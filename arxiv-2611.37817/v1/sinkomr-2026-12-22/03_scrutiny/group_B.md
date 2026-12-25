# Group B: weak localization against temperature and field angle

The refits used below are described in `05_methods.md`, Topic 3. They use curves read from the vector paths of Figs. 3 and 5.

### B-01: positive magnetoconductance from weak localization

**Claim (verbatim).** "the capped channel exhibits large positive magnetoconductance characteristic of weak localization (WL)" (Abstract)

**Internal evidence.** Fig. 3(a): Δσ reaches about 2.1 e²/πh at 9 T and 1.7 K, symmetric, shrinking with temperature. Fig. 4(b): low-field response follows the perpendicular field.

**Alternatives.** Classical magnetoresistance gives negative magnetoconductance. Magnetic-impurity or spin effects would not follow B cos θ. A spin-independent WL form with a free prefactor already gives the overall shape (prefactor 0.8–1.0).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3(a), 4(b)
- **Summary:** Sign, temperature and angle dependence identify weak localization.

### B-02: the 4 T window limits classical magnetoresistance

**Claim (verbatim).** "The fits were restricted to a magnetic field range of 4 T to limit contributions from ordinary orbital magnetoresistance" (p.6)

**Internal evidence.** No estimate of the classical term is given. With μ ≈ 37 cm²/Vs, (μB)² = 2 × 10^-4 at 4 T and 1 × 10^-3 at 9 T, so it is negligible at either limit. The diffusive theory needs B well below Btr = ħ/(4eDτtr), about 40 T for the capped channel, so a higher limit would be harder to justify, but the paper does not say so. Refitting the 1.7 K data with windows ending at 1, 2 and 4 T gives Lφ = 52, 63 and 113 nm, and windows ending at 6 or 9 T have no finite best-fit Lφ.

**Alternatives.** Departures from the model at higher field or an ill-constrained fit, not classical magnetoresistance, can explain the window sensitivity.

**Standard practice.** Show the parameters against the fit window (P-7).

**Strongest reading.** A 4 T limit was used.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a,b); paper: p.6
- **Would settle it:** Lφ and Lso against upper and lower fit limits.
- **Summary:** The stated reason is negligible in size, and the result depends strongly on the window.

### B-03: phase-coherence length against temperature

**Claim (verbatim).** "The extracted phase-coherence length increases from 23.3 nm at 20 K to 112.1 nm at 1.7 K." (Abstract)

**Internal evidence.** Refitting the plotted 1.7–20 K fit curves returns Lφ = 119, 55, 35, 23.5 nm, close to the printed values, so the model is reproduced. At 20 K the data agree (23.2 nm). At 1.7 K the printed pair (Lφ = 112, Lso = 39.6 nm) predicts antilocalization below the 0.1 T reference: a dip of about 0.15 e²/πh near 0.13 T relative to B = 0. The Fig. 3(a) data rise monotonically from zero (+0.013 at 0.05 T, +0.048 at 0.1 T), where the model gives −0.08 and −0.14. The paper's own 1.7 K fit curve in Fig. 3(b) shows the start of this: it falls to about −0.004 near 0.13 T before rising. Referencing to 0.1 T and fitting from 0.11 T removes the region that tests this.

**Literature.** ILP with Lso < Lφ gives weak antilocalization at low field; Lso = ħ²/(2m*α) is the spin precession length [C-003].

**Alternatives.** The 1.7 K value also depends on the choices: 90 or 113 nm from the Fig. 3(a) data with the paper's window, depending on how field points are sampled, 52–113 nm across windows, 58 nm without spin-orbit term (poorer fit). The printed ±4.8 nm is a fit standard error only, and the prefactor A (about 0.65 here) is not reported.

**Standard practice.** Fit from B = 0 and report A (P-14, P-15).

**Strongest reading.** Lφ increases strongly on cooling, from about 23 nm at 20 K to some tens of nanometres, possibly near 100 nm, at 1.7 K. 112.1 nm is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-02
- **Basis:** paper: Fig. 3(a,b); C-003
- **Would settle it:** A fit including 0–0.1 T with A reported.
- **Summary:** The trend holds; the 1.7 K value conflicts with the zero-field shape and depends on fit choices.

### B-04: spin-relaxation length against temperature

**Claim (verbatim).** "The Lso decreases from 39.6 to 28.2 nm as the temperature increases from 1.7 to 20 K." (p.7)

**Internal evidence.** Fig. S4 is not supplied. The 1.7 K value belongs to the pair contradicted by the low-field data (B-03). At 20 K, Lso < Lφ is not satisfied and the data constrain it weakly.

**Internal note on weight.** The paper draws no conclusion from Lso(T) (p.7; Conclusions), so correcting it would leave the conclusions standing.

**Alternatives.** For linear Rashba coupling in the DP regime, Lso = ħ²/(2m*α) does not depend on temperature or scattering time [C-003]. A 30% fall from 1.7 to 20 K in a degenerate film points to the fit, not a change of α, or to another spin-relaxation mechanism. The paper does not discuss it.

**Strongest reading.** The fits return these numbers.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-02
- **Basis:** paper: p.7; paper: Fig. 3(a); C-003
- **Would settle it:** Fits from B = 0, with Lso held common across temperatures.
- **Summary:** Fit outputs exist, but are not shown to be a physical spin-relaxation length.

### B-05: ILP beating HLN as evidence for spin-orbit coupling

**Claim (verbatim).** "The smaller fitting residuals of the ILP model compared to the HLN model suggest the presence of SOC, likely of the Rashba type" (Conclusions)

**Internal evidence.** The comparison is in Supplementary Note 2, not supplied; the text calls the ILP fit "slightly more accurate" (p.6).

**Alternatives.** Both HLN and ILP contain spin-orbit terms, so their ranking cannot establish that spin-orbit coupling is present; a comparison with a no-spin-orbit fit is needed. In the refit, a no-spin-orbit form leaves rms residuals of 0.006–0.035 e²/πh against 0.003–0.022 for ILP on the data, with one fewer parameter, and no antilocalization cusp appears. The authors could note that the spin-orbit form does fit better than the no-spin-orbit one; that is weak support while its own predicted low-field dip is absent (B-03). A small residual difference can also come from interaction or model-breakdown backgrounds.

**Standard practice.** Show nested-model comparison with all parameters (P-5).

**Strongest reading.** ILP fits slightly better than HLN.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.6; paper: Fig. 3(a)
- **Would settle it:** Residuals of a no-SOC fit, and data showing an antilocalization feature.
- **Summary:** Ranking two spin-orbit models does not show spin-orbit coupling is needed.

### B-06: temperature exponent

**Claim (verbatim).** "which yields a temperature exponent p = 1.32 ± 0.03. This p falls between the expected values for electron-electron dephasing in the two-dimensional (2D) (p = 1) and three-dimensional (3D) (p = 1.5) diffusive limits" (p.7)

**Internal evidence.** From the four printed Lφ, log-log fits give p = 1.28 (unweighted) and 1.21 (weighted by the printed errors); pairwise slopes are 1.36, 1.25, 1.17. The quoted ±0.03 does not cover this.

**Literature.** Ref. 13 reads p = 1.36 in a 30 nm film as 3D interaction dephasing [C-001].

**Alternatives.** Electron-phonon dephasing added to a 2D interaction term also gives 1 < p. The thickness remark is weak: Lφ/t is about 7 at 1.7 K.

**Strongest reading.** p is about 1.2–1.4, between the two values.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.7; C-001
- **Would settle it:** More temperatures and a two-term rate fit.
- **Summary:** The range holds; the uncertainty and dimensional reading are understated or loose.

### B-07: collapse against perpendicular field

**Claim (verbatim).** "All the curves collapse under low B⊥, indicating that the WL response is governed primarily by the perpendicular field." (p.7)

**Internal evidence.** Fig. 4(b): the five curves coincide up to about 1 T and fan out above, the 75° curve first. Endpoints agree with 9 cos θ T.

**Alternatives.** An isotropic (spin) origin would not collapse. The axis label |B cos(θ−θ0)| introduces an undefined offset θ0 (P-3); the endpoints show it is near zero.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** Collapse is visible up to about 1 T.

### B-08: in-plane coherent transport

**Check.** The collapse (B-07) and Lφ above the 15.4 nm thickness at all fitted temperatures (B-03, any of the refit values) support quasi-2D interference. No 90° measurement is shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b); paper: p.7
- **Summary:** Perpendicular-field scaling and Lφ exceeding thickness support quasi-2D coherence.

### B-09: origins of high-field deviations

**Check.** Offered as possibilities, which is all the data allow; the deviation grows with the in-plane component.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b)
- **Summary:** Appropriately hedged.

## Group B summary

- Verdicts: 4 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
