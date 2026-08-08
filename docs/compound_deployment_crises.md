# Compound and Dynamic Deployment Crises

This page translates Section 5 of the manuscript into a repository navigation
and audit layer. It focuses on interactions among constraints, rather than
treating every failure as a missing loss term. It contains no new experimental
results and does not claim that the listed mitigation primitives solve the
corresponding crises.

## Why compound regimes matter

Real deployments often combine source unavailability or heterogeneity (Axis 2),
label-space uncertainty (Axis 3), and streaming dynamics (Axis 4). Their
interactions can invalidate the assumptions behind an otherwise reasonable
bridge proxy. The manuscript groups the dominant system-level failures as
identifiability, validation, and stability crises, with additional multi-source,
federated, and foundation-interface risks.

## Table 3 interaction map

The following compact map preserves the logic of the manuscript's Table 3. The
entries are failure diagnoses, not method rankings.

| Axis 3 condition | Source-free constraint (Axis 2) | Streaming or TTA constraint (Axis 4) | Multi-source constraint (Axis 2) |
|---|---|---|---|
| **Closed-set** | **Validation crisis**: without a source anchor, tuning, checkpointing, and stopping depend on potentially circular proxies | **Stability-plasticity dilemma**: repeated updates can accumulate proxy error, forget prior competence, or collapse | **Negative transfer through conflict**: inconsistent source priors or correlations can produce harmful averaging |
| **Open or universal** | **Identifiability crisis**: shifted-known and novel-unknown samples can be observationally confounded | **Temporal error locking**: unknowns assimilated early can alter future updates and become difficult to recover | **Semantic fragmentation**: global composition across non-commensurate sources can corrupt local class structure |

The cells identify the dominant interaction. A deployment can occupy more than
one cell and may expose several crises simultaneously.

## Six crisis tags used by the manuscript

### C1. Identifiability under label uncertainty

When the source-target label relation is unknown and target supervision is weak,
confidence alone cannot reliably distinguish a hard shifted-known example from
a novel unknown. Relevant mitigation primitives include explicit unknown
modeling, overlap-aware or asymmetric bridges, calibrated selective prediction,
and limited target-side supervision when the claimed regime permits it.

### C2. No-anchor validation in source-free regimes

Without raw source validation data, entropy, confidence, or pseudo-label
stability can favor a wrong but internally consistent solution. Proxy-only or
fixed policies, declared weak source summaries, and monitoring can make the
selection channel auditable, but do not certify correctness.

### C3. Long-horizon streaming stability

Repeated self-referential updates create a sequential feedback system.
Conservative update interfaces, explicit stabilizers, episodic reset or rollback,
limited memory, and monitor-driven freeze policies can bound exposure, while a
biased proxy can still remain biased.

### C4. Multi-source conflict

More sources do not monotonically improve transfer. Target-dependent weighting,
gating, mixture-of-experts designs, or robust objectives can reduce harmful
averaging, but source relevance itself can be difficult to estimate without an
admissible target anchor.

### C5. Federated and governed deployment

Privacy, retention, and communication policies restrict which summaries can be
shared and which states can be updated. Summary-based bridges and compact local
personalization may respect governance constraints, but privacy guarantees do
not imply adaptation correctness or open-set safety.

### C6. Foundation-model interface fragility

Prompts, adapters, prototypes, caches, retrieved context, modality-reliability
weights, tool outputs, and memory can all become mutable failure surfaces.
Restricting backbone updates improves feasibility but can concentrate
calibration, contamination, or selection risk at the interface.

## Interpreting mitigation status

Section 5 distinguishes three evidence-status labels for mitigation primitives:

| Status | Meaning | Important restriction |
|---|---|---|
| `H` | heuristic mechanism or empirical practice | no general guarantee is implied |
| `P` | partial guarantee or limited supporting theory | applies only under the stated assumptions and outcome |
| `G` | a guarantee for a specified property | commonly coverage, abstention, or privacy - not necessarily predictive accuracy |

These labels attach to a precise primitive and claim, not to an entire method.
They must be accompanied by provenance and the scope of the guarantee.

## Recommended crisis metadata

| Recommended field | Purpose |
|---|---|
| `crisis_tags` | one or more of `C1`-`C6` that the paper studies or exposes |
| `compound_axis_setting` | explicit combination of Axis 1-4 conditions |
| `failure_mechanism` | unknown assimilation, circular selection, temporal collapse, source conflict, governance loss, interface contamination, or another declared mechanism |
| `mitigation_primitive` | concrete intervention on the bridge, feasible update set, stabilizer, selection, or monitor |
| `acts_on_objective_component` | `anchor`, `bridge`, `stabilizer`, `update_set`, `selection_channel`, or `monitor` |
| `status` | `H`, `P`, or `G`, tied to a specific statement |
| `status_scope` | assumptions and guaranteed or evaluated outcome |
| `known_limitations` | limitations stated by the paper or identified by the manuscript |
| `risk_metric` | metric that can reveal the tagged failure in the declared protocol |
| `provenance` | primary-paper location or manuscript section/table anchor |

Do not infer a crisis tag merely from a method's publication venue or acronym.
For example, a method evaluated in a closed-set stream is relevant to C3, but it
is not automatically evidence for C1 or open-world streaming.

## Repository use

1. Start from a method in the [generated catalogue](../generated/METHODS.md).
2. Declare its experiment-specific four-axis setting.
3. Assign only crises that arise under that setting and are supported by a
   source.
4. Record the mitigation primitive and the objective component it changes.
5. Pair the risk with a diagnostic metric and admissible selection policy from
   the [evidence playbook](evidence_and_reporting_playbook.md).

## Boundary and limitations

- A case anchor shows where a crisis was studied, exposed, or partly mitigated;
  it does not show that the crisis is solved.
- Stable predictions can remain wrong, privacy can coexist with poor accuracy,
  and selective coverage is not the same as semantic identification.
- Crisis metadata should describe protocol-specific evidence rather than attach
  a permanent success or failure label to a method.
- This page does not reproduce the manuscript's mitigation table or introduce
  quantitative comparisons.
