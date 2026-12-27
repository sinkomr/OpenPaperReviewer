# Group D: Bose-Einstein analysis

### D-01: The two-oscillator model reproduces Eg(T)

**Check.** Table I parameters evaluated by this review (E0 = 1256.0, A1 = 35.6, A2 = −2.98 meV, E1 = 8.93, E2 = 1.24 meV): Eg(6 K) = 1272.0 meV; minimum 1268.3 meV at 41 K; Eg(100 K) = 1272.6; Eg(150 K) = 1278.5; Eg(200 K) = 1284.8; Eg(250 K) = 1291.3; Eg(300 K) = 1297.9 meV. Against the readings of Fig. 3 (1272.6, 1279.4, 1284.0, 1291.0, 1298.3 meV, ± 0.5 meV) the differences are 0.0 to 0.9 meV, and the low-T cluster scatters by ≈ 1 meV around the curve. The high-T slope of the model, Σ A_i kB/E_i = 0.344 − 0.207 = 0.136 meV/K, agrees with the measured ≈ 0.13 meV/K (150-300 K). No residuals, χ² or fit uncertainties are given, and five parameters describe ≈ 18 points; reproducing a curve with one minimum and a linear rise needs at least four parameters, so agreement is expected for this functional form and is not by itself a strong test (P-28).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Table I parameters reproduce the points of Fig. 3 within ≈ 1 meV; five parameters fit ≈ 18 points.

### D-02: Values of E1 and E2 and their amplitudes

**Claim (verbatim).** "The fitting yields A1 = 35.6 meV and A2 = −3.0 meV, together with two effective phonon energies, E1 = 8.9 meV and E2 = 1.2 meV" (Sec. III B, p. 5; the abstract says "two characteristic phonon energies of approximately 8.9 meV and 1.2 meV")

**Internal evidence.** Table I gives three digits and no uncertainty or correlation (P-3, P-28). The two terms nearly cancel: at 300 K the i = 1 term is +104 meV and the i = 2 term −62 meV (recomputed, zero-point included), net +41 meV; A1/E1 ≈ 4. Coverage is thin where E1 is set: no points between ≈ 50 and 100 K, and above 100 K the curve is nearly linear, so E1 rests on the curvature at 40-150 K with three or four points.

To see how well the parameters are constrained, I fitted noise-free model data at 19 temperatures mimicking Fig. 3 (6-50 K in 14 points, then 100-300 K every 50 K) with an assumed σ = 1 meV and amplitudes free (calculation; the grid and σ are assumptions, and real scatter or an unmodelled component can only widen the ranges). Profile Δχ² < 1, with the signs held at A1 > 0 and A2 < 0 (recomputed in Phase 7): with E2 free, E1 = 4.4-11.6 meV (σ = 0.5 meV: 5.1-10.3); with E2 held at 1.24 meV, E1 = 7.0-11.3 meV; E2 is unbounded below and reaches ≈ 6 meV, with A2 from about −1 meV (E2 = 0.5 meV) to −8 to −24 meV (3 meV) to below −200 meV (6 meV, where the two terms cancel) at equal fit quality. The signs (A1 > 0, A2 < 0) are required by the shape; E1 ≈ 9 meV is a best fit within ≈ 4-12 meV; E2 is not determined. D-05 says so; the abstract states "1.2 meV" as a characteristic phonon energy.

**Literature.** C-004 fits "two Bose-Einstein oscillators with weights of opposite sign"; C-003 uses the same form. Both use it phenomenologically and test the assignment (isotope substitution; DOS correlation).

**Alternatives.** Another functional form (a Varshni term plus one BE term, or a band-tail model, C-002) also gives a dip and a rise; none is tried.

**Standard practice.** BE parameters with uncertainties and correlations, and a showing that the data constrain the energies, before a DOS comparison (P-28).

**Strongest reading.** Within the BE form the data need a positive and a negative term; the positive term's effective energy is ≈ 9 meV (≈ 4-12 meV at the stated noise); the negative term's is below ≈ 6 meV and not determined.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I, Fig. 3, p. 5; C-004
- **Would settle it:** The fit covariance, a Δχ² profile in E1 and E2, and points between 50 and 100 K.
- **Summary:** E1 is loosely set (≈ 4-12 meV) and E2 not at all (≲ 6 meV) by Fig. 3-like data.

### D-03: A single term cannot give a dip

**Check.** Eq. (2) with one term is A[1/(exp(E/kBT) − 1) + 1/2], and d/dT of 1/(exp(E/kBT) − 1) is positive for all T > 0, so one term is monotonic for either sign of A. A nonmonotonic curve from a sum of such terms needs at least two terms with opposite signs. The statement is correct as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The bracket in Eq. (2) rises monotonically, so one term is monotonic.

### D-04: The non-monotonic behaviour is a competition between two terms

**Claim (verbatim).** "This indicates that the nonmonotonic behavior arises from the competition between two contributions with opposite signs, namely those associated with A1 and A2" (Sec. III B, p. 5)

**Internal evidence.** D-03 shows that within a sum of BE terms two terms with opposite signs are needed. It does not show that the physical mechanism is two electron-phonon contributions: any non-monotonic curve is fitted by two terms of opposite sign, and a localization-induced shift (C-001) can be written the same way. The cited precedents (C-003, C-004) describe opposite-sign BE terms for gaps whose non-monotonic or anomalous dependence is established by other evidence in those papers (isotope shifts; many samples and ab initio phonons).

**Strongest reading.** In a BE-sum description, opposite signs are needed to reproduce this curve.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III B, p. 5; C-003; C-004
- **Would settle it:** An isotope-substitution or e-ph calculation test of the sign and size of each term (see F-02).
- **Summary:** Opposite signs follow from the BE form; that they are two electron-phonon contributions is not shown.

### D-05: E2 is an effective scale

**Check.** The statement is correct: for T above ≈ E2/kB = 14 K the i = 2 term is nearly linear (slope A2 kB/E2 = −0.21 meV/K), so it carries little information on E2. The profile calculation in D-02 confirms that E2 ranges from near 0 to ≈ 6 meV at Δχ² < 1. The paper states it and then uses "1.2 meV" in the abstract and Table I (E-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The authors' caution that E2 is not a precisely determined energy is borne out.

### D-06: E_eff differing from E1, E2 is "consistent" with electron-phonon interactions

**Claim (verbatim).** "this difference is consistent with the interpretation of the band-gap variation in terms of electron–phonon interactions." (Appendix A2, p. 8)

**Internal evidence.** The Appendix fits a different quantity (volume) with its own effective energy, E_eff = 20.1 meV, and finds it differs from E1 = 8.9 and E2 = 1.2 meV. The statement says the difference is "consistent with" the interpretation; but any value of E_eff would be consistent, including E_eff = E1, which the paper does not say would contradict the interpretation. The text does not say what result would count against it. The Grüneisen-weighted mean energy that controls thermal expansion and the coupling-weighted energies of the gap differ by construction.

**Strongest reading.** The Appendix shows that the volume and gap analyses use different effective energies, as expected for different weightings; it does not test the electron-phonon interpretation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Appendix A2, p. 8
- **Would settle it:** State the prediction (for example E_eff from DOS weighted by mode Grüneisen parameters) and compare it with the fit.
- **Summary:** An unequal E_eff would be "consistent" for any value, so the statement does not test anything.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-05 (E-04, E-05, F-02, F-04)
- Registry changes made in this phase: none
