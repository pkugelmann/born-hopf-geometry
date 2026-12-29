#!/usr/bin/env python3
"""Check publication bytes, edition provenance, source indices, and site links.

CI checks the external GitHub Release asset against local provenance records.
It does not download the archive or rerun proof reviews.
"""

import hashlib
import html.parser
import json
import pathlib
import re
import sys
from urllib.parse import unquote, urlsplit
import zipfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
DOC = ROOT / 'docs'
errors = []


class SiteHTML(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            self.ids.add(attrs['id'])
        if tag in ('a', 'link', 'script', 'img', 'iframe', 'source', 'base'):
            target = attrs.get('href') or attrs.get('src')
            if target:
                self.links.append((tag, target))


def need(ok, message):
    if not ok:
        errors.append(message)


def sha(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def check_archives(entries):
    archives = {entry['kind']: entry for entry in entries}
    need(len(archives) == len(entries), 'Duplicate archive kinds')
    need(len({entry['name'] for entry in archives.values()}) == len(archives), 'Duplicate archive names')
    for kind, entry in archives.items():
        name = entry['name']
        need(name == pathlib.Path(name).name and name.endswith('.zip'), f'Invalid archive name: {name}')
        need(re.fullmatch(r'[a-f0-9]{64}', entry['sha256']), f'Invalid archive digest: {name}')
        need(entry['bytes'] > 0, f'Invalid archive size: {name}')
        if kind == 'parent-papers':
            link = urlsplit(entry['sitePath'])
            prefix = '/pkugelmann/born-hopf-geometry/releases/download/'
            path = unquote(link.path)
            asset = path.removeprefix(prefix).split('/')
            need(link.scheme == 'https' and link.netloc == 'github.com' and path.startswith(prefix)
                 and len(asset) == 2 and asset[0] not in ('', '.', '..') and asset[1] == name
                 and not (link.query or link.fragment), f'Invalid external GitHub Release asset: {name}')
            continue
        expected_path = f'data/{name}'
        need(entry['sitePath'] == expected_path, f'Invalid local archive path: {entry["sitePath"]}')
        local = DOC / expected_path
        size = local.stat().st_size
        need(size == entry['bytes'], f'Archive size mismatch: {name}')
        need(size <= 100 * 1024 * 1024, f'Archive exceeds GitHub single-file limit: {name}')
        need(sha(local) == entry['sha256'], f'Archive SHA-256 mismatch: {name}')
    return archives


def member_sha(bundle, member):
    return hashlib.sha256(bundle.read(member)).hexdigest()


def verify_papers(papers, book, receipt, source, pdf):
    by_code = {paper['code']: paper for paper in papers}
    records = book['active_source_papers']
    publications = receipt['publications']
    need(len(by_code) == len(papers), 'Duplicate paper codes in website manifest')
    need(by_code.keys() == records.keys() == publications.keys(), 'Website, author, and build paper inventories differ')
    need(receipt['manuscripts'] == len(records), 'Build receipt manuscript count mismatch')
    need(receipt['pages'] == sum(row['pdf_pages'] for row in records.values()), 'Build receipt total page count mismatch')
    pdfs = {row['pdf'] for row in records.values()}
    tex = {row['source_file'] for row in records.values()}
    need(len(pdfs) == len(tex) == len(records), 'Duplicate filenames in author inventory')
    need({p.name for p in (DOC / 'manuscripts').glob('Paper*.pdf')} == pdfs,
         'Unexpected superseded or missing paper PDFs')
    need({p.name for p in (DOC / 'manuscripts').glob('Paper[1-7][A-G]-*.tex')}
         - {book['historical_math_import']['file']} == tex, 'Unexpected superseded or missing primary TeX sources')
    need({name for name in pdf.namelist() if name.endswith('.pdf')} == {f'pdf/{name}' for name in pdfs},
         'Author PDF bundle contents differ from author inventory')
    for code, record in records.items():
        paper, publication = by_code[code], publications[code]
        for field, web_hash, name, digest, bundle, member in (
            ('source', 'sourceSha256', record['source_file'], record['source_sha256'], source, record['source_file']),
            ('pdf', 'pdfSha256', record['pdf'], record['pdf_sha256'], pdf, f'pdf/{record["pdf"]}'),
        ):
            path = f'manuscripts/{name}'
            need(paper[field] == path and paper[web_hash] == digest, f'{code}: website {field} differs from author manifest')
            need(member_sha(bundle, member) == digest, f'{code}: {field} author ZIP digest mismatch')
            need(sha(DOC / path) == digest, f'{code}: published {field} differs from author ZIP')
        need(publication['file'] == record['pdf'] and publication['pages'] == paper['pages'] == record['pdf_pages'],
             f'{code}: build receipt or website PDF page count mismatch')
        audit = paper.get('audit')
        if audit:
            need((DOC / audit).is_file(), f'{code}: missing companion audit page')


def verify_author_edition(manifest, archives):
    release = manifest['papersRelease']
    prefix = f'Born-Hopf-Geometry-{release.replace("_", ".")}'
    source_entry, pdf_entry = archives['author-source'], archives['author-pdfs']
    need(source_entry['name'] == f'{prefix}-Source.zip' and pdf_entry['name'] == f'{prefix}-PDFs.zip',
         'Website names different author bundle editions')
    need(manifest['sourceReleaseSha256'] == source_entry['sha256'], 'Website author source digest mismatch')
    with zipfile.ZipFile(DOC / source_entry['sitePath']) as source, zipfile.ZipFile(DOC / pdf_entry['sitePath']) as pdf:
        book_name = f'Paper00-CurrentSourceManifest-{release}.json'
        values = []
        for key, name in (
            ('sourceManifest', book_name),
            ('sourceAnchorMap', f'Paper00-CurrentSourceAnchorMap-{release}.json'),
            ('buildVerification', f'Paper00-BuildVerification-{release}.json'),
        ):
            raw = source.read(name)
            need((DOC / manifest[key]).read_bytes() == raw, f'Published metadata differs from author ZIP: {name}')
            values.append(json.loads(raw))
        book, anchor_map, receipt = values
        need(book['release'] == anchor_map['release'] == receipt['edition'] == release,
             'Author manifest, anchor map, and build receipt identify different editions')
        need(receipt['source_manifest_sha256'] == member_sha(source, book_name),
             'Build receipt does not bind the author source manifest')
        verify_papers(manifest['papers'], book, receipt, source, pdf)
        active, imported, source_lines = {}, {}, {}
        records = book['active_source_papers']
        historical = book['historical_math_import']
        need(member_sha(source, historical['file']) == historical['sha256'], 'Historical mathematics import digest mismatch')
        need(sha(DOC / 'manuscripts' / historical['file']) == historical['sha256'], 'Published historical import differs from author ZIP')
        for label, anchor in anchor_map['claims'].items():
            filename = anchor['source_file']
            if anchor['scope'] == 'active':
                need(records[anchor['paper']]['source_file'] == filename, f'{label}: wrong current paper file')
                active[label] = anchor
            elif anchor['scope'] == 'historical_math_import':
                need(filename == historical['file'], f'{label}: wrong historical import source file')
                imported[label] = anchor
            else:
                need(False, f'{label}: unknown author anchor scope {anchor["scope"]}')
            if filename not in source_lines:
                source_lines[filename] = source.read(filename).decode('utf-8').splitlines()
            lines = source_lines[filename]
            line = anchor['line']
            need(isinstance(line, int) and 0 < line <= len(lines) and f'\\label{{{label}}}' in lines[line - 1],
                 f'Invalid exact source anchor {label}: {filename}:{line}')
        need(len(active) == book['source_label_count'] == receipt['source_labels'], 'Author active anchor count mismatch')
        need(len(imported) == receipt['historical_import_labels'] == manifest['explorerCounts']['historicalImportLabels'],
             'Author historical import anchor count mismatch')
    return book, active


def verify_companions(manifest, archives, book):
    parent, atlas, audits, network = (archives[kind] for kind in ('parent-papers', 'dag', 'proof-audits', 'geometry'))
    parent_name = f'Paper00-PapersMinimal-{manifest["parentPapersRelease"]}.zip'
    need(parent['name'] == book['parent_archive'] == parent_name and
         parent['sha256'] == book['parent_archive_sha256'] == manifest['parentPapersSha256'],
         'Author edition parent PapersMinimal archive mismatch')
    need(atlas['name'] == book['historical_atlas'] and atlas['sha256'] == book['historical_atlas_sha256'],
         'Author edition atlas archive mismatch')
    need(audits['name'] == book['historical_proof_audit'] and audits['sha256'] == book['historical_proof_audit_sha256'],
         'Author edition audit archive mismatch')
    with zipfile.ZipFile(DOC / atlas['sitePath']) as dag:
        release = json.loads(dag.read(f'DAG/ActiveRelease-{manifest["dagRelease"]}.json'))
        need(release['release'] == manifest['dagRelease'] and release['archive'] == atlas['name'],
             'Website names a different DAG edition from the archive')
        need(release['source_release'] == parent['name'] and release['source_archive_sha256'] == parent['sha256'],
             'DAG release does not bind the authenticated PapersMinimal parent')
        audit_archive = release['proof_audit_archive']
        need(audit_archive['archive'] == audits['name'] and audit_archive['sha256'] == audits['sha256'],
             'DAG release does not bind the companion audit archive')
        registry = release['current_registered_audit_layers']
        need(member_sha(dag, registry) == release['current_registered_audit_layers_sha256'],
             'DAG audit layer registry digest mismatch')
        layers = json.loads(dag.read(registry))
        need(layers['proofchain_audits_external'] == audits['name'] and layers['proofchain_audits_sha256'] == audits['sha256'],
             'DAG audit layer registry binds a different audit archive')
        graph = release['historical_canonical_graph']
        need(member_sha(dag, graph) == release['historical_canonical_sha256'], 'Inherited canonical graph digest mismatch')
        nodes = json.loads(dag.read(graph))['nodes']
    audit_root = f'Paper00-ProofChainAudits-{manifest["auditRelease"]}'
    need(audits['name'] == f'{audit_root}.zip', 'Website audit edition differs from the companion audit archive')
    with zipfile.ZipFile(DOC / audits['sitePath']) as bundle:
        index = json.loads(bundle.read(f'{audit_root}/{audit_archive["current_index"]}'))
        need(index['release'] == audits['name'] and index['paired_atlas'] == atlas['name'] and
             index['source_release'] == parent['name'] and index['source_release_sha256'] == parent['sha256'] and
             index['source_manifest_sha256'] == release['external_source_manifest_sha256'],
             'Audit index identifies a different source or paired atlas')
        for audit in manifest['audits']:
            need((DOC / audit['href']).is_file(), f'Missing report page {audit["href"]}')
            original = DOC / 'verification/reports' / audit['name']
            need(sha(original) == member_sha(bundle, f'{audit_root}/{audit["name"]}'),
                 f'Published audit differs from archive: {audit["name"]}')
    geometry_root = f'Paper00-S3StructureNetwork-{manifest["geometryRelease"]}'
    need(network['name'] == f'{geometry_root}.zip', 'Website geometry edition differs from the companion network')
    with zipfile.ZipFile(DOC / network['sitePath']) as bundle:
        data = json.loads(bundle.read(f'{geometry_root}/MANIFEST.json'))
        geometry_source = f'Paper00-PapersMinimal-{manifest["geometrySourceRelease"]}.zip'
        need(data['archive_root'] == geometry_root and data['paper_owner_snapshot'] == geometry_source,
             'Geometry network has a different edition or paper-owner snapshot')
        diagrams = {pathlib.Path(row['path']).name: row for row in data['files'] if row['path'].endswith('.svg')}
        need(set(manifest['diagrams']) == diagrams.keys(), 'Geometry network diagram inventory mismatch')
        for name, row in diagrams.items():
            need(sha(DOC / 'geometry' / name) == row['sha256'] == member_sha(bundle, f'{geometry_root}/{row["path"]}'),
                 f'Published geometry diagram differs from archive: {name}')
    return {node['id'] for node in nodes if node.get('id')}


def read_js(name, assignment):
    contents = (DOC / 'assets' / name).read_text(encoding='utf-8')
    return json.loads(contents.split(assignment, 1)[1].strip().rstrip(';'))


def check_indices(manifest, active_anchors, canonical_nodes):
    browser = read_js('explorer-data.js', 'window.BH_EXPLORER=')
    catalog = read_js('catalog.js', 'window.BH_CATALOG=')
    counts = browser['counts']
    need(counts == manifest['explorerCounts'], 'Website and explorer counts differ')
    need(catalog['papers'] == manifest['papers'] and catalog['archives'] == manifest['archives'],
         'Browser catalog differs from the publication inventory')
    need(catalog['release'] == manifest['papersRelease'].replace('_', '.'), 'Browser catalog edition mismatch')
    for browser_key, manifest_key in (
        ('sourceRelease', 'papersRelease'), ('integrationRelease', 'parentPapersRelease'),
        ('dagRelease', 'dagRelease'), ('auditsRelease', 'auditRelease'),
    ):
        need(browser[browser_key] == manifest[manifest_key], f'Explorer {browser_key} edition mismatch')
    need(counts['papers'] == len(manifest['papers']), 'Explorer paper count mismatch')
    for count_field, item_field in (
        ('anchors', 'labels'), ('canonicalNodes', 'nodes'), ('obligations', 'obligations'),
        ('reports', 'audits'), ('diagrams', 'diagrams'),
    ):
        need(counts[count_field] == len(browser[item_field]), f'Explorer {count_field} count mismatch')
    labels = {row['id']: row for row in browser['labels']}
    nodes = {row['id']: row for row in browser['nodes']}
    need(len(labels) == len(browser['labels']) and labels.keys() == active_anchors.keys(),
         'Explorer source labels differ from the active author anchor map')
    need(len(nodes) == len(browser['nodes']) and nodes.keys() == canonical_nodes,
         'Explorer canonical nodes differ from the inherited DAG graph')
    need(sum(bool(row['new']) for row in labels.values()) == counts['newLabels'], 'Explorer integration label count mismatch')
    for label in labels.keys() & active_anchors.keys():
        row, expected = labels[label], active_anchors[label]
        need((row['paper'], row['file'], row['line']) == (expected['paper'], expected['source_file'], expected['line']),
             f'Explorer label points to the wrong edition location: {label}')
    for label, node in nodes.items():
        current = active_anchors.get(label)
        need(bool(node['current_anchor']) == bool(current), f'DAG node anchor state mismatch: {label}')
        if current:
            need((node['source_file'], node['source_line']) == (current['source_file'], current['line']),
                 f'DAG node points to the wrong current source: {label}')



def check_html_links():
    parsed = {}
    for path in DOC.rglob('*.html'):
        page = SiteHTML()
        page.feed(path.read_text(encoding='utf-8'))
        parsed[path.resolve()] = page
    for path, page in parsed.items():
        base = path.parent
        for tag, link in page.links:
            if tag == 'base':
                base = (path.parent / link).resolve()
                continue
            parts = urlsplit(link)
            if parts.scheme or parts.netloc:
                continue
            relative = unquote(parts.path)
            dest = (base / relative).resolve() if relative else path
            location = path.relative_to(ROOT)
            if not dest.exists():
                need(False, f'{location}: broken link {link}')
            elif DOC not in dest.parents and dest != DOC:
                need(False, f'{location}: link escapes site {link}')
            elif parts.fragment and dest in parsed and path.parent == DOC:
                # Audit transcriptions may contain historical Markdown fragment references.
                need(unquote(parts.fragment) in parsed[dest].ids, f'{location}: broken anchor {link}')
    return len(parsed)


def check_historical_assets(manifest):
    historical_dir = DOC / 'historical'
    history = json.loads((historical_dir / 'manifest.json').read_text(encoding='utf-8'))
    need(history['schemaVersion'] == 1, 'Unknown historical archive manifest format')
    reference = history['referenceArchive']
    if reference['release'] == manifest['parentPapersRelease']:
        need(reference['sha256'] == manifest['parentPapersSha256'], 'Historical reference archive SHA-256 mismatch')
    expected_kinds = {'pdf', 'source', 'deprecation-notice', 'historical-xref'}
    records = history['files']
    need(len(records) == len(expected_kinds) and {row['kind'] for row in records} == expected_kinds,
         'Incomplete historical archive inventory')
    for row in records:
        path = (DOC / row['path']).resolve()
        if path.parent != historical_dir or path.name != pathlib.PurePosixPath(row['member']).name:
            need(False, f'Invalid historical publication path: {row["path"]}')
            continue
        need(path.stat().st_size == row['bytes'] and sha(path) == row['sha256'],
             f'Historical asset bytes differ from the archive: {row["path"]}')


def check_visual_guide():
    index = json.loads((ROOT / 'content' / 'visuals.json').read_text(encoding='utf-8'))
    asset_dir = DOC / 'figures' / 'xposts'
    topics = index['topics']
    slugs = {topic['slug'] for topic in topics}
    cards = [card for topic in topics for card in topic['cards']]
    need(len(slugs) == len(topics), 'Duplicate visual topic')
    need(len({card['id'] for card in cards}) == len(cards), 'Duplicate visual card ID')
    gallery = (DOC / 'visuals.html').read_text(encoding='utf-8')
    for topic in topics:
        slug = topic['slug']
        need(gallery.count(f'id="{slug}"') == 1 and f'href="#{slug}"' in gallery,
             f'Missing or duplicate gallery topic: {slug}')
        page = DOC / f'visuals-{topic["slug"]}.html'
        need(page.is_file(), f'Missing visual topic page: {topic["slug"]}')
        if page.is_file():
            markup = page.read_text(encoding='utf-8')
            for card in topic['cards']:
                need(f'id="{card["id"]}"' in markup, f'Missing visual in its published topic: {card["id"]}')
    for card in cards:
        image = f'src="{card["src"]}" width="{card["width"]}" height="{card["height"]}"'
        need(gallery.count(f'id="{card["id"]}"') == 1 and gallery.count(image) == 1,
             f'Missing or duplicate full gallery card: {card["id"]}')
        path = (DOC / card['src']).resolve()
        need(path.parent == asset_dir and path.name == f'{card["id"]}.png', f'Unexpected visual path: {card["src"]}')
        need(bool(card['title'].strip() and card['text'].strip() and card['alt'].strip()),
             f'Visual lacks readable text: {card["id"]}')
        with path.open('rb') as asset:
            header = asset.read(24)
        size = (int.from_bytes(header[16:20], 'big'), int.from_bytes(header[20:24], 'big'))
        need(header[:8] == b'\x89PNG\r\n\x1a\n' and size == (card['width'], card['height']),
             f'Visual dimensions differ from the source: {card["id"]}')
        need(sha(path) == card['sha256'], f'Visual bytes differ from the source: {card["id"]}')
    table = index['massTable']
    need(sha(DOC / table['src']) == table['sha256'], 'Particle comparison CSV differs from the source')
    return len(cards), len(topics)


def main():
    manifest = json.loads((DOC / 'data/manifest.json').read_text(encoding='utf-8'))
    archives = check_archives(manifest['archives'])
    book, active_anchors = verify_author_edition(manifest, archives)
    canonical_nodes = verify_companions(manifest, archives, book)
    check_indices(manifest, active_anchors, canonical_nodes)
    check_historical_assets(manifest)
    visual_count, topic_count = check_visual_guide()
    for visual in manifest.get('newVisuals', []):
        path = DOC / visual['path']
        need(sha(path) == visual['sha256'], f'Visual digest mismatch: {path}')
    html_pages = check_html_links()
    for name in (
        'index.html', 'start.html', 'visuals.html', 'ideas.html', 'matter.html', 'papers.html', 'paper.html', 'framework.html',
        'observables.html', 'pathways.html', 'updates.html', 'research.html', 'geometry.html',
        'verification.html', 'downloads.html', 'about.html', 'glossary.html', '.nojekyll',
    ):
        need((DOC / name).is_file(), f'Missing publication entry {name}')
    need((ROOT / '.github/workflows/pages.yml').is_file(), 'GitHub Pages workflow absent')
    print(f"Checked {len(manifest['papers'])} current paper pairs, {len(manifest['audits'])} reports, "
          f"{html_pages} HTML pages, {len(manifest['diagrams'])} SVGs, {len(active_anchors)} exact active anchors "
          f"and {len(archives)} archive records. Checked {visual_count} visual cards across {topic_count} topics.")


if __name__ == '__main__':
    try:
        main()
    except (OSError, KeyError, ValueError, zipfile.BadZipFile) as exc:
        need(False, f'Cannot read or validate publication data: {exc}')
    if errors:
        for error in errors[:100]:
            print('FAIL:', error)
        print('TOTAL:', len(errors), 'integrity/navigation failures')
        sys.exit(1)
    print('PASS: author edition bytes, edition-specific archive provenance, source anchors, and site links.')
