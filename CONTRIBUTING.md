# Contributing

Corrections, missing methods, and newly verified official implementations are welcome.

Before contributing, read the [scope and inclusion policy](docs/inclusion_exclusion_policy.md)
and the [data dictionary](schema/DATA_DICTIONARY.md). By participating, you
agree to follow the [Code of Conduct](CODE_OF_CONDUCT.md).

## Before opening an issue or pull request

Please provide:

1. Method name and complete paper title.
2. The manuscript section or bibliography key, if applicable.
3. A primary paper URL.
4. An official author/institution code URL, if one exists.
5. The proposed dominant paradigm and deployment regime.
6. The proposed `entry_type`, Four-Axis coordinates, and code-verification status.

Use the structured issue forms for a small correction. For a pull request,
edit the source CSV files under `data/`; do not hand-edit generated Markdown.

## Link policy

- Prefer publisher, conference, OpenReview, PMLR, or arXiv paper pages.
- Code links must be maintained by the authors or their institution, or linked by the official paper/project page.
- Do not replace a missing official implementation with an unverified third-party reimplementation.
- Do not upload or copy third-party source code into this repository.
- Record `last_verified` whenever a paper or code URL is added or changed.
- Use `official_active`, `official_archived`, `official_deprecated`, `project_page_only`,
  `not_verified`, `no_public_code`, or `community_only` for `code_status`.

## Classification policy

Method placement follows the dominant update interface used in the manuscript's mechanism-level taxonomy. Hybrid methods may receive cross-links or multiple regime tags, but should have one primary paradigm for navigation.

## Reference-number updates

When the manuscript bibliography changes, update all three fields together:

- Numeric manuscript reference.
- Stable bibliography key.
- Complete paper title.

This prevents a numeric renumbering from silently pointing to the wrong work.

## Local validation

Run these commands from the repository root before opening a pull request:

```bash
python scripts/validate_data.py
python scripts/check_bibliography.py
python scripts/generate_markdown.py --check
python scripts/check_links.py --offline
```

The default bibliography command must report all 157 mappings. Maintainers
preparing a manuscript-synchronized release should also run the exact local
source check:

```bash
python scripts/check_bibliography.py --aux /path/to/manuscript.aux --bib /path/to/references.bib
```

Do not hand-edit `data/manuscript_reference_snapshot.csv` or its manifest.
Maintainers regenerate them with `scripts/build_reference_snapshot.py` from a
local manuscript build; the manuscript source files themselves remain outside
this repository.

The continuous-integration workflow repeats the deterministic checks. Network
link checks are advisory because publisher sites may rate-limit automated
requests.

## Licensing contributions

Contributed documentation and metadata are accepted under CC BY 4.0.
Contributed files under `scripts/` or `.github/` are accepted under MIT. See
[`LICENSE`](LICENSE) for the complete scope and third-party exclusions.
