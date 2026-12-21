# Phase 3: Group A, sample, magnetism and thermodynamics

Figures re-read for this group: Fig. 1(a)-(d) and inset, Fig. S1. Quantities recomputed from the figures are in `07_verification.md`, section 2.

### A-01: composition close to nominal

**Check.** The quoted ratios sum to 100 and deviate from 1:1:1 by -2.0 (Dy), +1.7 (Pt) and +0.4 (Sb) atomic percent (my arithmetic from 31.3:35:33.7 against 33.33 each; -2.03, +1.67 and +0.37 before rounding). That is ordinary energy-dispersive x-ray agreement, so the loose statement "close to the nominal stoichiometry" holds. No uncertainty or number of spots is given and Fig. S1(c) shows only the spectrum, so it cannot fix the stoichiometry at the level that matters for carrier densities near 10^18 cm^-3 (about 7 x 10^-5 per formula unit, using a lattice parameter near 6.5 angstrom that is my estimate for this family); the claim does not assert that (P-3, P-5).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-02: antiferromagnet ordering at 2.2 K

**Claim (verbatim).** "single-crystalline DyPtSb, a half-Heusler antiferromagnet that orders at 2.2 K" (Abstract; Sec. III.A)

**Internal evidence.** Fig. 1(a): at 5 mT chi(T) has a broad maximum near 2.3 K and falls by about 2% to the lowest point at 2.0 K; the arrow at 2.2 K sits just below the maximum. Fig. 1(d) inset: a lambda-shaped heat-capacity peak of about 12.5 J mol^-1 K^-1 near 2.0 K that broadens and weakens with field, giving a hump at 3 T and no peak at 5 T. Fig. 1(b): theta_P is negative. Fig. 1(c) inset: a weak maximum of dM/dB at 0.8 T. The ordering temperature read from chi (2.2 to 2.3 K) and from C (about 2.0 K) differs by 0.2 to 0.3 K. No raw-data table, no derivative criterion for T_N.

**Literature.** No reference is cited for the transition itself.

**Alternatives.** A minority magnetic phase would not give a field-suppressed lambda peak of this size, and a spin glass would show frequency dependence and a rounded C anomaly; nothing in the paper excludes either by measurement, but the evidence does not suggest them. The kind of order (antiferromagnetic against another non-ferromagnetic order) is inferred from the chi cusp, the negative theta_P and the metamagnetic feature, not from diffraction.

**Standard practice.** Susceptibility plus heat capacity with field dependence is the usual demonstration of an ordering temperature (P-6, P-13). A magnetic structure would need neutron diffraction, which the claim does not require.

**Strongest reading.** The claim as written: a bulk magnetic transition near 2.2 K, with antiferromagnetic exchange, whose detailed structure is not determined.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-03: Curie-Weiss parameters

**Claim (verbatim).** "yielding an effective magnetic moment µeff = 10.41 µB and a Curie-Weiss temperature θP = −14 K" (Sec. III.A, Fig. 1(b))

**Internal evidence.** The red line in Fig. 1(b) runs from about 1.0 mol Oe emu^-1 at 0 K to about 26.7 at 300 K. Its slope is 0.0856 mol Oe emu^-1 K^-1 for fit windows of 50-300, 100-300 and 150-300 K alike, which gives C = 11.7 emu K mol^-1, mu_eff = (8C)^(1/2) = 9.67 mu_B and theta of about -12 K. The data lie on this line (about 26.7 at 300 K and 9.6 at 100 K). The quoted 10.41 mu_B and -14 K would give C = 13.55, chi^-1(300 K) = 23.2 and chi^-1(100 K) = 8.4, so the plotted data sit 15% above the quoted law at both ends, about ten times the reading error of the axis. An additive temperature-independent term cannot reconcile the two (the required differences, about 0.006 at 300 K and 0.015 emu mol^-1 Oe^-1 at 100 K, are not equal). No uncertainty, fit window beyond "100-300 K" or molar-mass information is given.

**Literature.** None cited for this fit.

**Alternatives.** The quoted values may come from a different data set or normalization than the plotted one. The paper does not say, so within the paper nothing excludes the inconsistency.

**Standard practice.** Quote the fit window, uncertainty and any constant term (P-3, P-16, P-17); here the figure and the numbers disagree.

**Strongest reading.** The plotted data follow a Curie-Weiss law over 100-300 K with theta of about -12 K and mu_eff of about 9.7 mu_B per formula unit (my digitization of the figure); the quoted 10.41 mu_B and -14 K are not reproduced from it.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b), Sec. III.A
- **Would settle it:** The raw chi(T) file with the fit output, window and any constant term.

### A-04: moment smaller than the free-ion value, CEF influence

**Claim (verbatim).** "This value is considerably smaller than 10.48 µB free-ion moment of Dy3+, indicating a strong influence of CEF on the magnetic ground state." (Sec. III.A, Fig. 1(c))

**Internal evidence.** Fig. 1(c): M at 2 K reaches about 5.7 mu_B at 7 T and is still rising (about 0.2 mu_B per tesla between 6 and 7 T; my pixel reading of the figure), against "gradually approaches saturation, reaching approximately 6 µB in 7 T" in the text. The comparison is made with 10.48 mu_B, which is an effective paramagnetic moment; for Dy3+ (g_J = 4/3, J = 15/2) that is g_J[J(J+1)]^(1/2) = 10.65 mu_B, while the saturation moment is g_J J = 10 mu_B. Against 10 mu_B, M(7 T) is about 57%. No crystal-field model is fitted.

**Literature.** None cited.

**Alternatives.** Crystal field is the usual cause of a reduced, slowly saturating moment in a J = 15/2 ion. Antiferromagnetic exchange (theta_P near -12 to -14 K, a metamagnetic feature at 0.8 T) and measurement along one cubic axis only also lower M at 7 T and 2 K. The paper has no magnetization along other axes and no level scheme to separate them.

**Standard practice.** A crystal-field statement is normally backed by a fit of chi, C and M (P-6, P-7); optional for a hedged inference, but the like-for-like comparison is needed (P-16).

**Strongest reading.** M(7 T, 2 K) is about 5.7 mu_B, well below the 10 mu_B saturation moment of free Dy3+, which is consistent with a crystal-field-reduced moment together with exchange; a strong crystal-field influence is plausible but not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** A joint crystal-field fit to chi(T), C(T) and M(B) along three axes, or an inelastic neutron spectrum.

### A-05: Schottky anomaly near 8 K

**Check.** The broad contribution of 5 to 6 J mol^-1 K^-1 between about 4 and 15 K in Fig. 1(d) is far above a lattice term (below 1 J mol^-1 K^-1 at 8 K for any Debye temperature above about 150 K, my estimate; none is given), and a crystal-field Schottky anomaly is the ordinary explanation for a 4f ion in a cubic site. The claim is hedged ("can be attributed"). Subtracting a non-magnetic reference and checking the entropy, as done for HoPdBi [C-011], would turn it into a demonstration; here that is optional (P-6, P-7).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-06: antiferromagnetic state suppressed above about 3 T

**Check.** In the Fig. 1(d) inset the peak drops from about 12.5 J mol^-1 K^-1 (0 T) to a broad hump of about 6 at 3 T and is gone at 5 T; the peak position moves only from about 2.0 K (0 and 1 T) to about 1.8-1.9 K (2 T). "Above approximately 3 T" is a fair reading of an anomaly that is broadened at 3 T and absent at 5 T, with only four non-zero fields. It also shows that at 2 K the sample is outside the antiferromagnetic state for fields of about 2 T and above, which matters for D-03 and G-01 (P-17, P-20).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-06 (B-04, D-05, G-01), A-02 (G-03)
- Registry changes made in this phase: none
