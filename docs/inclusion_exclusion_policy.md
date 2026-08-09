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

## Implemented record types

The release uses separate tables instead of forcing every scholarly item into
one overloaded `entry_type` field:

| File / field | Implemented values | Purpose |
|---|---|---|
| `methods.csv` / `entry_type` | `method`, `cross_mechanism_anchor` | Separates named adaptation procedures from interfaces, priors, and baselines needed to interpret the taxonomy. |
| `supporting_resources.csv` / `resource_type` | statistical/generative foundations, foundation-model priors, uncertainty/calibration, theory, surveys, protocol studies | Keeps supporting works outside the DA-method count. |
| `benchmarks.csv` / `benchmark_type` | benchmark suite, dataset, corruption benchmark | Keeps evaluation resources separate from algorithms. |
| `figure5_mapping.csv` / `mapping_status` | exact, corrected label, resolved alias, bibliography-unmapped, prior-only | Preserves what is printed without inventing identities or citations. |

Hybrid methods remain `entry_type=method`; the composite `paradigm` tokens
(`A/C`, `B/C`, and `C/D`) express their cross-mechanism placement. This is the
implemented v1.1 data contract. A richer normalized ontology may be introduced
in a future major version, but is not implied by the current files.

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
- a method with no current bibliography mapping remains
  `bibliography_unmapped` until a primary source and manuscript key are
  explicitly reconciled.

See the [generated Figure 5 mapping](../generated/FIGURE5.md) for the
snapshot-specific mapping. This policy
does not authorize changing the manuscript or silently rewriting its figures.

## Hybrid classification

The four paradigms are non-exclusive. The current schema stores one `paradigm`
cell using A-D, an explicit composite (`A/C`, `B/C`, or `C/D`), or
`cross_cutting`. The choice is a curator navigation label justified by the
dominant update interface and bridge proxy, not by publication year or the
section in which a citation first appears. Separate primary/secondary paradigm
fields are a possible future normalization, not a field promised by this
release.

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
