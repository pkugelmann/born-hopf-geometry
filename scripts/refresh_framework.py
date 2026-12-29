#!/usr/bin/env python3
"""Import the author edition and its version-bound research companions."""

import argparse
from collections import Counter
from contextlib import ExitStack
import hashlib
import html
import json
from pathlib import Path, PurePosixPath
import re
import shutil
from tempfile import TemporaryDirectory
from urllib.parse import unquote, urlsplit
from zipfile import ZipFile

import mistune

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / 'docs'
REPOSITORY = 'https://github.com/pkugelmann/born-hopf-geometry'
BLOB_LIMIT = 100 * 1024 * 1024
H = lambda value: html.escape(str(value), quote=True)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def sha256(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def verify_hash(digest, expected, description):
    require(digest == expected, 'SHA-256 mismatch: ' + str(description))


def read_json(archive, member):
    return json.loads(archive.read(member))


def write_browser_data(path, variable, value):
    data = json.dumps(value, ensure_ascii=False, separators=(',', ':'))
    path.write_text(f'window.{variable}={data};\n', encoding='utf-8')


def members(archive):
    files = [entry.filename for entry in archive.infolist() if not entry.is_dir()]
    for name in files:
        path = PurePosixPath(name)
        require(not path.is_absolute() and '..' not in path.parts and '\\' not in name, 'Unsafe ZIP path: ' + name)
    require(len(files) == len(set(files)), 'Duplicate ZIP member: ' + str(archive.filename))
    return set(files)


def release_archive(path, digest, kind, version, stage, edition):
    size = path.stat().st_size
    if kind == 'parent-papers' and size >= BLOB_LIMIT:
        location = f'{REPOSITORY}/releases/download/{edition}/{path.name}'
        publishing = 'GitHub Release asset'
    else:
        require(size < BLOB_LIMIT, 'Archive exceeds GitHub blob limit: ' + path.name)
        location = f'data/{path.name}'
        publishing = 'Direct site download'
        shutil.copyfile(path, stage / location)
    return {'kind': kind, 'name': path.name, 'version': version, 'bytes': size,
            'sha256': digest, 'sitePath': location, 'publishing': publishing}


def prepare_manuscripts(source, pdfs, records, source_names, stage, previous):
    title_rows = re.findall(r'^\| [IVX]+-[A-G] \| \[([^\]]+)\]\(pdf/([^/)]+\.pdf)\) \| (\d+) \|$',
                            pdfs.read('READ-ME.md').decode('utf-8'), re.M)
    titles = {pdf: (title, int(pages)) for title, pdf, pages in title_rows}
    require(len(titles) == len(previous) == len(records) == 31, 'Incomplete author edition manuscript inventory')
    directory = stage / 'manuscripts'
    files = {name: source.read(name) for name in sorted(source_names) if '/' not in name}
    for name, data in files.items():
        (directory / name).write_bytes(data)
    papers = []
    for code, record in records.items():
        tex = record['source_file']
        pdf = record['pdf']
        require(PurePosixPath(tex).name == tex and PurePosixPath(pdf).name == pdf, 'Unexpected manuscript path')
        pdf_bytes = pdfs.read('pdf/' + pdf)
        verify_hash(hashlib.sha256(files[tex]).hexdigest(), record['source_sha256'], tex)
        verify_hash(hashlib.sha256(pdf_bytes).hexdigest(), record['pdf_sha256'], pdf)
        title, pages = titles[pdf]
        require(pages == record['pdf_pages'], 'Page count disagrees for ' + pdf)
        (directory / pdf).write_bytes(pdf_bytes)
        papers.append({**previous[code], 'title': title,
                       'source': 'manuscripts/' + tex, 'pdf': 'manuscripts/' + pdf,
                       'sourceSha256': record['source_sha256'], 'pdfSha256': record['pdf_sha256'],
                       'pages': pages, 'pdfVersion': pdf.rsplit('-v', 1)[1][:-4].replace('_', '.'),
                       'rebuildStatus': 'Author publication edition. See the production verification record.'})
    review = 'Paper00-PublicationReview-v1_0.md'
    if review in pdfs.namelist():
        (directory / review).write_bytes(pdfs.read(review))
    return papers, files


def validate_anchors(anchor_map, records, files, build):
    lines = {}
    scopes = Counter()
    for label, record in anchor_map.items():
        filename = record['source_file']
        owner = records[record['paper']]
        scope = record['scope']
        if scope == 'active':
            require(filename == owner['source_file'], 'Active anchor has a different owner file: ' + label)
        scopes[scope] += 1
        if filename not in lines:
            lines[filename] = files[filename].decode('utf-8').splitlines()
        line = record['line']
        require(isinstance(line, int) and 0 < line <= len(lines[filename])
                and re.search(r'\\label\s*\{' + re.escape(label) + r'\}', lines[filename][line - 1]),
                f'Invalid exact source anchor {label}: {filename}:{line}')
    require(scopes == {'active': build['source_labels'], 'historical_math_import': build['historical_import_labels']},
            'Author anchor scopes disagree with production verification')
    return {label: row for label, row in anchor_map.items() if row['scope'] == 'active'}


def report_page(title, body, original, edition, template):
    head, rest = re.split(r'<main id="main"(?: tabindex="-1")?>', template, maxsplit=1)
    foot = rest.split('</main>', 1)[1]
    head = head.replace('<head>', '<head><base href="../../">', 1)
    head = re.sub(r'<title>.*?</title>', f'<title>{H(title)} · Born–Hopf Geometry</title>', head)
    main = f'''<section class="page-hero"><div class="container">
<div class="eyebrow"><a class="micro-link" href="verification.html">← Verification</a> · {H(edition)}</div>
<h1 style="font-size:clamp(2rem,3.4vw,3.25rem)">{H(title)}</h1>
<a class="btn btn-secondary" download href="{H(original)}">Original Markdown ↓</a>
</div></section><div class="container page-section">
<article class="prose report-prose">{body}</article></div>'''
    return head + '<main id="main" tabindex="-1">' + main + '</main>' + foot


class ArchiveMarkdown(mistune.HTMLRenderer):
    """Keep archive-local citations usable in a site-rooted HTML report."""

    def __init__(self, targets):
        super().__init__(escape=True)
        self.targets = targets

    def link(self, text, url, title=None):
        parts = urlsplit(url)
        if parts.scheme or url.startswith('#'):
            return super().link(text, url, title)
        target = self.targets(unquote(parts.path))
        if target:
            return super().link(text, target + ('#' + parts.fragment if parts.fragment else ''), title)
        # Mistune treats mathematical expressions such as [G_u,G_v](x) as links.
        return f'[{text}]({H(url)})'


def prepare_audits(archive, root, allowed, stage, template, release):
    report_dir = stage / 'verification/reports'
    registry_dir = stage / 'verification/registries'
    protocol_dir = stage / 'verification/protocols'
    root_files = {name[len(root):] for name in allowed if name.startswith(root) and '/' not in name[len(root):]}
    reports = sorted(name for name in root_files if name.endswith('.md'))

    def target(relative):
        if relative in reports:
            return 'verification/reports/' + relative[:-3] + '.html'
        member = root + relative
        if member in allowed:
            destination = registry_dir / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_bytes(archive.read(member))
            return 'verification/registries/' + relative
        return None

    for name in sorted(root_files):
        if name.endswith('.json'):
            target(name)

    markdown = mistune.create_markdown(renderer=ArchiveMarkdown(target), plugins=['table', 'strikethrough', 'url'])
    report_index = []
    paper_audits = {}
    for name in reports:
        raw = archive.read(root + name)
        (report_dir / name).write_bytes(raw)
        out = name[:-3] + '.html'
        href = 'verification/reports/' + out
        title = name[:-3].replace('-', ' ')
        (report_dir / out).write_text(report_page(title, markdown(raw.decode('utf-8-sig')),
                                                'verification/reports/' + name, release.replace('_', '.'), template), encoding='utf-8')
        match = re.match(r'(Paper[1-7][A-G])-(?:ExceptionalGeometry)?ProofChainAudit-v', name)
        code = match.group(1) if match else 'Cross-paper'
        if match:
            require(code not in paper_audits, 'Multiple root reports for ' + code)
            paper_audits[code] = href
        report_index.append({'name': name, 'paper': code, 'href': href, 'release': release})

    protocol_markdown = mistune.create_markdown(renderer=ArchiveMarkdown(lambda _: None),
                                                plugins=['table', 'strikethrough', 'url'])
    for path in sorted((ROOT / 'content/protocols').glob('*.md')):
        shutil.copyfile(path, protocol_dir / path.name)
        out = protocol_dir / (path.stem + '.html')
        out.write_text(report_page(path.stem.replace('-', ' '), protocol_markdown(path.read_text(encoding='utf-8')),
                                   'verification/protocols/' + path.name, 'Verification protocol', template), encoding='utf-8')
    return report_index, paper_audits


def prepare_geometry(archive, root, allowed, stage, version):
    path = stage / 'geometry'
    diagrams = []
    seen = set()
    for member in sorted(allowed):
        if member.endswith('.svg'):
            name = PurePosixPath(member).name
            require(name not in seen, 'Duplicate geometry diagram filename: ' + name)
            seen.add(name)
            svg = archive.read(member)
            (path / name).write_bytes(svg)
            diagrams.append({'file': name, 'name': name.removesuffix('.svg').replace('_', ' ').replace('batch', 'Batch '),
                             'sha256': hashlib.sha256(svg).hexdigest()})
    (path / f'Paper00-S3StructureNetwork-README-{version}.md').write_bytes(archive.read(root + 'README.md'))
    return diagrams


def prepare_issues(audits, audit_root, audit_index, dag, atlas, current, stage, edition):
    registry_dir = stage / 'verification/registries'
    registry_path = 'verification/registries/'
    layer_member = audit_root + audit_index['current_audit_layer']
    layer_raw = audits.read(layer_member)
    verify_hash(hashlib.sha256(layer_raw).hexdigest(), audit_index['current_audit_layer_sha256'], layer_member)
    layer = json.loads(layer_raw)
    interface_member = str(PurePosixPath(layer_member).parent / layer['open_interfaces'])
    interface_raw = audits.read(interface_member)
    interface_name = PurePosixPath(interface_member).name
    (registry_dir / interface_name).write_bytes(interface_raw)
    interfaces = json.loads(interface_raw)['items']
    require([row['id'] for row in interfaces] == audit_index['current_operation_centered_open_interfaces'],
            'Current operation-centered issue index does not match the audit interface registry')
    records = []
    for row in interfaces:
        owners = {current[label]['paper'] for label in row['anchors'] if label in current}
        records.append({'id': row['id'], 'paper': next(iter(owners)) if len(owners) == 1 else 'Cross-paper',
                        'status': row['status'], 'description': row['scope'], 'edition': edition,
                        'href': registry_path + interface_name, 'scope': 'Recorded open interface'})

    graph_raw = dag.read(atlas['current_audit_graph'])
    verify_hash(hashlib.sha256(graph_raw).hexdigest(), atlas['current_audit_graph_sha256'], atlas['current_audit_graph'])
    graph_name = PurePosixPath(atlas['current_audit_graph']).name
    (registry_dir / graph_name).write_bytes(graph_raw)
    audit_graph = json.loads(graph_raw)
    for issue_id, row in audit_graph['issues'].items():
        origin = row.get('first_origin') or row.get('origin') or {}
        paper = origin.get('paper') if isinstance(origin, dict) else None
        if not paper and row.get('source_file'):
            paper = row['source_file'].split('-')[0]
        description = (row.get('exact_obligation') or row.get('disposition_or_remaining_obligation')
                       or row.get('remaining') or row.get('disposition') or row.get('resolution'))
        if not isinstance(description, str):
            description = 'See the original audit graph for this issue and its source-specific resolution.'
        status = row.get('status') or row.get('lifecycle') or ('OPEN' if row.get('open') else 'See registry')
        records.append({'id': issue_id, 'paper': paper or 'Cross-paper', 'status': status,
                        'description': description, 'href': registry_path + graph_name,
                        'edition': atlas['release'].replace('_', '.'), 'scope': 'Inherited reviewed graph issue'})
    require(len(records) == len({row['id'] for row in records}), 'Duplicate browser audit issue IDs')
    return records


def publish_staged(stage, relative_paths):
    """Restore the previous managed files if a directory swap fails."""
    backup = stage / 'backup'
    swaps = []
    try:
        for path in relative_paths:
            target = DOC / path
            saved = backup / path
            saved.parent.mkdir(parents=True, exist_ok=True)
            if target.exists():
                target.replace(saved)
            swaps.append((target, saved))
            (stage / path).replace(target)
    except BaseException:
        for target, saved in reversed(swaps):
            if target.is_dir():
                shutil.rmtree(target)
            elif target.exists():
                target.unlink()
            if saved.exists():
                saved.replace(target)
        raise


def refresh(args):
    paths = {key: getattr(args, key).resolve() for key in ('source', 'pdfs', 'papers', 'audits', 'dag', 'geometry')}
    hashes = {key: sha256(path) for key, path in paths.items()}
    checksums = {Path(name).name: digest for digest, name in
                 (line.split(maxsplit=1) for line in args.checksums.read_text(encoding='utf-8').splitlines() if line.strip())}
    for key in ('source', 'pdfs'):
        verify_hash(hashes[key], checksums[paths[key].name], paths[key].name)
    with ExitStack() as context:
        zips = {key: context.enter_context(ZipFile(path)) for key, path in paths.items()}
        zip_members = {key: members(archive) for key, archive in zips.items()}
        source, pdfs, parent, audits, dag, geometry = (zips[key] for key in paths)
        versions = {key: re.search(r'(v\d+_\d+)\.zip$', paths[key].name).group(1)
                    for key in ('papers', 'audits', 'dag', 'geometry')}
        edition = re.search(r'-(v\d+\.\d+)-Source\.zip$', paths['source'].name).group(1)
        release = edition.replace('.', '_')
        source_manifest_name = f'Paper00-CurrentSourceManifest-{release}.json'
        source_anchor_name = f'Paper00-CurrentSourceAnchorMap-{release}.json'
        build_name = f'Paper00-BuildVerification-{release}.json'
        author_raw = source.read(source_manifest_name)
        author = json.loads(author_raw)
        build = read_json(source, build_name)
        verify_hash(hashlib.sha256(author_raw).hexdigest(), build['source_manifest_sha256'], source_manifest_name)
        require(author['release'] == build['edition'] == release, 'Publication edition metadata disagrees')
        for key, name, digest in [('papers', 'parent_archive', 'parent_archive_sha256'),
                                  ('dag', 'historical_atlas', 'historical_atlas_sha256'),
                                  ('audits', 'historical_proof_audit', 'historical_proof_audit_sha256')]:
            require(paths[key].name == author[name], 'Wrong companion archive: ' + paths[key].name)
            verify_hash(hashes[key], author[digest], paths[key].name)
        parent_version = versions['papers']
        parent_name = f'Paper00-CurrentSourceManifest-{parent_version}.json'
        parent_raw = parent.read(parent_name)
        parent_manifest = json.loads(parent_raw)
        require(parent_manifest['structure_release'] == paths['geometry'].name, 'Unexpected geometry companion')
        atlas = read_json(dag, f'DAG/ActiveRelease-{versions["dag"]}.json')
        verify_hash(hashes['papers'], atlas['source_archive_sha256'], paths['papers'].name)
        verify_hash(hashlib.sha256(parent_raw).hexdigest(), atlas['external_source_manifest_sha256'], parent_name)
        verify_hash(hashes['audits'], atlas['proof_audit_archive']['sha256'], paths['audits'].name)
        audit_root = paths['audits'].stem + '/'
        audit_index = read_json(audits, audit_root + atlas['proof_audit_archive']['current_index'])
        verify_hash(hashes['papers'], audit_index['source_release_sha256'], audit_root)
        require(audit_index['paired_atlas'] == paths['dag'].name, 'Audit and atlas references disagree')
        geometry_root = paths['geometry'].stem + '/'
        geometry_manifest = read_json(geometry, geometry_root + 'MANIFEST.json')
        historical_owner = re.search(r'(v\d+_\d+)\.zip$', geometry_manifest['paper_owner_snapshot']).group(1)
        parent_anchor_raw = dag.read(atlas['current_source_anchor_map'])
        verify_hash(hashlib.sha256(parent_anchor_raw).hexdigest(), atlas['current_source_anchor_map_sha256'], atlas['current_source_anchor_map'])
        parent_anchors = json.loads(parent_anchor_raw)['claims']
        previous_version = re.search(r'(v\d+_\d+)\.zip$', parent_manifest['parent']).group(1)
        previous_anchors = read_json(dag, f'DAG/CurrentSourceAnchorMap-{previous_version}.json')['claims']
        integration_labels = parent_anchors.keys() - previous_anchors.keys()
        require(len(integration_labels) == atlas['new_source_label_count'], 'Parent integration label count disagrees')
        canonical_raw = dag.read(atlas['historical_canonical_graph'])
        verify_hash(hashlib.sha256(canonical_raw).hexdigest(), atlas['historical_canonical_sha256'], atlas['historical_canonical_graph'])
        canonical = json.loads(canonical_raw)
        historic_nodes = canonical['nodes']
        require(len(historic_nodes) == len({row['id'] for row in historic_nodes}), 'Duplicate historical DAG nodes')
        anchor_map = read_json(source, source_anchor_name)
        require(anchor_map['release'] == release, 'Author publication anchor map has a different edition')

        old_manifest = json.loads((DOC / 'data/manifest.json').read_text(encoding='utf-8'))
        previous = {row['code']: row for row in old_manifest['papers']}
        catalogue_text = (DOC / 'assets/catalog.js').read_text(encoding='utf-8')
        catalogue = json.loads(catalogue_text.split('window.BH_CATALOG=', 1)[1].strip().rstrip(';'))
        template = (DOC / 'index.html').read_text(encoding='utf-8')
        stage = Path(context.enter_context(TemporaryDirectory(prefix='born-hopf-framework-', dir=ROOT.parent)))
        for dirname in ('manuscripts', 'verification/reports', 'verification/protocols', 'verification/registries', 'geometry', 'assets', 'data'):
            (stage / dirname).mkdir(parents=True, exist_ok=True)
        papers, files = prepare_manuscripts(source, pdfs, author['active_source_papers'], zip_members['source'], stage, previous)
        require(sum(paper['pages'] for paper in papers) == build['pages'], 'Edition page count disagrees')
        current = validate_anchors(anchor_map['claims'], author['active_source_papers'], files, build)
        require(len(current) == author['source_label_count'], 'Author source label count disagrees')
        reports, paper_audits = prepare_audits(audits, audit_root, zip_members['audits'], stage, template, versions['audits'])
        audit_inventory = audit_index['latest_per_paper_reports']
        require(set(paper_audits) == set(audit_inventory) == {paper['code'] for paper in papers},
                'Incomplete paper audit inventory')
        for paper in papers:
            code = paper['code']
            witness = audit_inventory[code]
            require(paper_audits[code] == 'verification/reports/' + witness['file'][:-3] + '.html',
                    'Indexed audit filename disagrees for ' + code)
            verify_hash(sha256(stage / 'verification/reports' / witness['file']), witness['sha256'], witness['file'])
            paper['audit'] = paper_audits[code]
        old_registry = DOC / 'verification/registries/Paper00-RemainingProofObligations-v1_3.json'
        if old_registry.exists():
            shutil.copyfile(old_registry, stage / 'verification/registries' / old_registry.name)
        obligations = prepare_issues(audits, audit_root, audit_index, dag, atlas, current, stage,
                                     parent_version.replace('_', '.'))
        diagrams = prepare_geometry(geometry, geometry_root, zip_members['geometry'], stage, versions['geometry'])
        archives = [release_archive(paths[key], hashes[key], kind, label, stage, edition) for key, kind, label in (
            ('source', 'author-source', f'Author edition {edition} · LaTeX source'),
            ('pdfs', 'author-pdfs', f'Author edition {edition} · PDF series'),
            ('papers', 'parent-papers', 'PapersMinimal ' + parent_version.replace('_', '.')),
            ('audits', 'proof-audits', 'ProofChainAudits ' + versions['audits'].replace('_', '.')),
            ('dag', 'dag', 'DAG Atlas ' + versions['dag'].replace('_', '.')),
            ('geometry', 'geometry', 'S³ Structure Network ' + versions['geometry'].replace('_', '.')),
        )]
        titles = {row['id']: row.get('title', '') for row in historic_nodes}
        labels = [{'id': label, 'paper': row['paper'], 'line': row['line'], 'file': row['source_file'],
                   'reference_number': row.get('reference_number', ''), 'title': titles.get(label, ''),
                   'new': label in integration_labels} for label, row in current.items()]
        nodes = []
        for row in historic_nodes:
            anchor = current.get(row['id'])
            nodes.append({'id': row['id'], 'title': row.get('title', ''), 'paper': row.get('paper', ''),
                          'type': row.get('type', ''), 'current_anchor': bool(anchor),
                          'source_line': anchor['line'] if anchor else None,
                          'source_file': anchor['source_file'] if anchor else ''})
        counts = {'papers': len(papers), 'anchors': len(labels), 'canonicalNodes': len(nodes),
                  'obligations': len(obligations), 'reports': len(reports), 'diagrams': len(diagrams),
                  'newLabels': sum(row['new'] for row in labels), 'historicalImportLabels': build['historical_import_labels']}
        status = {'nodes': len(nodes), 'proofEdges': len(canonical['proof_edges']), 'strictEdges': len(canonical['strict_edges']),
                  'sourceLabels': len(labels), 'newLabelCount': counts['newLabels'],
                  'proofPromotions': atlas['new_proof_authorizations'], 'occurrencePromotions': int(atlas['physical_claim_promotion']),
                  'scopedRoutes': atlas['operation_centered_scoped_routes']}
        manifest = {**old_manifest, 'site': args.site_version, 'snapshotDate': args.snapshot_date,
                    'papersRelease': release, 'sourceReleaseSha256': hashes['source'],
                    'parentPapersRelease': parent_version, 'parentPapersSha256': hashes['papers'],
                    'integrationRelease': parent_version, 'auditRelease': versions['audits'],
                    'dagRelease': versions['dag'], 'geometryRelease': versions['geometry'],
                    'geometrySourceRelease': historical_owner,
                    'sourceManifest': 'manuscripts/' + source_manifest_name,
                    'sourceAnchorMap': 'manuscripts/' + source_anchor_name,
                    'buildVerification': 'manuscripts/' + build_name,
                    'publicationReview': 'manuscripts/Paper00-PublicationReview-v1_0.md',
                    'papers': papers, 'archives': archives, 'audits': reports,
                    'diagrams': [row['file'] for row in diagrams], 'explorerCounts': counts, 'atlasStatus': status,
                    'statusNote': (f'The current reader edition is {edition}. The audit and DAG companions retain '
                                   f'their {parent_version.replace("_", ".")} source binding. The production record verifies '
                                   'publication integrity. Physical claims retain their original scope and open inputs.')}
        (stage / 'data/manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        write_browser_data(stage / 'assets/explorer-data.js', 'BH_EXPLORER', {
            'sourceRelease': release, 'integrationRelease': parent_version, 'dagRelease': versions['dag'],
            'auditsRelease': versions['audits'], 'counts': counts, 'labels': labels, 'nodes': nodes,
            'obligations': obligations, 'audits': reports, 'diagrams': diagrams,
        })
        catalogue.update(papers=papers, release=edition, archives=archives, releaseName=f'Author edition {edition}')
        write_browser_data(stage / 'assets/catalog.js', 'BH_CATALOG', catalogue)
        publish_staged(stage, ('manuscripts', 'verification/reports', 'verification/registries',
                               'verification/protocols', 'geometry', 'data', 'assets/catalog.js', 'assets/explorer-data.js'))
    print(f'Imported {edition}: {len(papers)} manuscripts, {len(labels):,} source anchors, '
          f'{len(nodes):,} historical nodes, {len(obligations)} issue records and {len(reports)} audit archive documents.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('source', 'pdfs', 'checksums', 'papers', 'audits', 'dag', 'geometry'):
        parser.add_argument('--' + name, required=True, type=Path)
    parser.add_argument('--snapshot-date', required=True, help='Author publication date in YYYY-MM-DD format')
    parser.add_argument('--site-version', default='Paper00-GitHubPage-v1_6')
    refresh(parser.parse_args())


if __name__ == '__main__':
    main()
