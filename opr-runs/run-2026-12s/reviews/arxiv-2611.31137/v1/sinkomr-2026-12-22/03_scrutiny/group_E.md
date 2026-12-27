# Phase 3: Group E

### E-01: 40% fall of R0

**Check.** 0.02 K isotherm: 12.45 to 7.15 mOhm, -43%; still falling between 10 and 18 T. Only two measured fields above 8 T.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Directly measured; 'almost 40%' slightly understates it.

### E-02: what Fig. 3b plots

**Claim (verbatim).** "In Fig. 3(b), we plot R0 (H), as obtained from Fig. 2(b), in function of µ0 H." (p6)

**Internal evidence.** Fig. 3b gives R/R0 = 0.962, 0.902, 0.845 at 1, 2, 3 T. Fig. 2b and the 0.02 K isotherm of Fig. S5 give 0.944, 0.877, 0.833; Fig. 3c uses R0(1 T) = 11.76 mOhm (ratio 0.945). Vector positions show that Fig. 3b matches the 0.82 K isotherm (rms 0.0025) and not the 0.02 K one (rms 0.012). Fig. 3b also has points at 12 and 14 T; neither Fig. 2b nor S5 has data there. They lie close to a straight line between 10 and 18 T.

**Literature.** Not applicable.

**Alternatives.** Plotting a finite-temperature isotherm, or interpolating, would explain what is seen; the paper states neither.

**Standard practice.** P-6, P-12.

**Strongest reading.** Fig. 3b is close to R0(H) from 8 T up (Fig. S5), and Fig. 3c uses low-temperature values. A refit on the 0.02 K data up to 8 T gives a field unit of 2.3 T (H* about 4.8 T) and still a faster fall above 8 T, so the paper's comparisons keep their direction.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2b, 3b, 3c, S5
- **Would settle it:** Replot Fig. 3b from the lowest-temperature data, showing only measured fields, and refit.
- **Summary:** The plotted 'R0' matches the 0.82 K data and includes fields not shown as measured.

### E-03: decrease impossible in a Kondo lattice

**Check.** Asserted without reference. A lattice with strong intersite fluctuations or partial coherence, as this paper argues for its zero-field state, is not the ideal coherent lattice the argument assumes (P-8).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p6
- **Would settle it:** A lattice calculation with disorder and intersite correlations.
- **Summary:** True for an ideal coherent lattice; this system is not shown to be one.

### E-04: faster fall above 8 T

**Claim (verbatim).** "above 8 T the experimental R0 (H) value decreases much faster than the theoretical prediction" (p6)

**Internal evidence.** Under r_inf = 0.61, H* = 4.3 T the 18 T theory point is 0.664 and the datum 0.573. Above 8 T there are two measured fields (10, 18 T). The theory is shown at five nonzero fields. The fit used only fields up to 8 T.

**Literature.** [31] reports that a dilute CexLa1-xAl2 alloy, a single-ion system, also shows a stronger suppression at large fields than NRG and Bethe-ansatz theory [C-001].

**Alternatives.** A free refit by the review over all measured fields (0.02 K data, exact T = 0 single-ion curve) gives rms 0.018 and a largest residual 0.032 (r_inf = 0.53, field unit 3.0 T), with a systematic S-shaped pattern. Higher CEF levels, field-dependent hybridization and ordinary magnetoresistance are not discussed.

**Standard practice.** P-13, P-19.

**Strongest reading.** A single-ion curve plus constant leaves systematic residuals of a few percent over 0-18 T; with parameters fixed from low field the 18 T misfit is 0.09.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; C-001
- **Would settle it:** A global fit over all measured fields with residuals, from the lowest-temperature data.
- **Summary:** The mismatch is real but smaller under a global fit and also seen in a dilute system.

### E-05: two field scales, two mechanisms

**Claim (verbatim).** "The much larger field scale for the suppression of the residual resistivity … indicates that the field dependence of these two quantities cannot be fully accounted for by a single, identical mechanism." (p6)

**Internal evidence.** H*_gamma = 2.25 T against H*_r = 4.3 T, both obtained by fitting the same function, A_up(H) proportional to the T = 0 resistivity: once to gamma, once to R0.

**Literature.** In the single-impurity model gamma and the residual resistivity are different functions of field: gamma follows dM/dH [C-002] and resistivity follows cos^2(pi M) [C-001].

**Alternatives.** Refit by the review with the right functions: field unit 2.2 T for gamma, 2.3 T for R0 up to 8 T and 3.0 T for R0 up to 18 T (each with a constant term). The ratio is 1.06 to 1.36, not about 2, and depends on the constant term.

**Standard practice.** P-19, P-20: one model, its own observables, one scale definition. No uncertainties on either scale.

**Strongest reading.** The two fields' dependences are not fitted by one scale exactly; a difference of up to about 1.4 remains, within what model assumptions can absorb.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** C-002; C-001; paper: Fig. 3
- **Would settle it:** A joint fit of gamma(H) and R0(H) with the exact single-ion functions and one field scale, with uncertainties.
- **Summary:** The factor of two comes from comparing gamma with the wrong theoretical function.

### E-06: log relation between R0 and gamma

**Check.** Refit: R0 = 10.77 + 1.66 ln(gamma) mOhm holds for 1-8 T (R^2 = 0.998). At 0 T (gamma = 2.2) it gives 12.08 mOhm against 12.45 measured, about eight times the rms residual. The text states the range 0-8 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c, Fig. 2b
- **Would settle it:** State the range as 1-8 T and show the 0 T point.
- **Summary:** An empirical relation from 1 to 8 T; it fails at zero field.

### E-07: log relation as a second mechanism

**Check.** The paper words this cautiously ('might be taken as evidence') and neither the abstract nor the summary (pp. 1, 8) rests on it. The expectation of direct proportionality assumes gamma and residual resistivity measure the same spectral density. In the single-ion model they are different functions of field (D-02), so a nonlinear relation is expected; the review's exact curves give a curved, not exactly logarithmic, relation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** C-002; C-001
- **Would settle it:** Compare the data with the single-ion parametric curve of R0 against gamma.
- **Summary:** A nonlinear relation between these two quantities is expected within one Kondo ion.

### E-08: TK = 2.5 K from scaling

**Check.** a/b = 0.39/0.155 = 2.5 K recomputes. The K_i values come from forcing the isotherms to meet at one ordinate although the paper says they do not collapse; no uncertainty is given (P-16).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p7, Fig. 4
- **Would settle it:** K_i obtained at other matching ordinates, with uncertainties.
- **Summary:** An empirical scale that depends on the chosen matching point.

### E-09: high-T Kondo, low-T second mechanism

**Claim (verbatim).** "the high temperature curve is dominated by the single-impurity Kondo effect … while an additional mechanism is active at low T ." (p7)

**Internal evidence.** A curve 0.43 rho_S + 0.57 with a fitted field scale follows the 4 K isotherm; low-temperature isotherms lie off it after scaling (Fig. 4).

**Literature.** The cited curve is described in its title as a ground-state solution [C-011, not opened], so it applies to the lowest temperature, not 4 K. Single-impurity theory gives different field dependences at different T/TK [C-001, Fig. 4a].

**Alternatives.** Finite-temperature single-ion behaviour (T/TK from near 0 to about 0.6 here) explains a change of shape; intersite correlations would too.

**Standard practice.** P-8, P-19.

**Strongest reading.** The isotherms change shape with temperature.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-001; paper: Fig. 4
- **Would settle it:** Compare each isotherm with finite-temperature NRG curves at its T/TK.
- **Summary:** Change of shape with temperature is expected from one Kondo ion.

### E-10: resistivity field scale much larger

**Check.** The 6.9 T (Schlottmann parametrization), 4.3 T (Costi, half-width TK) and 2.25 T (spectral density fitted to gamma) scales use different definitions or observables. The moment from b (0.544 mu_B) conflicts with the paper's 0.8 mu_B (M(H)) and 1.04 mu_B (T_max).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-02, E-09
- **Basis:** paper: pp. 6-7; C-001
- **Would settle it:** One field-scale definition applied to all three fits.
- **Summary:** The numbers compared are not the same quantity.

### E-11: two distinct mechanisms from failed scaling

**Check.** The scaling form f(H/(TK+T)) is an approximation: single-impurity magnetoresistivity calculated by NRG has a temperature-dependent shape [C-001]. Failure of it does not show a second mechanism (P-8, P-9).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-09, E-10
- **Basis:** C-001; paper: Fig. 4
- **Would settle it:** Finite-temperature single-ion curves as the null model.
- **Summary:** The scaling test cannot tell one mechanism from two.

## Group E summary

- Verdicts: 1 Supported, 4 Partially Supported, 5 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-05, E-11
- Registry changes made in this phase: none
