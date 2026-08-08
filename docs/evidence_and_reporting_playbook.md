# Evidence and Reporting Playbook

This page operationalizes Section 6 of the manuscript, including the family
audit in Table 5 and the reporting standard in Table 6. It is a checklist for
interpreting and curating evidence. The repository does not currently rerun the
listed methods, provide a benchmark leaderboard, or independently validate the
numerical claims of the linked papers.

## Evidence is part of the method claim

An adaptation result is meaningful only together with its observable signals,
selection channel, protocol, metrics, and resource conditions. The same target
accuracy can carry different evidential weight when one checkpoint is selected
with hidden target labels and another is selected by a pre-declared admissible
policy.

Section 6 highlights three recurring pathologies:

- **coverage gap**: evaluation occupies a benign corner of the four-axis space
  while the claim implies broader deployment relevance;
- **selection-channel mismatch**: tuning, checkpointing, threshold choice, or
  stopping uses information unavailable in the claimed regime;
- **metric mismatch**: averages conceal unknown assimilation, temporal collapse,
  calibration failure, semantic drift, or resource infeasibility.

## Minimum coverage declaration

Every experiment-level record should declare all four axes. A deployment-facing
claim should also include at least one stress test aligned with its dominant
risk. The manuscript emphasizes:

- **Axis 3 stress**: partial, open, or universal label-space protocols that test
  rejection, overlap awareness, and unknown assimilation;
- **Axis 4 stress**: time-resolved streaming protocols that expose drift,
  intermittent collapse, forgetting, and sensitivity to reset policy;
- **compound stress**: a matched protocol when the claim combines source-free,
  open-world, multi-source, federated, or streaming constraints.

## Selection-channel vocabulary

| Value | Meaning | Interpretation |
|---|---|---|
| `oracle` | target labels influence tuning, thresholding, checkpointing, or stopping | report only as an oracle reference or upper bound when labels are unavailable in deployment |
| `proxy` | an unlabeled, weakly labeled, or otherwise admissible observable signal selects the model or action | specify the proxy and when it is evaluated |
| `source_only` | source validation or a declared retained source artifact is used | disclose whether this is allowed by the source-access and governance claim |
| `fixed_policy` | hyperparameters, update horizon, threshold, and stop/reset behavior are fixed before target exposure | state how the policy was chosen |

`Best target step`, post-hoc threshold tuning, and hindsight selection are oracle
operations even when the underlying adaptation loss is unsupervised.

## Table 5: family-level audit guide

This compact table mirrors the audit dimensions of manuscript Table 5 without
ranking individual papers.

| Representative family | Selection-channel check | Protocol and metric check | Resource-reporting check |
|---|---|---|---|
| **Classical batch UDA** | disclose any target-label checkpoint or hyperparameter selection as oracle | declare closed/partial/open label relation, target access pattern, and limits of average accuracy | updated modules, target passes, and adaptation/training cost |
| **Pixel or generative DA** | separate task-model selection from generator or translation selection | report semantic or task preservation, not visual realism alone | generation/training cost and whether generation occurs offline or during deployment |
| **Source-free self-training or SFDA** | strict source-free claims require proxy/fixed selection; declare retained source artifacts | calibration, pseudo-label drift, class collapse, and unknown behavior when relevant | update steps, source summaries, teacher/prototype/cache/optimizer state, and memory |
| **Streaming TTA** | no post-hoc best-step selection; stop/reset should be pre-declared or proxy-driven | stream order, batch size, horizon, episodic/continual mode, worst degradation, collapse frequency, and temporal variation | online backward cost, update latency, peak memory, and retained teacher/replay/optimizer state |
| **Open or universal DA/SFDA** | disclose how unknown thresholds and rejection rules are tuned | known accuracy plus unknown detection/rejection, H-score or coupled metrics, and calibration | rejection, prototype, or overlap-estimation state and cost |
| **Foundation-model interface adaptation** | separate fixed-interface inference, prompt/template selection, and target-driven tuning | calibration, interface sensitivity, selection rule, and exact adaptive interface | trainable parameters, backbone freeze status, prompt/adapter/cache state, update cost, and extra latency |

The checks identify what evidence is needed for a claim; they do not state that
every linked paper reports every item.

## Risk-aware metrics

Metric choice should follow the declared axes and risk point:

- **closed-set batch adaptation**: overall and per-class task metrics, with the
  selection rule and target-pass budget;
- **open or universal settings**: known/shared-class performance, unknown
  AUROC or an OSCR-style curve, a coupled summary such as H-score, and
  calibration when thresholds are used;
- **streaming settings**: mean and final performance plus worst-case degradation,
  temporal variance, collapse frequency, forgetting, or time-to-collapse;
- **self-referential bridges**: calibration and class-frequency or pseudo-label
  trajectories that can reveal feedback failure;
- **generative adaptation**: task or semantic preservation and qualitative
  failure cases in addition to downstream metrics;
- **foundation interfaces**: calibration, prompt/template sensitivity,
  interface-selection leakage, and state pollution where applicable.

A metric must be tied to a precise risk point. High average accuracy does not
establish open-world rejection or long-horizon stability.

## Table 6: reporting-standard record

The manuscript's Table 6 defines six required reporting blocks:

| Block | What to record | Why it is needed |
|---|---|---|
| **Axis coordinates and metadata** | Axis 1-4; batch, limited-round, streaming, or no-update; label-space relation | states observability and structural identifiability conditions |
| **Constrained-objective instantiation** | label anchor, bridge proxy, stabilizer, and fixed/scheduled/adaptive coefficient policy | prevents proxy improvement from being read automatically as target-risk reduction |
| **Feasible update set** | updated parameters, update steps/frequency, retained state, and reset/rollback allowance | exposes stability, access, and governance feasibility |
| **Selection channel** | oracle, proxy, source-only, or fixed policy; any target labels used for tuning or stopping | makes supervision leakage visible |
| **Risk metrics and audited risk point** | task performance plus calibration, selective risk, unknown rejection, stability, semantic drift, or interface risk as applicable | aligns evidence with the failure mechanism |
| **Resource footprint** | pre-deployment compute; base and adaptation-inclusive latency; extra forward/backward steps; update frequency; trainable and retained state; peak adaptation memory; communication and energy | tests whether the method is deployable under the declared budgets |

For selective or sparse-update methods, record both per-update latency and
stream-averaged latency. Sustained throughput should be interpreted relative to
the target arrival rate under declared hardware, batch size, numerical precision,
and update protocol.

## Recommended experiment-level fields

The method catalogue should remain bibliographic. Evidence belongs in a separate
experiment- or claim-level table with fields such as:

```text
record_id
method_id
paper_id
dataset_and_shift
axis1_target_supervision
axis2_source_count
axis2_source_artifact
axis3_label_space
axis4_exposure
protocol_family
stream_order
batch_size
update_horizon
selection_channel
selection_signal
target_labels_used_for_selection
anchor
bridge_proxy
stabilizer
coefficient_policy
mutable_component
update_frequency
reset_rollback_policy
retained_state
risk_point
reported_metrics
predeployment_compute
base_inference_latency
adaptation_inclusive_latency
extra_forward_views
backward_optimizer_steps
peak_adaptation_memory
communication_cost
energy_cost
hardware
numerical_precision
random_seeds
source_location
curation_status
```

Use `not_reported` when the paper does not provide a value, `not_applicable` when
the field is outside the declared protocol, and `not_verified` when a curator
has not checked the primary source. These states must not be encoded as zero.

## Practical audit workflow

1. Declare the four-axis coordinates and the protocol family.
2. Declare the admissible selection channel before reading the best reported
   result.
3. Instantiate anchor, bridge, stabilizer, coefficient policy, and mutable state.
4. Select metrics that reveal the dominant Axis 3, Axis 4, semantic, interface,
   or resource risk.
5. Add at least one aligned stress test for a deployment-facing claim.
6. Separate pre-deployment cost from adaptation-inclusive deployment overhead.
7. Record provenance at the table, appendix, configuration, or official-code
   location from which each value was extracted.
8. Mark evidence gaps explicitly; do not impute values from another backbone,
   dataset, or implementation.

## Benchmark-case templates

The manuscript illustrates this workflow with protocol templates rather than a
leaderboard: batch UDA on VisDA-2017; generative or feature adaptation for
GTA5/SYNTHIA to Cityscapes; open/universal source-free evaluation on
Office-Home or DomainNet; streaming TTA on corruption benchmarks; and
foundation-interface comparisons under matched backbones. These examples show
which contrasts and diagnostics make a result interpretable. They do not imply
that this repository has reproduced those experiments.

## Boundary and limitations

- This playbook describes what should be reported; it does not certify that a
  paper satisfies every item.
- Cross-paper runtime numbers are not directly comparable without controlled
  hardware, input, batch, precision, and update protocols.
- Oracle evidence remains useful as an explicitly labeled upper bound, but it
  cannot support a strict source-free or test-time deployment claim.
- Repository curation must distinguish reported facts, curator classifications,
  and manuscript-level recommendations.
