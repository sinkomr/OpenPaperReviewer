# Group C: Structural distortions (powder diffraction) and magneto-structural scaling

### C-01: Octahedral rotation constant above about 245 K and rising below

**Check.** Fig. 3(a) shows a rotation of about 8.3 degrees that is flat within a scatter of roughly 0.05-0.1 degrees above about 245 K and rises to about 9.2 degrees by 160 K; the inset shows the Ir-O1-Ir angle decreasing from about 164 to 162 degrees. The change (about 0.9 degrees, 10 %) is large against the visible scatter, and SM Table I is consistent with it (O1 x coordinate 0.2913 at 300 K, 0.2966 at 200 K, 0.2976 at 15 K). Caveats: no error bars are given, so the scatter is the only guide (P-20, P-21); and the absolute values are about 20-25 % below the neutron rotation of 11.8(1) degrees at 4 K [C-002] and the in-plane Ir-O distance (1.9645 Angstrom) is below the neutron 1.981 Angstrom, which indicates a systematic offset in an x-ray refinement of oxygen positions (SM Table I: GOF 62-66; negative Uiso for Sr at 15 K; O Uiso values that are equal for O1 and O2 at four temperatures and larger at 15 K than at 300 K), so the shape of the curve is credible more than its absolute scale.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-02: alpha(Ir-O1) has an absolute minimum at TN = 240 K

**Claim (verbatim).** "The extracted αIr−O1 (see Fig. 3(b)-inset) exhibit a sharp negative drop to its absolute minimum precisely at TN = 240 K." (Sec. IV.B.1)

**Internal evidence.** alpha is the numerical derivative of d(Ir-O1) with respect to T on a 5 K grid. d(Ir-O1) itself changes by only about 0.0025 Angstrom (1.9625 to 1.9650) between 255 K and 195 K and scatters by about 0.0005-0.001 Angstrom point to point (Fig. 3b), i.e. 20-40 % of the whole signal; differentiating on a 5 K grid amplifies that. The inset (Fig. 3b) accordingly oscillates with several extrema of comparable height (peaks near 175, 195 and 215 K; dips near 190, 210 and 240 K), and no error bars are drawn. The depth at the 240 K point is one of those extrema; "absolute minimum" and "precisely at TN" require a statement of the uncertainty of each point (P-20, P-22). The apical Ir-O2 distance in SM Fig. 5(c) scatters by 0.01-0.03 Angstrom between neighbouring temperatures, 5-10 times the whole Ir-O1 anomaly, which shows the noise level of this refinement for bond lengths.

**Literature.** The Ehrenfest-type relation invoked links the thermal-expansion anomaly to the magnetic specific heat; no specific heat is shown (P-26). [18] gives the neutron structure but no temperature series of bond lengths [C-002].

**Alternatives.** Refinement noise and parameter correlation (the O1 x coordinate is correlated with the oxygen displacement parameters, which behave irregularly in SM Table I).

**Standard practice.** Error bars from the refinement (and a view on systematic error), smoothing or a fit before differentiating (P-20, P-22).

**Strongest reading.** The Ir-O1 distance rises on cooling through about 250-200 K; the derivative shows a dip at 240 K among comparable features, and the data do not isolate it as an anomaly.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b) and inset; SM Fig. 5(c,d)
- **Would settle it:** the refinement uncertainties on each d(Ir-O1) point, and the same derivative from a smoothed fit with its confidence band.

### C-03: A second dip at 210 K matches the 2D-3D crossover

**Claim (verbatim).** "the derivative increases before showing a second pronounced dip around T2D−3D = 210 K. Crucially, this structural leveling directly matches the crossover to the 3D long-range antiferromagnetic interaction driven by the interlayer coupling." (Sec. IV.B.1)

**Internal evidence.** Same inset as C-02. The dip near 210 K is one of several similar-sized features (see C-02), and the claimed matching uses a crossover (B-06) that is itself defined to within about 10 K by eye. The caption of Fig. 3 names the 210 K minimum "T3D", whereas the text uses T3D = 225 K and T2D-3D = 210 K: the labels are not used consistently (P-3).

**Literature.** None needed beyond C-02.

**Alternatives.** Noise in the derivative; coincidence with an arbitrary temperature in a series with several dips (SM Fig. 5c,d show larger fluctuations in the apical distance).

**Standard practice.** A coincidence of two features is evidence only if their positions and widths are defined independently with uncertainties (P-21, P-25).

**Strongest reading.** A dip appears in a derivative of a noisy bond-length series near 210 K; no coincidence with a magnetic crossover has been shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-02, B-06
- **Basis:** paper: Fig. 3(b) inset, caption of Fig. 3; SM Fig. 5(c,d)
- **Would settle it:** as C-02, plus an independent definition of T2D-3D.

### C-04: beta = 0.186 for the octahedral rotation, "consistent with 2D XY h4"

**Claim (verbatim).** "The fit yields TN = 243 K and β = 0.186, consistent with the critical exponent associated with the 2D XY h4 universality class." (Sec. IV.B.2)

**Internal evidence.** Table II and Fig. 3(a): beta = 0.186 +/- 0.022, TN = 243.26 +/- 2.26 K, for Delta theta proportional to (TN - T)^(2 beta). The plotted fit curve runs from about 160 to 245 K, a reduced temperature of up to 0.34, and the fit visibly lies above or below the data by about the scatter at several points; no residuals are shown. TN is a free parameter with a 2.3 K uncertainty, and [25] shows that beta changes a lot over a window of about 1 K in TN [C-001]; the correlation of beta with TN is not reported (P-39). The rotation baseline above TN is set flat. The tabulated exponent is the exponent of the quantity (2 beta = 0.37), not an independent measurement of the order-parameter exponent: it is assigned beta by assuming Delta theta is proportional to M^2.

**Literature.** The magnetic order parameter of Sr2IrO4 has beta = 0.195(4) [25] and 0.18(1) [18] [C-001, C-002], and the 2D XY h4 class covers 0.125-0.231 [C-001]. The number 0.186 agrees with these.

**Alternatives.** The exponent measures the shape of a gradually rising curve over a wide window; a similar number results for any smooth saturating function with a TN near 243 K.

**Standard practice.** Fix the fit window, scan TN, include uncertainties from the refinement (P-28, P-21).

**Strongest reading.** Over about 160-245 K the rotation increment is described by a power law with exponent 0.37 +/- 0.04 (beta = 0.186 +/- 0.022), numerically equal to the exponent reported for the AFM order parameter of the same compound; this is an effective exponent over a wide window, not a critical exponent.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a), Table II; C-001; C-002
- **Would settle it:** the fit repeated in windows of reduced temperature below 0.1 (given refinement uncertainties per point) with TN scanned and common to a magnetic measurement on the same specimen.

### C-05: The rotation scales as the square of the order parameter

**Claim (verbatim).** "This behavior supports a quadratic coupling between the octahedral distortion and the magnetic order parameter (∆θoct ∝ M 2 ), as expected from minimizing the magnetoelastic free energy within Ginzburg–Landau theory [25, 41, 42]." (Sec. IV.B.2)

**Internal evidence.** The fit function is Delta theta proportional to (TN - T)^(2 beta); M^2 is built into the form, so the fit cannot show that the rotation depends on M^2. A test needs the rotation and the intensity (which is proportional to M^2) measured on the same specimen with a common temperature scale: a plot of Delta theta against the (1 2 0) or (3 2 4̄) intensity. This is not given. The exponents can be compared: 2 beta from the rotation is 0.372 +/- 0.044; 2 beta1 from the (1 2 0) 2D term is 0.50 +/- 0.12, a difference of 0.13, which is 1.0 sigma, and 2 beta2 of the 3D term is 0.72 +/- 0.16 from (1 2 0) (2.1 sigma from the rotation) and 0.668 +/- 0.014 from (3 2 4̄) (6.4 sigma). So the exponents agree with the narrow-peak term only, and are unconstrained by that term's large uncertainty. The temperature scales also differ: TN = 243 K from the powder rotation, 244 K from Table I, 225 K from the 3D term; the powder was ground (P-56, P-29).

**Literature.** Quadratic magnetoelastic coupling is the standard lowest-order form [C-001 for the use in this compound]. Near the critical point a quantity coupled to M^2 follows the energy-like density, whose singular part scales with the specific-heat exponent, not as 2 beta; the paper's own Ehrenfest argument for alpha points the same way. This is reasoning, not an opened source (Medium confidence).

**Alternatives.** (i) Linear coupling of the rotation to an induced canting or to M through the DM interaction, since the canting is locked to the rotation; (ii) any smooth quantity with onset near TN; (iii) the energy-density scaling above. The exponent comparison does not select among them.

**Standard practice.** A direct plot of the secondary quantity against the primary one; both measured on the same sample and temperature scale (P-11, P-24).

**Strongest reading.** The rotation increment onsets at a temperature (243 +/- 2 K) near the magnetic transition and has an effective exponent compatible, at 1 sigma, with twice the narrow-term exponent; quadratic coupling is the standard expectation but is imposed by the fit, not tested.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-02
- **Basis:** paper: Fig. 3(a), Tables I and II, Eq. 1; C-001
- **Would settle it:** the rotation (from single-crystal refinement) plotted against the simultaneously measured magnetic Bragg intensity for the same crystal.

### C-06: c-axis strain follows (TN - T)^(2 beta) with beta = 0.258

**Claim (verbatim).** "following a critical scaling form ∆cmag ∝ (TN − T )2β with β = 0.258. This behavior is consistent with a quadratic dependence on the AFM order parameter (∆cmag ∝ M 2 )" (Sec. IV.B.2)

**Internal evidence.** Table II: beta = 0.258 +/- 0.11 (43 %), TN = 240.38 +/- 1.87 K; the range 0.15-0.37 includes 2D XY, 2D XY h4 and 3D values. Fig. 3(c) is labelled "Delta(dc/dT)" in Angstrom/K with values 0.9-1.3 around a baseline of 1.0, which cannot be a change in c (c varies by 0.01 Angstrom over 100 K) and is not the quantity in the text; points above TN scatter by up to a third of the signal. The baseline is a straight line fitted above 340 K: the data leave it gradually from about 335 K, the gap is 0.004 Angstrom at 240 K and 0.005 at 200 K, so what is subtracted is ordinary curvature of thermal expansion with no visible change at TN. SM Fig. 5(a,b) calls c/a and V "smooth, conventional thermal contraction profiles across the bulk magnetic transition", while the text speaks of a "distinct anomalous response" of c in 200-240 K (P-3).

**Literature.** The baseline is attributed to [37], a nickelate neutron study of which only the abstract was read [C-008]; it cannot validate a baseline for this compound (Could not access).

**Alternatives.** Anharmonic thermal expansion (a non-linear baseline) gives the same deviation.

**Standard practice.** A non-magnetic reference or a Debye-Gruneisen baseline (P-35, P-16).

**Strongest reading.** c(T) lies 0.004-0.005 Angstrom below a line extrapolated from above 340 K; a critical-scaling reading with exponent 0.26 +/- 0.11 cannot be told from thermal-expansion curvature.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c) and inset, Table II; SM Fig. 5(a,b)
- **Would settle it:** c(T) of a non-magnetic analogue, or a Debye-Gruneisen baseline fitted in the paramagnetic range, with error bars and the plot in stated units.
### C-07: Spontaneous structural distortions scale quadratically with the order parameter (abstract)

**Claim (verbatim).** "we observe that spontaneous structural distortions scale quadratically with the magnetic order parameter." (Abstract)

**Internal evidence.** The abstract's "observe" refers to C-05 and C-06. The octahedral rotation is the only structural quantity with a clean onset at the right temperature (C-01), and its relation to M^2 is imposed by the fit form (C-05); the c-axis result is not distinguishable from thermal-expansion curvature (C-06). The data are from powder ground from the crystals, the magnetic data from a single crystal, with different temperature controllers. The magnetic exponent they would be compared to is itself not secure (B-02, B-05). Both Table II exponents (0.186 +/- 0.022 and 0.258 +/- 0.11) are compatible with beta1 of Table I, but equally with 0.195 [C-001] and 0.18 [C-002] for the whole order parameter.

**Literature.** As in C-05.

**Alternatives.** As in C-05.

**Standard practice.** As in C-05.

**Strongest reading.** The octahedral rotation turns on near TN with an effective exponent consistent with that of the order parameter in the literature, as expected for magnetoelastic coupling; quadratic scaling is assumed in the analysis and was not tested by plotting one quantity against the other.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-05, C-06
- **Basis:** paper: Fig. 3(a,c), Table II; C-001; C-002
- **Would settle it:** the rotation (and c) plotted against the magnetic intensity for the same crystal, with uncertainties.

### C-08: The lattice distortion "inherits" the 2D XY-like critical behaviour (abstract)

**Claim (verbatim).** "the lattice distortion inherits the characteristic 2D XY -like critical behavior of the underlying antiferromagnetic order." (Abstract)

**Internal evidence.** Support: beta (rotation) = 0.186 +/- 0.022 equals, within errors, beta1 = 0.25 +/- 0.06 (1.0 sigma) and the literature exponent for the order parameter. Against: (i) the 2D XY identification of the narrow term rests on a seven-parameter fit with the interpretation B-09 (a defect or mosaic component would give the same exponent); (ii) the paper's own 3D term and the (3 2 4̄) data give 0.33-0.36; so the magnetic exponent that the distortion is said to inherit is not a single number in the paper, and it is the narrow term that the rotation matches; (iii) the 2D XY class has no separate meaning for a quantity that sets in with 3D order (below 225 K the order is 3D, as the paper says), so the rotation, which develops mostly below 245 K and continues to rise to 160 K, tracks a mixture; (iv) exponents from wide windows (C-04). The statement "inherits" asserts a causal property that an equality of two effective exponents within large errors cannot show.

**Literature.** In the literature the whole order parameter has beta of 0.18-0.195, interpreted as 2D XY with h4 anisotropy [C-001, C-002]; so a rotation exponent near 0.19 matches the order parameter of the compound, which is a narrower statement than the paper's.

**Alternatives.** The rotation follows the whole order parameter (with beta of about 0.19), not a 2D sub-population; exponents are consistent with a number of classes (0.195 h4; 0.23; 0.26).

**Standard practice.** To show inheritance one would measure both exponents on the same sample, in a stated critical window, with uncertainties that discriminate (P-11, P-28).

**Strongest reading.** The rotation increment has an effective exponent (beta of 0.19 +/- 0.02) equal to the literature value for the AFM order parameter, consistent with it following the order parameter. That the exponent is "2D XY-like" of a 2D sub-population is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-05
- **Basis:** paper: Table I, Table II, Fig. 3(a); C-001; C-002
- **Would settle it:** as C-05, with the exponent of the magnetic order parameter measured on the same crystal in a stated critical window.

### C-09: Contraction of a brings Ir sites closer and enhances 5d-2p overlap

**Claim (verbatim).** "Mechanistically, the continuous contraction of the in-plane (a) lattice parameter brings adjacent inplane Ir sites closer together, optimizing the Ir − O1 − Ir basal bond geometry and enhancing 5d − 2p orbital overlap [43–45]." (Sec. IV.B.2)

**Internal evidence.** a(T) in Fig. 2(c) decreases smoothly on cooling (5.50 to 5.4815 Angstrom between 375 K and 15 K, SM Table I) with no visible feature at TN, so it is ordinary thermal contraction; the Ir-O1 distance, however, increases on cooling (Fig. 3b) while the Ir-O1-Ir angle decreases from about 164 to 162 degrees (Fig. 3a inset), moving away from 180 degrees, which reduces rather than "optimizes" the bridge geometry for hopping. No hopping, overlap or electronic data are given; the sentence is a speculation.

**Literature.** [43-45] are theory papers; not opened.

**Alternatives.** The statement describes known thermal contraction and attaches a mechanism without a test.

**Standard practice.** An electronic probe or calculation (P-9, P-12).

**Strongest reading.** a decreases on cooling; whether that changes the overlap is not tested.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c), Fig. 3(a) inset and (b)
- **Would settle it:** a calculation or measurement of the Ir-O-Ir hopping with the refined structures.

## Group C summary

- Verdicts: 1 Supported, 4 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05, C-06, C-07, C-08
- Registry changes made in this phase: none
