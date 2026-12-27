# Phase 3, Group F: Headline method, agreement and significance

Passages re-read: Abstract; Sec. 1 (pp. 1–2); Secs 2.3, 2.5 (p. 5); Sec. 4 (pp. 11–12); Figs 5–9; Table 2. Depends on the verdicts of Groups A–E.

### F-01: a framework that extracts parameters directly, without iterative refinement

**Claim (verbatim).** "We introduce a hybrid quantum neural network framework designed to extract quantitative parameters, such as phase weight fractions and scale factors, directly from one-dimensional powder diffraction patterns without iterative refinement." (Abstract)

**Internal evidence.** The framework is described completely enough to follow (Secs 2.1–2.7, Figs 1–3): a 64-bin pattern goes through the circuit once; the heads output weight fractions and scale factors in one forward pass, with no refinement loop. It produces both quantities on simulated (Figs 5, 6) and experimental data (Figs 7–9). How well it extracts them is the subject of F-03 and Groups B, D, E; this claim is about what the framework is designed to do and does.

**Literature.** Single-pass extraction of Rietveld-type parameters by a classical network is the precedent the paper names ([15], PQ-Net, not opened in this run); the claim here is only that the hybrid version exists and runs.

**Alternatives.** None for the claim as written.

**Standard practice.** Code and enough detail to reimplement (P-2): code is linked; several training details are missing (`00_extraction.md` §4), which limits reproduction but not this claim.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Secs 2.1–2.5; Figs 3, 5–9
- **Summary:** A single-pass hybrid model producing weight fractions and scale factors is described and run.

### F-02: noise-aware pre-training plus QPU fine-tuning ensures stability against decoherence

**Claim (verbatim).** "The model combines noise-aware classical simulator pre-training with fast downstream fine-tuning on quantum processing unit features, ensuring stability against hardware decoherence." (Abstract)

**Internal evidence.** The combination is described (Secs 2.3, 2.5; A-06) and fine-tuning is fast (Table 2). "Ensuring stability against hardware decoherence" is not tested: no result compares the model before and after head retraining, or simulated with hardware features; no repeated runs, drift over time or second backend are reported (C-06). The SOFC maps were inferred on ibm_kingston while the principal SOFC calibration corpus ran on ibm_boston (Sec. 2.7, p. 7), which the authors could cite as a backend change survived; but a "cross-backend calibration subset" was also run on ibm_kingston, and which features the Fig. 7 heads were fitted on is not stated, so this is not a transfer test. The stability the results do show comes from retraining the heads on hardware features of 16,000 labelled simulated patterns, which calibrates out whatever the hardware did on that run; that is calibration, not demonstrated stability.

A calculation (speculation in its inputs, which are not stated in the paper) shows why the noise model's coverage matters. The injected noise covers the variational part: 36 × 5 × 10⁻⁴ + 12 × 5 × 10⁻³ = 0.078 expected error events per circuit (P(no error) ≈ 0.92). Amplitude encoding of a general 64-amplitude state needs ≈ 23/24 × 2⁶ ≈ 61 CNOTs in leading order [C-008] before routing, and the ring's closing CX on a linear "path" needs SWAPs. With N₂ two-qubit gates of error ε₂, P(no error) ≈ exp(−N₂ε₂): N₂ = 60 gives 0.94, 0.84, 0.55 for ε₂ = 10⁻³, 3 × 10⁻³, 10⁻²; N₂ = 150 gives 0.86, 0.64, 0.22. If the encoding circuit is not in the noise model (the paper does not say), the hardware features can differ substantially from anything seen in pre-training, and stability then rests wholly on the head retraining. The result is most sensitive to N₂ (unreported) and ε₂ (not reported for the run).

**Literature.** The two references cited for the premise do not report such a scheme (A-12; C-004, C-005).

**Alternatives.** Head retraining alone, without noise-aware pre-training, might give the same results; untested.

**Standard practice.** Simulated-versus-hardware test metrics; with and without noise-aware pre-training; repeat runs (P-6, P-25, P-26).

**Strongest reading.** Pre-training under injected Pauli noise followed by head retraining on hardware features gives working models on one run per dataset; that it ensures stability, or that the noise-aware pre-training contributes, is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Secs 2.3, 2.5, 2.7; Table 2; C-008; C-004; C-005
- **Would settle it:** test metrics for (a) heads pre-trained without noise, (b) with noise, each before and after retraining on hardware features, and on a repeat run.
- **Summary:** The scheme is described and works on one run; its claimed stability is never measured.

### F-03: quantitative phase maps in strong agreement with Rietveld

**Claim (verbatim).** "The network successfully reconstructs quantitative spatial phase maps in strong agreement with classical Rietveld refinement" (Abstract)

**Internal evidence.** Geometry: strong agreement for every phase of both devices (D-01 to D-04, E-01 to E-03). Values (colour-bar inversion of Figs 7–9; Groups D and E): SOFC median relative errors 0.04–0.06 (NiO, YSZ) and 0.11 (LSM), but in the nearly uniform anode bulk a constant predictor does as well (D-06). Battery weight fractions: 0.03–0.04 for LCO and graphite (much better than constant), 0.17 for Cu, 0.28 for Al (no better than constant). Battery scale factors: 0.07 (Cu), 0.15–0.19 (LCO, graphite), 0.67 (Al, much worse than constant) (E-09 Contradicted). The paper reports no aggregate metric for any experimental map (P-21), and the reference is one per-pixel Rietveld analysis whose quality is not reported (mean-pattern Rwp 28.1 % for the battery, A-14; Topic 5).

**Literature.** [C-002] for what a reference refinement should report.

**Alternatives.** Errors in the Rietveld reference itself, especially for the minority metallic phases; nothing in the paper bounds them.

**Standard practice.** Aggregate per-phase metrics with uncertainties and a trivial-predictor comparison (P-13, P-21, P-28, P-29).

**Strongest reading.** Phase geometry agrees for all phases; weight fractions agree to a median 3–6 % for the majority phases of both devices; Cu weight fraction ≈ 17 %; Al weight fraction and scale factor, and the graphite scale factor, do not agree beyond their regional levels.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs 7–9; Table 2; C-002
- **Would settle it:** per-phase aggregate errors (median, percentiles) for every map, with Rietveld uncertainties.
- **Summary:** Geometry and majority-phase fractions agree; minority metallic phases and several scale factors do not.

### F-04: paving the way

**Claim (verbatim).** "paving the way for using quantum computing hardware to analyse real-world materials characterisation data" (Abstract)

**Internal evidence.** A forward-looking statement with no criterion it could fail. The paper's own Sec. 4 lists the obstacles (barren plateaus, concentration, data loading, dequantisation, [25]–[30]).

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** Under the rubric, a statement too vague to test is Unsupported.

**Strongest reading.** The work is a feasibility demonstration on which later work can build.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Abstract; Sec. 4
- **Would settle it:** a stated target (accuracy, throughput or cost per pattern against a classical pipeline) that later hardware is projected to meet.
- **Summary:** Too vague to test; testable if tied to a stated performance target.

### F-05: first direct application of quantum hardware to large-scale experimental characterisation data

**Claim (verbatim).** "To the best of our knowledge, it represents the first direct application of physical quantum computing hardware to large-scale, real-world experimental materials characterisation data." (Sec. 1, p. 2)

**Internal evidence.** Asserted. The citation attached to the neighbouring sentence, [14], is a 2019 paper defining quantum volume and does not bear on it (C-007; ref_14).

**Literature.** Judging priority needs a systematic literature search, which this review did not do.

**Alternatives.** Earlier hardware QML studies on experimental spectra or images may exist; not searched.

**Standard practice.** Novelty claims usually cite the closest prior work and say how this differs.

**Strongest reading.** Novel within the authors' knowledge.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. 1, p. 2; C-007
- **Would settle it:** a literature search for QML runs on hardware with experimental characterisation data, and citations to the closest prior work.
- **Summary:** Priority could not be checked without a literature search; the nearby citation does not bear on it.

### F-06: contemporary hardware already capable of quantitative extraction on imaging streams

**Claim (verbatim).** "this study provides an essential baseline demonstrating that contemporary quantum hardware is already capable of executing quantitative parameter extraction on real experimental imaging streams." (Sec. 1, p. 2; restated in Sec. 4)

**Internal evidence.** The hardware did execute the feature stage for real XRD-CT data (C-01), and the pipeline produced maps that agree with Rietveld in part (F-03). Three things narrow the claim. (1) The quantitative extraction is done by 36,675–47,172-parameter classical heads (from the stated layer sizes: per branch 64·64+64 + 64·64+64 + 64·32+32 + 32+1 = 10,433, plus the shared layers) retrained on that run's hardware features; the circuit contributes 36 parameters and 18 features. (2) What the hardware stage adds is untested: the noiseless features are 18 quadratic forms of the 64-bin pattern, computable classically in ≈ 7 × 10⁴ multiply-adds per pattern (A-11), and no classical-feature baseline is reported (P-6, P-24) [C-001]. (3) "Streams" suggests on-line processing; the run took ≈ 6 h of compilation plus 64 min of QPU time for 38,343 patterns, ≈ 0.7 s per pattern end-to-end (C-04).

**Literature.** Bowles et al. [C-001]: classical baselines matter for small QML tasks.

**Alternatives.** The same maps from classically computed features; untested.

**Standard practice.** A classical-feature control and the end-to-end time (P-24, P-14).

**Strongest reading.** Contemporary hardware can execute the feature-extraction stage of a pipeline whose classical heads, recalibrated on hardware features, produce weight-fraction maps agreeing with Rietveld for majority phases, offline, at ≈ 1 pattern s⁻¹.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Secs 2.1, 2.4; Table 2; Figs 7–9; C-001
- **Would settle it:** the same heads trained and run on classically computed (noiseless and simulated-noise) features, compared with the hardware-feature maps.
- **Summary:** Hardware executes the feature stage; the quantum stage's contribution and "stream" capability are not shown.

### F-07: utility for large imaging datasets within practical timeframes

**Claim (verbatim).** "By scaling this hybrid execution to process over 38,000 combined simulated calibration and experimental patterns within practical timeframes, this study provides evidence towards the utility of physical quantum processors for processing large chemical imaging datasets." (Sec. 4, p. 11)

**Internal evidence.** 38,343 battery patterns in 64 min of QPU time (C-02) plus ≈ 6 h of compilation. "Evidence towards" is modest wording, and the paper states that it does not claim speed or accuracy advantages (p. 2), which bounds "utility". Utility in the ordinary sense (doing something better or cheaper) is not assessed.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** End-to-end comparison with the classical route (P-14).

**Strongest reading.** Batches of ≈ 4 × 10⁴ patterns can be run through current hardware in hours.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2.4; Table 2; Sec. 1, p. 2
- **Would settle it:** an end-to-end time and cost comparison with the classical heads on classical features.
- **Summary:** Scale in hours is shown; utility is not compared, a limitation the paper states.

### F-08: the circuit effectively encodes non-linear relationships for a lightweight MLP

**Claim (verbatim).** "The parametrised quantum circuit effectively encodes non-linear structural relationships, allowing a lightweight downstream multi-layer perceptron to recover critical phase weight fractions and scale factors across extensive imaging datasets." (Sec. 4, p. 11)

**Internal evidence.** The noiseless features are quadratic forms of the normalised pattern (A-11): non-linear, but of a fixed and simple kind. The downstream networks have ≈ 37,000–47,000 parameters against the circuit's 36, so "lightweight" is relative to nothing stated. No ablation shows the circuit's encoding matters: no classical quadratic or random-projection features, no raw-input baseline, no entanglement-free circuit (P-8, P-24) [C-001]. What is shown is that the 18 features retain enough information for those networks (B-01, B-03), with recovery failing for Al (F-03).

**Literature.** [C-001]: removing entanglement from QML models often leaves performance unchanged on small tasks, which is why such ablations are expected.

**Alternatives.** The classical heads, with 1,000 times more parameters, may do the non-linear work on any adequate 18-feature summary.

**Standard practice.** Ablations of the quantum component (P-24).

**Strongest reading.** The circuit's 18 hardware features retain enough information for 37k–47k-parameter classical networks to recover majority-phase weight fractions and some scale factors.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Secs 2.1, 2.5; Figs 5–9; C-001
- **Would settle it:** the same heads on classical quadratic features, random projections and an entanglement-free circuit.
- **Summary:** Features retain the information; that the circuit's encoding matters, or that the MLP is lightweight, is not shown.

### F-09: avoids real-time error mapping while maintaining stability

**Claim (verbatim).** "combining classical simulator pre-training under stochastic Pauli noise injection with fast classical fine-tuning on QPU-derived features avoids the computational burden of real-time backend error mapping while maintaining stability against experimental noise." (Sec. 4, p. 11)

**Internal evidence.** That the scheme "avoids the computational burden of real-time backend error mapping" holds by design: none was used. "Maintaining stability against experimental noise" is not tested, as for F-02; experimental (Poisson, Gaussian) noise was added to synthetic patterns (Sec. 2.2), but robustness to it is not reported as a function of noise level.

**Literature.** As F-02.

**Alternatives.** As F-02.

**Standard practice.** Performance against noise level; repeat runs (P-26).

**Strongest reading.** The scheme needs no real-time error mapping and worked on one run.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Secs 2.2, 2.3, 2.5
- **Would settle it:** test metrics as a function of injected and photon-counting noise, and on repeat hardware runs.
- **Summary:** No error mapping is needed by design; stability against noise is asserted, not measured.

## Group F summary

- Verdicts: 1 Supported, 6 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
