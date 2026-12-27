# Group C: Structure and magneto-structural coupling (powder diffraction)

Structure from powder diffraction and the coupling inferred from it. The exponent comparisons below use the uncertainties of Tables I and II; the recomputation is in 07_verification.md.

### C-01: Lattice parameters evolve continuously

**Check.** a(T) and c(T) (Fig. 2(c,d)) and c/a and V (SM Fig. 5(a,b)) are smooth through the magnetic transitions, with no discontinuity; the SM calls them 'smooth, conventional thermal contraction profiles'.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-02: Distinct anomaly of the c axis between 200 and 240 K

**Claim (verbatim).** "The c-axis lattice parameter exhibits a distinct anomalous response within the 200–240 K range, which coincides with the onset of antiferromagnetic (AFM) order at TN [38, 39]." (Sec. IV.B.1, p. 5; Fig. 2(d); Fig. 3(c) inset)

**Internal evidence.** In Fig. 2(d) c(T) has a shallow plateau near 190-215 K of about 0.001 A against error bars of about 0.0008 A (drawn on every fifth point). SM Fig. 5(a) shows c/a as smooth and monotonic. The inset of Fig. 3(c) shows c departing from its extrapolated linear baseline from about 335 K, about 95 K above TN.

**Literature.** The abstract of C-016 concerns local lattice distortions and says nothing on a c-axis anomaly; C-033 (Crawford et al. 1994) was not opened.

**Alternatives.** Ordinary anharmonic thermal expansion, or Rietveld correlation between c and the oxygen parameters.

**Standard practice.** A baseline from a non-magnetic analogue or a Debye-Gruneisen fit with uncertainties (P-3, P-11).

**Strongest reading.** c(T) shows a weak change of slope near 200-240 K and an earlier departure from the high-temperature line.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d); paper: SM Fig. 5(a); C-016
- **Would settle it:** Show c(T) with Rietveld error bars at every point against a fitted anharmonic baseline.

### C-03: Rotation, Ir-O-Ir angle and Ir-O1 bond change below ~250 K

**Claim (verbatim).** "Below ∼ 250 K, the in-plane basal Ir − O1 − Ir bond angle drops sharply untill 150 K, signaling enhanced staggered octahedral rotations (Fig. 3(a)-inset)." (Sec. IV.B.1, p. 5; Fig. 3(a,b))

**Internal evidence.** Fig. 3(a): rotation 8.30 deg above 250 K to 9.24 deg at 150 K (0.9 deg), scatter about 0.05-0.1 deg; inset angle 164.0 deg at 280 K to 161.8 deg at 160 K, scatter about 0.2 deg, with the decrease starting near 280 K. Fig. 3(b): d(Ir-O1) 1.9625 to 1.9645 A (0.002 A), scatter about 0.0003 A. None has error bars. SM Table I: GOF 61.8-66.4, Rwp 14.2-15.5 %, negative Sr Uiso at 15 K, O1 and O2 Uiso set equal, O1 x non-monotonic. SM Fig. 5(c): apical Ir-O2 scatters by 0.01-0.02 A, with an anomaly at 325 K as deep as at 200 K.

**Literature.** C-003 (neutrons, full text): rotation 11.8(1) deg at 4 K and Ir-O distances 1.981 A (basal) and 2.055 A (apical). The paper's 9.2 deg at 150 K, 1.9645 A and apical about 2.09-2.11 A differ by 2.6 deg, 0.017 A and 0.04-0.06 A, more than the changes claimed, and the paper does not comment. X-ray powder data are weakly sensitive to oxygen positions next to Ir and Sr (unverified judgement).

**Alternatives.** Rietveld correlation between oxygen coordinates, thermal parameters and lattice parameters.

**Standard practice.** Standard uncertainties on refined parameters (P-3); C-021 lists e.s.d. calculation and R-value interpretation among refinement guidelines, and C-020 notes that a small R index does not guarantee a correct model.

**Strongest reading.** Rotation and basal bond length show a smooth change below about 245 K whose size is a few times the point scatter; absolute values are offset from neutron results.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a,b); paper: SM Table I; paper: SM Fig. 5(c,d); C-003
- **Would settle it:** Rietveld standard uncertainties at every temperature, and a comparison with neutron or oxygen-sensitive data.

### C-04: Ir-O1 expansion coefficient has a minimum precisely at TN

**Claim (verbatim).** "The extracted αIr−O1 (see Fig. 3(b)-inset) exhibit a sharp negative drop to its absolute minimum precisely at TN = 240 K." (Sec. IV.B.1, p. 5; Fig. 3(b) inset)

**Internal evidence.** The inset gives alpha = (1/d) dd/dT from adjacent points 5 K apart, with swings of about +1.8e-5 to -1.2e-5 per K elsewhere. The minimum at 240 K is about three times that scatter. TN is 244, 243.3 or 240.4 K in other places, so 'precisely 240 K' can only mean within the 5 K grid.

**Literature.** Not applicable.

**Alternatives.** Noise amplified by differentiation of the bond length.

**Standard practice.** Error bars on the derivative (P-3).

**Strongest reading.** The derivative has a minimum within about 5 K of 240 K.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b) inset; paper: Table I, Table II
- **Would settle it:** Error bars on d(Ir-O1) and a smoothing-independent derivative.

### C-05: Dip at 210 K matches the 3D crossover, with Ehrenfest correlation to Cmag and dchi/dT

**Claim (verbatim).** "Crucially, this structural leveling directly matches the crossover to the 3D long-range antiferromagnetic interaction driven by the interlayer coupling." (Sec. IV.B.1, p. 6; Fig. 3(b) inset)

**Internal evidence.** The second dip is one point at about -3.6e-5 per K; values at 160-200 K swing between +1.8e-5 and -1.2e-5. No error bars. The Ehrenfest argument says the anomaly 'may' correlate with Cmag and dchi/dT, but neither was measured or compared with literature data. The 'leveling' is the plateau of d(Ir-O1) below about 205 K, which is flat within about 0.0003 A. The Fig. 3 caption calls 210 K 'T3D', against T3D = 225 K elsewhere.

**Literature.** The abstract of C-030 (single-crystal magnetic, thermal and electrical properties) does not settle whether it shows such correlations.

**Alternatives.** Differentiation noise; Rietveld correlation.

**Standard practice.** Specific heat and susceptibility on the same crystal, and uncertainties (P-3, P-13).

**Strongest reading.** The Ir-O1 derivative has a pronounced minimum near TN and a one-point dip near 210 K of marginal significance.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b) inset; paper: Sec. IV.B.1
- **Would settle it:** Specific heat and dchi/dT on the same crystal, with error bars on the derivative.

### C-06: Octahedral rotation as a direct indicator of the magnetic configuration

**Claim (verbatim).** "The intrinsic geometric locking between the in-plane pseudospin-canting angle (ϕ) and the structural octahedral rotation angle (θoct) establishes θoct as a direct structural indicator for the magnetic configuration [14, 20, 40]." (Sec. IV.B.2, p. 6)

**Internal evidence.** Fig. 3(a) shows a rotation of about 8.3 deg at 250-270 K, with no magnetic order.

**Literature.** C-009 (full text): the canting follows the rotation; C-010 (full text, DFT): 'θ follows the octahedral rotation angle'; C-003 (full text): the spin orientation tracks the staggered rotation; C-008 (full text): pseudospin-lattice coupling is essential. These establish a static locking of canting to rotation.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** The canting angle is locked to the rotation angle. This does not make the rotation magnitude a measure of the order parameter M.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-009; C-008; C-010; C-003; paper: Fig. 3(a)
- **Would settle it:** Show the rotation change against a direct measure of M.

### C-07: Fit of the rotation change gives TN = 243 K and beta = 0.186

**Claim (verbatim).** "The fit yields TN = 243 K and β = 0.186, consistent with the critical exponent associated with the 2D XY h4 universality class." (Sec. IV.B.2, p. 6; Fig. 3(a); Table II)

**Internal evidence.** Fig. 3(a): the curve has a flat baseline of 8.30 deg above 243 K and a cusp at TN; the baseline value, fit range (about 150-270 K, reduced temperature up to 0.38) and TN sensitivity are not stated; data scatter about the curve by 0.05-0.1 deg, with no error bars. The exponent of the distortion is 2 beta = 0.372 +/- 0.044. The paper's own 2D XY value 0.26 is (0.26-0.186)/0.022 = 3.4 sigma above 0.186, and the 'h4' label is invoked because the class covers 0.231 to 0.125.

**Literature.** C-001 (full text) places 0.195(4) in the 2D XY h4 window and C-003 gives 0.18(1) for the magnetic order parameter; the fitted beta is close to both. The abstract of C-011 is about the ideal 2D XY model, with no h4 term.

**Alternatives.** Linear coupling to a 3D-like order parameter (beta about 0.35 gives the same exponent 0.35-0.37).

**Standard practice.** Baseline, range and TN sensitivity (P-11, P-22); error bars (P-3).

**Strongest reading.** Delta-theta switches on near 243 +/- 2 K with an effective exponent 0.37 +/- 0.04 above an assumed baseline.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a), Table II; C-001; C-003; C-011
- **Would settle it:** Rietveld error bars, fits over several windows and baselines, and a fixed-TN fit.

### C-08: structural distortions scale quadratically with the magnetic order parameter

**Claim (verbatim).** "we observe that spontaneous structural distortions scale quadratically with the magnetic order parameter" (Abstract, p. 1; Sec. IV.B.2, p. 6 (fits); Fig. 3; Table II)

**Internal evidence.** The fit function itself is Delta ~ (TN-T)^(2 beta), so beta is half the fitted exponent and the form is assumed, not tested. No plot of Delta-theta or Delta-c against the measured intensity (proportional to M^2) is given. Against Table I: the exponent 0.372 +/- 0.044 is 1.0 sigma from the quadratic prediction 2 beta1 = 0.50 +/- 0.12 and 1.6 sigma from the linear prediction beta1 = 0.25 +/- 0.06; against (3 2 -4), quadratic predicts 0.668 +/- 0.014, which is 6.4 sigma above the measurement, while linear (0.334 +/- 0.007) is 0.9 sigma away. By symmetry a time-reversal-even distortion couples to M^2 at lowest order, so the form is expected on general grounds. The c-axis result adds nothing (claim C-10).

**Literature.** C-001 (0.195(4)) and C-003 (0.18(1)) give published order-parameter exponents for which quadratic coupling predicts 0.36-0.39, matching 0.372, and linear coupling would give 0.19, about 4 sigma away; this comparison is not made in the paper. The abstract of C-012 reports biquadratic coupling of structural and magnetic order parameters in BaFe2As2, a different system. C-007 (full text) predicts orthorhombic deformation concomitant with magnetic ordering, bilinear in the pseudospins, which supports a quadratic form for that strain, not for octahedral rotation.

**Alternatives.** Linear coupling to a 3D-like order parameter; coupling to short-range order or energy density; thermal background under the rotation (the angle changes from about 280 K); refinement artefacts.

**Standard practice.** A plot of the distortion against measured M^2 through the origin (P-8, P-13); a second independent line of evidence (P-13).

**Strongest reading.** The rotation switches on near TN with an effective exponent 0.37 +/- 0.04, consistent with distortion proportional to M^2 for published beta about 0.19 and with the 2D component here, and equally with linear coupling to a beta about 0.35 order parameter. The quadratic form is expected on symmetry grounds but not shown by these data.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a), Table I, Table II; paper: Sec. IV.B.2; C-001; C-003; C-007; C-012
- **Would settle it:** Plot Delta-theta against the measured I(T) proportional to M^2 for the same crystal (or against neutron intensities) and test linearity through the origin against Delta-theta against sqrt(I).

### C-09: the lattice distortion inherits the 2D XY-like critical behavior

**Claim (verbatim).** "the lattice distortion inherits the characteristic 2D XY -like critical behavior of the underlying antiferromagnetic order" (Abstract; Sec. IV.B.2; Table II)

**Internal evidence.** The class is assigned from one exponent. 'h4' spans beta from 0.231 to 0.125, so 0.186 fits by flexibility, while the plain 2D XY value 0.26 is 3.4 sigma away (claim C-07). Delta-c: 0.258 +/- 0.11 is within 1 sigma of 0.26 and equally of 0.15 and 0.36. The paper's own magnetic exponents are 0.25 +/- 0.06 (2D) and 0.33-0.36 (3D) and are never set against the structural one; the structural TN values (243.26 +/- 2.26, 240.38 +/- 1.87 K) are close to the 2D TN (244 +/- 0.8 K). The (3 2 -4) result says the 3D order has an exponent near 0.33, not 2D XY.

**Literature.** C-001 and C-003 (full texts) give beta = 0.195(4) and 0.18(1) for the order parameter near 225-227 K, so a distortion exponent 0.186 matches those studies, but they refer to the 3D order near 225 K, not a separate 2D transition at 244 K.

**Alternatives.** Response of the lattice to the 3D order (T3D) or to short-range energy density; linear coupling to a 3D XY order parameter (0.35 vs measured 0.37).

**Standard practice.** A common scaling collapse of distortion and intensity with a shared TN (P-12, P-13).

**Strongest reading.** The effective exponent of the rotation (0.37 +/- 0.04) is what quadratic coupling to an order parameter with beta about 0.19 would give, in line with published order-parameter exponents; membership of the 2D XY class, and a separate 2D transition at 244 K, are not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I, Table II; paper: Fig. 3(a,c); C-001; C-002; C-003
- **Would settle it:** A scaling collapse of Delta-theta and the (1 2 0) narrow-component area with a shared TN, with fits of 2D XY and 2D XY h4 forms compared.

### C-10: c-axis strain follows (TN-T)^(2 beta) with beta = 0.258 and is quadratic in M

**Claim (verbatim).** "This behavior is consistent with a quadratic dependence on the AFM order parameter (∆cmag ∝ M 2 ), providing further complementary evidence of magnetostructural coupling in Sr2 IrO4 ." (Sec. IV.B.2, p. 6; Fig. 3(c); Table II)

**Internal evidence.** The ordinate is labelled Delta(dc/dT) in A/K, with values 1.0 to 1.3 and a baseline at 1.0, i.e. a dimensionless ratio, and the legend reads 'dc/dT - High-T slope', which would be zero above TN. The text says Delta-c-mag is obtained by subtracting a linear baseline from c. If Delta-c ~ t^(2 beta), its derivative scales as t^(2 beta -1), so fitting t^(2 beta) to the derivative-like quantity gives a different exponent; the plotted curve is of the form 1 + A t^0.52. The baseline uses the T > 340 K data (about eight points) extrapolated about 140 K; in the inset c departs from it from about 335 K. Above TN the scatter is 0.83-1.07, against a signal of 0.3. beta = 0.258 +/- 0.11 is 43 % uncertain.

**Literature.** The abstract of C-029 describes neutron powder diffraction on a nickelate and does not show the baseline method; the abstract of C-035 (the paper's [29], cited for the Landau minimisation) is a magnetostriction study of polycrystalline AlFe2B2, a different system.

**Alternatives.** Anharmonic thermal expansion not linear over 140 K; electronic or orbital contributions; Rietveld correlations.

**Standard practice.** Plot the strain itself with a justified baseline and uncertainties (P-3, P-9, P-11).

**Strongest reading.** c(T) lies below the extrapolated high-temperature line below about 335 K, and its slope changes near TN; quadratic dependence on M is not tested.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c) and inset; paper: Sec. IV.B.2; paper: Table II; C-029
- **Would settle it:** Plot Delta-c in angstrom against measured intensity, using a baseline from a non-magnetic analogue or a Debye-Gruneisen fit with uncertainties.

### C-11: In-plane contraction enhances 5d-2p overlap

**Claim (verbatim).** "Mechanistically, the continuous contraction of the in-plane (a) lattice parameter brings adjacent inplane Ir sites closer together, optimizing the Ir − O1 − Ir basal bond geometry and enhancing 5d − 2p orbital overlap [43–45]." (Sec. IV.B.2, p. 6)

**Internal evidence.** a(T) (Fig. 2(c)) contracts smoothly with no anomaly at TN. The basal bond lengthens by 0.002 A and the Ir-O1-Ir angle decreases (Fig. 3(a) inset, 3(b)), both of which usually reduce overlap. No calculation is given.

**Literature.** C-007 (full text) concerns pseudo-Jahn-Teller orthorhombic deformation; text search found no statement on overlap, contraction or lattice parameters. The abstract of C-023 says strain affects both the Ir-Ir distance and the Ir-O-Ir angle and that the rigid-octahedra picture is not relevant. [44] was not opened (C-034).

**Alternatives.** Competing effects of bond length and angle give no net sign without a calculation.

**Standard practice.** Hopping or DFT calculation on the refined structures.

**Strongest reading.** The in-plane lattice parameter contracts smoothly on cooling; its effect on overlap is not shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a,b) and inset; paper: Fig. 2(c); C-007; C-023
- **Would settle it:** Slater-Koster or DFT hopping from the refined structures at several temperatures.

### C-12: System lies near the ab-canted / c-collinear phase boundary

**Claim (verbatim).** "Moreover, the co-evolving octahedral rotation and tetragonal distortion (apical to basal bond length ratio) places this system near the phase boundary separating the ab-canted and c-collinear magnetic regimes (blue box in Fig. 1(e))." (Sec. IV.B.2, p. 6; Fig. 1(e))

**Internal evidence.** SM Fig. 5(d) gives d_apical/d_basal of 1.06-1.077, with point scatter of about 0.005; Fig. 3(a) gives a rotation of 8.3-9.2 deg. Both come from X-ray-derived oxygen positions that differ from neutron values (claim C-03).

**Literature.** C-010 (full text, DFT): spin-flop to c-collinear for c/a above 1.09 at any rotation, and canted-to-collinear in the plane below a critical rotation (below 7 deg, near c/a = 1 +/- 0.06); DFT optimum 11.5 deg and 1.04. C-003: 11.8 deg and 2.055/1.981 = 1.037.

**Alternatives.** The proximity depends on the accuracy of the X-ray-derived oxygen parameters.

**Standard practice.** Not applicable.

**Strongest reading.** With the paper's X-ray-derived values the system is within about 0.02 of the spin-flop ratio and 1-2 deg of the rotation boundary; with neutron values it is farther.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM Fig. 5(d); paper: Fig. 3(a); C-010; C-003
- **Would settle it:** Oxygen-sensitive (neutron) structure at the temperatures of interest.

## Group C summary

- Verdicts: 1 Supported, 8 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-06, C-08, C-09
- Registry changes made in this phase: none
