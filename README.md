# Domain Adaptation Under Deployment Constraints

Companion repository for the survey manuscript:

> **Domain Adaptation Under Deployment Constraints: A Unified Four-Axis Space,
> Evolutionary Paradigms, and System-Level Crises**

The [method catalogue](METHODS.md) publicly lists 92 domain adaptation methods
cited or shown in the manuscript. They are organized around the four
non-exclusive methodological paradigms in Section 4, with multi-paradigm methods
listed separately. Each entry links to its primary paper and, where applicable,
the current manuscript reference and a public project or implementation page.
Supporting works and benchmarks are listed separately and are not counted as DA
methods. The catalogue is a reading guide rather than a comparative ranking.

## Contents

| Page | Scope |
|---|---|
| [Method catalogue](METHODS.md) | 92 DA method entries organized around the manuscript's four non-exclusive paradigms |
| [Supporting works](SUPPORTING_WORKS.md) | 46 supporting works and 10 contextual entries kept outside the named-method count |
| [Benchmarks and datasets](BENCHMARKS.md) | 11 benchmarks and datasets cited in the manuscript |
| [Manuscript framework](MANUSCRIPT_FRAMEWORK.md) | Concise guide to Sections 2–6 |

## Manuscript organization

The catalogue follows the manuscript's Four-Axis Problem Space: target
supervision, source configuration/accessibility, label-space relationship, and
target exposure/update protocol. Its method view follows the four non-exclusive
families in Section 4: statistical and adversarial feature alignment;
pixel-level and generative transformation; self-referential adaptation in
source-free and test-time regimes; and foundation-model priors and interface
adaptation.

The framework further distinguishes the label anchor, bridge proxy, stabilizer,
feasible update set, and retained deployment state. See the [manuscript
framework](MANUSCRIPT_FRAMEWORK.md) for the connection to Sections 2–6.

## Authors

Jindong Liu, Chao Ma, Bingyan Liu, Xiang Li, Jianguo Ju, Ziyu Guan, and Pengfei
Xu.
