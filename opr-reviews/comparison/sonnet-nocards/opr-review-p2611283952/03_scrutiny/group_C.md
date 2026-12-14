# Phase 3: Scrutiny, group C: Structure and magneto-structural coupling

### C-01: A small c-axis shoulder at 200-240 K is visible; [38] is not shown to 

**Check.** Fig. 2d shows a shoulder in c between about 200 and 240 K, with a total change of about 0.001-0.002 A against error bars of a similar size on several points, so the anomaly is small but visible. [38]'s abstract concerns local lattice distortions in the room-temperature phase and does not mention a c-axis anomaly at TN [C-004] (abstract only; the paper may report one in the full text). The observation is plausible; the citation is not shown to support it.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d; C-004
- **Would settle it:** The source that reports the c-axis anomaly, or error bars and a derivative plot for the paper's own data.

### C-02: A trend is visible, but GOF about 66, unphysical Uiso and no error bar

**Claim (verbatim).** "Below ∼ 250 K, the in-plane basal Ir − O1 − Ir bond angle drops sharply untill 150 K, signaling enhanced staggered octahedral rotations (Fig. 3(a)-inset). Concurrently, the basal bond length increases abruptly below ∼ 250 K before plateauing below ∼ 200 K (Fig. 3(b))." (Sec. IV.B.1, p. 5; Fig. 3a-b; SM Table I)

**Internal evidence.** The bond length varies by about 0.002 A (1.9625 to 1.9645 A, Fig. 3b), with point-to-point scatter of about 0.0005 A, and no uncertainties are given. SM Table I reports GOF = 61-66 and Rwp = 14-15.5% for every temperature; the O1 thermal parameter falls from 0.0101 (100 K) to 0.0023 (200 K) and the Sr value is negative at 15 K (-0.00095), which are not physical trends for thermal displacements and indicate correlated refinement of oxygen position and Uiso. O1 x changes from 0.29132 (300 K) to 0.29241 (375 K), a reversal of 0.0011, similar in size to the 100-200 K change (0.00087). Ir-O-Ir of 162-164 degrees (inset) corresponds to a rotation of about 8-9 degrees (180 - 2 theta), while Boseggia et al. report 11.8(1) degrees [C-005]; the paper does not comment on the 25 percent gap.

**Literature.** The established octahedral rotation is 11.8(1) degrees [C-005] (abstract). Sensitivity of X-ray powder data to oxygen positions next to Ir (Z = 77) is limited; the paper does not discuss it.

**Alternatives.** Refinement correlations between x(O1), Uiso, and background/peak profile; Rwp-limited systematic error; a preferred-orientation or microstrain effect after grinding (the powder was ground).

**Standard practice.** Sub-0.01 A bond-length changes from X-ray powder data require refinement with stated uncertainties, constrained or physically sensible Uiso, and a check against an independent probe, ideally neutron data (P-27, P-28).

**Strongest reading.** The refined positions give a smooth rise of the nominal rotation on cooling below about 245 K. The magnitude of the effect (about 0.9 degrees) and its shape are not established to the precision used in later fits.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SM Table I; Fig. 3a-b; C-005
- **Would settle it:** Neutron or PDF refinement with reported uncertainties and a fixed, physically constrained Uiso, and the rotation compared with the 11.8 degree value.

### C-03: Dips in a numerically differentiated, noisy bond-length series are not

**Claim (verbatim).** "Crucially, this structural leveling directly matches the crossover to the 3D long-range antiferromagnetic interaction driven by the interlayer coupling." (Sec. IV.B.1, pp. 5-6; Fig. 3b inset)

**Internal evidence.** The derivative is taken numerically from a bond-length series with scatter of about 0.0005 A at 5 K steps (Fig. 3b), so alpha is noise-dominated: the inset changes sign repeatedly from point to point, and the two 'minima' at 210 and 240 K are individual points among similar fluctuations at 175-190 K. The paper states a minimum 'precisely at TN = 240 K' while TN is 244 +/- 0.8 K in Table I and 243.26 K in Table II. The caption labels the 210 K minimum T3D, the text T2D-3D (and T3D = 225 K elsewhere).

**Literature.** The Ehrenfest-relation argument is qualitative and cited generally ([16], [27], [30], [34]); these were not opened and the internal point does not depend on them.

**Alternatives.** Noise in a differentiated refinement series; coincidence with a single outlying point.

**Standard practice.** An anomaly in a derivative should be shown to exceed the noise (smoothing, error propagation, or comparison with specific heat or susceptibility measured on the same sample).

**Strongest reading.** The bond length rises below about 250 K and levels off around 200 K, giving two nominal features that are not distinguishable from scatter at the 5 K spacing and 0.0005 A noise level.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b inset; Table I; Table II; Fig. 3 caption
- **Would settle it:** Heat capacity or thermal expansion on the same crystals, and a bond-length series with error bars.

### C-04: Landau theory gives epsilon proportional to M^2 with beta = 1/2; the u

**Check.** The SM derivation (Eqs. 3-14) gives epsilon = -(lambda/C_EL) M^2 and, after renormalizing the quartic coefficient, beta = 1/2, a mean-field result 'provided that b* > 0'. The main text writes Eq. 2 with a general beta and then fits beta = 0.19-0.36. The relation epsilon proportional to M^2 follows from the Landau model; using it with non-mean-field exponents is an assumption that neither the main text nor the SM justifies, and the SM never mentions the 2D XY class that the paper wants to apply. Standard Landau result; the extension is untested.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III; SM Eqs. 3-14
- **Would settle it:** A statement that the relation is applied beyond mean field, with theory for the critical regime.

### C-05: Static locking of canting to rotation is established in the literature

**Check.** Boseggia et al. confirm that the moments rigidly follow the octahedral rotation (canting 12.2(8) degrees vs rotation 11.8(1) degrees) [C-005]; Liu et al. map the canted-to-collinear transition against the rotation [C-013]. The locking is established as a static, low-temperature property. The statement is supported, but it concerns the static relation and does not say that small temperature changes in the rotation track M^2.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-005; C-013

### C-06: 0

**Check.** 0.186 +/- 0.022 is 0.4 sigma from the XY h4 value 0.195(4) reported by Vale et al. [C-001], so the stated consistency holds numerically. Caveats: the fit range is not given, TN is free and covaries with beta, and the data (Fig. 3a) rest on the refinement of C-02. The same paper uses 0.26 as the '2D XY' value, which is 3.4 sigma from this beta, so the structural exponent is not consistent with the benchmark used in B-04.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table II; Fig. 3a; C-001

### C-07: Exponents are compatible within about one sigma, but the quadratic rel

**Claim (verbatim).** "This behavior supports a quadratic coupling between the octahedral distortion and the magnetic order parameter (∆θoct ∝ M 2 ), as expected from minimizing the magnetoelastic free energy within Ginzburg–Landau theory [25, 41, 42]." (Sec. IV.B.2, p. 6; Abstract)

**Internal evidence.** The fit form is Delta theta proportional to (TN - T)^(2 beta). Quadratic dependence on M is assumed in this form, so a good fit cannot test it. A direct test would plot Delta theta against the measured (1 2 0) or (3 2 -4) intensity, which is proportional to M^2 (B-01); this is not shown. Exponent comparison: the intensity exponent in Eq. 3 is 2 beta1 = 0.50 +/- 0.12 for the 2D term (Table I), while the rotation exponent is 2 beta = 0.372 +/- 0.044 (Table II); the difference 0.128 is 1.0 sigma, so the exponents are compatible but not strongly tested. The intensity is dominated (weight 0.71) by the 3D term with beta2 = 0.36, which is a third comparison the paper does not make. SM Sec. II derives only the mean-field result beta = 1/2 and epsilon proportional to M^2.

**Literature.** [25] supplies the exponent for the magnetic order, not a structural scaling; [41] and [42] were not opened. The proportionality between a magnetoelastic strain and M^2 is standard Landau theory (SM Sec. II).

**Alternatives.** Any smooth, order-parameter-like onset with a similar exponent, including a response tied to the energy density (which scales differently near a critical point) or to a structural change not linked to M. A temperature-dependent refinement artefact (C-02) could also produce a similar onset.

**Standard practice.** Show the structural quantity against the independent magnetic intensity (a linear plot would test the quadratic relation) and show a magnetostrictive coefficient, with uncertainties; a second structural probe (for example c strain, or neutron data) would add an independent line (P-13, P-32).

**Strongest reading.** A rotation-like quantity from the refinement turns on near TN with an exponent that agrees within about one sigma with the magnetic intensity exponent, which is compatible with a coupling proportional to M^2. The quadratic relation itself is assumed in the fit and not independently shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I; Table II; Fig. 3a; SM Sec. II
- **Would settle it:** Plot of the refined rotation (and c strain) against the integrated (1 2 0) and (3 2 -4) intensities measured on the same temperature grid, with uncertainties on both axes.

### C-08: Fig

**Claim (verbatim).** "following a critical scaling form ∆cmag ∝ (TN − T )2β with β = 0.258. This behavior is consistent with a quadratic dependence on the AFM order parameter (∆cmag ∝ M 2 ), providing further complementary evidence of magnetostructural coupling in Sr2 IrO4 ." (Sec. IV.B.2, p. 6; Fig. 3c; Table II)

**Internal evidence.** The text calls the plotted quantity Delta c_mag, but the y-axis of Fig. 3c reads Delta(dc/dT) in A/K with values 0.9-1.3, which is not a length and is some orders of magnitude larger than a thermal-expansion slope (c changes by about 0.006 A between 200 and 375 K, SM Table I). The legend suggests a ratio of dc/dT to the high-T slope (dimensionless). If the derivative were fitted, the exponent for Delta c would be 2 beta, not the fitted exponent, so the fitted function and the stated scaling form do not match. The exponent has a relative uncertainty of 43 percent. Above TN the points scatter between 0.9 and 1.07, comparable to the signal (about 0.3). The baseline is a linear extrapolation from a 35 K window (340-375 K) down to 200 K. TN = 240.38 K differs from 244 K (Table I).

**Literature.** [37] is a neutron study of a nickelate in which an anomalous c/a shrinkage was found [C-012]; it supports the general idea of a lattice anomaly from extrapolated high-temperature behaviour, not this analysis.

**Alternatives.** Ordinary anharmonic thermal expansion that deviates from a short-window linear baseline; negative thermal expansion of c is already present at 300-375 K (Fig. 3c inset), so the baseline is a choice.

**Standard practice.** A strain anomaly is shown as the difference from an extrapolated baseline with the baseline's uncertainty propagated; the plotted quantity and units must match the text (P-17, P-18).

**Strongest reading.** c shows a shoulder between 200 and 240 K (C-01). That it follows (TN - T)^(2 beta) with beta about 0.26 is not demonstrated: exponent error 43 percent, mismatched plotted quantity.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; Table II; Sec. IV.B.2; C-012
- **Would settle it:** Plot of Delta c = c - baseline against T and against M^2, with baseline uncertainty, on at least one further crystal.

### C-09: Exponents agree within one sigma but cannot separate 2D XY from nearby

**Claim (verbatim).** "Importantly, the lattice distortion inherits the characteristic 2D XY -like critical behavior of the underlying antiferromagnetic order." (Abstract)

**Internal evidence.** Three exponents are available: magnetic 0.25 +/- 0.06, rotation 0.186 +/- 0.022, c strain 0.258 +/- 0.11. They are mutually compatible within about 1 sigma. But (i) none discriminates 2D XY from neighbouring classes (B-04); (ii) the rotation exponent matches the XY h4 value 0.195(4) [C-001], while the paper's own '2D XY' benchmark is 0.26, 3.4 sigma away; (iii) the Landau treatment gives beta = 1/2 and says nothing about the class (C-04); (iv) the rotation and c-strain data have the reliability problems of C-02 and C-08. 'Inherits' also implies that the structure takes the critical behaviour from the order parameter; compatible exponents show co-variation, not inheritance, and strain coupled to M^2 couples to an energy-like quantity near a critical point, so the same exponent is not guaranteed (reasoned from theory; not checked against a source in this run).

**Literature.** [25] found 0.195(4) and the XY h4 class for the magnetic order parameter [C-001]; it did not study the lattice. Fujiyama [24] found isotropic 2D Heisenberg behaviour above TN [C-002].

**Alternatives.** Both quantities show an onset near TN with exponents of 0.2-0.26 simply because both turn on at the same transition (any order-parameter-like onset gives a similar fit), and the structural exponent is a fit parameter of a noisy refined quantity.

**Standard practice.** A claim that a secondary quantity shares the criticality of the order parameter is normally tested by plotting one against the other over the critical region and by exponents with uncertainties that exclude neighbouring classes (P-13, P-26).

**Strongest reading.** The refined octahedral rotation turns on near TN with an exponent in the range of the magnetic exponent, within the large uncertainties. The paper establishes co-evolution near TN; it does not establish that the lattice 'inherits' a 2D XY-like criticality.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I; Table II; Fig. 3; C-001
- **Would settle it:** A direct plot of refined rotation against measured (1 2 0) intensity, an independent structural probe such as single-crystal diffraction of the rotation-sensitive reflections, and independent crystals.

### C-10: Only [25] supports the XY h4 relevance; [24] and [33] do not

**Check.** [25] assigns beta = 0.195(4) to the 2D XY h4 class and stresses XY anisotropy [C-001], which supports relevance. [24] reports isotropic Heisenberg behaviour [C-002] and [33] concerns the pure 2D XY model without a fourfold term [C-003] (abstract only), so neither supports the h4 statement. Supported by [25] only.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-002; C-003
- **Would settle it:** Remove [24] and [33] from that sentence, or show where they report a fourfold term.

### C-11: The a-axis contraction is ordinary thermal contraction; 'optimized geo

**Check.** Fig. 2c and SM Fig. 5 show a smooth contraction of a on cooling, which the SM describes as 'smooth, conventional thermal contraction'. The Ir-O1-Ir angle decreases on cooling (162-164 degrees, Fig. 3a inset), i.e. the bond becomes more bent, which would not by itself increase overlap. The claim of optimized geometry and increased overlap is asserted; the cited works [43-45] were not opened and no calculation is shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; Fig. 3a inset; SM Fig. 5
- **Would settle it:** A calculation of orbital overlap against the measured Ir-O-Ir angle.

## Group C summary

- Verdicts: 2 Supported, 6 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02 (used by C-03, C-07, C-09)
- Registry changes made in this phase: none
