# Group A: Samples, magnetization and heat capacity

### A-01: Composition

**Check.** Fig. S1(c) shows the EDS spectrum, and the three values sum to 100 at.%. Dy is 2 at.% (about 6% relative) below and Pt 1.7 at.% above ideal; no uncertainty is given, but 2-3 at.% is ordinary EDS precision, so the claim holds at that precision. Phase purity beyond Laue and EDS (no powder or single-crystal XRD refinement) and atomic order are not shown; the Bi-flux growth leaves flux inclusions possible, and related RPtSb work reports disorder-driven transport (C-018). These bear on interpretation, not on this claim.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S1(c)

### A-02: AFM transition at 2.2 K

**Check.** Fig. 1(a) shows a maximum near 2.3 K with the arrow at 2.2 K, and Fig. 1(d) a lambda-type heat-capacity anomaly at the same temperature, two independent thermodynamic probes. The susceptibility is measured down to only 2 K, 0.2 K below TN, so the low-temperature branch is barely sampled. The ordering vector and structure are not determined (no neutron data), but "antiferromagnetic" is the ordinary reading of a susceptibility maximum with negative Curie-Weiss temperature and a bulk heat-capacity anomaly.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(a), Fig. 1(d)

### A-03: Curie-Weiss parameters

**Claim (verbatim).** "The inverse magnetic-susceptibility (χ−1(T)) follows the Curie-Weiss law in the temperature range 100–300 K [Fig. 1(b)], yielding an effective magnetic moment μeff = 10.41 μB and a Curie-Weiss temperature θP = −14 K." (Sec. III.A, p. 2; Fig. 1(b))

**Internal evidence.** Fig. 1(b) is plotted as chi^-1 in emu^-1 mol Oe against T. Reading the red fit line at 100 K (about 10.0) and 300 K (about 26.8), the slope is (26.8 - 10.0)/200 = 0.084 mol Oe emu^-1 K^-1, so C = 1/slope = 11.9 emu K mol^-1 Oe^-1 and mu_eff = sqrt(8C) = 9.75 mu_B; the intercept gives theta_P of about -19 K. Both differ from the stated 10.41 mu_B and -14 K. For 10.41 mu_B, C = 13.55 and chi^-1 at 300 K would be (300+14)/13.55 = 23.2, not 26.8: a 13% difference in chi^-1, well outside the 1-2% reading error of the plot. The figure and the text therefore disagree by about 6-7% in mu_eff. The reading is from a rendered figure, so the confidence is Medium.

**Literature.** None needed.

**Alternatives.** A unit or molar-mass slip in the plotted axis, or a fit range different from the stated one, would explain it; neither is stated. Contributions of crystal-field effects below 100 K do not enter the 100-300 K fit.

**Standard practice.** A fit table (range, C, theta_P, uncertainties) and the data in a repository would settle it (P-3, P-16). The quantity is a supporting detail; no later claim needs mu_eff.

**Strongest reading.** The data follow a Curie-Weiss law over 100-300 K with a negative theta_P of order -15 to -20 K and mu_eff near 10 mu_B; the quoted two-digit values are not reproduced by the plot.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b) against the values in Sec. III.A
- **Would settle it:** The fitted C and theta_P with the underlying chi(T) data, or a re-plot with the molar normalization stated.

### A-04: Moment close to free ion

**Check.** For Dy3+ (J = 15/2, g = 4/3) the effective moment g*sqrt(J(J+1)) is 10.65 mu_B (and the saturation moment gJ is 10 mu_B), so 10.48 mu_B is not the standard free-ion value; it differs by 1.6%. The quoted 10.41 mu_B is within about 2% of 10.65, but the plotted fit (A-03) implies about 9.75 mu_B, 8% below it. The comparison is therefore only as good as A-03 and the quoted free-ion number.

- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Blocked by:** A-03
- **Basis:** paper: Fig. 1(b) and Sec. III.A
- **Would settle it:** State the source of 10.48 and the fitted mu_eff with its uncertainty.

### A-05: Metamagnetic anomaly at 0.8 T

**Check.** The inset of Fig. 1(c) shows a broad maximum in dM/dB at about 0.8 T for 2 K. It is a smooth rounded maximum, not a step, and no hysteresis is shown, so "metamagnetic transition" is the ordinary reading of a broad susceptibility maximum in a low-TN antiferromagnet. The feature matters later: the Hall nonlinearity (C-02) and the MR maximum (B-05) occur at the same field.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c) inset

### A-06: Magnetization at 7 T

**Claim (verbatim).** "the magnetization gradually approaches saturation, reaching approximately 6 μB in 7 T. This value is considerably smaller than 10.48 μB free-ion moment of Dy3+, indicating a strong influence of CEF on the magnetic ground state." (Sec. III.A, p. 2; Fig. 1(c))

**Internal evidence.** Fig. 1(c) gives M(7 T, 2 K) of about 5.7 mu_B, so "approximately 6" is fair. The curve is still rising at 7 T (no plateau), so "approaches saturation" is not shown. The saturation moment for free Dy3+ is gJ = 10 mu_B, not the 10.48 mu_B effective moment used in the comparison (A-04). A value of 60% of gJ at 7 T and 2 K, with B along [001], is ordinary for a Dy compound with a CEF-split ground doublet and an antiferromagnetic exchange that has not been fully overcome, so a CEF contribution is plausible but not separated from incomplete polarization.

**Literature.** No source is cited. The relevant fact for the paper: the AFM-to-spin-polarized crossover that G-01 invokes at about 4 T is not seen as saturation of M up to 7 T.

**Alternatives.** Incomplete polarization of an AFM state, CEF anisotropy along [001], or both.

**Standard practice.** A magnetization measurement along other axes, or an estimate of the CEF scheme, would separate the two (P-12).

**Strongest reading.** M reaches about 6 mu_B at 7 T, about 60% of the free-ion gJ = 10 mu_B, and is not saturated; this is consistent with CEF and incomplete polarization.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c)
- **Would settle it:** M(B) to higher field along [001] and a CEF analysis of the heat capacity.

### A-07: Heat-capacity lambda anomaly

**Check.** Fig. 1(d) shows a sharp peak of about 12 J mol^-1 K^-1 at 2.2 K, and the inset shows it moving and broadening in field. A lambda anomaly of that size is a bulk thermodynamic signature; no entropy integration is shown, which would be a useful but optional check.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(d)

### A-08: Schottky hump

**Check.** The hump is marked in Fig. 1(d). No phonon background (non-magnetic reference such as an isostructural Lu or Y compound) is subtracted and no CEF Schottky fit is made, so the attribution is a plausible reading rather than an analysis. The cited work [6] (C-007, full text) reports the same kind of feature in HoPdBi: "the shoulder of C(T) around 15 K seems to be the Schottky anomaly arising from the splitting of the ground-state multiplet of Ho3+ due to crystalline electric field"; that supports the statement as written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(d); C-007

### A-09: Field suppression of the ordering

**Check.** The inset shows the peak moving down and broadening from 0 to 2 T, and only a broad hump at 3 T and none resolved at 5 T. Only five fields are sampled, so the quoted 3 T is a rough upper bound on where the order disappears; the paper gives about 3 T here and about 4 T elsewhere for the AFM-to-spin-polarized crossover (G-01), which is not the same number.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(d) inset

## Group A summary

- Verdicts: 6 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: 
- Registry changes made in this phase: none
