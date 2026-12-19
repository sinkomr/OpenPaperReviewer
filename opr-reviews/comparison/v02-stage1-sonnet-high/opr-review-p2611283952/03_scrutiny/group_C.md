# Group C: Magneto-structural scaling

### C-01: Landau relations for strain and order parameter

**Check.** For a symmetry-allowed term lambda*epsilon*M^2 and elastic energy, minimisation over the strain gives epsilon proportional to M^2, a textbook result. Eq. 2, M = A0 (T_C - T)^beta, is the critical form with a free exponent; the Landau expansion itself gives beta = 1/2, so Eq. 2 is a generalisation, not a result of the minimisation (a wording point). The derivation is in SM Sec. II (not supplied) but is standard.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** epsilon proportional to M^2 follows from the stated coupling; Eq. 2 with free beta is a scaling generalisation.

### C-02: Locking of canting and octahedral rotation

**Check.** [18] (Ye et al., full text, C-005): "the spin orientation rigidly tracks the staggered rotation of the IrO6 octahedra in Sr2IrO4", with a canted moment of 0.208 Bohr magnetons per Ir within the plane; the locking is established in the literature the paper cites ([14], [20], [40] not opened). Using the rotation as an indicator of the magnetic configuration follows. (Note that the structural rotation exists well above T_N, so it indicates the canting direction, not the ordering.)

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Neutron diffraction ([18]) establishes rigid spin-rotation locking.

### C-03: Rotation fit, T_N = 243 K and beta = 0.186

**Claim (verbatim).** "The fit yields TN = 243 K and β = 0.186, consistent with the critical exponent associated with the 2D XY h4 universality class." (p. 6)

**Internal evidence.** Fig. 3a shows 25 points from 150 to 270 K, rising from 8.3 deg above about 245 K to 9.2 deg at 150 K, with the curve drawn through them; Table II gives beta = 0.186 ± 0.022, T_N = 243.26 ± 2.26 K. The data have no error bars; point-to-point scatter is about 0.05 deg against a total change of 0.9 deg. The exponent is that of Delta-theta proportional to (T_N - T)^(2 beta), so the fitted power of the temperature is 0.372. The fit window runs to a reduced temperature of 0.38. The curve describes the shape within the scatter, with deviations near 195 to 210 K.

**Literature.** [25] (C-001) reports that the 2D XY h4 window runs from 0.231 (2D XY) toward 1/8, and finds beta = 0.195(4) for the order parameter of Sr2IrO4; [18] (C-005) finds 0.18(1). 0.186 ± 0.022 lies in that window and is 7 sigma from 3D XY (0.345); it is 2.8 sigma from 2D Ising (0.125) and 2.0 sigma from 2D XY (0.231). The paper's text compares to a "2D XY (0.26)" value elsewhere (A-10), not here.

**Alternatives.** The same exponent is expected for any quantity proportional to a magnetic intensity of Sr2IrO4 according to [18] and [25]; the number does not by itself identify the origin.

**Standard practice.** Refinement error bars on the plotted quantity and a fit-range test (P-24, P-29).

**Strongest reading.** The magnetically induced change in the refined rotation follows a power law with exponent 0.372 (beta 0.186 ± 0.022) onset near 243 K, compatible with the 2D XY h4 window and with the order-parameter exponent reported by [18] and [25].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The fit (beta 0.186 ± 0.022) is compatible with the 2D XY h4 window and with published order-parameter exponents.

### C-04: Evidence for quadratic coupling

**Claim (verbatim).** "This behavior supports a quadratic coupling between the octahedral distortion and the magnetic order parameter (∆θoct ∝ M 2 ), as expected from minimizing the magnetoelastic free energy within Ginzburg–Landau theory [25, 41, 42]." (p. 6)

**Internal evidence.** The argument uses a single number. If Delta-theta is proportional to M^2 and M follows an exponent beta, the fitted exponent of Delta-theta fixes beta without a check: the fit defines beta through the assumed quadratic relation, so obtaining a value does not test the relation. A test needs the magnetic exponent from independent data. Compare the exponents of intensity (proportional to M^2) with that of Delta-theta (0.372 ± 0.044): (1 2 0) "2D" term 2*beta1 = 0.50 ± 0.12 (1.0 sigma); "3D" term 2*beta2 = 0.72 ± 0.16 (2.1 sigma); (3 2 -4) 0.668 ± 0.014 (6.4 sigma). The paper's own magnetic data therefore agree with the structural exponent only for the term with the largest error, and not for the (3 2 -4) intensity. The comparison with the literature is better: intensity exponents 2*beta = 0.39 ([25], C-001) and 0.36 ([18], C-005) match 0.372. Plotting Delta-theta against the measured intensity of the same crystal (I proportional to M^2), which the paper had the data to do, would test the linear relation directly (P-26).

**Literature.** [25], [41], [42] cited; [41] and [42] concern other materials (BaFe2As2, Sr2IrO4 synthesis) and were not opened. C-001, C-005 as above.

**Alternatives.** Rotation changes caused by a magnetoelastic coupling to the canting angle (linear in canting, not M^2), by a thermal-expansion anomaly, or by refinement correlation with c(T).

**Standard practice.** Direct plot of the structural quantity against the measured order parameter (P-26).

**Strongest reading.** The rotation anomaly follows a power law whose exponent matches twice the order-parameter exponent reported in earlier studies of Sr2IrO4, which is what a quadratic coupling predicts; it is not tested against the order parameter measured in this paper, whose exponents differ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-03
- **Basis:** paper: Fig. 3a, Table I, Table II; C-001; C-005
- **Would settle it:** Delta-theta plotted versus the (3 2 -4) or total (1 2 0) integrated intensity from the same crystal, with a test for a straight line through the origin
- **Summary:** An exponent match with published order-parameter data is shown; the paper's own magnetic exponents (0.50 to 0.67) do not match 0.372 and no direct plot is given.

### C-05: Fit of Delta c_mag

**Claim (verbatim).** "∆cmag develops near TN and increases upon cooling, following a critical scaling form ∆cmag ∝ (TN − T )2β with β = 0.258." (p. 6)

**Internal evidence.** Fig. 3c does not plot Delta-c_mag. Its vertical axis is labelled "Delta(dc/dT)" with units of Angstrom per K and values 0.83 to 1.33 around a horizontal line at 1.0. A slope of order 1 Angstrom per K is impossible since c changes by only about 0.015 Angstrom over the whole 360 K (Fig. 2d); the plotted quantity is therefore a normalised ratio or a mislabelled quantity, and if it is a slope, a power law applied to it would imply Delta-c proportional to a different power. Above T_N the plotted points scatter between 0.83 and 1.07 (about +/- 0.1), a third of the signal below. The fit curve lies below the points at 225 to 235 K. The inset shows the c(T) data meeting the linear baseline only above about 350 K and falling below it progressively on cooling (about 0.005 Angstrom at 200 K), so the deviation from the baseline starts about 100 K above T_N and does not "develop near T_N"; the baseline is a line fitted to under 40 K of data (340 to 375 K) extrapolated 140 K. Table II: beta = 0.258 ± 0.11 (43 percent).

**Literature.** [37] (Abeykoon et al., C-008) uses a comparable construction (deviation of c/a from a smooth high-temperature extrapolation as an order parameter) in a nickelate, so the method has precedent.

**Alternatives.** An anomalous thermal expansion on cooling not related to magnetic order; baseline choice.

**Standard practice.** State the plotted quantity and baseline, test the baseline range (P-9, P-11, P-18).

**Strongest reading.** c(T) lies below a high-temperature extrapolation at low temperature, a deviation visible well above T_N; a critical scaling of a magnetic strain with beta = 0.258 is not shown, and the plotted quantity does not correspond to the text.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c and inset; paper: Table II; paper: Fig. 2d
- **Would settle it:** Delta-c_mag (data minus a stated baseline) plotted versus temperature with refinement error bars, for several baseline ranges
- **Summary:** The plotted quantity and units do not match the text, the deviation starts far above T_N, and beta = 0.258 ± 0.11 cannot discriminate classes.

### C-06: Position near the ab-canted and c-collinear boundary

**Check.** The claim rests on the tetragonal distortion (apical to basal bond ratio), shown only in SM Fig. 5, which was not supplied, and on Fig. 1e from [13]. From the main text alone, only the rotation (8 to 9 degrees) is available; and its absolute value differs from neutron results (B-03).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. IV B 2 p. 6; paper: SM Fig. 5 not supplied
- **Would settle it:** SM Fig. 5 and the c/a and bond-length ratios with uncertainties
- **Summary:** Needs SM Fig. 5, which was not supplied.

### C-07: Mechanism of in-plane contraction and orbital overlap

**Check.** Fig. 2c shows a(T) falling smoothly on cooling without an anomaly at T_N, so nothing links the contraction to the magnetic order. The paper's own data show on cooling a longer Ir-O1 bond (Fig. 3b, +0.1 percent) and a smaller Ir-O1-Ir angle (Fig. 3a inset, by about 2 degrees), both of which tend to reduce, not increase, Ir 5d to O 2p overlap, while the Ir-Ir distance shortens by 0.35 percent. No overlap, bandwidth or transport measurement is given. The cited works [43 to 45] were not opened.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; paper: Fig. 3a inset and 3b
- **Would settle it:** a calculation of hopping or overlap from the refined structure, or an optical or transport measurement
- **Summary:** Asserted mechanism, with no measurement and in tension with the paper's own bond-angle and bond-length trends.

### C-08: Distortions scale quadratically with the order parameter (headline)

**Claim (verbatim).** "we observe that spontaneous structural distortions scale quadratically with the magnetic order parameter." (Abstract)

**Internal evidence.** What is observed: a rotation change with exponent 0.372 ± 0.044 (C-03) and a c-axis quantity with a 43 percent exponent uncertainty (C-05, Unsupported). The quadratic scaling with the magnetic order parameter is assumed in the fit and not tested (C-04). The magnetic order parameter measured here has exponents (2*beta) 0.50 ± 0.12, 0.72 ± 0.16 and 0.668 ± 0.014, of which only the least precise matches the rotation's 0.372. The plural "distortions" is supported by one measured quantity (the rotation) with c strain not shown to scale.

**Literature.** C-001 and C-005 give intensity exponents of 0.39 and 0.36 for Sr2IrO4, in agreement with the rotation's exponent 0.37.

**Alternatives.** Any anomaly with an exponent near 0.37 would fit; magnetoelastic coupling not proportional to M^2; sample- and window-dependent exponents.

**Standard practice.** Plot the distortion against the measured order parameter (P-26); independent measures of both on one sample (P-13).

**Strongest reading.** The change in the refined octahedral rotation below about 243 K has the power-law exponent expected for a quantity proportional to the squared order parameter if the order-parameter exponent is the 0.18 to 0.195 reported by earlier studies; the scaling against the order parameter measured here is not demonstrated, and the c-axis result does not add evidence.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, Table I, Table II; C-001; C-005
- **Would settle it:** the rotation (and c strain) plotted against the integrated magnetic intensity of the same crystal, with refinement error bars
- **Summary:** The rotation exponent matches published order-parameter exponents, but scaling with the measured order parameter is assumed, not shown.

### C-09: Distortion inherits 2D XY-like criticality (headline)

**Claim (verbatim).** "Importantly, the lattice distortion inherits the characteristic 2D XY -like critical behavior of the underlying antiferromagnetic order." (Abstract)

**Internal evidence.** Table II gives beta = 0.186 ± 0.022 (rotation) and 0.258 ± 0.11 (c strain, uninformative: compatible with 0.125, 0.23, 0.345 and 0.365). Within the paper, the exponent attributed to the 2D magnetic component is 0.25 ± 0.06 (A-10, non-discriminating) while the 3D term gives 0.334 or 0.36; the rotation's 0.186 is 1.0 sigma from the first and 6.4 sigma from the second, but the 2D term carries a weight of 0.29 of the (1 2 0) intensity. The text compares with a quoted 2D XY value of 0.26, which is 3.4 sigma from 0.186; against 0.231 (the value in [25]) the difference is 2.0 sigma, and the paper's later phrase is "2D XY h4". "Inherits" implies the distortion's criticality is derived from a particular magnetic component; the paper does not show which component the rotation follows.

**Literature.** [25] (C-001) reports beta = 0.195(4) for the order parameter of Sr2IrO4 and places it in the 2D XY h4 window; [18] (C-005) 0.18(1). So a distortion scaling as the squared order parameter with the exponent seen here would be expected to follow the published order-parameter exponent, which [25] interprets as 2D XY h4.

**Alternatives.** The rotation's exponent is the same as the published order-parameter exponent regardless of whether the "2D" or "3D" components of this paper's decomposition are real; the 2D label depends on the doubtful decomposition (A-06, A-10).

**Standard practice.** Compare the structural exponent with the exponent of the same sample's order parameter with proper uncertainties (P-24, P-25, P-26).

**Strongest reading.** The rotation anomaly has an exponent compatible with the 2D XY h4 window and with the order-parameter exponent reported for Sr2IrO4 by earlier work; that it inherits criticality from a 2D component of this crystal's magnetic order is not shown, and the c-axis strain adds nothing.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-10
- **Basis:** paper: Table I, Table II, Fig. 3a; C-001; C-005
- **Would settle it:** the same-crystal order-parameter exponent measured at a strong magnetic reflection in the critical region, compared with the rotation exponent with refinement-based uncertainties
- **Summary:** The rotation exponent fits the 2D XY h4 window and published order-parameter exponents; inheritance from a 2D component is not demonstrated.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate (C-01, C-02, C-03 Supported; C-04, C-08, C-09 Partially Supported; C-05, C-07 Unsupported; C-06 Cannot Evaluate)
- Claims that other groups depend on: C-08, C-09
- Registry changes made in this phase: none
