# Domain Adaptation Under Deployment Constraints

Public companion catalogue for the survey manuscript:

> **Domain Adaptation Under Deployment Constraints: A Unified Four-Axis Space,
> Evolutionary Paradigms, and System-Level Crises**

This repository indexes the domain adaptation methods and related works
discussed in the manuscript. It is intended as a navigational resource: entries
connect papers and deployment regimes to current manuscript references, with
code or project links where recorded. It does not rank methods or claim
independent reproduction of the linked implementations.

## Browse the catalogue

| Content | Reader view | Source data |
|---|---|---|
| 92 named DA methods | [Method catalogue](generated/METHODS.md) | [`methods.csv`](data/methods.csv) |
| 10 contextual entries (not counted as methods) and 46 cited supporting works | [Supporting works](generated/SUPPORTING_RESOURCES.md) | [`methods.csv`](data/methods.csv), [`supporting_resources.csv`](data/supporting_resources.csv) |
| 11 benchmarks and datasets | [Benchmarks and datasets](generated/BENCHMARKS.md) | [`benchmarks.csv`](data/benchmarks.csv) |
| Manuscript reference crosswalk (157 references) | [Reference crosswalk](generated/REFERENCE_CROSSWALK.md) | [`manuscript_reference_snapshot.csv`](data/manuscript_reference_snapshot.csv) |
| Named-method regime coverage | [Regime coverage](generated/SUMMARY.md) | - |

## Manuscript alignment

The catalogue follows the manuscript's Four-Axis Problem Space: target
supervision, source configuration/accessibility, label-space relationship, and
target exposure/update protocol. Its method view uses four non-exclusive
mechanism families: statistical/adversarial feature alignment, pixel/generative
transformation, self-referential adaptation, and foundation-model interface
adaptation.

The structured records also describe the label anchor, bridge proxy,
stabilizer, feasible update set, and retained deployment state. These labels are
navigation aids rather than performance ranks or universal descriptions of
every experimental configuration. The concise [manuscript framework
guide](docs/MANUSCRIPT_FRAMEWORK.md) connects the catalogue to Sections 2-6.

## Authors

Jindong Liu, Chao Ma, Bingyan Liu, Xiang Li, Jianguo Ju, Ziyu Guan, and Pengfei
Xu.
