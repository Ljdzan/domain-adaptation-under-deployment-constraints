# Theoretical Lenses and Audit Questions

This page summarizes the diagnostic role of Section 3 of the manuscript. It
connects method metadata to assumptions about target risk without reproducing
the paper's derivations. It does not introduce a new theorem, certify any
method, or convert empirical claims into guarantees.

## Central question: is the proxy coupled to deployment risk?

Most adaptation procedures can optimize an observable bridge proxy, while the
true target risk is partly or entirely unobserved during adaptation. The key
question is therefore not only whether the proxy decreases, but under which
assumptions that decrease is expected to reduce target risk.

The manuscript uses the constrained objective from Section 2 as an audit frame:

```text
label anchor + bridge proxy + stabilizer, optimized inside a feasible update set
```

The frame complements classical target-risk decompositions. It does not claim a
tighter generalization bound. Its purpose is to expose the anchor, proxy,
stability mechanism, and action space that must remain risk-consistent under the
declared four-axis setting.

## Five diagnostic lenses

### 1. Source fit, discrepancy, and compatibility

Classical bounds relate target risk to source risk, a source-target discrepancy,
and a compatibility term. Discrepancy reduction is informative only when source
and target tasks are sufficiently compatible. Adding more sources can improve
coverage, but heterogeneous priors, annotation policies, or spurious
correlations can also reduce the set of hypotheses that jointly fit all domains.

Repository implication: a feature-alignment entry should not be described only
by its discrepancy. Its label-space assumption, source configuration, and
compatibility requirements must be visible.

### 2. Identifiability under restricted observability

Different shifts can be observationally confounded when target labels are
absent, source access is restricted, label sets differ, or target samples arrive
sequentially. Changes in predicted class frequency, for example, can reflect
label-prior shift, miscalibration, representation drift, or unknown-class
contamination.

Repository implication: a future experiment-level `shift_factor` field should
record what a study investigates, while an `identifiability_assumptions` field
should record what makes that factor actionable. Neither field is implemented
in the v1.1 method table. An unlabeled prediction pattern alone must not be
presented as proof of a particular shift.

### 3. Geometry and Axis 3 compatibility

MMD, adversarial confusion, and optimal transport define different geometries
over distributions. Under closed-set conditions, global matching can be a
useful bridge. Under partial, open, or universal label spaces, unmatched mass
can be transported or collapsed into semantically incorrect regions. A low
global discrepancy can then coexist with unknown assimilation or negative
transfer.

Repository implication: records for global-alignment methods should expose
whether the evaluated protocol is closed-set and whether overlap, rejection, or
asymmetric mass is modeled.

### 4. Structural limitation under label-space mismatch

Section 3 gives a diagnostic counterexample: if target-private classes have
positive mass but the classifier can output only source labels, perfect global
feature-marginal alignment can still leave an irreducible target error. The
point is not that every alignment method fails; it is that global marginal
alignment alone cannot guarantee risk reduction when semantic commensurability
is broken.

Repository implication: avoid language such as "solves open-set adaptation"
based only on a bridge design. Record the explicit unknown/rejection mechanism,
the evaluation protocol, and the evidence scope.

### 5. Streaming stability and stop rules

In streaming adaptation, small systematic proxy bias can accumulate across
updates even when instantaneous proxy losses improve. Restricted update sets,
stabilizers, monitoring, and stop/reset policies limit amplification but do not
make an unreliable proxy correct.

Repository implication: a TTA entry needs more than the word `streaming`. It
should identify mutable state, update rate, retained state, stabilizer,
monitoring signal, and any pre-declared stop, freeze, reset, or rollback rule.

## Theory-to-practice audit

The following questions are adapted from the manuscript's Section 3 audit
criteria:

1. **Proxy validity** - what property is the bridge intended to approximate,
   and under which assumptions is it tied to target risk?
2. **Axis 3 compatibility** - what prevents unmatched classes or mass from
   being forced into shared semantic regions?
3. **Identifiability** - which shift factors are identifiable from the declared
   supervision and source artifacts, and which additional assumptions are used?
4. **Update-subspace justification** - why is the mutable component appropriate
   for the shift, budget, and governance conditions?
5. **Stability control** - how is accumulated proxy bias or noise limited, and
   which stability outcome is evaluated?
6. **Stop/reset policy** - which observable signal, if any, triggers freezing,
   rollback, or reset without using hidden target labels?

## Recommended metadata mapping

The method catalogue already records the first four structural fields below.
The remaining claim-level fields require finer primary-source provenance and
belong in a future evidence table; they must not be backfilled by assumption.

| Recommended field | Meaning | Allowed evidence source |
|---|---|---|
| `anchor` | admissible supervised or pretrained anchor | method paper or explicit protocol description |
| `bridge_proxy` | observable target-facing objective or signal | method paper |
| `stabilizer` | penalty or trajectory control distinct from the update set | method paper |
| `feasible_update_set` | parameters or states inside the feasible update set | method paper or official implementation |
| `proxy_validity_assumptions` | conditions asserted or required for risk coupling | stated theory; otherwise leave unasserted in the future evidence table |
| `label_space_safeguard` | overlap, unknown, rejection, or asymmetric-mass mechanism | method paper |
| `identifiability_assumptions` | side information or assumptions used to distinguish shifts | stated analysis; otherwise leave unasserted in the future evidence table |
| `monitor_signal` | observable deployment monitor | method paper or protocol |
| `stop_reset_policy` | fixed, stop, freeze, rollback, or reset rule | method paper or protocol |
| `theory_status` | theorem, bound, diagnostic argument, heuristic, or none stated | primary source, with a precise citation |
| `evidence_scope` | conditions under which a claim was evaluated | experiment-level record, not a method-wide inference |

`anchor`, `bridge_proxy`, `stabilizer`, and `feasible_update_set` are curated
method-level summaries in [`data/methods.csv`](../data/methods.csv). Use explicit
provenance for any finer claim. `Not declared` and `not applicable` are
different: the former is an evidence gap, while the latter means the concept
does not apply to the declared protocol.

## Boundary and limitations

- This repository guide paraphrases the manuscript's analytical frame; it is
  not a proof appendix.
- A method's dominant paradigm does not determine its assumptions or guarantee.
- Lack of a theorem is not evidence that a method is ineffective, and a theorem
  under restricted assumptions is not evidence of deployment robustness.
- The repository provides structured paper/project metadata and curator
  classifications; it does not independently reproduce theoretical or empirical
  claims.
