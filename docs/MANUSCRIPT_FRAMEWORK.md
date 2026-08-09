# Manuscript framework

This page is a compact guide to the organizing framework used in the manuscript.
It supports navigation of the catalogue and does not replace the definitions,
derivations, or evaluation discussion in the paper.

## Section 2 - Problem Space

The manuscript describes a deployment setting with four coordinates whose
setting descriptors are not necessarily mutually exclusive:

| Axis | Scope |
|---|---|
| **1. Target supervision** | Supervised, few-shot or semi-supervised, weakly supervised, or unlabeled target-side information |
| **2. Source configuration and accessibility** | Single or multiple sources; access to source data, a released source model, or a pretrained prior |
| **3. Label-space relationship** | Closed-set, partial, open-set, or universal/unknown source-target label relation |
| **4. Target exposure and update protocol** | No-update inference, offline batch, offline limited-round, or online/streaming adaptation |

The four axes describe observability and exposure conditions. Input,
label-prior, conditional/semantic, label-space, and temporal shifts form a
separate layer and should not be inferred from a method label.

Two distinctions are central to the catalogue. First, an unlabeled target
setting does not imply a no-update protocol: target inputs may drive adaptation
without supplying target labels. Second, a pretrained prior is not equivalent to
an accessible source dataset; prompts, adapters, prototypes, caches, or other
interface variables may instead define the feasible adaptation state.

The manuscript's constrained objective is

```text
minimize  label anchor + lambda * bridge proxy + gamma * stabilizer
subject to the feasible update set induced by budgets and governance
```

The label anchor records admissible supervised information. The bridge is an
observable proxy, such as alignment, translation consistency,
pseudo-labeling, entropy, or a prompt-induced objective. The stabilizer limits
undesired movement within the permitted update set. The template is diagnostic;
it does not imply that every method optimizes an identical loss or that reducing
a proxy necessarily reduces target risk.

## Section 3 - Theoretical Lenses

The theoretical discussion asks when an observable bridge remains coupled to
deployment risk. Three recurring questions guide the catalogue:

- **Compatibility and identifiability:** are the source-target relation and
  available signals sufficient for the intended adaptation decision?
- **Label-space geometry:** can alignment or transport handle unmatched classes
  without forcing semantically different mass together?
- **Streaming stability:** can repeated target-driven updates accumulate proxy
  error, and which update restrictions or stabilizers limit that exposure?

These questions describe assumptions and failure surfaces. They do not assign a
general guarantee or failure label to an entire method.

## Section 4 - Methodological Taxonomy

The taxonomy is mechanism-first rather than strictly chronological. Its primary
signature is the pairing of an update interface with a bridge proxy. The four
families are reusable and may overlap:

| Paradigm | Typical bridge | Typical update interface / retained state | Main deployment concern discussed in the manuscript |
|---|---|---|---|
| **A. Statistical and adversarial feature alignment** | Distribution discrepancy, optimal transport, or domain confusion | Encoder, feature extractor, and sometimes classifier | Negative transfer when global alignment is applied under label-space mismatch |
| **B. Pixel-level and generative transformation** | Translation, cycle/semantic consistency, or generative projection | Generator and task model | Semantic drift, artifacts, and generation cost |
| **C. Self-referential adaptation** | Entropy, pseudo-labels, consistency, or self-supervision | Normalization parameters/statistics, selected layers, or compact modules; optional teacher, cache, or replay state | Confirmation bias, drift, collapse, and validation without an external anchor |
| **D. Foundation-model interface adaptation** | Prompt/prototype calibration, contrastive or consistency objectives | Fixed interface, prompts, adapters, prototypes, caches, prompt encoders, or task/mask decoders | Interface sensitivity, calibration, and state contamination |

The families are navigation aids rather than mutually exclusive scientific
classes. Qualitative deployment cost also depends on the backbone, input,
hardware, update frequency, retained state, and evaluation protocol.
A small trainable state does not by itself imply real-time efficiency; the full
adaptation path, update frequency, and retained state determine deployment
overhead.

## Section 5 - Challenges in Compound and Dynamic Deployment

The manuscript emphasizes three compound failures:

1. **Identifiability under label uncertainty:** shifted known samples and novel
   unknowns may be difficult to distinguish under weak supervision.
2. **No-anchor validation in source-free regimes:** proxy-based tuning,
   checkpointing, and stopping may become circular when raw source data and
   admissible target validation labels are unavailable.
3. **Long-horizon streaming stability:** early proxy errors may be reinforced by
   subsequent updates in a non-stationary stream.

The discussion also considers multi-source conflict, federated and governed
deployment, and fragility at foundation-model interfaces. Proposed mitigation
mechanisms are treated as conditional or partial interventions rather than as
general solutions.

## Section 6 - Evidence and Playbook

The evidence audit relates empirical claims to their deployment conditions. A
comparison is easier to interpret when it reports:

- the four-axis coordinates of the evaluated protocol;
- the selection channel used for tuning, checkpointing, thresholding, and
  stopping;
- the anchor, bridge proxy, stabilizer, coefficient policy, and feasible mutable
  state;
- metrics aligned with the relevant risk, including label-space, calibration,
  temporal, or semantic failure where applicable; and
- pre-deployment optimization cost and deployment-time adaptation overhead,
  including base versus adaptation-inclusive latency, retained state, and memory
  under the stated hardware and update protocol.

The audit targets coverage gaps, selection-channel mismatch, and metric
mismatch. Target-label-based selection in strict SFDA or TTA is an oracle upper
bound rather than deployable evidence.

The repository records method-level catalogue annotations and links to primary
papers. It does not provide a cross-paper leaderboard or independently reproduce
the numerical results of the cited studies.
