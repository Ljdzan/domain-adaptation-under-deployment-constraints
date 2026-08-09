# Changelog

All notable changes to the public companion index are documented here. The
format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and
version numbers follow [Semantic Versioning](https://semver.org/spec/v2.0.0.html)
for the repository data model and generated views.

## Unreleased

### Changed

- Refocused the public README on the method catalogue and the manuscript's
  Four-Axis Problem Space and four non-exclusive methodological paradigms.
- Limited the main reader-facing method table to the 92 named DA methods; the 10
  contextual entries now appear separately with the supporting works.
- Replaced raw catalogue tokens in reader tables with concise labels while
  retaining the full structured annotations in the CSV data.
- Consolidated the Section 2-6 repository guides into one concise manuscript
  framework page and removed future-schema and maintenance-oriented discussion
  from the reader path.
- Removed duplicate root-level redirect pages and the specialized Figure 5
  reader table; the structured Figure 5 mapping remains in `data/` and under
  automated validation.

## [1.1.0] - 2026-08-09

### Added

- A committed 157-reference manuscript snapshot and SHA-256 manifest, making
  full bibliography coverage independently checkable in public CI without
  publishing the manuscript sources.
- Human-readable supporting-resource, benchmark, and complete reference
  crosswalk pages, plus stable method/resource anchors.
- Eleven previously uncovered manuscript references, bringing the public
  bibliography crosswalk from 146 to 157 unique keys.
- Figure 5 marker-shape and Axis-3 colour metadata, kept separate from catalogue
  paradigm classification.

### Corrected

- Corrected the SWR/NSP, HSG/SPA, and DIFO identities that had been conflated
  with NOTE, ViDA, and FMML respectively.
- Corrected Open Set DA, U2K, and GTA5 primary links; updated DANN, RTN, MAE,
  and DINO verification states.
- Added verified author/institution implementations for ADDA, DIRT-T, CORAL,
  UCon, LEAD, TTT, U2K, CoLA, DIFO, DAPL, AD-CLIP, PODA, DAMP, ULDA, R-TPT,
  M3SDA, gPerXAN, and MSLC-TSD.
- Refined primary-source mechanism profiles for AdaBN, DIRT-T, and DSN, and
  corrected TPT's per-sample test-time protocol.
- Reconciled the inclusion policy and Four-Axis documentation with the fields
  and enums actually implemented by the v1.1 schema.

### Changed

- Clarified that the main catalogue contains 92 named methods and 10 contextual
  entries, rather than describing all 102 records as methods.
- Simplified the public README around the manuscript catalogue, Four-Axis
  problem space, and four methodological paradigms.
- Strengthened validation for record counts, required values, code-status/URL
  contracts, Figure 5 semantics, generated views, and exact full-bibliography
  coverage.

## [1.0.0] - 2026-08-08

### Added

- A structured, manuscript-aligned catalogue of named domain-adaptation
  methods and cross-regime case anchors.
- Separate tables for supporting resources, benchmarks, and the Figure 5
  mapping.
- Method-level fields for the Four-Axis Problem Space, mechanism signature,
  update interface, deployment risks, selection channel, and resource
  footprint.
- A machine-readable schema and data dictionary.
- Companion guides for the manuscript's theoretical lenses, methodological
  taxonomy, compound deployment crises, and evidence/reporting playbook.
- Reproducible generation, data validation, bibliography checks, and link
  auditing scripts.
- Continuous-integration checks, structured issue forms, a pull-request
  template, contribution guidance, citation metadata, and dual licensing.

### Corrected

- Canonicalized the Figure 5 labels EATA and TDA/CLIP-TTA while preserving the
  displayed labels for traceability.
- Recorded the unresolved 3C-GAN bibliography mapping and the status of the
  DINO-FT baseline without assigning unsupported references.
- Corrected three malformed CVF paper links for CycleGAN, GDA, and Everything
  to the Synthetic.
- Reclassified DeepInversion, Domain Randomization, CoCoOp, VPT, LoRA, and
  CLIP-Adapter as cross-mechanism anchors and refined their Four-Axis states.
- Replaced template-level foundation-model label-space values with
  method-specific closed, open, category-shift, or not-applicable mappings.
- Replaced five secondary/arXiv project links with primary publisher or
  proceedings pages where primary records were available.

[1.0.0]: https://github.com/Ljdzan/domain-adaptation-under-deployment-constraints/releases/tag/v1.0.0
[1.1.0]: https://github.com/Ljdzan/domain-adaptation-under-deployment-constraints/releases/tag/v1.1.0
