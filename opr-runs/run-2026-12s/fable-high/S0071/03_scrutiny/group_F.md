# Phase 3: Group F — Synthesis and significance

### F-01: Charge transfer dominates and drives the phonon coupling

**Claim (verbatim).** "The measurements highlight that the photodynamics are dominated by charge transfer between metallic sites which drives phonon coupling in the nonequilibrium state." (abstract)

**Internal evidence.** The sentence joins two inferred processes by a cause: hole transfer from Re to Se (D-02) drives the coherent phonon (E-05). The body puts it as "photoexcited holes transporting through metallic sites from Re to Se atoms ... mediate coherent phonon oscillations" (p. 10). No measurement links the two: there is no fluence, wavelength or temperature dependence in which one is varied and the other followed. The link is the schematic in Fig. 4c.

The paper's own numbers argue against the link. The transfer is given a time constant of 0.8 ± 0.2 ps (Fig. 2d; 0.7–0.9 ps at Se, Fig. 3d). The oscillation is said to start with cosine phase at time zero and a period of 270 fs (p. 10), or 0.56 ps on the drawn fit (E-01). A force that turns on as 1 − exp(−t/τ) drives a mode of angular frequency ω to an oscillation amplitude smaller than a sudden step's by 1/√(1 + ω²τ²), with a phase lag of arctan(ωτ) (the solution of Q″ + ω²Q = F₀[1 − e^(−t/τ)] from rest). For τ = 0.8 ps:

- at 3.6 THz, ωτ = 2π × 3.6 × 0.8 = 18.1: amplitude factor 0.055, lag 87°;
- at 1.8 THz, ωτ = 9.0: amplitude factor 0.11, lag 84°.

A process that takes 0.8 ps is therefore a poor displacive driver of either mode and would give a sine-like, not cosine-like, start. A cosine-phase oscillation from time zero points to a force set up within a fraction of the period, that is, by the photoexcitation itself. The schematic also orders the steps as "Hole thermalization and diffusion" at Δt < 1 ps followed by "Cluster tilt phonon" at Δt > 1 ps, while Fig. 4a shows the modulation from the first 0.2 ps.

Two further points. "Dominated by" is a comparison with other processes (recombination, heating, electron dynamics) that are not quantified. "Metallic sites" is not explained: selenium is not a metal.

**Literature.** In the Te study the paper cites, the displacive force is set by the carriers created by the pump pulse [C-007]. Density-dependent Auger recombination is reported for this compound [C-006].

**Alternatives.** The oscillation, if real, is launched by photoexcitation at time zero and is independent of the 0.8 ps relaxation; the 0.8 ps process is cooling or recombination.

**Standard practice.** P-8, P-13, P-14.

**Strongest reading.** Two things are seen in the Re-edge data: a 0.8 ps decay of a hole-assigned feature and a modulation with a period near 0.5 ps. Neither "dominated by charge transfer" nor "which drives phonon coupling" is supported, and the stated timescales are inconsistent with the second. No narrower form of the causal statement is supported by the evidence.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-02, E-03, E-04
- **Basis:** paper: abstract; p. 10; Fig. 2d (τ = 0.8 ± 0.2 ps); Fig. 4a, 4c; C-007
- **Would settle it:** oscillation amplitude and phase against pump fluence and photon energy, set beside the hole-feature kinetics in the same data
- **Summary:** No measurement links the 0.8 ps hole relaxation to the oscillation; a force rising in 0.8 ps would drive a 1.8–3.6 THz mode at 6–11% of a step's amplitude and with sine, not cosine, phase.

### F-02: Decomposition into electron, hole, band-gap and phonon dynamics at Re and Se

**Claim (verbatim).** "We simultaneously measure photodynamics at the Re O2 and Se M4,5 edges, enabling decomposition of excited-state dynamics into the contributions of electron, hole, band gap, and phonon dynamics occurring around Re and Se atoms." (abstract); the summary has "observed and separated at both Re and Se sites" (p. 11).

**Internal evidence.** What is shown, by edge:

| Contribution | Re edge | Se edge |
|---|---|---|
| Hole-assigned feature | yes (Figs. 2b, 2d) | yes (Figs. 3b, 3d) |
| Electron-assigned feature | yes (bleach, Fig. 2a) | yes (Fig. 3d) |
| Band-gap dynamics | a weak SVD residual (Fig. S2b; B-08) | nothing shown |
| Phonon | one window (Fig. 4a; E-05) | nothing shown |

The SVD was applied at the Re edge only ("at the Re O2 edge three singular values are needed", SI p. 17). So band-gap and phonon dynamics are not "separated at both Re and Se sites". At the Re edge the decomposition is the SVD of B-07, whose physical labels are not demonstrated, and the band-gap term is B-08. The simultaneous measurement itself stands (A-05), and positive and negative features are distinguished at both edges (B-03, C-03, C-08).

**Literature.** The method paper notes that a simple assignment of features in reflection can mislead and requires the full modelling [C-004].

**Alternatives.** Covered under B-03, B-07, B-08.

**Standard practice.** P-14, P-28.

**Strongest reading.** Both edges are measured at once, and at each edge a hole-like positive region and an electron-like negative region are distinguished with the help of a state-filling model. Band-gap and phonon contributions are proposed at the Re edge only, on weak evidence.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-07, B-08
- **Basis:** paper: abstract; p. 11; SI Note 3, p. 17; Figs. 2–4, S2; C-004
- **Would settle it:** the same decomposition at the Se edge, with a model-based global fit in place of SVD labels
- **Summary:** Hole- and electron-like features are distinguished at both edges, but band-gap and phonon terms are shown only at Re, and the Re-edge decomposition rests on unverified SVD labels.

### F-03: Insight into enhanced thermal transport

**Claim (verbatim).** "The element-specific observation of flat CBs and the displacive excitation of coherent phonon motions provides insights into the nature of enhanced thermal transport properties within this class of superatomic crystals." (pp. 2–3)

**Internal evidence.** No transport quantity, thermal or electronic, is measured or calculated, and the paper does not say what the insight is. Both premises are themselves not established as observations (D-01, E-03).

**Literature.** Of the three references attached, [17] concerns exciton-polaron transport, not thermal transport [C-002]; [25] and [26] were not opened. Reference [17] also bears on the regime: it reports that the transport behaviour saturates "at exciton densities between 0.45 x 1018 /cm3 and 1.8 x 1018 /cm3" and it worked at fluences of order 1 μJ/cm² [C-002]. The present experiment states 4.1 × 10²¹ cm⁻³ (A-04), which is 2,300 to 9,100 times that saturation range. Whatever is learned here is learned far outside the regime of the transport result it is said to illuminate.

**Alternatives.** Not applicable.

**Standard practice.** P-14, P-23.

**Strongest reading.** None that can be tested: the sentence names no specific insight.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-01, E-03
- **Basis:** paper: pp. 2–3, p. 4; C-002
- **Would settle it:** a stated, testable link between a measured quantity here and a transport property, at a comparable excitation density
- **Summary:** No transport quantity is measured, the insight is not stated, and the experiment runs 2,300–9,100 times above the saturation density that reference [17] reports for the transport behaviour.

### F-04: Insights for optoelectronic applications

**Claim (verbatim).** "This work provides insights into the optoelectronic applications of superatomic crystals for future tuning of emergent material properties." (abstract)

**Internal evidence.** The paper names no application, device quantity or design rule that follows from its results; the closing sentences (p. 11) are similarly general. Under the rubric a statement too vague to test is Unsupported. To become testable it would have to say which property is to be tuned, by what structural change, and what this experiment predicts for it. The statement is plausible as a general hope and affects no result.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: abstract; p. 11
- **Would settle it:** naming the property, the tuning parameter and the prediction
- **Summary:** A general statement of relevance with no specific, testable content; it would need a named property, a tuning parameter and a prediction.

### F-05: Prior work: quasi-ballistic exciton transport with mobility above silicon

**Claim (verbatim).** "Recent optical studies reveal efficient quasi-ballistic exciton transport in superatomic crystals up to room temperature, with exciton mobility exceeding Si, making them promising candidates for efficient optoelectronic devices." (p. 2)

**Internal evidence.** Citation only.

**Literature.** The source, read in full, reports "quasi-ballistic transport" of exciton-polarons in Re6Se8Cl2 at room temperature and that the mean squared displacement at 1.1 ns is "almost twice that of electrons in intrinsic Si" [C-002]. Its comparison with silicon is of propagation distance over about a nanosecond, in one compound; it stresses the polaron's "large effective mass (and thus low intrinsic velocity)". "Mobility exceeding Si" and "in superatomic crystals" generalise the wording.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** In Re6Se8Cl2, exciton-polarons travel quasi-ballistically at room temperature and farther in a nanosecond than carriers in silicon.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: p. 2; C-002
- **Would settle it:** rewording to the source's quantity (propagation distance of exciton-polarons in Re6Se8Cl2)
- **Summary:** The source reports quasi-ballistic exciton-polaron transport and a larger displacement than silicon over a nanosecond in one compound, not a mobility comparison across superatomic crystals.

### F-06: Background on superatomic crystals

**Check.** The sources behind this framing say what it needs: three kinds of coherent phonon tied to the structural hierarchy [C-005], and unusual exciton transport attributed to quasi-flat bands and exciton–phonon coupling [C-002]. "Unique" and "intriguing" are matters of emphasis.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The cited work reports hierarchical coherent phonons and unusual exciton transport in this compound, which is what the framing sentence needs.

### F-07: Hole transport excites twisting phonons that carry energy between clusters

**Claim (verbatim).** "We further find that hole transport from Re to Se atoms displacively excites coherent cluster twisting phonons, which facilitate energy transfer towards adjacent interclusters within 2D metal layers." (p. 11)

**Internal evidence.** This is the body-text form of F-01 with one more step. Each link is a claim already judged: hole transfer (D-02, not identified), the twisting mode (E-02, not established), displacive launch (E-03, not established), and the causal join, which the stated timescales argue against (F-01). The final step, that the phonons "facilitate energy transfer towards adjacent interclusters", has no evidence at all: no energy flow is measured or modelled, and the damping of the oscillation is not even reported.

**Literature.** None cited for the energy-transfer step.

**Alternatives.** As for F-01.

**Standard practice.** P-8, P-14.

**Strongest reading.** A hole-assigned relaxation and a coherent modulation are both present in the data; no causal or energetic relation between them is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-02, E-02, E-03
- **Basis:** paper: p. 11; p. 10; Fig. 4
- **Would settle it:** the measurements named under F-01, plus a measured or calculated energy flow for the last step
- **Summary:** Each link (transfer, mode, displacive launch, causation) is unestablished, and the final energy-transfer step has no evidence of any kind.

## Group F summary

- Verdicts: 1 Supported, 2 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
