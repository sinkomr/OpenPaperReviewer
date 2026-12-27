# Group C: Magneto-structural scaling and coupling

Passages re-read before judging: Sec. III, Sec. IV.B.1-2, Fig. 3(a-c), Table II, Fig. 2(c, d), SM Sec. II, SM Table I and Fig. 5, and the Phase 4 files for [25] (C-001) and [37] (C-009).

### C-01: Distortions "scale quadratically with the magnetic order parameter" (headline)

**Claim (verbatim).** "we observe that spontaneous structural distortions scale quadratically with the magnetic order parameter." (Abstract; Sec. I)

**Internal evidence.** The paper never plots a distortion against the magnetic order parameter or against the magnetic intensity (which is proportional to M squared). It fits each quantity with its own power law and compares exponents. For the octahedral rotation, Delta-theta follows (TN - T)^(2 beta) with beta = 0.186 +/- 0.022, an exponent for Delta-theta of 0.372 +/- 0.044 (Table II). If Delta-theta is proportional to M squared, M must have exponent 0.186. The magnetic exponents measured in this paper are beta1 = 0.25 +/- 0.06 for the narrow (1 2 0) component, which makes M squared go as 0.50 +/- 0.12 (1.0 sigma from 0.372), and beta2 = 0.334 +/- 0.007 for the (3 2 -4) reflection, which makes M squared go as 0.668 +/- 0.014 (6.4 sigma above 0.372). The other distortion, the c-axis strain, has beta = 0.258 +/- 0.11, which fits any exponent from about 0.15 to 0.37 (C-04). The one outside value that matches is the order-parameter exponent 0.195(4) reported for 3D magnetic Bragg scattering in a different crystal (C-001). **Alternatives.** Any quantity that turns on near the same temperature with a power-law of similar exponent would pass this comparison; the structural anomaly could follow the 3D order, the 2D component, or the narrow defect-related component. **Standard practice.** P-8, P-12, P-13, P-21: a direct plot of Delta-theta against measured intensity on the same specimen, a second structural quantity with a constraining exponent, and magnetic and structural data from the same sample. Here the structural data are from a ground powder, the magnetic data from a crystal. **Strongest reading.** The refined octahedral rotation rises below ~245 K with a power-law exponent (0.372 +/- 0.044) consistent with M squared if M has the exponent 0.19 reported for this compound in [25] (C-001) and within 1 sigma if M follows the paper's own 2D-component exponent; the c-axis result does not add independent evidence; the quadratic scaling itself has not been tested directly.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none (judged on its own evidence)
- **Basis:** paper: Fig. 3(a); Table I; Table II; C-001
- **Would settle it:** a scatter plot of Delta-theta against the integrated (1 2 0) and (3 2 -4) intensities from one specimen, with uncertainties.

### C-02: Delta-theta fit: TN = 243 K, beta = 0.186, "consistent with" 2D XY h4

**Claim (verbatim).** "The fit yields TN = 243 K and β = 0.186, consistent with the critical exponent associated with the 2D XY h4 universality class." (Sec. IV.B.2, p. 6)

**Internal evidence.** Fig. 3(a) and Table II: beta = 0.186 +/- 0.022, TN = 243.26 +/- 2.26 K. The data points (about 20 between ~160 and ~270 K) scatter by ~0.05 degrees above TN and ~0.1 degrees below about 200 K; no error bars are drawn, so the quoted uncertainties are fit-only and the weighting is not stated. The fit window reaches reduced temperatures of ~0.34, beyond the asymptotic critical region, and TN is free. A 2D XY h4 exponent lies between 0.231 and 0.125 (C-001); 0.186 is 2.0 sigma below 0.231 and 2.8 sigma above 0.125, so the value falls inside the range but cannot pick a point in it. **Literature.** Vale et al. (C-001) report 0.195(4) from the magnetic Bragg intensity of Sr2IrO4 and place it in the same class; the agreement is real but the structural exponent is not the same quantity. **Alternatives.** A different fitting window or baseline function. **Standard practice.** P-3, P-4, P-11, P-23, P-29. **Strongest reading.** The rotation follows a power law with exponent 0.186 +/- 0.022 (statistical, window-dependent), inside the 2D XY h4 range.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a); Table II; C-001
- **Would settle it:** theta_oct with refinement uncertainties and a fit window varied systematically.

### C-03: "supports a quadratic coupling" (Delta-theta proportional to M squared)

**Claim (verbatim).** "This behavior supports a quadratic coupling between the octahedral distortion and the magnetic order parameter (∆θoct ∝ M2), as expected from minimizing the magnetoelastic free energy within Ginzburg–Landau theory [25, 41, 42]." (Sec. IV.B.2, p. 6)

**Internal evidence.** The Landau result epsilon proportional to M squared (SM Sec. II; C-06) is the standard lowest-order form for a coupling lambda epsilon M squared. The data argument is the exponent comparison of C-01: it is compatible with Delta-theta proportional to M squared only for particular choices of M. **Literature.** [25] (C-001) concerns critical scattering and has no magnetoelastic Landau analysis that was identified; [41] and [42] treat other materials (not opened). **Alternatives.** A coupling to the in-plane weak-ferromagnetic moment or to a different invariant would give different exponents; thermal expansion with a magnetic Grueneisen term would give a different temperature dependence. **Strongest reading.** The onset of the rotation anomaly at the magnetic ordering range and its exponent do not contradict a quadratic coupling; they do not discriminate it from the alternatives.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a); Table I; Table II; C-001
- **Would settle it:** the direct Delta-theta against intensity plot of C-01 and the sign and size of the coupling from independent thermodynamic data.

### C-04: c-axis strain follows (TN - T)^(2 beta) with beta = 0.258

**Claim (verbatim).** "following a critical scaling form ∆cmag ∝ (TN − T)2β with β = 0.258. This behavior is consistent with a quadratic dependence on the AFM order parameter (∆cmag ∝ M2), providing further complementary evidence of magnetostructural coupling in Sr2IrO4." (Sec. IV.B.2, p. 6; Fig. 3c)

**Internal evidence.** (1) The text says the fitted quantity is the strain Delta-c_mag obtained by subtracting a linear baseline; the Fig. 3(c) axis and caption call it "Delta(dc/dT)" with units A/K, with values 0.84-1.33 and a fit offset fixed at exactly 1.0; the legend reads "dc(T)/dT - High-T slope". A c parameter that changes by ~0.014 Å over 360 K has dc/dT of order 1e-4 Å/K, so values near 1 Å/K are not a derivative in those units; the quantity plotted cannot be identified. (2) For a derivative, the power would differ by one from that of the strain. (3) Table II gives beta = 0.258 +/- 0.11, which spans about 0.15 to 0.37, including both the 2D XY h4 values and 3D XY (0.345). (4) Above TN the points scatter between 0.84 and 1.07, comparable with the signal below TN (up to 1.33). (5) The baseline is a straight line fitted above 340 K and extended over 140 K; in the inset the data depart from it already near 330-340 K, well above TN, as expected for ordinary non-linear thermal expansion. **Literature.** [37] (C-009, metadata only) concerns a nickelate and is cited for the baseline procedure, which could not be checked. **Alternatives.** Ordinary anharmonic thermal expansion. **Standard practice.** P-3, P-9, P-11, P-18, P-33. **Strongest reading.** A small departure of c(T) from a linear baseline develops on cooling; no exponent or relation to the magnetic order parameter can be drawn from Fig. 3(c).

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c) and caption; Table II; Sec. IV.B.2; Fig. 3(c) inset
- **Would settle it:** Delta-c plotted in angstroms with refinement uncertainties, a baseline from a phonon expansion model over the whole range, and the fit repeated with the offset free.

### C-05: Contraction of a "enhancing 5d-2p orbital overlap"

**Claim (verbatim).** "Mechanistically, the continuous contraction of the in-plane (a) lattice parameter brings adjacent in-plane Ir sites closer together, optimizing the Ir − O1 − Ir basal bond geometry and enhancing 5d − 2p orbital overlap [43–45]." (Sec. IV.B.2, p. 6)

**Check.** Fig. 2(c) shows a(T) falling smoothly from 5.5004 to 5.4815 Å between 375 and 15 K with no feature at TN, and SM Fig. 5 calls the volume and c/a curves "smooth, conventional thermal contraction"; the contraction is therefore ordinary thermal contraction. No overlap, hopping or bandwidth quantity is measured or calculated, and the Ir-O1-Ir angle (inset of Fig. 3a) decreases on cooling (162-164 degrees), which in itself reduces rather than optimizes overlap in the usual picture. [43]-[45] are theory and strain studies (records matched; [43] carries a correction notice that was not read). The statement is a mechanism asserted without measurement.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium

### C-06: Landau minimization gives epsilon = N M^2

**Check.** SM Sec. II minimizes f = a(T - TC) M^2 + (b/2) M^4 - M B + lambda epsilon M^2 + (1/2) C epsilon^2 over epsilon (giving epsilon = -(lambda/C) M^2, so N = -lambda/C) and then over M (giving M = A0 (TC - T)^(1/2) with b* = b - lambda^2/C); the algebra of Eqs. 3-14 of the supplement was followed and is correct. The paper then uses beta as a free exponent, which departs from the mean-field value 1/2 derived there; that is a use of the form, not an error in the derivation.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-07: The lattice "inherits the characteristic 2D XY-like critical behavior" of the AFM order (headline)

**Claim (verbatim).** "Importantly, the lattice distortion inherits the characteristic 2D XY -like critical behavior of the underlying antiferromagnetic order." (Abstract; Sec. I; Sec. IV.B.2)

**Internal evidence.** The evidence is that beta of the rotation (0.186 +/- 0.022) lies in the range of the 2D XY h4 class and close to the beta1 of the narrow (1 2 0) component (0.25 +/- 0.06, difference 0.064, 1.0 sigma if the uncertainties are combined in quadrature, sqrt(0.022^2 + 0.06^2) = 0.064). The magnetic order parameter measured by the (3 2 -4) reflection gives 0.334 +/- 0.007, which differs from 0.186 by 6.4 sigma on the quoted uncertainties (0.148 over sqrt(0.007^2 + 0.022^2) = 0.023); the paper does not say which magnetic exponent the lattice is supposed to inherit, or why the 2D narrow component (whose 2D character is not established, B-02) rather than the 3D one. "Inherits" is also a statement of dependence; an exponent in the same range shows similar scaling, not that one follows the other. **Literature.** Vale et al. (C-001) report beta = 0.195(4) for the magnetic order parameter of Sr2IrO4 and the 2D XY h4 class for it, so an exponent near 0.19 is a property of the AFM order reported elsewhere, and in that sense the structural exponent resembles it. **Alternatives.** The structural and magnetic data from different specimens may share an exponent by coincidence; a structural quantity that is itself a continuous order-parameter-like variable would give an exponent in a similar range. **Standard practice.** P-8, P-12, P-13: structural and magnetic data on one specimen; a quantity with a constraining exponent (the c-axis result is not, C-04). **Strongest reading.** The octahedral-rotation anomaly follows a power law with an exponent in the 2D XY h4 range and close to the 0.195 reported for the magnetic order parameter of this compound; that the lattice inherits the 2D XY criticality of the underlying order is not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a); Table I; Table II; C-001
- **Would settle it:** structural and magnetic data from the same specimen, a quantity with a small exponent uncertainty, and a direct plot of one against the other.

## Group C summary

- Verdicts: 1 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-07 (E-08, E-09); C-06 (C-03)
- Registry changes made in this phase: none
