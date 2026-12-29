# Edit the public explanations without rewriting the science

Edit the sources in `content/`. The renderer regenerates the HTML pages in `docs/`.

| File | What it controls |
| --- | --- |
| `site.json` | Homepage heading, introductory paragraph, concept cards and research path |
| `home.md` | Homepage narrative |
| `start.md` | Illustrated introduction |
| `visuals.json` | Author-supplied visual topics, image paths, captions, descriptions and checksums |
| `matter.md` | Illustrated 2O/2I and hadron-source guide; its equations, source links and captions can be edited independently |
| `ideas.md` | Question-led introductions adapted from the X-post series; all scientific claims and source links are editable |
| `framework.md` | Main plain-language technical explanation |
| `pathways.md` | The six guided routes through the papers |
| `observables.md` | What measurements and predictions must ultimately be explained |
| `updates.md` | Author-edition changes, evidence lineage and remaining obligations |
| `glossary.md` | Definition of terms for scientifically curious readers |
| `protocols/*.md` | Original verification protocol sources (not rewritten by website editing) |

Place `{{visual:13-particle-carrier-01}}` on its own line in an explanation to reuse a visual and its text from `visuals.json`. The original PNGs live in `docs/figures/xposts/`. The Visual guide displays the original images below a topic overview, with a direct anchor for each topic and card.

The **2O/2I matter geometry** page is generated from `content/matter.md`, with images in `docs/figures/`. The 600-cell illustration can be recreated with `python scripts/build_polyhedral_figure.py` from the exact Paper I-B quaternions.

The **Key ideas** page is generated directly from `content/ideas.md`. Headings become browseable anchors automatically. The **Visual guide** groups the supplied v1.13 cards by topic, with the original captions and separate long descriptions for the particle diagrams.

The paper catalog, audit browser, source anchors, geometry network, PDF series and archive downloads are generated from the versioned inputs by `scripts/refresh_framework.py`.

## Publish text edits on GitHub

Edit a Markdown file on GitHub, commit to `main`, and the Pages Actions workflow runs `scripts/render_content.py` followed by `scripts/check_site.py`. The public HTML is rebuilt and redeployed. This requires the repository's **Settings → Pages → Source: GitHub Actions**.

For local preview:

```bash
python3 -m pip install -r requirements-edit.txt
python3 scripts/render_content.py
python3 scripts/check_site.py
python3 -m http.server 8000 --directory docs
```

Then browse `http://localhost:8000/`.

## Future scientific updates

Use the author-edition source and PDF ZIPs, the publication checksums, and the original PapersMinimal, Proof Chain Audits, DAG Atlas and geometry archives. The importer validates their bindings and rebuilds the manuscript library, release manifest and search indexes. See the [complete import command](../GITHUB-SETUP.md#import-the-v4119-edition) and the [archive record](../RELEASE-ORIGINALS.md).

The v1.6 website uses the **v4.119 author edition** for manuscript references. PapersMinimal v4.118, Proof Chain Audits v1.169 and DAG Atlas v2.113 provide the version-specific evidence lineage. S³ Structure Network v1.53 retains its historical source bindings. Update the editorial text using the new publication notes and preserve the source scope of the audit records.

Use accessible, precise language. Describe the observable, state the theorem's domain, and retain the conditions on the source, action and measurement. Report any independent review with its version and scope.
