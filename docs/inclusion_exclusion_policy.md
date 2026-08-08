# Inclusion, Exclusion, and Provenance Policy

This policy keeps the companion repository aligned with the manuscript rather
than turning it into an unbounded "awesome list". It complements
[`CONTRIBUTING.md`](../CONTRIBUTING.md) by defining scientific scope, record
types, and evidence boundaries.

## Scope rule

An item is in scope when it has a traceable role in the current manuscript:

1. a named DA, SFDA, TTA, open/universal, multi-source, federated, generative,
   or foundation-interface adaptation method discussed in the text;
2. a representative method or baseline shown in a manuscript figure or table;
3. a foundation, interface mechanism, theory paper, benchmark, or evaluation
   study used as an explicit case anchor for the manuscript's framework; or
4. a correction needed to resolve a documented manuscript alias or reference
   mapping.

New papers that are relevant to DA but not discussed in the manuscript should
not be added silently. They require a clearly labeled post-snapshot extension
or inclusion in a later manuscript/repository release.

## Required entry types

Every record should use one of the following types so that supporting works are
not misrepresented as standalone DA methods:

| `entry_type` | Definition | Examples of roles in this survey |
|---|---|---|
| `adaptation_method` | proposes a concrete adaptation procedure for a declared regime | feature-alignment, SFDA, TTA, or prompt-adaptation methods |
| `hybrid_method` | composes multiple dominant adaptation mechanisms | translation plus alignment; interface adaptation plus self-training |
| `mechanism_or_interface` | reusable update mechanism that is broader than DA | prompt tuning, adapters, LoRA, normalization updates |
| `foundation_or_prior` | pretrained model or generative/statistical foundation used by adaptation systems | CLIP, DINO, SAM, GAN, diffusion, MMD, OT |
| `baseline_or_reference` | non-DA comparator or reference behavior used in a figure or audit | source-only, fixed-interface inference, open-set recognition baseline |
| `benchmark_or_protocol` | dataset, benchmark, protocol, or reporting template | corruption streams, open/universal splits, selection protocols |
| `theory_or_evaluation` | theoretical, validation, calibration, pitfall, or audit study | target-risk theory, model-selection studies, evidence audits |

The human-readable index may group these roles for navigation, but the
machine-readable record should retain the type.

## Inclusion requirements

Each included scholarly item should have:

- canonical method or work name and known aliases;
- complete primary-paper title;
- stable bibliography key when present in the manuscript;
- revision-specific numeric reference, stored separately from the stable key;
- manuscript location or role, such as Section 4 method, Table 3 case anchor,
  Figure 5 label, or Section 6 evaluation resource;
- primary paper URL, preferably publisher, conference, OpenReview, PMLR, DOI,
  or arXiv;
- official author- or institution-maintained project URL when one can be
  verified; and
- a curation status and last verification date.

A missing official implementation is a valid state. It must not be filled with
an unverified third-party repository merely to make the table look complete.

## Exclusion rules

Exclude or quarantine an item when:

- it is only thematically related and has no traceable manuscript role;
- the identity cannot be resolved to a primary scholarly source;
- a claimed code link is an unverified third-party reimplementation under the
  repository's official-code policy;
- the proposed entry duplicates an alias of an existing record;
- performance numbers lack a primary-paper or official-artifact location;
- a method-wide claim is inferred from one experiment without preserving its
  dataset, backbone, protocol, and selection conditions; or
- copyrighted paper text, figures, tables, or third-party source code would be
  copied rather than linked and summarized.

Excluded records may be documented in a curation log with a reason, but they
should not appear as equivalent entries in the main method catalogue.

## Names, aliases, and reference mappings

Use the canonical name from the primary paper as the main identifier and keep
figure labels or common aliases in a separate field. Never repair a stale
numeric citation by assigning it to a paper solely because the method name
looks plausible.

The current Figure 5 mapping illustrates this rule:

- the canonical acronym is **EATA**, even if a figure contains another spelling;
- **TDA** is the canonical paper method behind the descriptive `CLIP-TTA` label;
- `DINO-FT` denotes a fine-tuning baseline over the DINO prior, not a standalone
  paper title; and
- a method with no current bibliography mapping remains `not_mapped` until a
  primary source and manuscript key are explicitly reconciled.

See the [generated Figure 5 mapping](../generated/FIGURE5.md) for the
snapshot-specific mapping. This policy
does not authorize changing the manuscript or silently rewriting its figures.

## Hybrid classification

The four paradigms are non-exclusive. Store one `primary_paradigm` for stable
navigation and zero or more `secondary_paradigms` for composed mechanisms. The
choice should be justified by the dominant update interface and bridge proxy,
not by publication year or the section in which a citation first appears.

## Evidence and claim policy

Keep three layers distinct:

| Layer | What may be recorded | Required provenance |
|---|---|---|
| **reported fact** | title, protocol, metric, runtime, memory, implementation detail, or stated theorem | exact primary-paper, appendix, project, or configuration location |
| **curator classification** | paradigm, four-axis coding, entry type, crisis tag, or risk point | rule used plus curator/review status |
| **manuscript recommendation** | reporting or audit practice proposed by the survey | manuscript section/table anchor |

Do not phrase a curator classification as an author claim. Do not phrase a
manuscript recommendation as a result already demonstrated by every listed
method. Missing numerical evidence must remain `not_reported` or `not_verified`.

## Versioning and synchronization

- Treat each repository release as a snapshot tied to a specific manuscript
  build date and bibliography state.
- Keep stable bibliography keys even when numeric references change.
- Record additions after the snapshot separately from methods discussed in that
  snapshot.
- Update a paper URL, code status, alias, and reference mapping through a
  reviewable change with provenance.
- Recheck links and bibliography mappings before each manuscript or repository
  release.

## What inclusion does not mean

Inclusion does not imply endorsement, correctness, reproducibility, official
support by the survey authors, or superior performance. It means only that the
item has a documented role in the manuscript or a clearly versioned extension
of the companion resource.
