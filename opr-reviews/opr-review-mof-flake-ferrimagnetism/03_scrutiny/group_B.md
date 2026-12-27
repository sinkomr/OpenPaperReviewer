# Group B: SQUID magnetometry of the oriented ensemble

Re-read: p. 3–5 and Fig. 2 (rendered at 100 dpi).

### B-01: 180°-periodic angular response, maximum along c

**Check.** Fig. 2a,b show maxima at 0° and ±180° (≈ 0.0066 emu) and minima near ±90° (≈ 0.0042–0.0044 emu), a clear twofold pattern well above the scatter. A handful of outlying points (e.g. near −120°, 30°, 60°) are acknowledged in the text. Whether the sapphire/PPC background was subtracted is not stated (P-25), but a diamagnetic background of a sapphire plate is isotropic to first order and cannot produce a twofold pattern of this size.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: Fit values and anisotropy ratio of 1.5

**Check.** Recomputed from the stated fit: M(0°) = M0 + A2 + A4 = 0.0057 + 0.0011 − 0.00018 = 0.00662 emu; M(90°) = M0 − A2 + A4 = 0.0057 − 0.0011 − 0.00018 = 0.00442 emu; ratio 1.50. All agree with the text and with Fig. 2b. No uncertainties are given for any parameter (P-21, P-49), and the improvement from adding the 4θ term is judged by eye with no residuals or criterion (P-47, P-48); these are notes, not reasons to doubt the values, which match the plotted data. Because the ab-plane value is not saturated at 15 kOe (Fig. 2c), the ratio is field-specific and not a ratio of saturation moments.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-03: Pronounced easy-axis anisotropy (headline)

**Claim (verbatim).** "Superconducting quantum interference device (SQUID) magnetometry of an ensemble of oriented crystals reveals pronounced easy-axis magnetic anisotropy." (Abstract)

**Internal evidence.** Three consistent observations: (i) twofold angular dependence with maximum along c (Fig. 2a,b; B-01); (ii) square loop with high remanence at θ = 0° vs a slanted, unsaturated loop at 90° (Fig. 2c; B-05); (iii) lower low-field ZFC moment at 90° than at 0° (Fig. 2d–f). The ensemble mounting is described (crystals >100 μm, sheets parallel to a sapphire plate, PPC cover). The degree of alignment is not quantified, but misalignment would weaken, not create, an anisotropy. Shape anisotropy of platelets favours in-plane magnetization, so the out-of-plane easy axis is observed despite shape, which strengthens the conclusion (P-29).

**Literature.** Agrees with ref. [36], which reported strong uniaxial anisotropy with easy axis along c in the same compound [C-001]. The result is a confirmation with continuous angular data, which the paper says the earlier work lacked.

**Alternatives.** Background or holder artefacts (P-25): would not give a twofold pattern with a square easy-axis loop. Misalignment: reduces anisotropy. Neither explains the data.

**Standard practice.** Sample masses, background subtraction and moment per formula unit are not given (P-25, P-28); these would allow an anisotropy constant to be extracted, but are not needed for the qualitative claim.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a–c, Fig. 2d–f; C-001

### B-04: Fourfold fit discrepancy is an ensemble effect

**Claim (verbatim).** "Because these measurements were performed on an ensemble of oriented crystals rather than an individual crystal, the observed fitting discrepancy is likely a manifestation of this ensemble effect and does not reflect an intrinsic deviation of the sample." (p. 4)

**Internal evidence.** No test is offered. The single-crystal measurement could not be resolved (Fig. S4), so ensemble and single-crystal responses were not compared.

**Literature.** Ref. [43] (not opened) is cited for higher-order angular responses in uniaxial crystals.

**Alternatives.** For a uniaxial magnet measured below its anisotropy field (the ab loop is unsaturated at 15 kOe, Fig. 2c), the field-projected moment of even a single, perfectly aligned crystal is not a pure cos 2θ function; higher harmonics follow from coherent rotation. The fourfold term may therefore be intrinsic. Nothing in the paper excludes this.

**Standard practice.** A model of M(θ) for a uniaxial magnet at the measuring field, or a measurement at a field above the anisotropy field, would separate the two.

**Strongest reading.** A 4θ term improves the fit; its origin is not established.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. 2a–c
- **Would settle it:** Fitting M(θ) with a Stoner–Wohlfarth-type uniaxial model including a distribution of crystal tilts.

### B-05: Square loop at θ = 0°

**Check.** Fig. 2c, θ = 0°: at H = 0 the descending branch is at ≈ 0.0055–0.0058 emu against ≈ 0.0066 emu at 15 kOe, a remanence ratio of ≈ 0.85–0.9, and the reversal is abrupt near ±5.5 kOe. As described.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-06: Hc ≈ 5500 Oe at all three angles

**Check.** Read from Fig. 2c: the θ = 0° and 45° loops cross zero near ±5–5.5 kOe; the slanted 90° loop crosses near ±4.5–5.5 kOe. "Consistently ≈ 5500 Oe" is a fair rounding. No extraction method or uncertainty is given (P-21). The magnet's remanent field, typically tens of oersteds after a 15 kOe excursion, is negligible at this scale (P-53).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-07: ZFC maxima near 31.7, 30.5 and 15–22 K

**Check.** Fig. 2d–f show broad maxima at ≈ 30 K for 10 and 100 Oe and at ≈ 15–20 K for 1000 Oe, matching the text within reading precision; the exact values are in Table S1 (missing). Only ZFC curves are shown and the protocol (cooling field, nominal zero-field residual) is not given (P-53, P-54). At 10 Oe a superconducting magnet's remanent field may be comparable with the applied field, which affects the size but not the presence of the maxima.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-08: Peak shift explained by domain motion

**Claim (verbatim).** "The shift of peak temperature (Tpeak) to lower temperatures with increasing field may be related to the restricted motion of magnetic domains: stronger thermal fluctuations are needed to align magnetic domains at lower external magnetic field." (p. 4)

**Internal evidence.** Hedged; no test. FC curves, which would show where ZFC and FC separate, are not shown (P-54).

**Literature.** None cited.

**Alternatives.** The standard reading of a ZFC maximum in a hard magnet is the temperature where the coercive field falls to the applied field; it gives the same direction of shift and is testable from Hc(T) of the ensemble, which is not reported. Glassy freezing (which the paper mentions on p. 6 citing [36]) also gives field-dependent ZFC maxima.

**Standard practice.** ZFC/FC pairs and Hc(T) for the same sample.

**Strongest reading.** The peak shifts down with field; the mechanism is suggested, not shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. 2d–f
- **Would settle it:** Ensemble Hc(T) compared with T_peak(H), plus FC curves.

### B-09: T_ord ≈ 52 K from the dM/dT minimum

**Check.** Fig. 2d–f show the steepest fall of the low-field moment at ≈ 50 K at all fields and angles, with the moment close to zero by ≈ 60–65 K. A value near 52 K for the dM/dT minimum is consistent with the curves; dM/dT itself and Table S1 are not shown, and no uncertainty is given (P-21, P-30). The paper's wording of the criterion varies ("onset", "extremum", "minimum"; Q-10), but the operational definition (minimum of dM/dT) is stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-10: T_ord is "naturally higher" than the powder Tc

**Claim (verbatim).** "Because a broad low-temperature maximum prevents the direct extraction of 𝑇𝑐 from the 𝜒𝑇 − 𝑇 curve in oriented crystals, we instead define this initial magnetization state using the extremum of 𝑑𝑀/𝑑𝑇 . Consequently, this structural characteristic temperature 𝑇ord is naturally higher than the fully magnetized 𝑇𝑐 of the powder." (p. 5)

**Internal evidence.** No comparison on a common criterion is shown: the powder χT data are not reproduced and the ensemble χT maximum is not reported. A factor of two (25 vs 52 K) is attributed to criteria alone. The ensemble moment in Fig. 2d–f is still large at 40 K, well above the powder's 25 K, which is hard to reconcile with a single ordering temperature of 25 K.

**Literature.** The 25 K value could not be checked [C-002]. In a closely related framework, the ordering temperature changes from 26 K to 80 K with solvation alone [C-004], and from 26/80 K to 105 K with reduction [C-003]. Ref. [37]'s abstract formulates the compound as a DMF solvate [C-002]; the paper does not state the solvation state of its powder, ensemble or flakes.

**Alternatives.** (i) The powder and the crystals differ in solvation or redox state (the paper's own Fig. S1 shows 25–87 K depending on reduction). (ii) Different criteria (the paper's explanation). Nothing in the paper separates these.

**Standard practice.** Applying the same criterion to both samples, or measuring both in one session (P-41, P-51).

**Strongest reading.** The ensemble's low-field moment collapses near 52 K, well above the cited powder Tc; why is not established.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5, Fig. 2d–f; C-003; C-004
- **Would settle it:** χT(T) of the ensemble and of a powder from the same batch, with solvent content determined (TGA or elemental analysis).

## Group B summary

- Verdicts: 7 Supported, 0 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03 (E-01), B-06 (E-03), B-09 (C-07)
- Registry changes made in this phase: none
