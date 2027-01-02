# Group C: Temperature dependence: measurements and fits

### C-01: Excess over Mattis–Bardeen

**Claim (verbatim).** "In the three most resistive films the low-temperature frequency decrease exceeds the Mattis–Bardeen prediction for a gap near the weak-coupling value tenfold at 0.3 K" (Abstract; p.6; Fig. 4)

**Internal evidence.** Points extracted from the vector graphics of Fig. 4 and Eq. (8) with the Table 2 gaps give MB/data at 0.3 K of 0.09 (C), 0.10 (D), 0.11 (E), so a factor 9–11. With Δ = 1.764k_BT_c fixed instead: 6 (C), 15 (D), 14 (E).

**Literature.** Power-law stiffness suppression is reported in disordered InOx [C-001].

**Alternatives.** Upward shifts (TLS, granular-gap effects [C-002]) have the opposite sign. An Al ground plane contributes negligibly (participation of order 10⁻⁵ or less). Power dependence was checked at base temperature only; no chip thermometry is described.

**Standard practice.** The films A, B, F, measured the same way, show no such excess at 0.3 K (P-7); frequency is confounded with film, and within-film frequency dependence is tested (C-07).

**Strongest reading.** C, D, E shift down about ten times more at 0.3 K than activated MB predicts.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4; Table 2; Supplementary Table 6
- **Summary:** Recomputed from Fig. 4 points and Eq. (8): factor 9–11.

### C-02: Slope about 3, steepening

**Claim (verbatim).** "interpreted inductively, its logarithmic slope is about 3 below 0.3 K and steepens with temperature, so no single power law describes it" (Abstract; p.6)

**Internal evidence.** Fitting median points from Fig. 4 with a free offset gives b = 3.09, 2.99, 3.38 (C, D, E) up to 0.30 K and 3.79, 3.66, 3.90 up to 0.40 K, against the paper's 3.02, 2.98, 3.31 and 3.74, 3.59, 3.94. Residuals rise from about 5 to 23–32 kHz.

**Literature.** InOx work reports b ≈ 1.6 over a comparable stiffness range [C-001].

**Alternatives.** The steepening is expected if an activated term grows on top of a slower law (D-01); the paper calls the low-temperature limit undetermined.

**Standard practice.** Window scan and jackknife given (P-16). C has few resolved points (0.25 K upward).

**Strongest reading.** The raw inductive suppression is not one power law over 0.2–0.5 K; its slope near 0.2–0.3 K is about 3.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Supplementary Table 7; Fig. 4
- **Summary:** Reproduced from the figure's points: b ≈ 3.0–3.4 to 0.30 K, 3.7–3.9 to 0.40 K.

### C-03: Activation at a weak-coupling gap is insufficient

**Check.** See C-01; the statement is limited to activation at a near-weak-coupling gap.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** The fitted-gap curves fall an order of magnitude below the data.

### C-04: Goodness of fit from χ²

**Claim (verbatim).** "the MB reduced χ2 is 9 for C and 140–160 for D and E" (Results p.6; Table 2)

**Internal evidence.** The values match Table 2 and Supplementary Table 5. The errors are floored at 100 kHz (A–C) and 50 kHz (D–F), above every circle-fit uncertainty, while restricted fits leave 3–8 kHz residuals and the global power law gives χ²ν = 0.56 for C. The absolute size, and the comparison between C and D–E, depend on the assigned floors.

**Literature.** Not a literature question.

**Alternatives.** With the smaller measured noise all χ²ν values would rise, so the failure of the activated fit for C, D, E would not be weakened.

**Reply from the paper.** Methods (p.14) states the floors, and Supplementary Note 5 states that the floor sets the scale of χ²ν and cancels in ΔAIC.

**Standard practice.** Errors from repeated sweeps or off-resonance noise (P-19).

**Strongest reading.** As the claim says, under the stated floors.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 2; Methods, Temperature dependence; Supplementary Note 5
- **Summary:** Matches the tables; the floors that set its scale are stated and are conservative for rejecting the activated fit.

### C-05: AIC advantage of the global power law

**Check.** N ln(χ²_PL/χ²_MB) + Δk reproduces −625, −729, −886, −521, −47, −57 for C, D, E, F, A, B. The paper correctly limits what it tests.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Supplementary Table 5
- **Summary:** Recomputed from the reduced χ² values.

### C-06: Window dependence of the exponent

**Check.** Exponent rises by 0.6–0.7 between windows ending at 0.30 and 0.40 K (see C-02 for the independent refit).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Supplementary Table 7
- **Summary:** Reproduced independently from the plotted points.

### C-07: No frequency dependence within a film

**Check.** None differs from zero at 2σ; the frequency range is only a factor 1.3–1.4.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Supplementary Fig. 5(c); Supplementary Note 7
- **Summary:** Slopes 0.00 ± 0.14, −0.23 ± 0.23, −0.21 ± 0.13.

### C-08: No exponent for A, B, F

**Check.** Fig. 5: A and B lie within their error floors at 0.3 K; F is near zero.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Summary:** Below 0.3 K the frequency is at or above its base value.

### C-09: Low-temperature frequency rise

**Check.** Fig. 5 reads A, B 3–7 ppm and F 22–39 ppm; kHz conversion matches the frequencies. The paper states A and B are below the single-point floor.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5; Supplementary Table 5
- **Summary:** Matches the plotted curves; the shared shape across resonators supports it despite the floor.

### C-10: Same shape in every resonator

**Check.** The open-symbol resonator of A is negative at 0.15 K and about −20 ppm at 0.2 K; 'every' needs that exception.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 5(a)
- **Would settle it:** Name the exception in the text.
- **Summary:** One resonator of A, flagged as an outlier in the caption, falls from 0.15 K.

### C-11: Agreement with Winkel et al.

**Check.** Winkel et al. report a positive shift reaching 50 kHz and MB fits above about 360 mK with Δ/h = 88 GHz [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5; C-002
- **Summary:** 16–45 kHz at 0.10–0.20 K against up to 50 kHz at 100–200 mK.

### C-12: Upward shift cannot explain the slope

**Check.** An added rising term that dominates at low T steepens the net downward log slope.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Supplementary Table 5
- **Summary:** Upward part in C is at most 11 ppm against hundreds downward.

### C-13: Accuracy of Eq. (8)

**Check.** Eq. (8) is the usual low-temperature form; table ratios are within 1.9%. The integration was not repeated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Supplementary Table 6
- **Summary:** Tabulated ratios lie within 0.981–1.006.

## Group C summary

- Verdicts: 12 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, C-01
- Registry changes made in this phase: none
