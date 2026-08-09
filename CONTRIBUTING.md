# Contributing

Corrections to entries discussed in the manuscript are welcome. The catalogue is
kept within the scope of the current survey rather than expanded as a general DA
paper list.

For a proposed correction, please provide:

1. The method or work name and complete paper title.
2. Its manuscript section, reference number, or bibliography key when known.
3. A primary paper URL.
4. A code or project URL when it can be connected to the paper or its authors.
5. The field that should change and the proposed replacement.

Use an issue form for a small correction. For a pull request, edit the source CSV
files under `data/`; the reader-facing Markdown under `generated/` is produced
from those files.

## Classification notes

- Method placement follows the manuscript's mechanism-level taxonomy and may use
  a hybrid paradigm value where appropriate.
- The Four-Axis fields are method-level catalogue annotations. A correction
  should be supported by the primary paper and should not generalize one
  experiment to every configuration of a method.
- Keep foundations, general tuning interfaces, theory, surveys, and datasets
  outside the named DA-method count.
- Prefer publisher, conference, OpenReview, PMLR, DOI, or arXiv paper pages.
- Do not label an unverified third-party implementation as author/project code.

## Reference updates

Numeric references can change as the manuscript evolves. When updating a mapped
entry, check its numeric reference, stable bibliography key, and paper title
together. The reference count for the current catalogue is recorded in
`metadata/manuscript_snapshot.json`.

## Local checks

Run from the repository root:

```bash
python scripts/validate_data.py
python scripts/check_bibliography.py
python scripts/generate_markdown.py --check
python scripts/check_links.py --offline
python -m unittest discover -s tests -v
```

Maintainers synchronizing a new manuscript build can additionally compare the
catalogue with local `.aux` and `.bib` files:

```bash
python scripts/check_bibliography.py --aux /path/to/manuscript.aux --bib /path/to/references.bib
```

The manuscript source files remain outside this repository.
