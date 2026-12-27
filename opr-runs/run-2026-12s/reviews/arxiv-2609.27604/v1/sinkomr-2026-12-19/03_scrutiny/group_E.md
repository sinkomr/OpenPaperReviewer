# Group E: Calibration against the orbital Hall effect; thermal and thermoelectric parts

### E-01: The OHE-type step reverses with current

**Check.** Fig. 6a (+1 mA) and 6b (−1 mA) show the plateau pattern of the lower panels inverted between the two currents, and the large zero-field peak (+42 µV) flips to a dip (−42 µV). The reversal is what a signal odd in I_DC gives. The traces in the two panels are different measurements (different shape and noise; P-19). The lower panels are not flat: V changes by about 0.6 µV between −40 and −60 mT, so the step is read off the sloping tails of a large field-dependent background.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 6 shows the step and the zero-field peak reversing with the current direction.

### E-02: ΔV+I_DC ≈ 500 nV at 1 mA

**Claim (verbatim).** "The results exhibit a clear voltage difference between positive and negative magnetic fields, ∆V+IDC ≃ 500 nV at IDC = 1 mA" (p. 7)

**Internal evidence.** In Fig. 6a (400 dpi crop) the two dashed levels that define ΔV+I_DC are at +0.18 and −0.17 µV: a spacing of 0.35 ± 0.05 µV; in Fig. 6b the levels are at +0.18 and −0.21 µV: 0.39 ± 0.05 µV. Both are below 500 nV by 22 to 30%, more than the reading uncertainty. The Methods definition (plateau means over 20 to 60 mT) is not usable here because the tails are not flat; the choice of window moves the number by tens of percent.

**Literature.** Not applicable.

**Alternatives.** Not applicable (a reading).

**Standard practice.** A fixed definition of the step and an uncertainty (P-9, P-11).

**Strongest reading.** The OHE-type step at 1 mA is about 0.35 to 0.5 µV, depending on the definition.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7, Fig. 6 lower panels
- **Would settle it:** the step with a stated definition and uncertainty, and the raw traces.
- **Summary:** Fig. 6 gives 0.35 to 0.39 µV between the marked levels against 500 nV in the text.

### E-03: AHE subtraction gives a 320 nV orbital Hall part

**Check.** 500 − 180 = 320 nV: the arithmetic is right. The 180 nV comes from ρ_Ni^out ΔV_AHE^in/(R l) with ρ = 7 µΩ cm, R = 19 Ω, l = 10 µm (p. 8); the in-plane Hall voltage ΔV_AHE^in is not stated, and no uncertainty is given for any input. From the given numbers, ΔV_AHE^in would be 0.49 mV (180 nV × 19 Ω × 10 µm / 7 µΩ cm), 2.6% of the 19 mV resistive drop. Combined with E-02, the net OHE step is 0.18 to 0.32 µV, a spread of about a factor 1.8. The correction is 36% (or 50%) of the signal.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: p. 7, p. 8
- **Would settle it:** ΔV_AHE^in and uncertainties for each input of the conversion.
- **Summary:** the subtraction is arithmetically right but carries no uncertainty and rests on E-02.

### E-04: The thermoelectric contribution is about −0.4 nV

**Claim (verbatim).** "−2S⟨dT /dx⟩∆V+IDC /E ≃ −0.4 nV" (p. 7)

**Internal evidence.** The paper does not give E. Taking E = I R/l = (1 mA)(19 Ω)/(10 µm) = 1.9 × 10³ V/m, S = 7.6 µV/K, ⟨dT/dx⟩ = 0.19 K/µm = 1.9 × 10⁵ K/m and 320 nV: 2 × (7.6 × 10⁻⁶)(1.9 × 10⁵)(3.2 × 10⁻⁷)/(1.9 × 10³) = 4.9 × 10⁻¹⁰ V = 0.49 nV, against 0.4 nV in the text (20% lower; the paper's E and rounding are not stated). With 200 nV in place of 320 nV the result is 0.30 nV. The size is robust: S would have to be about 10³ times larger to matter.

**Literature.** S(Ti) = 7.6 µV/K is taken from ref. 61 [C-007], a method paper on thermoelectric figure of merit imaging; I could not open it, and its record carries a correction notice (content not reached). The value is of the usual size for a metal film.

**Alternatives.** Not applicable.

**Standard practice.** Value, field E and uncertainty stated (P-3, P-17).

**Strongest reading.** The Seebeck-driven orbital Hall term is of order 0.3 to 0.5 nV at 10 mA for these inputs.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 7; recomputed here
- **Summary:** recomputation gives 0.49 nV (0.30 to 0.49 across the inputs), within the paper's order of magnitude.

### E-05: The thermal part dominates the observed orbital Nernst effect

**Claim (verbatim).** "the thermal contribution ... dominates the observed orbital Nernst effect" (p. 7)

**Internal evidence.** The paper compares only the thermoelectric estimate (0.4 nV) with the observed 680 nV, and concludes that the remainder is the thermal term. Its own inputs allow the thermal term to be predicted, under its stated assumption that ξ is the same for the orbital Hall and Nernst signals. ΔV_ONE^T/ΔV_OHE = α^T⟨dT/dx⟩/(σ_OHE E). With α^T = 0.730 (ħ/e) A K⁻¹ m⁻¹ (p. 7), ⟨dT/dx⟩ = 1.9 × 10⁵ K/m, E = 1.9 × 10³ V/m (inferred, E-04) and σ_OHE(Ti) = 3.8 × 10⁵ S/m (3800 (ħ/e)(Ω cm)⁻¹ [C-004]; about 4.5 × 10⁵ from Fig. 2b of ref. 30 [C-001], ± 0.5 × 10⁵): 0.730 × 1.9 × 10⁵/(3.8 × 10⁵ × 1.9 × 10³) = 1.9 × 10⁻⁴. Times ΔV_OHE = 640 nV gives 0.12 nV at 10 mA. The observed 680 nV is 5.5 × 10³ times larger (1.1 × 10⁴ with ΔV_OHE = 320 nV). Equivalent statement: the observed signal needs α_eff ≈ 4 × 10³ (ħ/e) A K⁻¹ m⁻¹, against the calculated 0.730. In terms of the Mott relation, α^T/(Sσ_OHE) = 0.25, so the thermal term is smaller than the thermoelectric one; the observed signal needs a ratio of 680/0.4 = 1.7 × 10³, that is σ_OHE changing by its own size within about 0.6 meV, against about 4 eV implied by the paper's α^T. Sensitivity: with σ_OHE ten times smaller the gap is 550; a hundred times smaller, 55. The 3800 of Choi et al. is their calculated conventional value; they also give 200 after crystal-field relaxation and a fitted 36 ± 7 (all (ħ/e)(Ω cm)⁻¹), which would put the gap at about 290 and 52 if α^T were left unchanged, and unchanged at 5.5 × 10³ if α^T scaled with σ_OHE. The comparison of the two Nernst terms needs only σ_OHE: thermal equals thermoelectric at σ_OHE = α^T/S = 960 (ħ/e)(Ω cm)⁻¹, so the paper's reading that the thermal term exceeds the thermoelectric one holds only below that value. The full calculation is in `05_methods.md`.

**Literature.** C-001 (Mott formula for ONE) and C-004 (σ_OHE of fcc Ti), both opened.

**Alternatives.** (i) ξ for the ONE signal is about 10³ to 10⁴ times that of the OHE signal, which the paper's assumption excludes; (ii) the signal is not an orbital Nernst effect of the calculated size. Nothing in the paper separates them.

**Standard practice.** A stated comparison of the measured signal with the calibrated prediction (P-24). Not given.

**Strongest reading.** The thermoelectric term cannot explain the signal; the calibrated thermal term cannot either, by a factor of order 10³ to 10⁴.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6, p. 7; C-001; C-004
- **Would settle it:** the paper's own σ_OHE(Ti), the explicit predicted ΔV_ONE at 10 mA, and a test that ξ is equal for the two signals.
- **Summary:** the calibrated thermal prediction is about 0.1 nV against 680 nV observed.

### E-06: Cr/Ni suppression is consistent with the calculated trend

**Claim (verbatim).** "The strong suppression of ∆V in the Cr/Ni device is therefore consistent with the calculated trend of the orbital Nernst conductivity." (p. 7)

**Internal evidence.** Calculated α^T_ONE(Cr)/α^T_ONE(Ti) = 0.0391/0.730 = 0.054, a suppression by 19. Measured at equal gradient (Fig. 4c): 0.28 ± 0.04, a suppression by 3.6 ± 0.5. The direction agrees; the size differs by a factor of about 5. If the thermoelectric term is kept, as the paper's own decomposition α_ONE = α^T + α^TE (p. 6) requires, Sσ_OHE is 21.8 × 10⁻⁶ × 7 × 10⁵ ≈ 15 for Cr (σ_OHE(Cr) ≈ 7 × 10³ (ħ/e)(Ω cm)⁻¹ read ± 10³ from Fig. 2b of ref. 30 [C-001]) against about 3 for Ti, so the calculated total for Cr exceeds that of Ti by about 4 to 7. The paper drops the thermoelectric term because it is small against the observed signal, which is the step examined in E-05.

**Literature.** C-001.

**Alternatives.** As C-02 and D-08: any difference in detection efficiency between the stacks.

**Standard practice.** A quantitative comparison of the predicted and measured ratio (P-24).

**Strongest reading.** The Cr signal is smaller than the Ti one, in the direction of the calculated α^T ratio; the measured ratio is 5 times larger than that ratio.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7, Fig. 4c; C-001
- **Would settle it:** the predicted and measured Cr/Ti ratios stated together with their uncertainties.
- **Summary:** direction agrees with the calculated trend; the factor is 3.6 against a calculated 19.

## Group E summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-05
- Registry changes made in this phase: none
