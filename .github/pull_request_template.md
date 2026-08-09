## Proposed catalogue change

Describe the correction or manuscript-aligned addition and identify the affected
stable record IDs.

## Primary evidence

Link the primary paper and, when applicable, a code or project page connected to
the paper or its authors. State the evidence for that connection.

## Manuscript alignment

- Manuscript section/figure/table:
- Bibliography key:
- Current numeric reference in the declared snapshot:
- Affected four-axis coordinates or paradigm:

## Validation checklist

- [ ] I edited the source CSV data rather than hand-editing files under `generated/`.
- [ ] Stable record IDs are unchanged unless this PR explicitly documents an identity correction.
- [ ] Semicolon-delimited fields use the controlled vocabulary already present in the schema.
- [ ] `manuscript_ref` and `bib_key` were updated together.
- [ ] Paper links point to primary sources.
- [ ] Code links use an accurate `code_status` and are not presented as author/project code without supporting evidence.
- [ ] `python scripts/validate_data.py` passes.
- [ ] `python scripts/check_bibliography.py` passes.
- [ ] `python scripts/check_links.py --offline` passes.
- [ ] `python scripts/generate_markdown.py` was run and generated views were included.

## Notes for maintainers

State any remaining ambiguity, compound-regime classification, archived project,
or manuscript mapping exception that requires manual review.
