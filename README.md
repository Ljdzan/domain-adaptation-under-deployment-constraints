# Domain Adaptation Under Deployment Constraints

Public companion catalogue for the survey manuscript:

> **Domain Adaptation Under Deployment Constraints: A Unified Four-Axis Space,
> Evolutionary Paradigms, and System-Level Crises**

This repository accompanies the survey and lists the domain adaptation methods,
supporting literature, benchmarks, and references discussed in the manuscript.
Paper and code or project links are included where available. The catalogue is
a reading guide rather than a comparative ranking.

## Contents

| Page | Scope |
|---|---|
| [Method catalogue](METHODS.md) | 92 named DA methods organized by the manuscript's four non-exclusive paradigms |
| [Supporting works](SUPPORTING_WORKS.md) | 46 supporting works and 10 contextual entries kept outside the named-method count |
| [Benchmarks and datasets](BENCHMARKS.md) | 11 benchmarks and datasets cited in the manuscript |
| [Reference crosswalk](REFERENCES.md) | The manuscript's 157 references and their catalogue locations |
| [Manuscript framework](MANUSCRIPT_FRAMEWORK.md) | Concise guide to Sections 2-6 |

## Manuscript organization

The catalogue follows the manuscript's Four-Axis Problem Space: target
supervision, source configuration/accessibility, label-space relationship, and
target exposure/update protocol. Its method view uses four non-exclusive
mechanism families: statistical/adversarial feature alignment, pixel/generative
transformation, self-referential adaptation, and foundation-model interface
adaptation.

The framework further distinguishes the label anchor, bridge proxy, stabilizer,
feasible update set, and retained deployment state. See the [manuscript
framework](MANUSCRIPT_FRAMEWORK.md) for the connection to Sections 2-6.

## Authors

Jindong Liu, Chao Ma, Bingyan Liu, Xiang Li, Jianguo Ju, Ziyu Guan, and Pengfei
Xu.
