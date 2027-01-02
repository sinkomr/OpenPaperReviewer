# Group C: thermal analysis

### C-01: extraction of G_Q

**Claim (verbatim).** "To extract the thermal conductance, GQ, we plot JQ as a function of TM^2 − T0^2, where the slope directly yields GQ." (p. 6)

**Internal evidence.** I read the marker positions from the vector figures. The drawn lines are reproduced by a least-squares fit **with a free intercept** to the points with T_M² − T0² ≤ 2.5×10⁻³ K² (T_M ≲ 62 mK at T0 = 37 mK, ≲ 67 mK at 45 mK), and the quoted values and errors follow to about 0.01 (Methods, Topic 1). Neither the cut nor the intercept is stated. The T_M(J_Q) panels show data to 73–90 mK, where the slope is much steeper: for (−2,0), 12.5 fW gives T_M ≈ 80.5 mK, whereas 4κ0 alone gives about 90 mK. A free-intercept fit to all plotted points gives 4.87, not 4.12. Within the cut, forcing the line through the origin, as the stated heat balance requires, changes values by up to 0.7 (8.09 → 7.42 for Device 2 (−4,0) on the plotted points).

**Literature.** The paper says it follows earlier work. In [31] the window is stated: data up to about 60–70 mK, "where the curve is linear", with electron-phonon loss analysed separately [C-003]. Jezouin et al. fit a low-power range and include a p = 5 phonon term [C-004].

**Alternatives.** The steeper high-temperature part is the expected sign of electron-phonon cooling.

**Standard practice.** State the window, show the result is insensitive to it, or fit the extra term (P-12, P-13, P-19).

**Strongest reading.** Linear fits restricted to low temperature, by a convention the authors used before, give slopes near 2|t|.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2c,d, 3d,e; Supp. Figs. 6, 10–13; C-003
- **Would settle it:** the stated window and intercept, with G_Q against upper cut and a fit that includes phonon cooling
- **Summary:** The slopes need an unstated temperature cut and free intercept, and depend on the cut.

### C-02: gain and T0 calibration

**Check.** Recomputing from Supp. Fig. 4b, slope ≈ 1.46×10⁻¹² V²Hz⁻¹K⁻¹ and R = h/e² give g ≈ 1.01×10³ (quoted 1008). Supp. Fig. 5b gives T0 ≈ 36–38 mK (table: 37.6). Gains for three states are interpolated. Uncertainty propagation is taken up under C-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The calibration is shown and the checked gain and T0 recompute.

### C-03: meaning of the error bars

**Check.** The bars match the standard error of the free-intercept windowed fit, as the caption says. They exclude calibration: a 1% error in the voltage gain g (2% in noise power) moves G_Q by about 2.5%, a 2% error in g by about 5%, and a 1 mK change in T0 by about 2% or more, all above the typical 1–2% bar. Comparisons with integers should carry these (P-17).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The bars are fit errors, as stated; they are not the total uncertainty.

## Group C summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-03
- Registry changes made in this phase: none
