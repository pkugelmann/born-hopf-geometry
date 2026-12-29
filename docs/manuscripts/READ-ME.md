# Rebuilding the v4.119 author edition

Extract the source archive into one directory. Keep the supplied filtered files in `xref/`. They seed the first pass with the printed theorem and equation numbers from companion manuscripts. The build refreshes the cross-reference bank from the current sources on successive passes.

Run the following from the extracted directory with Python 3, pdfLaTeX, BibTeX, the required standard TeX packages, and Poppler's `pdfinfo` on the path.

```sh
python3 -B Paper00-RebuildCurrentSeries-v1_1.py --bibtex --jobs 4 --max-passes 8
```

The manifest names all 31 manuscript roots and the shared macro and bibliography files. The runner compiles the full series until the reference exports converge, regenerates the source/PDF bindings, and checks the filtered auxiliary files. It writes all 31 PDFs alongside the sources. The PDF archive supplies the same filenames so the relative cross-paper links resolve when the files are extracted together.

To check the resulting local PDF navigation, install `pypdf` for your Python interpreter and make Poppler's `pdffonts` available. From the same directory run the following.

```sh
python3 -B Paper00-VerifyPublication-v1_0.py . --report build-verification.json
```

The optional `--atlas` argument points to the authenticated v4.118 DAG Atlas archive. It checks the complete active label inventory and ownership against that release. The optional `--parent` argument verifies the existing printed reference numbers against the authenticated v4.118 papers archive. The optional `--anchors` argument writes the current publication source locations and printable references. Production checks concern the supplied sources, bibliographies, and PDF destinations. The manuscript claims retain their individual hypotheses and evidence.
