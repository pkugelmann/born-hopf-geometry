#!/usr/bin/env python3
"""Verify sources and cross-paper navigation in a converged publication build."""

import argparse
from collections import Counter
from hashlib import file_digest
import json
from pathlib import Path
import re
import subprocess
from zipfile import ZipFile

from pypdf import PdfReader

LABEL = re.compile(r"\\label\{([^{}]+)\}")
AUX_LABEL = re.compile(r"^\\newlabel\{([^{}]+)\}\{\{", re.M)
LOG_PROBLEM = re.compile(
    r"(?:Reference|Citation).*undefined|undefined (?:references|citations)|"
    r"multiply[- ]defined|Label\(s\) may have changed|Rerun to get cross-references|"
    r"destination with the same identifier|name\{[^}]+\} has been referenced but does not exist|"
    r"Token not allowed in a PDF string|Missing character:|Package amsmath Warning|"
    r"between bookmark levels|Rerun to get citations correct|"
    r"Overfull \\[hv]box|Font shape.*undefined|Size substitutions",
    re.I,
)


def digest(path):
    with path.open("rb") as stream:
        return file_digest(stream, "sha256").hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def reference_numbers(aux):
    numbers = {}
    for match in AUX_LABEL.finditer(aux):
        start = match.end()
        depth = 1
        escaped = False
        for index in range(start, len(aux)):
            char = aux[index]
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == "{":
                depth += 1
            elif char == "}":
                depth -= 1
                if depth == 0:
                    numbers[match[1]] = aux[start:index]
                    break
            require(char != "\n", f"Unterminated auxiliary label {match[1]}")
    return numbers


def check_build(root, rows, atlas):
    labels = {}
    for key, row in rows.items():
        file = root / row["source_file"]
        require(digest(file) == row["source_sha256"], f"Source hash mismatch: {key}")
        log = file.with_suffix(".log").read_text(errors="replace")
        issue = LOG_PROBLEM.search(log)
        if issue:
            raise ValueError(f"LaTeX diagnostic in {key}: {issue.group(0)}")
        numbers = reference_numbers(file.with_suffix(".aux").read_text())
        inputs = [file]
        if key == "Paper1D":
            inputs.append(root / "Paper1D-M8MathematicalImports-v1_1.tex")
        for source in inputs:
            for number, line in enumerate(source.read_text().splitlines(), 1):
                content = re.split(r"(?<!\\)%", line, maxsplit=1)[0]
                for name in LABEL.findall(content):
                    require(name not in labels, f"Duplicate source label {name}")
                    require(name in numbers, f"Unexported source label: {name}")
                    labels[name] = {"paper": key, "source_file": source.name,
                                    "line": number, "reference_number": numbers[name],
                                    "scope": "active" if source == file else "historical_math_import"}
    if atlas:
        with ZipFile(atlas) as archive:
            old = json.loads(archive.read("DAG/CurrentSourceAnchorMap-v4_118.json"))["claims"]
        active = {key for key, label in labels.items() if label["scope"] == "active"}
        require(active == old.keys(),
                f"Anchor differences: +{sorted(active - old.keys())}, -{sorted(old.keys() - active)}")
        require(all(labels[key]["paper"] == old[key]["paper"] for key in active),
                "A source label moved to another owner")
    return labels


def check_printed_numbers(parent, manifest, root):
    require(digest(parent) == manifest["parent_archive_sha256"], "v4.118 archive hash mismatch")
    count = 0
    with ZipFile(parent) as archive:
        previous = json.loads(archive.read("Paper00-CurrentSourceManifest-v4_118.json"))
        for paper, row in previous["active_source_papers"].items():
            previous_aux = Path(row["source_file"]).with_suffix(".aux").name
            old = reference_numbers(archive.read("xref/" + previous_aux).decode())
            current_source = manifest["active_source_papers"][paper]["source_file"]
            current = reference_numbers((root / Path(current_source).with_suffix(".aux")).read_text())
            for label, number in old.items():
                require(current.get(label) == number, f"Printed number changed: {paper} {label}")
                count += 1
    return count


def check_destination(pdf, names, page_count, target):
    if isinstance(target, str):
        require(str(target) in names[pdf], f"Missing PDF destination {target!r} in {pdf}")
    else:
        require(target and 0 <= int(target[0]) < page_count[pdf], f"Invalid remote destination in {pdf}")


def check_pdfs(root, rows):
    readers = {row["pdf"]: PdfReader(root / row["pdf"]) for row in rows.values()}
    names = {name: reader.named_destinations for name, reader in readers.items()}
    counts = {name: len(reader.pages) for name, reader in readers.items()}
    report = {}
    for paper, row in rows.items():
        name = row["pdf"]
        reader = readers[name]
        require(not reader.is_encrypted and reader.metadata.title and reader.metadata.author,
                f"Missing publication metadata or encrypted PDF: {name}")
        require(counts[name] == row["pdf_pages"], f"Page count mismatch: {name}")
        require(digest(root / name) == row["pdf_sha256"], f"PDF digest mismatch: {name}")
        require(reader.outline, f"Missing PDF outline: {name}")
        links = Counter()
        for page in reader.pages:
            width, height = float(page.mediabox.width), float(page.mediabox.height)
            require(abs(width - 595.276) < 0.1 and abs(height - 841.890) < 0.1,
                    f"Non-A4 media box in {name}")
            for reference in page.get("/Annots", []):
                annotation = reference.get_object()
                if annotation.get("/Subtype") != "/Link":
                    continue
                if "/Dest" in annotation:
                    dest = annotation["/Dest"]
                    if isinstance(dest, str):
                        check_destination(name, names, counts, dest)
                    links["local"] += 1
                if "/A" not in annotation:
                    continue
                action = annotation["/A"]
                if action.get("/S") == "/GoToR":
                    target = action["/F"]
                    if not isinstance(target, str):
                        target = target.get("/UF", target.get("/F"))
                    require(target in readers, f"External manuscript link outside publication: {name} -> {target}")
                    check_destination(target, names, counts, action["/D"])
                    links["cross_paper"] += 1
                elif action.get("/S") == "/GoTo":
                    dest = action["/D"]
                    if isinstance(dest, str):
                        check_destination(name, names, counts, dest)
                    links["local"] += 1
                elif action.get("/S") == "/URI":
                    links["web"] += 1
        fonts = subprocess.check_output(["pdffonts", str(root / name)], text=True)
        for line in fonts.splitlines()[2:]:
            require(line.split()[-5] == "yes" and "Type 3" not in line,
                    f"Non-embedded or bitmap font in {name}: {line}")
        report[paper] = {"pages": counts[name], "links": dict(links), "file": name}
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--atlas", type=Path, help="Authenticated v4.118 Atlas archive")
    parser.add_argument("--parent", type=Path, help="v4.118 source archive for printed-number comparison")
    parser.add_argument("--report", type=Path)
    parser.add_argument("--anchors", type=Path)
    args = parser.parse_args()
    root = args.root.resolve()
    manifest_path = root / "Paper00-CurrentSourceManifest-v4_119.json"
    manifest = json.loads(manifest_path.read_text())
    if args.atlas:
        require(digest(args.atlas) == manifest["historical_atlas_sha256"], "v4.118 Atlas hash mismatch")
    labels = check_build(root, manifest["active_source_papers"], args.atlas)
    require(sum(row["scope"] == "active" for row in labels.values()) == manifest["source_label_count"],
            "Active source anchor count does not match the manifest")
    papers = check_pdfs(root, manifest["active_source_papers"])
    report = {
        "edition": manifest["release"],
        "source_manifest_sha256": digest(manifest_path),
        "manuscripts": len(papers),
        "source_labels": sum(label["scope"] == "active" for label in labels.values()),
        "historical_import_labels": sum(label["scope"] == "historical_math_import" for label in labels.values()),
        "pages": sum(row["pages"] for row in papers.values()),
        "local_pdf_links": sum(row["links"].get("local", 0) for row in papers.values()),
        "cross_paper_pdf_links": sum(row["links"].get("cross_paper", 0) for row in papers.values()),
        "publications": papers,
    }
    if args.parent:
        report["inherited_printed_numbers_verified"] = check_printed_numbers(args.parent, manifest, root)
    if args.report:
        args.report.write_text(json.dumps(report, indent=2) + "\n")
    if args.anchors:
        args.anchors.write_text(json.dumps({"release": manifest["release"], "claims": labels}, indent=2) + "\n")
    print(json.dumps({k: v for k, v in report.items() if k != "publications"}, indent=2))


if __name__ == "__main__":
    main()
