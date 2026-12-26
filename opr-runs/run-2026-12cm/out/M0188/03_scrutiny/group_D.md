# Scrutiny, group D: Force, size and efficiency

### D-01: Stall force validates the model

**Claim (verbatim).** "The quantitative agreement obtained confirms the validity of our hydrodynamic model in the confined geometry." (p. 4)

**Internal evidence.** Read from Fig. 3b, F_measure/F_model is 0.52-0.70 (0.01 cmc), 0.7-1.65 (0.05 cmc), 0.28-0.87 (0.1 cmc), 0.6-0.9 with one point at 1.4 (0.5 cmc) and 1.15-1.35 (1 cmc); the offsets depend on concentration. Four 0.05 cmc points share 0.57 µN (Δz ≈ 0.10 mm), suggesting a height resolution that is not stated. Eq. (S52) uses, at stall, the h0 of the moving bubble, but Eq. (4) gives h0 → 0 at U_B = 0.

**Literature.** None.

**Alternatives.** The test shares U_B and h0 with the drag side, so it checks linearity between stall pressure and free speed more than the electrokinetic model.

**Standard practice.** Uncertainty on Δz and a stated film thickness at stall. (P-2, P-6)

**Strongest reading.** No-adjustment predictions give the right order of magnitude and trend over 0.2 to 8 µN.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b, Eqs. 7, S52
- **Would settle it:** Measure the film at stall, give Δz resolution, and report residuals by concentration.
- **Summary:** Most points agree within a factor of 2 (worst 3.5), with offsets by concentration; the film thickness at stall is assumed.

### D-02: Order-of-magnitude enhancement by confinement

**Claim (verbatim).** "confinement enhances it by an order of magnitude" (Abstract)

**Internal evidence.** Measured (Fig. 4, 0.01 cmc): 0.11-0.14 mm/s for the smallest bubbles against a maximum of 0.235, a factor of about 2. Against the unconfined value εΔζΔV/(ηL) = 2.6 µm/s with the fitted Δζ the factor is about 90, but that value was not measured. Against colloids in the same tube (0.255 µm/(V s), a different surface) a bubble at 0.01 cmc is about 11 times faster (2.9 µm/(V s)).

**Literature.** Takhistov et al. [C-001] report short bubbles exceeding the liquid electro-osmotic speed.

**Alternatives.** A larger true Δζ (surface conduction, C-03) would lower the computed factor, to about 50 with my refit. The paper states its baseline (p. 4): the unconfined speed εΔζΔV/(ηL), with a gain of L/L_f.

**Standard practice.** A measured unconfined reference for a bubble. (P-3, P-6)

**Strongest reading.** Against the computed unconfined speed (p. 4) the gain exceeds tenfold. It follows from current conservation in a thin film, and colloids in the same tube (Fig. S3c) are 11 to 25 times slower than the bubble at 0.01 and 1 cmc. A measured unconfined bubble would be a further control; its absence is a note.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, S3c, 2b
- **Summary:** The order of magnitude holds against a stated, computed baseline; no unconfined bubble was measured.

### D-03: Long bubbles slow as the inverse film length

**Claim (verbatim).** "long bubbles slow down as 1/Lf" (p. 4)

**Internal evidence.** Digitized Fig. 4: U(2.0 mm) = 0.220 and U(11.9 mm) = 0.103 mm/s, ratio 2.1; L_f ratio (11.04/1.17) is 9.5. Measured speed at 11.9 mm is 3.5 times the model. At 0.1 cmc, however, U falls 8.0 times from 2.0 to 9.5 mm while L_f grows 7.8 times, as 1/L_f predicts, although 2 to 6 mm lie 2 to 4.4 times above the model.

**Literature.** Not needed.

**Alternatives.** Gravity-thickened or asymmetric film [C-008], surface conduction, pinning.

**Standard practice.** A power-law fit of the long-bubble data. (P-7)

**Strongest reading.** Long bubbles slow down, about as 1/L_f at 0.1 cmc and more weakly at 0.01 cmc. The optimal length (conclusion, p. 5) rests on the data and does not need the exact exponent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Would settle it:** More lengths above 5 mm with repeats; a log-log fit.
- **Summary:** The 1/Lf fall fits the 0.1 cmc series end to end, not the 0.01 cmc series.

### D-04: Velocity has an optimal length

**Claim (verbatim).** "bubble velocity can be enhanced by one order of magnitude and maximized at an optimal bubble length" (Introduction)

**Check.** Judged for the optimal length: both concentrations in Fig. 4 rise from the smallest bubbles to a broad maximum near 1.5 to 2.5 mm and then fall. No error bars; the maximum is broad. The "order of magnitude" part of the sentence is D-02.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Summary:** Both series rise then fall with length; the enhancement wording is judged in D-02.

### D-05: Predicted position of the maximum

**Check.** My implementation gives 1.07 mm (0.01 cmc) and 1.04 mm (0.1 cmc). The paper states the offset. The peak height is also overpredicted at 0.01 cmc (about 0.35 on the Fig. 4 curve against 0.235 mm/s measured); see C-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** Recomputed maximum is at 1.07 mm.

### D-06: Spherical-regime theory

**Claim (verbatim).** "To be quantitative, we extend our theoretical approach to predict the bubble velocity as a function of confinement in the spherical regime" (p. 4, Sec. S3E)

**Internal evidence.** At L_B = 0.65 mm, h0/a ≈ 0.23 and Fig. S2 gives U/U0 ≈ 0.7, so U ≈ 1.8 µm/s; Fig. 4 shows 106 and 138 µm/s. At 0.1 cmc the small bubbles move with the opposite sign to the prediction. The text does not compare these points with the theory.

**Literature.** None.

**Alternatives.** Buoyancy presses a sub-tube bubble against the top wall, so it is not concentric as assumed.

**Standard practice.** Plot the spherical prediction against the sub-2a data. (P-6, P-7)

**Strongest reading.** The calculation may hold for a concentric sphere (it agrees with COMSOL, Fig. S2); it does not describe these bubbles. The maximum of Eq. (6) (p. 4) does not need it, and Sec. S3E uses it near L_B = 2a, but its stated aim of predicting speed against confinement is not met.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 4, S2; Sec. S3E
- **Would settle it:** Density-matched droplets smaller than the tube, or a vertical capillary.
- **Summary:** Measured small bubbles are about 60 to 80 times faster than predicted.

### D-07: Efficiency of bubble transport

**Claim (verbatim).** "the efficiency is q = Pm /Pe ≃ ρe ε2 ∆ζ 2 /(ηh20 )" (p. 5)

**Internal evidence.** Dimensions check and the algebra from Eq. (S52) is correct for a long bubble. Order of magnitude at 0.01 cmc: q ≈ 4×10^-5.

**Literature.** Surface current adds to input power [C-003].

**Alternatives.** None.

**Standard practice.** A measured input current. (P-9)

**Strongest reading.** q of this form bounds the efficiency in the thin-bulk-conduction limit.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. S3D; C-003
- **Would settle it:** Include surface conductance in R_tot.
- **Summary:** Algebra and units check; it omits surface current, so it is an upper estimate.

## Group D summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-06, D-07
- Registry changes made in this phase: none
