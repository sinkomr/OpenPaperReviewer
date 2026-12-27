# Group F: Upper critical field and coherence length

### F-01: Field suppresses and broadens the transition

**Check.** Fig. 4a shows about 20 R(T) curves from 0.25 T to 5 T moving to lower temperature and broadening, with the lowest-field curves reaching about zero at the 1.8 K floor and the 5 T curve still at about 0.4 of R(4.5 K) there. The statement matches the figure. The sample is not identified (R, N2 flow, Tc criterion).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 4a shows the suppression and broadening directly.

### F-02: Curvature expected for a dirty-limit type-II superconductor

**Check.** The text here says the Hc2(T) curvature is that "expected for a dirty-limit type-II superconductor" and, on p. 4, that WHH is "consistent with dirty-limit orbital pair breaking"; the abstract and conclusion say the data "depart from" WHH and are "not well described" by it (F-04). The two statements disagree. The size of Hc2 (about 5 T at 2 K) does identify a type-II film.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3 against Abstract and p. 4
- **Summary:** the type-II identity is clear; the claim that the curvature is dirty-limit conflicts with the paper's own conclusion about WHH.

### F-03: Parabola is the poorest fit; the films do not follow type-I scaling

**Check.** Eq. 1 is described as the thermodynamic critical field of a type-I superconductor and the Gorter-Casimir interpolation [24], [25] (records match; not opened for this point). It is not a prediction for Hc2 of a type-II superconductor, so its failure says little. That the films are not type-I follows at once from Hc2 of about 5 T. The quoted R^2 of 0.968 cannot be checked: the data points and fit parameters are not tabulated, and no uncertainties are given. In Fig. 4b the dotted "BCS" curve lies on the data above about 2.2 K and departs from it only at the lowest 2 to 3 points.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; p. 3 (Eq. 1)
- **Would settle it:** the Hc2 data in a table with uncertainties.
- **Summary:** the parabola fits worst, but a thermodynamic Hc form is not a type-II Hc2 prediction.

### F-04: Not well described by the BCS model nor by WHH

**Claim (verbatim).** "Magnetotransport measurements are not well described by the standard BCS model nor the dirty type-II Werthamer–Helfand–Hohenberg model." (Abstract; p. 4; Fig. 4b)

**Internal evidence.** Fig. 4b has about 18 Hc2 points from 2.0 K (about 50 kOe) to Tc of about 3.05 K, so T/Tc of 0.65 to 1. Above about 2.2 K the WHH and "BCS" curves lie on the points to within the plot's resolution (a few kOe); they separate from the data only over the last 2 or 3 points near 2.0 to 2.2 K. The quoted R^2 are 0.968 (parabola), 0.983 (WHH) and 0.999 (free exponent); with about 18 points this is a residual of about 2 kOe for WHH and about 0.5 kOe for the power law (my estimate from R^2 and the plotted range), with no uncertainties on Hc2 and no model-selection criterion that charges the power law its extra free parameter (Eq. 3 has three; Eq. 2 has Tc and the slope). The "BCS" curve is the Gorter-Casimir parabola, not a BCS Hc2 prediction; the BCS-based dirty-limit theory is WHH itself, so the two are not independent tests. Eq. 2 is the orbital-only form. WHH III [26], abstract opened, extends it to Pauli spin paramagnetism and spin-orbit scattering [C-012]. The paper's WHH does not include them although the free-exponent value 6.4 T exceeds the weak-coupling Pauli estimate for Tc of 3.05 K, about 5.6 T (coefficient 1.84 Tc in T/K, as given in an open paper [C-028]; the abstract of Clogston [C-018] confirms the limiting criterion). A flattened low-temperature Hc2 is what spin-limiting gives, and that family was not tested. The Hc2 criterion is the midpoint of a broad transition (Fig. 4a), so the quantity is not a thermodynamic Hc2.

**Literature.** WHH II [27] and III [26]: abstracts opened [C-013], [C-012]. The authors' earlier TiN paper [4], full text, takes Hc2(0) from the WHH slope relation [C-004].

**Alternatives.** WHH with spin and spin-orbit terms; a weakly Pauli-limited orbital curve; inhomogeneity (granular films); multiband behaviour.

**Standard practice.** Fit the models that apply (with spin and spin-orbit terms) with uncertainties and a criterion that counts parameters; extend the data to lower T (P-28 to P-30).

**Strongest reading.** Over 2.0 to 3.05 K, a three-parameter power law gives a smaller residual than the orbital-only WHH curve and a parabola; the data do not exclude the WHH family with spin terms, and the "BCS" curve is not a BCS prediction.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; p. 4; C-012; C-018; C-028
- **Would settle it:** Hc2(T) down to 0.1 K from the dilution refrigerator the paper mentions, fitted with WHH including spin and spin-orbit terms.
- **Summary:** the power law fits slightly better than orbital WHH over 0.65 to 1.0 Tc; that the WHH family fails is not shown.

### F-05: Free-exponent fit with n of 3.47 and Hc2(0) of 6.4 T

**Claim (verbatim).** "The phase boundary is instead captured by a free-exponent power law, µ0 Hc2 (T ) = µ0 Hc2 (0) [1 − (T /Tc )n ] with n ≈ 3.47,and extrapolates to µ0 Hc2 (0) ≈ 6.4 T." (Abstract; p. 4; Fig. 4b)

**Internal evidence.** The curve passes through the data (Fig. 4b) and gives Hc2 of 5.0 T at 2.0 K, as I recompute from the stated parameters with Tc of 3.1 K, agreeing with the plotted point at 2.0 K (about 50 kOe). The paper itself states that "none of them is anchored near T = 0" and that the three extrapolations are 6.4, 10.9 and 13.0 T, a factor of 2 apart. So 6.4 T is a model-dependent extrapolation from T/Tc of 0.65 and above. The paper discloses this model dependence in the text and the Fig. 4 caption, but the abstract and the conclusion quote 6.4 T (and 7 nm, F-07) without it, so the rule that caps a limitation the paper itself states at Minor does not apply. Neither n nor Hc2(0) has an uncertainty; they are strongly correlated for a fit this far from T = 0. Whether Tc is fitted or fixed is not stated. A power law with n of 3.47 has no theory behind it; the value is above the weak-coupling Pauli estimate of about 5.6 T (1.84 Tc, [C-028]). The fields used reached 9.8 T and some films were measured to 100 mK (pp. 2, 4), so Hc2 at 0.1 to 1.8 K could have been measured directly; it is not shown.

**Literature.** The paper's cited value for a different ZrN film, [8], is Hc2 of 6.40 T with Tc up to 7.32 K [C-001]; this agreement in Hc2 is not noted by the paper.

**Alternatives.** Pauli limiting; inhomogeneity; the Hc2 criterion.

**Standard practice.** Report fit parameters with uncertainties; measure Hc2 at low T directly where the cryostat allows (P-3, P-4, P-28).

**Strongest reading.** From 2.0 to 3.05 K Hc2(T) is reproduced by 1 - (T/Tc)^n with n of about 3.5 and extrapolated Hc2(0) of about 6.4 T, with this value depending on the form chosen (6.4 to 13 T across three forms) and no uncertainty.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** F-04
- **Basis:** paper: Fig. 4b; p. 4 ("none of them is anchored near T = 0"); C-028
- **Would settle it:** Hc2 measured at 0.1 to 1.8 K, with fit uncertainties.
- **Summary:** the power law describes 2.0 to 3.05 K; the 6.4 T extrapolation rests on the form and has no uncertainty.

### F-06: Repeat measurements to 9.8 T

**Check.** Not shown: no figure, table or fit parameters. Asserted.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** the 9.8 T data and the fits.
- **Summary:** asserted, with no data shown.

### F-07: Coherence length of 7 nm

**Check.** xi(0) = [Phi0 / (2 pi mu0 Hc2(0))]^(1/2) gives 7.2, 5.5 and 5.0 nm for Hc2(0) of 6.4, 10.9 and 13.0 T (my recomputation), agreeing with the paper's 7, 5.5 and 5.0 nm. The abstract's "extracted coherence length of 7 nm" quotes the value from the one form the data do not constrain (F-05) and omits the range; "the films" refers to one unidentified film. Its use in E-03 (xi smaller than 21 to 34 nm columns) holds for all three values. Phase 7 note: the abstract states this value, so the claim is marked headline and, being Partially Supported, Major (see 07_verification.md).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** F-05
- **Basis:** paper: p. 4 (three values)
- **Would settle it:** direct Hc2(0) and its uncertainty.
- **Summary:** the formula is right; 7 nm is the upper end of a model-dependent 5 to 7 nm.

### F-08: Agreement with 7 nm reported for reactively sputtered ZrN

**Check.** The abstract of [8] gives for ZrN "critical temperatures up to 7.32 K, critical fields of ... 6.40 T, and coherence lengths of ... 7 nm" [C-001], so 7 nm is reported there (abstract only). The ZrN film of [8] has a Tc more than twice that of the Fig. 4 film (3.05 K). The paper does not mention [8]'s Tc, or that its Hc2 is 6.40 T, equal to this paper's extrapolated 6.4 T. In the dirty limit Hc2(0) scales with Tc times the slope, so equal values at 2.4 times different Tc call for different slopes; the agreement is a coincidence of numbers, not a check.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** [8] reports 7 nm; the comparison holds as stated but compares films of different Tc.

## Group F summary

- Verdicts: 2 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-05, F-07 (E-03)
- Registry changes made in this phase: none
