# Data dictionary

This directory defines the machine-readable companion data for the manuscript build compiled on 2026-08-04. The numeric reference mapping is derived from `cas-dc-template.aux`; titles, years, and bibliography keys are reconciled against `cas-dc-template.bbl` and `cas-refs.bib`.

## General conventions

- Files are UTF-8 CSV with a single header row and RFC 4180 quoting.
- Each row is one record, and each column has one semantic type.
- Stable identifiers are lowercase ASCII slugs. They do not change when a display name is corrected.
- A semicolon (`;`) separates multiple controlled tokens inside one CSV cell.
- Controlled tokens use `snake_case`; human-readable prose is reserved for names, titles, sections, and notes.
- Dates use ISO 8601 `YYYY-MM-DD`.
- `manuscript_ref` is the current numeric reference, while `bib_key` is the stable manuscript identifier.
- Reference numbers must never be inferred from a paper title. They must match the current `.aux` entry for the row's `bib_key`.
- Primary-paper URL priority is DOI, official conference or journal page, PMLR/OpenReview, then arXiv.
- `code_url` is populated only for an author- or institution-maintained implementation, except when `code_status=community_only`.
- Empty strings are not the same as `unknown`. The allowed empty-field cases are documented below.

## Expected record counts

| File | Records | Stable ID prefix |
|---|---:|---|
| `data/methods.csv` | 102 | `m-` |
| `data/supporting_resources.csv` | 35 | `sr-` |
| `data/benchmarks.csv` | 11 | `bm-` or `ds-` |
| `data/figure5_mapping.csv` | 13 | Links to the IDs above |

## `data/methods.csv`

The authoritative catalog of named methods and cross-mechanism anchors. Its exact column order is also recorded under `x-csv.header` in `methods.schema.json`.

| Column | Type | Required | Meaning |
|---|---|---:|---|
| `method_id` | stable ID | yes | Unique `m-` identifier. |
| `canonical_name` | text | yes | Preferred public display name. |
| `aliases` | token/text list | no | Alternative acronyms or Figure 5 labels, separated by semicolons. |
| `entry_type` | enum | yes | `method` or `cross_mechanism_anchor`. |
| `year` | integer | yes | Publication year from the current bibliography. |
| `paradigm` | enum | yes | Dominant mechanism family or hybrid. |
| `regime` | enum list | yes | Deployment regime tokens. |
| `task` | enum list | yes | Primary task classes used by this index; multiple documented tasks may be separated by semicolons. |
| `modality` | enum | yes | Primary modality class used by this index. |
| `bridge_proxy` | token list | yes | Observable proxy used to connect source/prior and target. |
| `anchor` | token list | yes | Permissible label or model anchor. |
| `stabilizer` | token list | yes | Explicit stabilizer; `none_explicit` when absent. |
| `update_locus` | token list | yes | Parameters, states, or interface variables updated. |
| `feasible_update_set` | token list | yes | Deployment-permitted update scope. |
| `retained_state` | token list | yes | State retained after or during adaptation. |
| `axis_1_target_supervision` | enum | yes | Target-side supervision condition. |
| `axis_2_source_access` | enum | yes | Source configuration and accessibility. |
| `axis_3_label_space` | enum | yes | Source-target label-space relationship. |
| `axis_4_target_protocol` | enum | yes | Target exposure and update protocol. |
| `primary_failure_surface` | token list | yes | Dominant mechanism-level risk. |
| `compound_crisis` | enum | yes | Manuscript crisis most directly implicated. |
| `selection_channel` | enum | yes | Admissible model-selection or stopping channel. |
| `resource_footprint` | enum | yes | Qualitative adaptation/deployment footprint. |
| `manuscript_ref` | integer/null | yes | Current numeric reference; blank only for an explicitly unmapped paper. |
| `bib_key` | key/null | yes | Current bibliography key; blank only for an explicitly unmapped paper. |
| `manuscript_section` | text | yes | Main section or cross-index location. |
| `figure_or_table` | text list | no | Relevant manuscript figures/tables. |
| `paper_title` | text | yes | Full primary-paper title. |
| `paper_url` | HTTPS URL | yes | Verified primary-paper entry point. |
| `code_url` | HTTPS URL | conditional | Author/institution implementation when verified. |
| `code_status` | enum | yes | Verification state for `code_url`. |
| `last_verified` | date | yes | Last metadata/link audit date. |
| `notes` | text | no | Mapping qualifications or audit notes. |

### Method enums

`entry_type`

- `method`
- `cross_mechanism_anchor`

`paradigm`

- `A`: statistical or adversarial feature alignment
- `B`: pixel-level or generative transformation
- `C`: self-referential adaptation
- `D`: foundation-model interface adaptation
- `A/C`, `B/C`, `C/D`: explicit hybrid
- `cross_cutting`: not safely reducible to one paradigm

`regime` tokens

- `classical_uda`
- `semi_supervised_da`
- `sfda`
- `universal_sfda`
- `tta`
- `continual_tta`
- `open_set_da`
- `partial_da`
- `universal_da`
- `multi_source_da`
- `continual_multi_source_da`
- `federated_da`
- `federated_domain_generalization`
- `zero_shot_da`
- `foundation_model_da`
- `simulation_to_real`
- `source_free_generation`
- `open_set_recognition`
- `data_free_transfer`

`task`

- `classification`
- `semantic_segmentation`
- `object_detection`
- `re_identification`
- `general`

`modality`

- `vision`
- `vision_language`
- `multimodal`
- `remote_sensing`
- `medical_imaging`
- `synthetic_to_real`

### Four-axis enums

Axis 1:

- `unlabeled_target`
- `few_shot_target`
- `semi_supervised_target`
- `weakly_supervised_target`
- `no_target_labels`
- `no_target_data`: the cited mechanism does not consume a target domain/data stream
- `target_text_only`: target-domain information is supplied as text, without target images
- `not_applicable`: the cited cross-mechanism anchor has no target-supervision coordinate
- `mixed_or_unspecified`

Axis 2:

- `source_data_accessible`
- `source_model_only`
- `pretrained_prior`
- `multiple_sources_accessible`
- `federated_sources`
- `synthetic_or_generated_source`
- `mixed`

Axis 3:

- `closed_set`
- `partial_set`
- `open_set`
- `universal`
- `category_shift`
- `mixed_or_unspecified`
- `not_applicable`

Axis 4:

- `offline_batch`
- `test_batch`
- `online_streaming`
- `continual_streaming`
- `no_update_inference`
- `test_sample`: target-driven per-sample test-time update
- `not_applicable`: no target exposure/update protocol exists for the cited anchor
- `federated_rounds`
- `mixed`
- `unspecified`

### Audit enums

`compound_crisis`

- `identifiability`
- `validation`
- `stability`
- `source_conflict`
- `semantic_preservation`
- `interface_fragility`
- `not_applicable`

`selection_channel`

- `source_validation_or_unsupervised_proxy`
- `source_validation_or_predeclared`
- `proxy_only_or_predeclared`
- `source_few_shot_or_target_proxy`
- `distributed_predeclared`
- `no_update`
- `not_specified`

`resource_footprint`

- `low`
- `low_to_moderate`
- `moderate`
- `moderate_to_high`
- `high`
- `very_high`
- `not_reported`

`code_status`

- `official_active`: author/institution repository verified and not known to be archived
- `official_archived`: author/institution repository is archived or read-only
- `project_page_only`: verified author/institution project page, but no code repository
- `not_verified`: no official implementation was confirmed during this audit
- `no_public_code`: a primary source explicitly indicates no public implementation
- `community_only`: only a non-author/community implementation is linked

A blank `code_url` is valid only with `not_verified` or `no_public_code`.
`official_active`, `official_archived`, `project_page_only`, and
`community_only` require a non-empty URL; a community URL must never be
presented as official code.

## `data/supporting_resources.csv`

This table keeps theory, statistical and generative foundations, pretrained priors, surveys, uncertainty/calibration work, and protocol studies out of the main method count.

| Column | Meaning |
|---|---|
| `resource_id` | Stable `sr-` identifier. |
| `canonical_name` | Public display name. |
| `resource_type` | Controlled type below. |
| `year` | Publication year. |
| `role` | Why the resource is relevant to the taxonomy. |
| `manuscript_ref` / `bib_key` | Current manuscript mapping. |
| `paper_title` | Full title from the bibliography. |
| `paper_url` | Required verified primary-paper entry point. |
| `code_url` / `code_status` | Same verification semantics as the method table. |
| `last_verified` | ISO audit date. |
| `notes` | Qualification or unresolved-link note. |

`resource_type` values:

- `statistical_foundation`
- `generative_foundation`
- `foundation_model_prior`
- `uncertainty_calibration`
- `theory`
- `survey`
- `protocol_study`

The stable DINO prior record is `sr-dino`. Figure 5's DINO-FT label resolves to this supporting resource, not to a fabricated standalone method.

## `data/benchmarks.csv`

| Column | Meaning |
|---|---|
| `benchmark_id` | Stable `bm-` benchmark or `ds-` dataset identifier. |
| `canonical_name` | Benchmark/dataset name. |
| `benchmark_type` | `benchmark_suite`, `dataset`, or `corruption_benchmark`. |
| `year` | Publication year. |
| `task`, `modality`, `regime_coverage` | Semicolon-separated coverage metadata. |
| `manuscript_ref` / `bib_key` | Current manuscript mapping. |
| `paper_title`, `paper_url` | Primary publication metadata. |
| `homepage_url` | Official benchmark or dataset homepage when verified. |
| `last_verified` | ISO audit date. |
| `notes` | Scope and unresolved-link qualifications. |

Every benchmark/dataset row requires a verified `paper_url`. `homepage_url` is optional because not every resource maintains a separate official project or dataset page.

## `data/figure5_mapping.csv`

| Column | Meaning |
|---|---|
| `figure_order` | Stable reading order used by this data file. |
| `figure5_label` | Literal label displayed in Figure 5. |
| `method_id` | Linked method ID; blank for a prior-only baseline. |
| `supporting_resource_id` | Linked supporting resource; used by DINO-FT. |
| `canonical_name` | Correct public name. |
| `displayed_ref` | Number printed in the figure. |
| `current_ref` | Correct current manuscript number, when one exists. |
| `bib_key` | Current bibliography key, when one exists. |
| `mapping_status` | Controlled resolution status. |
| `paradigm` | Figure marker paradigm. |
| `zone` | Figure deployment zone. |
| `notes` | Human-readable mapping explanation. |

`mapping_status` values:

- `exact`
- `label_corrected`
- `alias_resolved`
- `bibliography_unmapped`
- `prior_only`

`zone` values:

- `zone_i_old_world`
- `zone_ii_source_free`
- `zone_iii_frontier`

Known exceptions:

- 3C-GAN is the sole `bibliography_unmapped` row. Figure 5 prints `[9]`, but current Ref. [9] is TCA.
- Figure 5's `EATE` resolves to canonical `EATA`.
- Figure 5's `CLIP-TTA` resolves to TDA.
- DINO-FT is a baseline over the DINO prior. It links to `sr-dino`; Ref. [139] is not a standalone DINO-FT method paper.

## Null and integrity policy

- In CSV, a permitted null is encoded as an empty field.
- When converting to JSON, empty `manuscript_ref` and `bib_key` become JSON `null`.
- In `methods.csv`, only 3C-GAN may have empty `manuscript_ref` and `bib_key`.
- Every other method's `bib_key` must exist in the current bibliography and its reference number must match the current `.aux`.
- Every method must have a non-empty primary `paper_url`.
- IDs and canonical names are unique within each file.
- A `figure5_mapping.csv` row must resolve to exactly one of `method_id` or `supporting_resource_id`, except the intentionally unmapped bibliography fields of 3C-GAN.
- Every supporting-resource and benchmark row must have a non-empty primary `paper_url`; optional code/homepage links may remain blank.
- No field may use `N/A`, `TBD`, `unknown`, or a dash as a hidden null value.
