# Publish Born–Hopf Geometry on GitHub Pages

The existing [Born–Hopf Geometry repository](https://github.com/pkugelmann/born-hopf-geometry) publishes `docs/` from `main`. The v1.6 website presents the v4.119 author edition, dated 29 December 2026.

## GitHub Pages setup

In the repository, open **Settings → Pages** and select **GitHub Actions** as the source under **Build and deployment**. The Pages workflow installs the Python dependencies, renders the editable content, runs the site checks and deploys `docs/`. Pull requests run a separate validation workflow.

After the workflow succeeds, check the [published website](https://pkugelmann.github.io/born-hopf-geometry/). If the workflow is missing, verify that `.github/workflows/pages.yml` is present on `main` and enabled in the repository's Actions settings.

## Import the v4.119 edition

Run these commands from a checkout of the existing repository. Replace the first two paths with the local author-edition and companion-archive directories. The example uses the author-edition package layout, in which the PDF ZIP is under `output/`.

```bash
publication_dir=/path/to/author-edition
companion_dir=/path/to/release-archives

python3 -m pip install -r requirements-edit.txt
python3 scripts/refresh_framework.py \
  --source "$publication_dir/Born-Hopf-Geometry-v4.119-Source.zip" \
  --pdfs "$publication_dir/output/Born-Hopf-Geometry-v4.119-PDFs.zip" \
  --checksums "$publication_dir/Paper00-PublicationSHA256-v4_119.txt" \
  --papers "$companion_dir/Paper00-PapersMinimal-v4_118.zip" \
  --audits "$companion_dir/Paper00-ProofChainAudits-v1_169.zip" \
  --dag "$companion_dir/Paper00-DAGAtlas-v2_113.zip" \
  --geometry "$companion_dir/Paper00-S3StructureNetwork-v1_53.zip" \
  --snapshot-date 2026-12-29 \
  --site-version Paper00-GitHubPage-v1_6
python3 scripts/render_content.py
python3 scripts/check_site.py
```

The importer verifies the edition ZIP checksums, all 31 manuscript pairs, current source anchors and original archive bindings. Use the source and PDF packages from the same publication, along with the exact companions named in its manifest. For another edition, check the arguments with `python3 scripts/refresh_framework.py --help` and use the matching dates, versions and original files.

## Release asset and deployment

The authenticated `Paper00-PapersMinimal-v4_118.zip` is approximately 162 MiB. Upload it as an asset on the repository's [`v4.119` GitHub Release](https://github.com/pkugelmann/born-hopf-geometry/releases/tag/v4.119) using its original filename. The other five ZIPs are below the regular Git file size limit and are served from `docs/data/`. The [archive record](RELEASE-ORIGINALS.md) lists the versions and their public download locations.

After reviewing the generated changes, merge them to `main`. Once GitHub Pages deploys, check that the [Downloads page](https://pkugelmann.github.io/born-hopf-geometry/downloads.html) can reach the original Release asset and the five Pages archives.

## Editorial changes

Edit the Markdown pages and homepage configuration under `content/`. The workflow rebuilds the generated HTML. To preview changes locally, follow the [editorial guide](content/EDITING.md). The [edition overview](https://pkugelmann.github.io/born-hopf-geometry/updates.html) records the source corrections and evidence scope.
