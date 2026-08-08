# Methodological Taxonomy

This page is the repository-level reading guide for Section 4 of the manuscript
and its Table 2. The organizing unit is a mechanism signature: the pairing of a
dominant update interface with an unlabeled bridge proxy. The four paradigms are
reusable building blocks, not mutually exclusive stages and not a performance
ranking.

## The four paradigms through the Table 2 lens

| Paradigm | Adaptation locus | Typical bridge proxy | Feasible update set and retained state | Typical four-axis region | Primary failure surface | Qualitative deployment footprint |
|---|---|---|---|---|---|---|
| **A. Statistical and adversarial feature alignment** | latent feature space | moment or integral-probability matching, optimal transport, domain confusion | encoder or feature extractor; sometimes the classifier | source-accessible, closed-set, offline batch UDA | negative transfer under label-space mismatch; fragile if used repeatedly online | broad offline optimization; usually little extra inference cost after adaptation |
| **B. Pixel-level and generative transformation** | input or appearance space | translation realism, cycle or semantic consistency, diffusion generation or projection | generator plus task model; potentially large auxiliary state | appearance/style shifts, mainly offline | semantic drift, artifacts, and deployment-time generation cost | high generation or adaptation cost; potentially high inference latency |
| **C. Self-referential adaptation** | target-side self-supervision loop | entropy, pseudo-labels, consistency, self-supervised tasks, sample selection | normalization state, selected layers, compact modules; optional teacher, cache, or replay state | source-free, test-time, continual, or streaming | confirmation bias, drift, collapse, and no-anchor validation | low to moderate online cost, strongly dependent on update frequency and state |
| **D. Foundation-model interface adaptation** | decision interface over a pretrained prior | prompt or prototype calibration, contrastive or entropy objectives, dense-output consistency | fixed interface, prompts, adapters/LoRA, prototypes, caches, prompt encoders, or decoders; backbone often frozen | prior-based Axis 2 region; fixed-interface or target-adaptive protocols | prompt/interface sensitivity, cache or prototype pollution, and miscalibration | low for fixed inference; low to moderate for target-driven interface tuning |

The footprint column is intentionally qualitative. Absolute latency, memory,
and energy depend on backbone, resolution, batch size, hardware, precision,
number of views, update frequency, and protocol.

## Mechanism-first, not chronology-first

The taxonomy asks two primary questions:

1. Which parameters or deployment states can change?
2. Which observable proxy bridges the available anchor to the target?

This separates superficially similar objectives that expose different risks.
For example, entropy minimization with full-backbone updates has a different
stability and memory profile from entropy minimization restricted to
normalization parameters or prompts.

The [generated method tables](../generated/METHODS.md) assign one dominant paradigm
for navigation. Hybrid systems can combine alignment and self-training,
translation and feature alignment, or foundation-model interfaces and
test-time updates. A primary label must therefore not be interpreted as an
exclusive scientific classification.

## Cross-paradigm deployment audit

Section 4 emphasizes that parameter efficiency and real-time efficiency are not
synonyms. A small trainable state may still require multi-view inference,
activation storage, backpropagation, prompt search, or repeated optimization.
Conversely, a parameter-free or forward-only method can retain prototypes,
caches, retrieval state, or other deployment memory.

For each method, separate:

- **pre-deployment cost**: target passes, generator training, broad network
  optimization, or auxiliary-model preparation before service;
- **deployment-time overhead**: extra views, forward/backward steps, optimizer
  updates, update frequency, retained state, communication, and monitoring;
- **base inference** from **adaptation-inclusive inference**;
- **per-update cost** from **stream-averaged cost** for sparse or triggered
  methods.

## Mapping the current index to the manuscript

The current files serve complementary purposes:

- [`generated/METHODS.md`](../generated/METHODS.md) is the human-readable
  catalogue organized by dominant paradigm and deployment regime.
- [`data/methods.csv`](../data/methods.csv) is the authoritative structured
  catalogue containing bibliography, Four-Axis, mechanism, risk, and project
  metadata.
- [`generated/FIGURE5.md`](../generated/FIGURE5.md) resolves the labels and
  revision-specific references used in the landscape figure.

The CSV encodes the main Table 2 dimensions as curator-level summaries:

| Current field | Table 2 or Section 4 role |
|---|---|
| `entry_type` | distinguishes named methods from typed cross-mechanism anchors; other resource classes are stored separately |
| `paradigm` | dominant navigation label A-D or an explicit hybrid/cross-cutting label |
| `update_locus` | input, latent feature, normalization, full backbone, classifier, prompt, adapter, prototype, cache, decoder, or other state |
| `bridge_proxy` | method-specific observable bridge signal |
| `anchor` | source labels, target labels, released source model, or pretrained prior |
| `stabilizer` | anchoring, consistency, distillation, gating, reset logic, or none declared |
| `feasible_update_set` | concrete mutable component or constrained update set |
| `retained_state` | teacher, optimizer, replay, prototype, cache, source summary, or none |
| `resource_footprint` | structural qualitative signature, not an unsupported runtime number |
| `primary_failure_surface` | manuscript-defined risk tag with source provenance |
| `task`, `modality` | classification, segmentation, detection, medical imaging, remote sensing, multimodal, or other discussed scope |
| `manuscript_section`, `figure_or_table` | section, table, or figure anchor in the current snapshot |

Experiment-specific values such as exact backward passes, update frequency,
latency, hardware, and reset timing remain outside the method table unless a
separate evidence record supplies primary-source provenance.

Method metadata and experimental evidence should be separate records. A method
can support several backbones or protocols, and cost or accuracy values cannot
be generalized from one experiment to the whole method.

## How to read a method entry

1. Verify its stable bibliography key and primary paper.
2. Read the dominant paradigm as a navigation aid.
3. Recover the four-axis coordinates of the specific evaluation.
4. Identify anchor, bridge, stabilizer, mutable state, and retained state.
5. Audit the primary failure surface and deployment footprint.
6. Compare numerical evidence only after protocol and resource conditions are
   aligned.

## Boundary and limitations

- Inclusion is not endorsement, and table order is not a leaderboard.
- Foundations such as CLIP, DINO, MMD, GANs, or diffusion can enable adaptation
  without being standalone DA methods. They require an explicit `entry_type`.
- Qualitative footprint labels cannot replace measurements on controlled
  hardware and protocols.
- Missing official code means that an author- or institution-maintained project
  was not verified under the repository policy; it does not prove that no
  implementation exists.
- Revision-specific naming and reference exceptions are documented in
  [generated Figure 5 mapping](../generated/FIGURE5.md), rather than silently assigned to unrelated
  bibliography entries.
