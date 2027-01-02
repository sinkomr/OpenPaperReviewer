# Group D: Model, extraction and metric

### D-01: 86% junction participation

**Claim (verbatim).** "Integrating the electric field energy in the metal oxide volumes results in a participation ratio of 86% in the junctions." (Sec. IV, p.4)

**Internal evidence.** A simulation result shown only as a field map (Fig. 4a). The text speaks of energy in the metal oxide volumes, so 86% is the junction share of oxide energy, not of total energy. Only metal-air (5 nm) and junction (1.5 nm) dielectrics are described; metal-substrate and substrate-air interfaces are not mentioned. Mesh, permittivities and excitation are not given.

**Literature.** None cited.

**Alternatives.** Including substrate interfaces, or a different density there, changes the junction share of loss.

**Standard practice.** P-2: model not reproducible.

**Strongest reading.** In a model with junction and metal-air oxides only, the junction holds 86% of the oxide field energy.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV
- **Would settle it:** List all dielectric regions and their energies.
- **Summary:** The number depends on which interfaces were modelled.

### D-02: Ensemble dominated by junction TLS

**Claim (verbatim).** "The measurement of the ensemble is dominated by strongly coupled TLS that are in or near the Josephson junction" (Abstract; Sec. IV; Sec. VI)

**Internal evidence.** Support: the 86% share (a model, D-01); single-TLS steps (C-06); a fit of the τD distribution (D-03); longer τD for smaller junctions (E-07), which is also confounded with Jc and geometry. No measurement isolates loss that is not from strong TLS.

**Literature.** [10] reports that for its flux qubits "the FQ lifetime set a background" to the τD decay, with flux-qubit quality factors around 200k [C-007]. At 5 to 15 GHz that is a T1 of about 2 to 6 µs (T1 = Q/2πf). The paper's τD is about 25 ns to 2 µs.

**Alternatives.** Flux-qubit relaxation from weakly coupled TLS and other channels adds to ΓD, and Eq. 4 and the Monte Carlo do not include it. The paper's own data bound it: ΓD is the sum of all channels, and Fig. 4b has measured τD up to about 1.8 µs, so for at least those devices the other channels total no more than about 0.6 µs⁻¹, under about 10% of ΓD at the median τD of about 150 ns (ΓD ≈ 6.7 µs⁻¹). The estimate from [10] (2 to 6 µs) agrees. The share is larger for long-τD devices.

**Standard practice.** P-6, P-24: a measured background (flux-qubit T1) would make this direct. Its absence is a missing control, noted here.

**Strongest reading.** Strongly coupled TLS at or near the junction account for most of the decay in typical devices; the background matters more in the long-τD tail.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. IV; Fig. 3; Fig. 4b; C-007
- **Summary:** Single-TLS steps, the fitted distribution and the long-τD tail indicate a small background for typical devices.

### D-03: Strong agreement with d = 2.5 D

**Claim (verbatim).** "Fitting distributions of loss with a numerical simulation shows strong agreement with the data for TLS with dipole moments of 2.5 Debye" (Abstract; Fig. 4b)

**Internal evidence.** Fig. 4b shows one comparison (BLP). The model follows the measured CDF from about 100 to 500 ns. Enlarged, the model lies at or just above the upper 67% band from about 40 to 60 ns (by about 0.01 in probability at 50 ns), and sits at the band edge near 100 ns and near 600 ns. Excursions this small from a 67% band are not significant on their own. Both d and σ were adjusted on the same data; the text also says σ is the only free parameter (for the splits). No goodness-of-fit statistic is given, and no fits for the other splits are shown.

**Literature.** None.

**Alternatives.** Since the mean rate scales as σd², d and σ are strongly correlated and only the distribution shape separates them. A background loss term or a different dielectric thickness could fit equally well.

**Standard practice.** P-11, P-18.

**Strongest reading.** A model with two adjusted parameters reproduces the BLP τD distribution approximately over most of its range, with small departures at short τD.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; Sec. IV
- **Would settle it:** Fit residuals or a test statistic for every split, and a d-σ likelihood contour.
- **Summary:** Approximate agreement shown for one split with two adjusted parameters.

### D-04: σ = 0.5 to 1 GHz⁻¹µm⁻²

**Claim (verbatim).** "and a TLS density of σ = 0.5 – 1 GHz−1µm−2 , with the density depending on the fabrication recipe." (Abstract; Fig. 6)

**Internal evidence.** Fig. 6 values run from 0.56 to 1.07 (±0.01 reading). Error bars are the spread of fits to 32 resamples, so they cover sampling only. d = 2.5 D (no uncertainty), dielectric thicknesses, field model and the neglected background are not propagated.

**Literature.** [10], by the same team, states σ = 0.22 ± 0.02 GHz⁻¹µm⁻² for its junctions [C-007]; the paper cites [10] but not this number. The difference is a factor of 2.5 to 5. The junctions or analysis may differ; neither is explained.

**Alternatives.** The absolute value can move with the choice of d, with loss not from strong TLS (which the fit must absorb into σ) and with the threshold implied by "strongly coupled".

**Standard practice.** P-3, P-4, P-13, P-15.

**Strongest reading.** Within this model and these assumptions, the splits give effective σ values of 0.56 to 1.07. The absolute scale is not established; relative values within one geometry are better constrained.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; C-007
- **Would settle it:** A systematic error budget and an explicit reconciliation with Ref. [10].
- **Summary:** Model-conditional values with sampling errors only, unreconciled with 0.22 from Ref. [10].

### D-05: Reproduces orders-of-magnitude extent

**Claim (verbatim).** "We find this accurately reproduces the multiple orders of magnitude extent of the observed distributions." (Sec. I, p.1; Sec. VI)

**Internal evidence.** Measured τD in Fig. 4b runs from about 22 ns to 1.8 µs; the model runs from below 22 ns to about 1.5 µs and follows the measured CDF to within a few hundredths over that range.

**Literature.** None.

**Alternatives.** A broad distribution follows from any sparse-defect model with random positions, so the width alone does not fix d or σ. That concerns D-03 and D-04, not this statement about extent. Only the BLP distribution is shown.

**Standard practice.** P-18.

**Strongest reading.** The model reproduces the breadth of the BLP distribution, about two decades.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Summary:** The model spans the same two decades as the measured BLP distribution.

### D-06: S ∝ √(f0 C)

**Claim (verbatim).** "The TLS splitting strengths scale with both frequency and flux qubit capacitance, S ∝ √f0 C" (Sec. V, p.5)

**Internal evidence.** For a junction shunted by capacitance C, the zero-point voltage is √(hf/2C), so the field and the splitting scale as √(f0/C). Then, with number of TLS ∝ f0 and v ∝ f0, ΓD ∝ f0/C and the invariant is τD f0/C, not τD f0 C. The defined ζ = 2πτD f0 C/C0 matches the paper's stated scaling, so the capacitance factor in ζ is inverted.

**Literature.** [11], Eq. 5: Smax = 2(d/x)√(e²E10/2C) [C-008].

**Alternatives.** A C meaning something other than total qubit capacitance would be needed; the text calls it flux qubit capacitance.

**Standard practice.** P-23.

**Strongest reading.** S ∝ √(f0/C); the metric should carry C0/C.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. V; C-008
- **Would settle it:** Correct ζ, list C per design and recompute Fig. 5 if C differs between splits.
- **Summary:** Capacitive voltage division gives the opposite capacitance dependence.

### D-07: τD scaled into ζ across Jc and capacitance

**Claim (verbatim).** "the contribution of strongly coupled TLS to photon loss can be distilled into a single metric, τD , which can be scaled into ζ for comparison across devices with varying Jc and shunt capacitance." (Sec. VI, p.6)

**Internal evidence.** With the capacitance factor inverted (D-06), ζ is wrong by (C/C0)² between designs of different C. C is not listed for any design, so the effect on Fig. 5 cannot be computed. If all devices share one C, rankings are unchanged. The f0 factor is consistent with the stated scalings. The Jc splits, where C is presumably fixed, give similar ζ (E-02).

**Literature.** [11] for the scaling [C-008].

**Alternatives.** Background flux-qubit loss (see D-02) does not scale like ζ either.

**Standard practice.** P-23, P-24; no device pair with different C is shown to give the same ζ.

**Strongest reading.** ζ can compare devices of equal shunt capacitance across modest changes in f0.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-06
- **Basis:** paper: Sec. V; C-008
- **Would settle it:** Corrected formula and a check on devices with two values of C.
- **Summary:** Comparison across capacitance is not supported by the formula as written.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
