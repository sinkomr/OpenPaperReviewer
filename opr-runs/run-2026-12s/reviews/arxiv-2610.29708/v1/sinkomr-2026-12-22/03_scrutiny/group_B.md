# Group B: Hall analysis

### B-01: Extra Hall term beyond magnetization scaling

**Claim (verbatim).** "An additional anomalous Hall effect (AHE) contribution beyond the conventional magnetization-scaling response is observed well below TN under an in-plane magnetic field B ∥ab" (Abstract; Sec. III.A; Figs. 2(g)-(i), S1)

**Internal evidence.** Fig. S1 shows the data above aB + bM below about 2 T at 5-30 K, by about 0.15 uOhm cm at 5 K (10 % of rho_yx). That residual is real relative to the model. The fit window, a, b and their uncertainties are not given, and it is not said whether M and rho_yx come from the same crystal (Q-4). Fig. S1 draws aB + bM below the data at low field and on it at high field, consistent with a high-field fit.

**Literature.** The three-term form follows the references the paper cites. Writing the anomalous term with a rho_xx dependence (recalled practice, not checked) would matter little at fixed temperature with magnetoresistance of 2 % or less.

**Alternatives.** Not excluded: (i) a magnetization with two parts that carry different anomalous Hall coefficients, for instance the saturating low-temperature weak ferromagnetism [C-002] beside a linear antiferromagnetic canting; bM then cannot follow rho_yx; (ii) multiband ordinary Hall response, nonlinear at low field; (iii) different demagnetization or composition of the crystals used for M and Hall.

**Standard practice.** No B||c Hall control, no second crystal, no robustness test (P-3, P-9). The last two alternatives the claim needs closed.

**Strongest reading.** rho_yx for B||ab departs from a single aB + bM(B) form below about 2 T at low temperature.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2(e), 2(g)-(i), S1; C-002
- **Would settle it:** Hall and M on the same crystal, with stated fit windows, a and b, two-carrier and multi-component anomalous fits, and a B||c control.
- **Summary:** A low-field residual of a two-parameter fit is visible; its attribution to a new Hall mechanism is not tested.

### B-02: Size of the extra Hall conductivity

**Claim (verbatim).** "an unconventional AHE with a nonzero" (Sec. III.A)

**Internal evidence.** Fig. 2(i) peaks at about 70 Ohm^-1 cm^-1 near 0.3 T at 5 K. Recomputed from Fig. S1 and Fig. 2(a): 0.15 uOhm cm / (46.5 uOhm cm)^2 = 69 Ohm^-1 cm^-1. The curve passes 20 only near 1.2 T, and no field is given in the text.

**Literature.** None needed.

**Alternatives.** None: the two figures agree with each other and not with the text.

**Standard practice.** A quoted value needs its field and uncertainty (P-2).

**Strongest reading.** The residual conductivity peaks near 70 Ohm^-1 cm^-1 at 5 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2(i), S1
- **Would settle it:** State the field at which the value is taken, or correct it.
- **Summary:** Text says about 20 Ohm^-1 cm^-1 at 5 K; Fig. 2(i) peaks near 70.

### B-03: Temperature and field limits of the extra term

**Claim (verbatim).** "The principal differences lie in the temperature (≈ 150 K) and field (≈ 2 T) thresholds" (Sec. III.A; Fig. 2(i) inset)

**Internal evidence.** The residual dies out above about 2 T, as stated, though that is also where the fit is anchored. The temperature limit is weak. At 140 and 180 K both M(B) (Fig. 2(e)) and rho_yx(B) (Fig. 2(g)) are straight lines, so any pair a, b with a + bM/B equal to the Hall slope fits exactly and the residual is zero whatever the physics. Consistently, the plotted bM jumps from about 3.0 (100 K) to 0.80 (140 K) and 0.32 uOhm cm (180 K) at 7 T while rho_yx goes 0.74, 0.52, 0.43.

**Literature.** YbFe6Ge6 ties its limit to an independently measured spin reorientation [C-001].

**Alternatives.** An extra term linear in B would be absorbed into aB or bM and be invisible at any temperature.

**Standard practice.** Separation of ordinary and anomalous terms needs curvature in M or an independent constraint (P-9).

**Strongest reading.** A nonlinear residual is seen only where M(B) is curved, below about 2 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2(e), 2(g), 2(h), S1
- **Would settle it:** Determine the ordinary coefficient independently, or show the residual for a range of a values at 100-180 K.
- **Summary:** At 140 and 180 K M is linear in B, so a and b are not separately determined and a vanishing residual follows from the fit.

### B-04: Negative ordinary Hall coefficient

**Claim (verbatim).** "where a is negative due to the single-band electron-type charge carrier" (SM section A)

**Internal evidence.** a follows from the plotted curves as (rho_yx - bM)/B near 7 T: 5 K (1.42-2.35)/7 = -0.13; 100 K (0.73-3.0)/6.8 = -0.33; 140 K (0.52-0.80)/6.9 = -0.04; 180 K (0.43-0.32)/6.8 = +0.016 uOhm cm/T. With +-0.05 on bM the 180 K value is +0.016 +- 0.007. Negative at most temperatures, not at 180 K, and varying non-monotonically by a factor of several.

**Literature.** A single band would give a smooth, weakly temperature-dependent coefficient in a metal; this is an expectation, not a checked result for this compound.

**Alternatives.** The variation is what a degenerate two-parameter fit produces (B-03); a real multiband response is the other possibility and contradicts single-band.

**Standard practice.** Fit parameters are normally reported (P-5).

**Strongest reading.** The ordinary term is not reliably determined by this analysis, which the size of the extra term depends on.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2(h), S1
- **Would settle it:** Tabulate a(T) and b(T) with uncertainties and compare with an independent carrier density.
- **Summary:** The plotted fit implies a from about -0.33 to slightly positive at 180 K, so a is not a stable single-carrier coefficient.

## Group B summary

- Verdicts: 0 Supported, 2 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03
- Registry changes made in this phase: none
