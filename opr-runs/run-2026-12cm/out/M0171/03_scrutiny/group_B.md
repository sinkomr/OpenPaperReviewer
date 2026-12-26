# Group B: slow stage

### B-01: diffusion-controlled shrinkage

**Check.** 1-(R/Req)^2 is linear in t over most of the record (Fig. 1G; Fig. 2E up to about 260 min, departing later as creases grow). Bruning et al. report the same law in Sylgard 184 [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The radius squared falls linearly in time, as diffusion-limited shrinkage predicts.

### B-02: definition of Req^s

**Claim (verbatim).** "where Req^s denotes the initial inclusion radius measured using the low-speed camera" (Results, p. 2)

**Internal evidence.** The text (p. 2) says Req^s is the initial inclusion radius. Table 1's caption calls it the final equilibrium radius after the droplet pops. In Fig. 1E the dashed Req^s line is near 668 µm while the record starts near 625 µm; Fig. 1G starts at about 0.1, which is 1-(625/668)^2 = 0.125.

**Literature.** None needed.

**Alternatives.** The text may intend a stress-free initial radius equal to the final one; it does not say so.

**Standard practice.** P-12.

**Strongest reading.** Req^s as plotted is the post-cavitation radius.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1E, 1G; Table 1 caption
- **Would settle it:** State which radius is used, and its effect on λc and Pcav (625 in place of 668 µm moves λc for the Fig. 1 event from 0.70 to 0.75).
- **Summary:** Figure and table use the post-cavitation radius, not the initial radius the text names.

### B-03: diffusivity

**Claim (verbatim).** "The fitted water diffusivity Dw remains approximately 2 × 10−8 m2 s−1 across the investigated PDMS mixing ratios, suggesting relatively weak dependence of the diffusivity on PDMS formulation" (Results, p. 6)

**Internal evidence.** The slope of 1-(R/Req)^2 fixes only the product Sf·Dw = -(1/2) dR²/dt, independent of Req. From Fig. 1E, (625² - 470²) µm² / 6300 s / 2 = 1.35×10^-11 m²/s, giving Dw = 1.9×10^-8 m²/s with Sf = 7.0×10^-4, which reproduces Table 1.

**Literature.** Sf rests on concentrations taken from Milner et al., for which only the abstract was read [C-002]. Harley et al. measured water-vapour diffusivities in Sylgard 184 of 0.5 to 3.5 ×10^-5 cm²/s, that is 0.5 to 3.5 ×10^-9 m²/s, at 30 to 70 °C (abstract) [C-003]. The paper's value is 6 to 40 times larger; an Arrhenius step from 70 to 80 °C is unlikely to close that.

**Alternatives.** Sf at 80 °C with heated faces and uncontrolled humidity may differ from the adopted value by a large factor; geometry is not an unbounded medium.

**Standard practice.** P-21. The paper notes that the estimate depends on Sf and boundary conditions.

**Strongest reading.** Sf·Dw is measured and is similar across formulations within its scatter; the separate value of Dw is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1; C-003
- **Would settle it:** Measure Sf (sorption at 80 °C) or report Sf·Dw.
- **Summary:** The measured quantity is Sf·Dw; the quoted diffusivity is 6 to 40 times Harley's sorption values.

### B-04: critical stretch

**Claim (verbatim).** "the critical circumferential stretch for the onset of spontaneous cavitation, ... varies substantially among the PDMS formulations" (Results, p. 6)

**Internal evidence.** Table 1: 0.676±0.039, 0.775±0.038, 0.347±0.220, 0.232±0.153 (n = 3). The stiffer and more compliant pairs differ by more than their scatter. For 17.5:1 the three values are spread so widely that the mean describes none well (see C-02).

**Literature.** Bruning et al. report cavitation at R/R0 = 0.48±0.1 in 10:1 Sylgard 184 at other temperatures [C-001], lower than 0.68 here.

**Alternatives.** Heterogeneous nucleation sites, residual gas, extra curing at 80 °C, and the choice of reference radius (B-02) can each shift λc.

**Standard practice.** n = 3 per formulation (P-15). Effective radius for creased shapes, as stated.

**Strongest reading.** Compliant formulations reach smaller and much more variable effective stretches.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 1
- **Summary:** The formulation difference exceeds the scatter; the values are effective ones, as the paper states.

### B-05: creasing stretch

**Check.** 0.76±0.03 agrees with Bruning et al.'s 0.73±0.05 in 10:1 Sylgard 184 [C-001]. Milner et al.'s abstract reports onset matching Gent-model prediction [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** Agrees with an independent measurement in Sylgard 184.

### B-06: two cameras differ slightly

**Claim (verbatim).** "The slight differences in Rc and Req between panels C and D arise from independent measurements using two cameras with different viewing perspectives" (Fig. 2 caption)

**Internal evidence.** Fig. 2C (low-speed): Rc^s ≈ 72±5 µm. Fig. 2D and SI Fig. 6a (high-speed): Rc^f ≈ 27±5 µm. The ratio is 2.7. The final radii are 632 and 577 µm (9%). For Fig. 1 the two Rc are about 470 and 515 µm (10%).

**Literature.** None needed.

**Alternatives.** A creased cavity has no single radius and two views see different outlines; that would explain the gap but means the initial radius is not known to better than a factor of two or three. The last low-speed frame may also precede nucleation by up to a minute, during which the radius was falling quickly.

**Standard practice.** P-12, P-14. Rc^f is the initial condition of the transient model (SI Eq. 39); gas pressure scales as Rc^-3, so a factor 2.7 changes it by about 20. The reviewer's refit of Fig. 2F is nevertheless only weakly sensitive to the starting radius (27 or 100 µm), and Table 1's pressures use the low-speed radius. The paper states that creased radii are effective ones (SI Sec. 2.4) and that the compliant pressures are sensitive to geometry (Discussion).

**Strongest reading.** The cameras agree to about 10% for the spherical 10:1 cavity, not for the creased 17.5:1 cavity.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2C, 2D; SI Fig. 6a
- **Would settle it:** Three-dimensional shape or a volume-equivalent radius at nucleation, with its uncertainty, propagated into the fit.
- **Summary:** For the 17.5:1 example the two critical radii differ by a factor of about 2.7, not slightly.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04
- Registry changes made in this phase: none
