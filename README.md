# Domain Adaptation Under Deployment Constraints

[![Validate catalogue](https://github.com/Ljdzan/domain-adaptation-under-deployment-constraints/actions/workflows/validate.yml/badge.svg)](https://github.com/Ljdzan/domain-adaptation-under-deployment-constraints/actions/workflows/validate.yml)
[![Release](https://img.shields.io/github/v/release/Ljdzan/domain-adaptation-under-deployment-constraints)](https://github.com/Ljdzan/domain-adaptation-under-deployment-constraints/releases)
[![Data: CC BY 4.0](https://img.shields.io/badge/data-CC%20BY%204.0-2E77BB.svg)](LICENSE)
[![Code: MIT](https://img.shields.io/badge/code-MIT-2E77BB.svg)](LICENSE)

Public companion resource for the survey manuscript:

> **Domain Adaptation Under Deployment Constraints: A Unified Four-Axis Space,
> Evolutionary Paradigms, and System-Level Crises**

This repository lists the domain adaptation (DA) methods discussed in the
survey and makes their manuscript mapping auditable. It records canonical
method identities, stable bibliography keys, current reference numbers,
primary papers, verified code provenance, Four-Axis descriptors, mechanism
signatures, and deployment-facing risk fields. It does not mirror third-party
implementations or introduce a performance leaderboard.

**Snapshot:** manuscript compiled 2026-08-04 (157 references) - repository data
release v1.0.0, curated 2026-08-08.

## Start here

| Need | Resource |
|---|---|
| Browse all catalogue entries | [Generated method catalogue](generated/METHODS.md) |
| Reuse or filter the data | [`data/methods.csv`](data/methods.csv) and the [data dictionary](schema/DATA_DICTIONARY.md) |
| Resolve every Figure 5 label | [Generated Figure 5 mapping](generated/FIGURE5.md) |
| Understand what is and is not a method | [Inclusion, exclusion, and provenance policy](docs/inclusion_exclusion_policy.md) |
| Audit deployment assumptions | [Four-Axis guide](docs/four_axis_space.md) and [evidence/reporting playbook](docs/evidence_and_reporting_playbook.md) |
| Propose a correction | [Contribution guide](CONTRIBUTING.md) or the structured GitHub issue forms |

## What the catalogue covers

The authoritative method table contains **102 unique entries**: the named DA
methods in the manuscript's four main paradigm tables plus the open/universal,
multi-source, federated, semi-supervised, and Figure 5 case anchors needed to
interpret the survey. Foundations, theory, evaluation studies, and benchmark
resources are kept in separate tables so they are not presented as equivalent
DA algorithms.

| Data source | Role |
|---|---|
| [`data/methods.csv`](data/methods.csv) | Named adaptation methods, interfaces, and explicitly typed cross-mechanism anchors |
| [`data/supporting_resources.csv`](data/supporting_resources.csv) | Statistical/generative foundations, pretrained priors, theory, surveys, and protocol studies |
| [`data/benchmarks.csv`](data/benchmarks.csv) | Benchmark and dataset resources explicitly used by the manuscript's evidence framework |
| [`data/figure5_mapping.csv`](data/figure5_mapping.csv) | Printed labels, displayed citations, canonical identities, and current bibliography mappings for Figure 5 |

The CSV files are the single source of truth. The pages under `generated/` are
deterministic views and must not be edited by hand.

## Manuscript-aligned navigation

| Manuscript layer | Repository guide | Question answered |
|---|---|---|
| Section 2 - Problem Space | [Four-Axis Problem Space](docs/four_axis_space.md) | What target supervision, source artifact, label-space relation, and exposure/update protocol are assumed? |
| Section 3 - Theoretical Lenses | [Theoretical lenses and audit questions](docs/theoretical_lenses.md) | Why should an observable bridge proxy track deployment risk, and under which assumptions? |
| Section 4 - Methodological Taxonomy | [Mechanism-first taxonomy](docs/methodological_taxonomy.md) | Where does adaptation act, what signal drives it, and what state may change? |
| Section 5 - Compound Deployment Crises | [Compound and dynamic crises](docs/compound_deployment_crises.md) | Which failures arise when access, label-space, temporal, multi-source, governance, and interface constraints interact? |
| Section 6 - Evidence and Playbook | [Evidence and reporting playbook](docs/evidence_and_reporting_playbook.md) | Is the selection channel admissible, the risk metric aligned, and the deployment cost reported? |

### The Four-Axis Problem Space

| Axis | Repository field | Core question |
|---|---|---|
| **Axis 1 - target supervision** | `axis_1_target_supervision` | Which target-side labels or annotation channels are available? |
| **Axis 2 - source accessibility** | `axis_2_source_access` | Are raw source data, multiple/federated sources, a source model, generated data, or only a pretrained prior available? |
| **Axis 3 - label-space relationship** | `axis_3_label_space` | Is the setting closed-set, partial, open-set, universal, or otherwise category-shifted? |
| **Axis 4 - target exposure/update protocol** | `axis_4_target_protocol` | Is adaptation offline, test-batch, online/continual, federated-round, or no-update inference? |

These are problem coordinates, not method classes. One method may be evaluated
at several coordinates, and method-level metadata cannot replace an
experiment-level protocol declaration.

### Four non-exclusive methodological paradigms

| Paradigm | Dominant locus | Representative entries |
|---|---|---|
| **A. Statistical and adversarial feature alignment** | latent feature space | DAN, Deep CORAL, DANN, CDAN, MCD, MADA, ADVENT |
| **B. Pixel-level and generative transformation** | input or appearance space | CycleGAN, CyCADA, FDA, DeepInversion, DDA, GDA |
| **C. Self-referential adaptation** | target-side learning loop | SHOT, Tent, CoTTA, EATA, LAME, MEMO, SoTTA, RoTTA |
| **D. Foundation-model interface adaptation** | prompts, adapters, prototypes, caches, or other constrained interfaces | CoCoOp, VPT, LoRA, CLIP-Adapter, TPT, TDA, VPTTA |

The primary paradigm is a navigation label. Hybrid systems can combine
alignment, generation, self-training, and foundation-model interfaces.

## Figure 5 traceability

The Figure 5 table deliberately keeps printed labels separate from canonical
identities. In the current manuscript snapshot:

- `EATE` resolves to the canonical method name **EATA**;
- `CLIP-TTA` resolves to **TDA**, the method described by Ref. [68];
- `DINO-FT` is recorded as a fine-tuning/interface baseline over the DINO prior,
  not as a standalone method paper; and
- `3C-GAN` remains explicitly bibliography-unmapped because the displayed
  Ref. [9] currently resolves to TCA.

No unsupported reference is silently assigned. See the
[generated mapping](generated/FIGURE5.md) for all labels and status definitions.

## Curation and provenance rules

1. **Primary papers first.** Links prefer publishers, conferences, PMLR,
   OpenReview, DOI records, or arXiv.
2. **Code provenance is explicit.** A project is called official only when it
   can be tied to the authors, institution, paper, or official project page.
   `code_status` distinguishes active, archived, project-only, unverified,
   unavailable, and community-only cases.
3. **Stable joins survive renumbering.** Numeric references are stored beside
   bibliography keys and complete paper titles.
4. **Unknown is not zero.** Missing or unverified evidence remains explicit;
   it is not imputed from a related method.
5. **Inclusion is not endorsement.** The catalogue reports a documented role
   in the manuscript, not superiority, reproducibility, or official support by
   a linked project's authors.

The complete decision rules are in the
[inclusion/exclusion policy](docs/inclusion_exclusion_policy.md).

## Reproduce the repository views

The maintenance tools use the Python standard library, except for the optional
CFF validator installed by continuous integration.

```bash
python scripts/validate_data.py
python scripts/check_bibliography.py
python scripts/generate_markdown.py --check
python scripts/check_links.py
```

Maintainers can additionally compare the public mapping to a local manuscript
snapshot without committing the manuscript files:

```bash
python scripts/check_bibliography.py --aux /path/to/manuscript.aux --bib /path/to/references.bib
```

Live HTTP probes are advisory because publisher sites may block or rate-limit
automated clients:

```bash
python scripts/check_links.py --online --strict
```

## Versioning, citation, and contribution

Repository releases are immutable curation snapshots. Use GitHub's **Cite this
repository** control or [`CITATION.cff`](CITATION.cff); publication metadata
and a DOI will be added when available. Changes are documented in the
[changelog](CHANGELOG.md).

Corrections are welcome through issues or pull requests. Read
[`CONTRIBUTING.md`](CONTRIBUTING.md) before editing the source CSV files.

## License and third-party material

Curated documentation and metadata are licensed under CC BY 4.0; maintenance
software under `scripts/` and `.github/` is MIT-licensed. Linked papers,
repositories, datasets, and trademarks retain their own terms. See
[`LICENSE`](LICENSE).

## Authors

Jindong Liu, Chao Ma, Bingyan Liu, Xiang Li, Jianguo Ju, Ziyu Guan, and Pengfei
Xu.
