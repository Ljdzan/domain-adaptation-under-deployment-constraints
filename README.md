# Domain Adaptation Under Deployment Constraints

Public companion catalogue for the survey manuscript:

> **Domain Adaptation Under Deployment Constraints: A Unified Four-Axis Space,
> Evolutionary Paradigms, and System-Level Crises**

This repository organizes the domain adaptation methods and related works
discussed in the manuscript. It is intended as a navigational resource: entries
link primary papers and deployment regimes, with current manuscript references
and code or project pages where available. It is not a performance leaderboard
or a claim that the listed implementations have been reproduced.

## Browse the catalogue

| Content | Reader view | Source data |
|---|---|---|
| 92 named DA methods | [Method catalogue](generated/METHODS.md) | [`methods.csv`](data/methods.csv) |
| 10 contextual entries and 46 cited supporting works | [Supporting works](generated/SUPPORTING_RESOURCES.md) | [`methods.csv`](data/methods.csv), [`supporting_resources.csv`](data/supporting_resources.csv) |
| 11 benchmarks and datasets | [Benchmarks and datasets](generated/BENCHMARKS.md) | [`benchmarks.csv`](data/benchmarks.csv) |
| Current manuscript reference crosswalk (157 references) | [Reference crosswalk](generated/REFERENCE_CROSSWALK.md) | [`manuscript_reference_snapshot.csv`](data/manuscript_reference_snapshot.csv) |
| Catalogue composition | [Summary](generated/SUMMARY.md) | - |

The named-method count excludes foundations, reusable tuning interfaces, and
figure or deployment-context baselines. Those contextual entries are displayed
separately with the supporting works.

## Manuscript framework

The catalogue follows the manuscript's four coordinates for describing a
deployment setting:

| Axis | Question represented in the manuscript |
|---|---|
| **1. Target supervision** | Whether target labels or weaker target-side annotation are available |
| **2. Source configuration and accessibility** | Whether one or multiple sources are available as data, a released source model, or a pretrained prior |
| **3. Label-space relationship** | Whether source and target label sets are closed, partial, open, or related in an unknown/universal way |
| **4. Target exposure and update protocol** | Whether target use is no-update inference, offline batch, limited-round, or online/streaming |

Within those coordinates, the manuscript uses a constrained objective view that
distinguishes the label anchor, bridge proxy, stabilizer, and
feasible update set. Methods are then organized into four non-exclusive
mechanism families:

| Paradigm | Main adaptation locus | Representative methods in the manuscript |
|---|---|---|
| **A. Statistical and adversarial feature alignment** | Latent feature space | DAN, Deep CORAL, DANN, CDAN, MCD, MADA, ADVENT |
| **B. Pixel-level and generative transformation** | Input or appearance space | CycleGAN, CyCADA, FDA, DDA, GDA |
| **C. Self-referential adaptation** | Target-side learning loop | SHOT, Tent, CoTTA, EATA, LAME, MEMO, SoTTA, RoTTA |
| **D. Foundation-model interface adaptation** | Prompts, adapters, prototypes, caches, or related interfaces | TPT, TDA, VPTTA, DAPL, AD-CLIP, PODA, DAMP, ULDA |

Hybrid entries use an explicit combined value when more than one mechanism is
needed for navigation. The grouping is not a performance ranking, and a
method-level entry does not replace the protocol details of an individual
experiment. See the concise [manuscript framework guide](docs/MANUSCRIPT_FRAMEWORK.md)
for the connection to Sections 2-6.

## Authors

Jindong Liu, Chao Ma, Bingyan Liu, Xiang Li, Jianguo Ju, Ziyu Guan, and Pengfei
Xu.
