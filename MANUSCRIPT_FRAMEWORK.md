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
| **2. Source configuration and accessibility** | Single or multiple sources; access to source data, a trained source model, or a pretrained prior |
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

The manuscript casts adaptation as the constrained optimization

$$
\theta^* \in \arg\min_{\theta \in \Theta(\mathbf{b}, \mathcal{G})}
\widehat{\mathcal{R}}_{\mathrm{anch}}(\theta)
+ \lambda\,\mathcal{L}_{\mathrm{bridge}}(\theta)
+ \gamma\,\Omega(\theta, \theta_0).
$$

Here, $\theta_0$ is the base model, while $\lambda \geq 0$ and $\gamma \geq 0$
weight the bridge proxy and stabilizer, respectively.

The label anchor represents supervised empirical risk derived from the labeled
data admissible in the regime. The bridge is an observable proxy, such as
alignment, translation consistency,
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

The taxonomy is mechanism-first rather than strictly chronological. Each family
is characterized by a dominant update interface and bridge proxy. Mechanisms may
recur across families, and individual methods may span more than one family:

| Paradigm | Typical bridge | Typical update interface / retained state | Representative deployment concern discussed in the manuscript |
|---|---|---|---|
| **A. Statistical and Adversarial Feature Alignment** | Distribution discrepancy, optimal transport, or domain confusion | Encoder, feature extractor, and sometimes classifier | Negative transfer when global alignment is applied under label-space mismatch |
| **B. Pixel-Level and Generative Transformation** | Translation, cycle/semantic consistency, or generative projection | Generator and task model | Semantic drift, artifacts, and generation cost |
| **C. Self-Referential Adaptation in Source-Free and Test-Time Regimes** | Entropy, pseudo-labels, consistency, or self-supervision | Normalization parameters/statistics, selected layers, or compact modules; optional teacher, cache, or replay state | Confirmation bias, drift, collapse, and validation without an external anchor |
| **D. Foundation-Model Priors and Interface Adaptation** | Prompt/prototype calibration, contrastive or consistency objectives | Fixed interface, prompts, adapters, prototypes, caches, prompt encoders, or task/mask decoders | Interface fragility, prompt sensitivity, cache/prototype pollution, and calibration error |

The families are navigation aids rather than mutually exclusive scientific
classes. Qualitative deployment cost depends on the backbone, input resolution,
batch size, hardware, numerical precision, update frequency, retained state, and
evaluation protocol. A small trainable state alone therefore does not establish
real-time efficiency.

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
deployable empirical claim should explicitly report:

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

The audit focuses on coverage gaps, selection-channel mismatch, and metric
mismatch. Target-label-based selection in strict SFDA or TTA should be reported
as an oracle-selected reference or upper bound, rather than as evidence of
deployable performance.
