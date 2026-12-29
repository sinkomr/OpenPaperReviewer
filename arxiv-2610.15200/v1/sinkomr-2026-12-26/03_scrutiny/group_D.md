# Scrutiny, group D: I_C R scaling

### D-01: One power law

**Claim (verbatim).** "The product of the critical current and the resistance of the lines follows a single power law in reduced temperature." (Abstract)

**Internal evidence.** Fig. 7 shows a common trend over T/Tc 0.5–0.98, with points 2–5 times off Eq. (1) near Tc. Point positions read from the vector figure and matched to the Fig. 5 temperatures give the Tc used. Exp. 2 (100 nm) lines: 6.34–6.39 K at 4.5e17, 4.67 K at 9.1e17, 3.47 K at 4.5e18. R(T) in Fig. 4c gives 7.4, 5.5 and about 3.5 K. Fig. 5c shows supercurrent at 6.5 and 5.0 K, above the first two values, so they cannot be the bracket midpoint Sec. 3.6 describes, and those points are absent. With R(T) Tc the 9.1e17 points would lie on a much steeper law (exponent near 3.5) than the 4.5e18 points (near 1.6). Exp. 1 Tc is a linear zero of the same J_C data (4.35 K for the 750 nm, 5e12 line, against 5.3 K from R(T)). The 200 nm Exp. 2 points are not plotted. The drawn line is also not Eq. (1) (D-08).

**Literature.** None relied on.

**Alternatives.** Much of the collapse may come from assigning each line a Tc from its own I_C data.

**Standard practice.** Independent Tc, all fitted points shown, parameter uncertainties (P-3, P-8, P-22).

**Strongest reading.** With Tc values taken from the I-V data, I_C R of the plotted lines follows a common curve, within about a factor of 2 for most points.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; paper: Fig. 5; paper: Fig. 4; paper: Sec. 2.3; paper: Sec. 3.6
- **Would settle it:** A table of Tc, R and I_C for every fitted point, and a refit with dR/dT Tc.
- **Summary:** A common trend holds with I-V-derived Tc values that sit up to 1 K below R(T) values and do not all match the stated definition.

### D-02: Estimate at any temperature

**Claim (verbatim).** "This gives an estimate of the critical current of a line at any temperature from its transition temperature and resistance." (Abstract)

**Internal evidence.** The data span T/Tc ≈ 0.5–0.98, so V0 is an extrapolation and 'any temperature' is not tested. The quoted factor 1.9 is one standard deviation of ln(ratio), so about a third of points would be expected outside it.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Test on lines left out of the fit (P-22). Exp. 1 is such a partial test (D-04).

**Strongest reading.** Within the measured range, and with Tc and R extracted from I-V data as in Fig. 7, Eq. (1) estimates I_C to about a factor of 2 (1σ).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.6; paper: Fig. 4b; paper: Fig. 5b
- **Would settle it:** Predict I_C of new lines from R(T) alone and then measure it.
- **Summary:** Shown only within T/Tc 0.5–0.98 and with Tc and R extracted from I-V data.

### D-03: One R(T) sweep suffices

**Claim (verbatim).** "One R(T) sweep of an implanted region gives TC and R, and (1) then gives IC at any temperature to within a factor of 1.9, for both write modes, the 100 and 200 nm films, and two orders of magnitude in fluence." (Sec. 3.6)

**Internal evidence.** The Tc in Fig. 7 come from I-V data and differ from R(T) values by up to 1 K (D-01). Test of the recipe on the Exp. 1 750 nm, 5e12 line with R(T) values Tc = 5.3 K and R ≈ 2.1 Ω (Fig. 4b): Eq. (1) at 4.2 K gives 6.0 × (1 − 4.2/5.3)^1.39 = 0.67 mV, or I_C ≈ 320 µA. Measured: 0.08 MA/cm² × 1.5e-9 cm² = 120 µA, so 2.7 times less; at 4.3 and 4.7 K the factor is 3.5 and 3.3. From 2.8 to 3.9 K the same prediction is 0.7 to 1.8 times measured, within the stated scatter, so the failure is nearer Tc. The figure itself uses Tc ≈ 4.35 K and R ≈ 1 Ω for this line. The 100 nm, 9.1e17, 1000 nm line, with R(T) Tc 5.5 K (500 nm electrode) and R ≈ 1.65 Ω, is overpredicted 2.6 times at 4.0 K and about 7 times at 4.5 K.

**Literature.** None.

**Alternatives.** Using the smaller R of Fig. 7 raises the predicted I_C and widens the gap.

**Standard practice.** The recipe must be validated as stated (P-22).

**Strongest reading.** With I-V-derived inputs the fit describes the plotted data (D-01); the R(T)-only recipe is untested and overpredicts near Tc on the lines tried here.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; paper: Fig. 5; paper: Fig. 7; paper: Sec. 2.3
- **Would settle it:** Recompute Fig. 7 with R(T) Tc and R.
- **Summary:** The fit’s Tc do not come from R(T); using R(T) values overpredicts I_C about threefold or more near Tc on two lines.

### D-04: Exp. 1 against the fit

**Check.** The 40 squares, read from the vector figure, average 0.96 times Eq. (1) (geometric mean 0.88, median 0.98), with 90 % within a factor of 1.9. Against the drawn line (D-08) the mean is 1.07. Neither gives 0.75 or 84 %. The paper may have averaged a different point list, which it does not give.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7
- **Would settle it:** The list of points and ratios.
- **Summary:** The plotted Exp. 1 points average about 0.9 to 1.0 times the fit, not 0.75.

### D-05: Geometry cancels

**Check.** I_C R = (J_C A)(ρ l / A) = J_C ρ l. Valid for a uniform cross section with current-independent R.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 3.6
- **Summary:** Follows from I_C = J_C A and R = ρ l / A for a uniform line.

### D-06: Variation of the material factor

**Claim (verbatim).** "With the TC and ρeff of the Experiment 1 lines, TC^3/2 ρeff^1/2 varies by a factor of 1.8 between the lowest and highest fluence, within the scatter of the fit." (Sec. 3.6)

**Internal evidence.** Tc^1.5 ρ^0.5 with (8.8, 100), (8.6, 160), (5.65, 410), (3.8, 590): 261, 319, 272, 180. Lowest to highest fluence: 261/180 = 1.45; maximum to minimum: 319/180 = 1.77. The conclusion drawn is unaffected.

**Literature.** Dirty-limit scaling J_d ∝ Tc^1.5 ρ^-0.5 rederived at fixed density of states.

**Alternatives.** None.

**Standard practice.** P-13.

**Strongest reading.** The factor varies by at most 1.8.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.3
- **Would settle it:** Reword.
- **Summary:** 1.8 is the spread over all four fluences; between lowest and highest it is about 1.5.

### D-07: Exponent and depairing

**Claim (verbatim).** "The exponent of 1.39 is close to the Ginzburg-Landau depairing value of 3/2 near TC, which supports this picture." (Sec. 3.6)

**Internal evidence.** The fit spans T/Tc 0.5–0.98, not only near Tc; n depends on how Tc was chosen, and the line drawn in Fig. 7 has n ≈ 1.62, not 1.39 (D-08).

**Literature.** None.

**Alternatives.** Weak-link or vortex-flow limited currents give power laws of similar exponent over a limited range; hysteretic switching from self-heating (Sec. 3.4) also shapes I_C.

**Standard practice.** Compare models with fixed independent Tc (P-6, P-8).

**Strongest reading.** The exponent is near 1.5.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.6
- **Would settle it:** Fits with independent Tc and alternative forms.
- **Summary:** The exponent has no uncertainty, is fitted far from Tc with an I-V-derived Tc, and does not single out depairing.

### D-08: Stated fit constants

**Claim (verbatim).** "The fit gives V0 = 6.0 mV and n = 1.39" (Sec. 3.6)

**Internal evidence.** The solid line in Fig. 7, captioned as this fit, was read from the vector drawing. It is a power law with V0 = 9.1 mV and n = 1.62. At T/Tc = 0.5 it gives 3.0 mV against 2.3 mV from the stated constants; near 0.95 it lies about 25 % below. The gray band, described as a factor of 1.9, spans about 1.35 either side of the line.

**Literature.** None.

**Alternatives.** The figure and the text may come from different versions of the fit; the paper's data do not say which is right.

**Standard practice.** Figure and text report the same fit (P-14).

**Strongest reading.** A power law of exponent 1.4–1.6 describes the plotted points; the two versions differ by less than 1.4 times over T/Tc 0.3–0.9.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7; paper: Sec. 3.6
- **Would settle it:** The fitted points and a corrected figure or equation.
- **Summary:** The line drawn in Fig. 7 has V0 ≈ 9.1 mV and n ≈ 1.62, and its band is about 1.35, not 1.9.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
