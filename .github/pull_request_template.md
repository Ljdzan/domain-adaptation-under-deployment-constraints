## Proposed catalogue change

Describe the correction or addition and identify the affected `method_id` values.

## Primary evidence

Link the primary paper and, when applicable, the author/institution-maintained code or project page. Explain how official ownership was verified.

## Manuscript alignment

- Manuscript section/figure/table:
- Bibliography key:
- Current numeric reference in the declared snapshot:
- Affected four-axis coordinates or paradigm:

## Validation checklist

- [ ] I edited authoritative CSV data rather than hand-editing files under `generated/`.
- [ ] Stable `method_id` values are unchanged unless this PR explicitly documents an identity correction.
- [ ] Semicolon-delimited fields use the controlled vocabulary already present in the schema.
- [ ] `manuscript_ref` and `bib_key` were updated together.
- [ ] Paper links point to primary sources.
- [ ] Code links satisfy the repository's official-code policy and have an accurate `code_status`.
- [ ] `python scripts/validate_data.py` passes.
- [ ] `python scripts/check_bibliography.py` passes.
- [ ] `python scripts/check_links.py` passes (syntax-only; no network required).
- [ ] `python scripts/generate_markdown.py` was run and generated views were included.

## Notes for maintainers

State any ambiguity, compound-regime classification, archived repository, or Figure 5 exception that requires manual review.
