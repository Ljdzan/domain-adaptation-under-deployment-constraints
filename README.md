# Domain Adaptation Under Deployment Constraints

[![Validate catalogue](https://github.com/Ljdzan/domain-adaptation-under-deployment-constraints/actions/workflows/validate.yml/badge.svg)](https://github.com/Ljdzan/domain-adaptation-under-deployment-constraints/actions/workflows/validate.yml)

Public method catalogue for the survey manuscript:

> **Domain Adaptation Under Deployment Constraints: A Unified Four-Axis Space,
> Evolutionary Paradigms, and System-Level Crises**

This repository lists the domain adaptation methods and related works discussed
in the manuscript. Each entry provides its paper, current manuscript reference,
method family, deployment setting, and a code link when available.

## Catalogue

| Content | Human-readable page | Source data |
|---|---|---|
| 92 named DA methods and 10 non-method contextual entries | [Method catalogue](generated/METHODS.md) | [`methods.csv`](data/methods.csv) |
| Foundations, theory, surveys, and evaluation studies cited by the manuscript | [Supporting resources](generated/SUPPORTING_RESOURCES.md) | [`supporting_resources.csv`](data/supporting_resources.csv) |
| Benchmarks and datasets cited by the manuscript | [Benchmarks and datasets](generated/BENCHMARKS.md) | [`benchmarks.csv`](data/benchmarks.csv) |
| All 157 manuscript references | [Reference crosswalk](generated/REFERENCE_CROSSWALK.md) | [`manuscript_reference_snapshot.csv`](data/manuscript_reference_snapshot.csv) |

The 10 contextual entries are foundations, reusable tuning interfaces, or
figure baselines used in the manuscript; they are kept separate from the count
of 92 named DA methods.

## Manuscript structure

| Manuscript section | Repository page |
|---|---|
| Section 2 — Four-Axis Problem Space | [Four-Axis Problem Space](docs/four_axis_space.md) |
| Section 3 — Theoretical Foundations | [Theoretical lenses](docs/theoretical_lenses.md) |
| Section 4 — Evolutionary Methodological Paradigms | [Methodological taxonomy](docs/methodological_taxonomy.md) |
| Section 5 — System-Level Crises | [Compound deployment crises](docs/compound_deployment_crises.md) |
| Section 6 — Evidence and Reporting | [Evidence and reporting](docs/evidence_and_reporting_playbook.md) |

## Four-Axis Problem Space

| Axis | Catalogue field | Setting described |
|---|---|---|
| **Axis 1 — Target supervision** | `axis_1_target_supervision` | Availability of target labels or other target-side supervision |
| **Axis 2 — Source accessibility** | `axis_2_source_access` | Available source data, source models, multiple/federated sources, generated data, or pretrained priors |
| **Axis 3 — Label-space relationship** | `axis_3_label_space` | Closed-set, partial-set, open-set, universal, or category-shift setting |
| **Axis 4 — Target protocol** | `axis_4_target_protocol` | Offline, test-batch, per-sample, online/continual, federated-round, or no-update protocol |

## Four Methodological Paradigms

| Paradigm | Adaptation locus | Representative methods from the manuscript |
|---|---|---|
| **A. Statistical and adversarial feature alignment** | Latent feature space | DAN, Deep CORAL, DANN, CDAN, MCD, MADA, ADVENT |
| **B. Pixel-level and generative transformation** | Input or appearance space | CycleGAN, CyCADA, FDA, DDA, GDA |
| **C. Self-referential adaptation** | Target-side learning loop | SHOT, Tent, CoTTA, EATA, LAME, MEMO, SoTTA, RoTTA |
| **D. Foundation-model interface adaptation** | Prompts, adapters, prototypes, caches, and other lightweight interfaces | TPT, TDA, VPTTA, DAPL, AD-CLIP, PODA, DAMP, ULDA |

Entries that combine more than one mechanism are marked with a combined
paradigm value in the data, such as `A/C`, `B/C`, or `C/D`.

## Authors

Jindong Liu, Chao Ma, Bingyan Liu, Xiang Li, Jianguo Ju, Ziyu Guan, and Pengfei
Xu.
