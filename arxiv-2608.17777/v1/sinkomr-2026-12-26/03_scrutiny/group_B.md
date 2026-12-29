# Scrutiny, group B: Absolute calibration

### B-01: Fitted amount of strained sample

**Claim (verbatim).** "The fit results in n = 0.76 ± 0.1 µmol and γ1 = (6.1 ± 0.5) × 103 Jm−3 K−1 ." (Sec. III A)

**Internal evidence.** Eq. 2 per mole is ds/dε = (Ts/ε) k/(ω T n). With f = 10 Hz, n = 0.76 µmol, k = 0.47 and 1.11 mW/K (Fig. 5b), one kelvin of Ts/ε is 4.9 (2 K) and 5.8 J/(mol K) (4 K) per unit strain. Digitizing the 10 Hz markers of Fig. 4 and integrating from 0 to -0.44 % gives |Δs| = 41 to 44 (2 K) and 54 to 57 mJ/(mol K) (4 K) in two separate digitizations. Fig. 9 shows 22 and 30. The ratios are 1.8 to 2.0. The same factor appears pointwise near -0.3 %. Fig. 5a agrees with Fig. 4, and the colour maps of Figs. 6 and 8 agree with Fig. 9 (see B-03). Fig. 5c is labelled 'prior to calibration' and cannot be used to check n. Units: Eq. 6 requires γ1 in J m^-3 K^-2, not J m^-3 K^-1; Ref. [12] prints the same unit.

**Literature.** Ref. [12] uses the same Fermi-liquid route [C-001]; its Γ near -0.4 % agrees in scale with Fig. 8, not with a scale 1.8 times larger.

**Alternatives.** (i) Fig. 4 and 5a may use a different amplitude convention (for example peak-to-peak temperature against strain amplitude) from the one entering Fig. 8. (ii) The stated n may be wrong; n ≈ 1.4 µmol would reconcile Fig. 4 with Fig. 9. (iii) k or ω may be defined differently. Nothing in the paper decides. The jump at -0.19 % in Fig. 10b staying close to the zero-strain input favours the scale of Figs. 8 to 10, if the jump barely changes over that range.

**Standard practice.** P-13, P-18: the amplitude convention and a worked conversion should be given.

**Strongest reading.** A Fermi-liquid fit yields a calibrated surface that agrees with Ref. [12]; the printed n is not reconciled with the plotted raw signal.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, 5b, 9; Eq. 2; C-001
- **Would settle it:** State the amplitude convention and show one point converted from raw voltage to (∂s/∂ε)T; confirm n.
- **Summary:** With n = 0.76 µmol, Eq. 2 applied to Fig. 4 gives entropy changes about 1.8 to 2.0 times those of Fig. 9.

### B-02: Strong coupling alone gives 30 % accuracy

**Claim (verbatim).** "even in samples without a Fermi liquid regime measurements in the strong coupling regime can give quantitative absolute results within 30 % accuracy with the main uncertainty arising from the strained sample volume." (Sec. III A; also Secs. I, V)

**Internal evidence.** Only one comparison exists: 1.04 against 0.76 µmol, a gap of 27 % of the geometric or 37 % of the fitted value. The paper estimates a geometric error of 'at least 10%' and quotes ±0.1 on the fit, so the gap is about twice their combination (taking the geometric error at its stated minimum). The factor in B-01 makes it unclear which n goes with the plotted data.

**Literature.** Ref. [12] is the source of the fit route [C-001].

**Alternatives.** A gap of this size can come from geometry, strain inhomogeneity, thermometer coupling or the elastic constant; the paper does not separate them.

**Standard practice.** P-3, P-11, P-15: one sample cannot establish an accuracy for other materials.

**Strongest reading.** In this experiment the geometric and Fermi-liquid estimates of the strained amount agree to about 30 to 40 %.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Secs. III A, II C; B-01
- **Would settle it:** An error budget, and the same comparison on a second sample or a second material of known entropy.
- **Summary:** One sample, a 27 to 37 % gap between the two routes, an unreconciled n, and no error budget.

### B-03: Low-frequency map is accurate in absolute value

**Claim (verbatim).** "While accurate in absolute value, we found that the signal-to-noise ratio is insufficient for the calculation, of e.g., the specific heat" (Sec. III A, Fig. 6)

**Internal evidence.** The colour scale of Figs. 6 and 8 is labelled mJ mol^-1 K^-1 for a derivative with respect to strain. Integrating Fig. 8 from -0.44 % to 0 and comparing with Fig. 9 gives a factor 8 to 11 (at 2, 3 and 3.9 K) relative to 'per %', so the values are per 0.1 % (10^-3 strain). Read as per unit strain they would be 1000 times too small.

**Literature.** The Γ scale of Ref. [12] is consistent with the per-0.1 % reading [C-001].

**Alternatives.** The absolute value inherits B-01.

**Standard practice.** P-14: the strain unit belongs in the label.

**Strongest reading.** The map agrees with the Fig. 9 entropy once read per 0.1 % strain.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 6, 8, 9
- **Would settle it:** Label the unit.
- **Summary:** The colour scale is per 0.1 % strain, which is not stated; otherwise it agrees with Fig. 9 and Ref. [12].

## Group B summary

- Verdicts: 0 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
