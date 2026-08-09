# Four-Axis Problem Space

This page is a compact repository guide to Section 2 of the manuscript. It
explains how to describe an adaptation problem before comparing methods. It is
not a new taxonomy, an experimental benchmark, or a substitute for the formal
definitions in the paper.

## Why the axes come first

A method name such as "UDA", "SFDA", or "TTA" does not fully specify the
deployment problem. The manuscript therefore treats observability and
feasibility as four separate coordinates. Two evaluations of the same method
can occupy different coordinates, and two methods in the same broad family can
be incomparable if their coordinates differ.

| Coordinate | Question | Controlled vocabulary used by the manuscript |
|---|---|---|
| **Axis 1 - target supervision** | What target-side annotation channel is available? | supervised; few-shot or semi-supervised; weakly supervised; unlabeled |
| **Axis 2 - source configuration and accessibility** | What source artifact is available, and from how many sources? | single-source or multi-source; raw source data; source summaries; source model only (source-free); pretrained prior |
| **Axis 3 - label-space relationship** | How are source and target label sets related? | closed-set; partial; open-set; universal or unknown relation |
| **Axis 4 - target exposure and update protocol** | How are target samples exposed, and do they drive an update? | no-update inference; offline batch; offline limited-round; online or streaming |

The coordinates are descriptors, not mutually exclusive method classes.
Multi-source adaptation can also be source-free; a pretrained prior can be
used in either a fixed-interface or target-adaptive protocol; and an unlabeled
target stream may be processed with or without target-driven updates.

## Two distinctions that must remain explicit

### Unlabeled is not the same as no update

"Unlabeled" is an Axis 1 statement: target labels are unavailable. "No update"
is an Axis 4 statement: target inputs do not change model parameters or mutable
deployment state. Zero-shot inference is therefore a no-update protocol, while
unsupervised adaptation may still optimize on target inputs.

### A pretrained prior is not an accessible source dataset

In foundation-model pipelines, the transferable artifact may be a pretrained
model whose original training distribution cannot be resampled. The manuscript
treats this as a distinct Axis 2 condition. Prompts, adapters, prototypes,
caches, or other interface variables can then become the feasible adaptation
locus.

## Constrained-objective view

Section 2 uses the following diagnostic template:

```text
minimize  label anchor + lambda * unlabeled bridge + gamma * stabilizer
subject to the feasible update set Theta(budgets, governance)
```

The terms have different roles:

- **Label anchor**: supervised empirical risk on labels that are admissible in
  the declared regime.
- **Bridge**: an observable proxy constructed from unlabeled or weakly labeled
  information, such as distribution alignment, translation consistency,
  pseudo-labeling, entropy, or prompt-induced objectives.
- **Stabilizer**: a constraint on the update trajectory, such as anchoring,
  teacher-student consistency, distillation, or other drift control.
- **Feasible update set**: the parameters or states that may change under the
  compute, memory, latency, communication, privacy, retention, and access
  constraints of the deployment.

This template is diagnostic. It does not assert that every paper writes its
loss in this exact form, and a reduction in a bridge proxy is not automatically
evidence of lower target risk.

## Shift factors are a separate layer

The four axes describe what is observable and permissible. They do not, by
themselves, identify what changed in the data-generating process. The manuscript
separately considers changes in the input marginal, label prior,
class-conditional or semantic relationship, label support, and temporal target
distribution. The current method catalogue does **not** implement a
`shift_factor` column because one method can cover several experiments with
different shifts. A future experiment-level table should store shift factors
separately from the four axis fields and allow more than one value.

## Mapping to repository records

The authoritative [`data/methods.csv`](../data/methods.csv) stores a curated
method-level profile in four separate axis fields. The `regime` field remains a
human-readable summary; neither it nor the four method-level fields is a
lossless record of every experiment reported by a paper.

| Current field | Manuscript concept | Representation rule |
|---|---|---|
| `axis_1_target_supervision` | Axis 1 | controlled, semicolon-delimited method-level settings; explicit text-only, no-target-data, and not-applicable states prevent false target-data assumptions for context entries |
| `axis_2_source_access` | Axis 2 | raw/multiple/federated source access, source model, generated source, or pretrained prior |
| `axis_3_label_space` | Axis 3 | closed, partial, open, universal, category shift, mixed, or not applicable |
| `axis_4_target_protocol` | Axis 4 | offline/test batch, per-sample test update, online/continual stream, federated rounds, no-update inference, mixed, unspecified, or not applicable |
| `retained_state` | accessibility and governance | model weights, normalization statistics, teacher, prototypes, replay, cache, optimizer, or other retained state |
| `feasible_update_set` | budget/governance boundary | the parameters or state the method permits to change |

Experiment-level extensions should separately record source count, shift
factor, target update count or policy, and explicit governance constraints.
Those values are not inferred in the method catalogue when the primary source
does not declare them.

Method-level defaults and experiment-level settings should not be collapsed.
For example, a method may support both episodic and continual evaluation; each
reported experiment needs its own Axis 4 record even if the method has one
primary regime in the [generated catalogue](../generated/METHODS.md).

## How to use this page

1. Declare all four coordinates for the comparison being considered.
2. Record the assumed shift factors separately.
3. Identify the available anchor and bridge signal.
4. State which parameters and deployment states may change.
5. Compare only results with compatible coordinates, or label the coordinate
   change as a controlled protocol contrast.

## Boundary and limitations

- The axes specify problem conditions; they do not rank methods or predict
  performance.
- A paper may evaluate several points in the space. One method row cannot
  replace experiment-level metadata.
- Missing information must use the field-specific token documented in the data
  dictionary (`unspecified`, `mixed_or_unspecified`, `not_specified`,
  `not_reported`, or `not_applicable`); it must not be guessed from a method
  family. A universal `not_declared` token is not implemented in v1.1.
- Numerical reference labels are revision-specific. Stable bibliography keys
  in the method index should be used when synchronizing a later manuscript.
