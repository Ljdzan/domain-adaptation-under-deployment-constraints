# Domain Adaptation Under Deployment Constraints

Public companion index for the survey manuscript:

> **Domain Adaptation Under Deployment Constraints: A Unified Four-Axis Space, Evolutionary Paradigms, and System-Level Crises**

This repository provides a curated, public list of the domain adaptation (DA) methods discussed in the manuscript. It is intended to make the survey easier to navigate, reproduce, and extend without redistributing third-party source code.

[Browse the method index](METHODS.md) | [See the Figure 5 mapping](FIGURE5.md) | [Download the machine-readable table](data/methods.csv)

## What is included

- Named DA methods organized by the manuscript's four methodological paradigms.
- Cross-cutting indexes for source-free, test-time, open/universal, multi-source, and federated settings.
- Current manuscript reference numbers and stable bibliography keys.
- Links to primary papers and author/institution repositories when an official implementation could be verified.
- Notes that distinguish named methods from mechanisms, pretrained foundations, benchmarks, and analysis papers.

## Four-axis problem space

The manuscript characterizes an adaptation setting using four coordinates:

| Axis | Question |
|---|---|
| **Axis 1 - Target supervision** | What target labels, if any, are available? |
| **Axis 2 - Source accessibility** | Are raw source data, source summaries, only a source model, or a pretrained prior available? |
| **Axis 3 - Label-space relationship** | Is the setting closed-set, partial, open-set, or universal? |
| **Axis 4 - Target exposure/update protocol** | Is adaptation offline, limited-round, online, continual, or inference-only? |

## Four methodological paradigms

| Paradigm | Dominant adaptation locus | Representative methods |
|---|---|---|
| **A. Statistical and adversarial feature alignment** | Latent feature space | DAN, Deep CORAL, DANN, CDAN, MCD, MADA, ADVENT |
| **B. Pixel-level and generative transformation** | Input/appearance space | CycleGAN, CyCADA, FDA, DeepInversion, DDA, GDA |
| **C. Self-referential adaptation** | Target-side learning loop | SHOT, Tent, CoTTA, EATA, LAME, MEMO, SoTTA, RoTTA |
| **D. Foundation-model interface adaptation** | Prompts, adapters, prototypes, caches, or lightweight interfaces | CoCoOp, VPT, LoRA, CLIP-Adapter, TPT, TDA, VPTTA |

These paradigms are mechanism-level building blocks, not mutually exclusive labels or a chronological ranking. A method may combine several mechanisms; the index assigns its dominant interface for navigation.

## Repository map

| File | Purpose |
|---|---|
| [`METHODS.md`](METHODS.md) | Human-readable method tables grouped by paradigm and deployment regime |
| [`FIGURE5.md`](FIGURE5.md) | Explicit mapping for every method label displayed in Figure 5 |
| [`data/methods.csv`](data/methods.csv) | Machine-readable method metadata |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | Policy for proposing corrections, papers, or official code links |
| [`CITATION.cff`](CITATION.cff) | Citation metadata for this companion resource |

## Curation policy

1. **Primary sources first.** Paper links point to publisher, conference, OpenReview, PMLR, or arXiv pages.
2. **Official code only.** A code link is included only when it could be verified as an author- or institution-maintained repository. A blank entry does not imply that no implementation exists.
3. **Stable identity.** Each entry records the complete paper title and bibliography key in addition to the manuscript's numeric reference, because numeric references can change between revisions.
4. **No ranking or endorsement.** Inclusion means that the work is discussed or used as a case anchor in the manuscript; it is not a performance ranking.
5. **No third-party code is mirrored.** Licenses and usage conditions remain those of the linked projects.

## Snapshot and maintenance

- **Manuscript snapshot:** source files compiled on 2026-08-04.
- **Bibliography size:** 157 references in the current compiled manuscript.
- **Repository index release:** 2026-08-08.

Corrections and additions are welcome through GitHub issues or pull requests. Please follow [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Citation

If this index supports your work, please cite the survey manuscript. Publication metadata will be added when it becomes available. GitHub's **Cite this repository** control can also export the metadata in [`CITATION.cff`](CITATION.cff).

## Authors

Jindong Liu, Chao Ma, Bingyan Liu, Xiang Li, Jianguo Ju, Ziyu Guan, and Pengfei Xu.

## Disclaimer

Paper and code copyrights belong to their respective authors and publishers. This repository is a bibliographic companion resource and does not redistribute the linked implementations.
