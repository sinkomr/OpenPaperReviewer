# Phase 3: Group E, Single-crystal anisotropy and magnetoresistance

### E-01: Crystal Curie-Weiss behaviour

**Check.** Fit lines follow the data for both axes. χ0 values are not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Inset is linear up to about 43 K, with χ0 fitted.

### E-02: Moment anisotropy

**Check.** Slopes read from the inset (0.119 and 0.205 ×10^4 mol/emu/K) give C = 8.4 and 4.9×10^-4 emu K/mol and µeff = 0.082 and 0.063 µB. One crystal, no uncertainties.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Inset slopes reproduce 0.082 and 0.063 µB.

### E-03: Weiss temperatures

**Claim (verbatim).** "along with a Weiss temperature of 12 K for field along a-axis and 4 K for field along b-axis" (p.4, Table II)

**Internal evidence.** The paper writes χ = χ0 + C/(T − θ), so 1/χs = (T − θ)/C. The inset lines have positive values at T = 0: reading a ≈1.75 at 2 K and 6.7 at 43 K gives an intercept 1.51 and θ = −12.7 K; b ≈1.3 at 2 K and 9.3 at 41 K gives 0.90 and θ = −4.4 K (reading error about ±1.5 K). A Phase 7 fit to the plotted points gives θ ≈ −11 K (a) and −5 K (b).

**Literature.** In this convention negative θ indicates antiferromagnetic interactions [C-001].

**Alternatives.** A different sign convention would have to be stated and contradicts the paper's own formula.

**Standard practice.** Nothing beyond the items in the registry is needed.

**Strongest reading.** |θ| ≈ 12 K (a) and 4 K (b), with θ negative.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a inset, p.3 formula; C-001
- **Would settle it:** Quote θ with sign and fit range.
- **Summary:** The inset gives θ ≈ −12 K and −4 K: magnitudes right, sign wrong.

### E-04: Easy axis

**Claim (verbatim).** "the a-axis is the magnetic easy axis" (p.4)

**Internal evidence.** With θ negative, χs = C/(T + |θ|). From the inset points and lines, χs at 2 K is about 6×10^-5 (a) and 6.5–7.5×10^-5 emu/mol (b), and the lines cross between about 3 and 7 K. The total measured χ (Fig. 3a main panel) stays slightly larger for a down to 2 K (about 6.3 against 6.0×10^-5). The ordering of the surface term therefore rests on the fitted χ0 and bulk term, which are not reported. The MR was measured at 2 K.

**Literature.** No outside source bears on this verdict.

**Alternatives.** Anisotropic exchange versus anisotropic g-factor are not separated; M(B) along each axis is not shown.

**Standard practice.** Nothing beyond the items in the registry is needed.

**Strongest reading.** a has the larger Curie constant and slightly the larger total χ; which axis has the larger surface susceptibility at 2 K is not established as a.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a inset
- **Would settle it:** M(B) at 2 K along a and b.
- **Summary:** a has the larger Curie constant, but the fitted surface term at 2 K is not larger along a.

### E-05: Ferromagnetic correlations

**Claim (verbatim).** "a magnetocrystalline anisotropy for which the a-axis is the magnetic easy axis with ferromagnetic correlations." (p.4)

**Internal evidence.** See E-03: both intercepts give θ < 0. A Curie-Weiss law with θ = +12 K would also diverge at 12 K, while the data stay smooth to 2 K.

**Literature.** Negative θ means antiferromagnetic interactions in this convention [C-001].

**Alternatives.** θ from a dilute, disordered system can reflect several couplings; none of that yields a ferromagnetic reading here.

**Standard practice.** Nothing beyond the items in the registry is needed.

**Strongest reading.** Net antiferromagnetic (negative θ) correlations, stronger for B∥a.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a inset; C-001
- **Would settle it:** Refit with sign stated.
- **Summary:** The paper's own inverse susceptibility implies antiferromagnetic sign of θ.

### E-06: Current direction

**Check.** B∥a is longitudinal and B∥b transverse for the sketched j∥a, so this matters. The Fig. 3 caption says current along c, which cannot lie in a (001) surface; the text and sketch say a. The companion study [C-005] finds surface MR set by crystal axes on Corbino [110] and [101] faces, and similar patterns on uniaxial (010)/(001) samples. It does not test the (001) face by Corbino geometry.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Ref. 16 reports field-angle dependence tied to crystal axes.

### E-07: MR fit quality

**Check.** Refit: B∥a b = 3.1 /T, a = 0.14, rms 0.017 %; B∥b rms 0.020 %. Table II A1JρF values correspond to MR in percent, not the fractional form of Eq. 2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A refit of digitized points reproduces it (rms 0.02 %).

### E-08: Ratio agreement

**Claim (verbatim).** "the a/b ratio of the Curie-Weiss moment (1.30) and that of the magnetic scattering field scale in the magnetoresistance (1.19) agree to within 10%" (p.5, Table II)

**Internal evidence.** Refit of digitized Fig. 3b: for B∥a the field scale b is 2.7–3.7 /T; for B∥b any b from about 0.8 to 6 /T fits comparably (rms 0.020–0.021 %, noise treated as about 40 independent points). So the a/b ratio can be anywhere from about 0.5 to 4. The interval depends on the fit assumptions (about 1.2–4 /T with 100 independent points; with a free zero offset b for B∥a moves to about 2), and the authors' data may be denser than the plotted markers. At b = 2.8 /T (paper) the b-axis amplitude is small and trades against the positive term.

**Literature.** No outside source bears on this verdict.

**Alternatives.** Fixed or shared parameters in the authors' fit would make 1.19 reflect the constraint; none is stated. Agreement of a moment ratio with a field-scale ratio at one temperature can be chance.

**Standard practice.** Uncertainties and correlations of fit parameters (P-2, P-11).

**Strongest reading.** The two axes differ in negative-MR amplitude (0.134 vs 0.028).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, Table II
- **Would settle it:** Fit uncertainties, and the temperature dependence of b on both axes.
- **Summary:** The b-axis field scale is essentially unconstrained by a curve with no negative MR.

### E-09: Anisotropy agreement

**Claim (verbatim).** "find good agreement between the anisotropy in the surface magnetization and surface magnetotransport." (Abstract)

**Internal evidence.** Negative MR is strong for B∥a and weak for B∥b, and the Curie constant is larger for a. But at the 2 K of the MR, the fitted surface susceptibility is not larger along a (E-04), and the 10 % ratio is not constrained (E-08).

**Literature.** Li et al. [C-004] report, from ARPES as summarised in their Results, that (001) is free of surface states; the paper studies (001) and does not discuss this. That report is for cleaved (001); a rough polished or transport surface may differ. The companion study [C-005] does note it.

**Alternatives.** Two independent anisotropic properties of one crystal can share a sign without a common moment; with two axes the chance of the same ordering is one half.

**Standard practice.** Same surface, same temperature, M(B) and MR on both axes, with a second sample.

**Strongest reading.** Both the crystal Curie tail and the low-field MR are anisotropic in the a-b plane.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Table II
- **Would settle it:** M(B) at 2 K along a and b compared with MR scaled by M².
- **Summary:** Both depend on in-plane field direction; quantitative agreement is not shown.

### E-10: Surface retains bulk anisotropy

**Claim (verbatim).** "find that this surface magnetism retains the anisotropy of the bulk crystal structure" (p.6)

**Internal evidence.** No area dependence is measured on the crystal (one thickness, no regrinding). By my estimate, scaling the fine powder (C = 0.013, V/S = 632.5 nm) to a plate with V/S of 25–50 µm predicts C ≈ (1.6–3.3)×10^-4, against 4.9–8.4×10^-4 measured: 1.5–5 times more, unless the polished crystal is much rougher. Assumes V/S ≈ half the thickness; the paper gives only "less than 0.1 mm", and a plate near 20 µm thick would remove the discrepancy.

**Literature.** Bulk single crystals carry a very small low-temperature impurity tail [C-006]; bulk Te-doped FeSb2 is reported anisotropic (cited by [C-005]; Hu et al. [C-019] abstract does not state anisotropy).

**Alternatives.** Bulk defect or impurity moments on Fe sites in an orthorhombic lattice would also be anisotropic; so would polishing damage that keeps crystal registry. (001) is reported free of surface states [C-004].

**Standard practice.** A thickness or roughness series on the same crystal, subtracting the bulk tail.

**Strongest reading.** The low-temperature Curie tail of one (001) plate differs between a and b.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, p.4; C-004; C-006
- **Would settle it:** Measure the same crystal at two or three thicknesses.
- **Summary:** One crystal's Curie tail is anisotropic; that it is surface magnetism is not shown.

### E-11: Oxide-layer argument

**Claim (verbatim).** "which is difficult to reconcile with an isotropic or polycrystalline surface state, which might be expected for a disordered magnetic oxide layer" (p.6)

**Internal evidence.** The paper (p.5) says a modified layer would need to be crystallographically coherent, and (p.4) that it cannot be excluded without surface chemistry.

**Literature.** No outside source bears on this verdict.

**Alternatives.** Anisotropic tail from bulk moments; textured or epitaxial oxide; damaged but crystalline near-surface layer.

**Standard practice.** XPS and a thickness series.

**Strongest reading.** If the tail were surface in origin, a wholly isotropic layer would not explain its anisotropy.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, p.4-6
- **Would settle it:** XPS and the thickness series of E-10.
- **Summary:** Holds only if the anisotropic tail is the surface signal; epitaxial or coherent layers are not excluded.

## Group E summary

- Verdicts: 4 Supported, 4 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-10
- Registry changes made in this phase: E easy-axis and ferromagnetic-correlation parts split into E-04 and E-05
