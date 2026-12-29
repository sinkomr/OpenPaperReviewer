# Group B: Spin-wave model and fit

### B-01: Model used to describe the spectrum

**Check.** Figs. 1 and 2 compare data and calculation. The reviewer rebuilt the model from the paper (methods, Topic 1) and obtains the paper's dispersion curves: maxima 3.158 and 3.212 meV against calculated annotations 3.154-3.205 meV.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The model, reimplemented independently, gives the plotted dispersion.

### B-02: High accuracy

**Claim (verbatim).** "We measured the spin-wave spectrum by inelastic neutron scattering and reproduce it with high accuracy by linear spin-wave theory" (p. 1)

**Internal evidence.** Overall the dispersion and intensity pattern are reproduced (Figs. 1, 2). At the half-integer maxima the calculated peak centres (3.154-3.205 meV) lie 0.030-0.047 meV above the measured ones (3.119-3.165 meV), about 7-10 times the quoted fit errors; map (c2) is taken at 3.22 meV against 3.20 meV for the data. At the zone centre the model is 0.106 meV (15%) low at (0 1 0): 0.608 vs 0.714(2) meV (p. 11).

**Literature.** None needed.

**Alternatives.** An energy-scale calibration offset or different integration handling could account for the half-integer offset; neither is discussed.

**Standard practice.** Report a residual measure in energy units for the 151 points (P-9).

**Strongest reading.** The model reproduces the dispersion to roughly 0.03-0.1 meV (0.03-0.05 at the maxima) on a 3 meV band.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2 annotations; SM p. 11
- **Would settle it:** Table of residuals for all 151 points.
- **Summary:** Good overall, but offsets of 30-50 µeV at the maxima and 0.1 meV at the zone centre exceed fit errors.

### B-03: J1-J3 cannot give k = 0

**Check.** The derivation (Eqs. S2-S5) was checked by hand and by a numerical Luttinger-Tisza search: for J1-J3 the minimum is at (1/2 0 -1/2), equivalent to (1/2 0 1/2); with the fitted J1-J5 it is at q = 0.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Analytic and numerical checks agree.

### B-04: Minimal model

**Claim (verbatim).** "it appears to be the minimal model that does so." (p. 4)

**Internal evidence.** The paper shows that J1-J3 fail (B-03). It shows no fit with J1 or J2 set to zero, or with J4 or J5 alone, so minimality among five-coupling subsets is not tested. Exchange-only classical energies keep q = 0 as ground state with J1 = 0 or J2 = 0.

**Literature.** None.

**Alternatives.** A four-coupling model could fit comparably; nothing excludes it. J1 and J2 differ from zero by many times their quoted errors, which is indirect evidence that they are needed.

**Standard practice.** Compare χ² of reduced models (P-6).

**Strongest reading.** Couplings beyond J3 are required; the paper's hedged 'appears' is not tested further.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM S1, S2
- **Would settle it:** χ² for fits with each of J1, J2 removed.
- **Summary:** Only the three-coupling model is excluded; reduced four-coupling fits are not shown.

### B-05: J3 and J4 strongest

**Claim (verbatim).** "The fit yields a well-defined solution in which J3 and J4 are the strongest exchange interactions." (p. 3, Table I)

**Internal evidence.** Table I; the two-fold degeneracy J2↔J3, J4↔J5 is resolved by intensities (B-09).

**Literature.** Liang et al. report that theoretical estimates give J3 strongest and J4 sizable, with the same labels [C-003]. The geometry reconstructed here from the bond lengths puts J4 on the cell translated along a, as Liang et al. describe.

**Alternatives.** The twin solution with J2 and J5 strongest: disfavoured by Fig. S8.

**Standard practice.** Intensity discrimination rests on two wave vectors (P-14); this is enough given a measured ratio of about 2 against a predicted inverted one.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table I, Fig. S8; C-003
- **Summary:** Fit plus intensity test select J3 and J4.

### B-06: Well-defined uncertainties

**Claim (verbatim).** "The fitted interaction parameters have well-defined uncertainties" (p. 4)

**Internal evidence.** Table I gives 2σ bounds of 0.005-0.020 meV. The SM does not say whether the other couplings are re-optimised in the scans of Fig. S6. The reviewer propagated the model along the listed paths (equal weights, assumed sampling): correlation-inclusive errors exceed one-at-a-time errors by factors of 2 (J1) to 5 (J2-J5), and the ratios of the quoted errors (1 : 2.1 : 3.6 : 3.5 : 2.3) follow the correlation-inclusive ones (1 : 2.1 : 3.0 : 2.8 : 2.4), not one-at-a-time (1 : 0.85 : 1.2 : 1.2 : 1.0).

**Literature.** None.

**Alternatives.** One-at-a-time errors would be underestimates; the ratio test argues the quoted ones are not of that kind.

**Standard practice.** Say that the other parameters are re-fitted, and give the correlation matrix (optional).

**Strongest reading.** Finite, correlation-inclusive statistical errors.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table I, Fig. S6; reviewer calculation (05_methods.md)
- **Summary:** Quoted errors behave like marginal errors, though the procedure is not fully described.

### B-07: Agreement with spin-dimer analysis

**Check.** The primary source [15] was not opened (C-008). Liang et al., citing it, report J3 strongest and J4 sizable [C-003], which agrees with Table I.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-003
- **Summary:** Agrees with the secondary account of the cited analysis.

### B-08: Twin degeneracy is exact

**Claim (verbatim).** "interchanging the exchange parameters J2 ↔ J3 and J4 ↔ J5 (applied together) yields exactly the same dispersion as the original parameter set." (SM S2)

**Internal evidence.** For exchange only, the two parameter sets give identical branch energies (numerically to 1e-14 meV at 300 random q). With the dipole interaction included, as in the paper's model, they differ by up to 8.5 µeV.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** State that exactness holds for the exchange part.

**Strongest reading.** Exact for the Heisenberg part; nearly exact (below 0.01 meV) for the full model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SM S2; reviewer calculation
- **Would settle it:** Quote the maximum difference with dipoles included.
- **Summary:** The dipole term lifts the exact degeneracy by at most 8.5 µeV.

### B-09: Intensities resolve the twin

**Check.** Fig. S8(a) data and curves differ between q1 and q2 by about a factor of 2; panel (b) inverts the order. The text's ratio 2.5 is about 2.1 on the plotted curves (read ±0.2), which does not change the conclusion.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The measured intensity order matches only the Table I set.

## Group B summary

- Verdicts: 6 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
