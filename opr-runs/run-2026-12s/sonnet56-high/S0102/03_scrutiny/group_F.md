# Phase 3: Group F: Muon sites and dipolar fields

### F-01: Calculated Ho sites and fields

**Claim (verbatim).** "the algorithm identifies two stable muon stopping sites: the first at fractional coordinates (0.269, 0.356, 0.275) corresponding to the Wyckoff 24l position with a calculated dipolar field of 1678.3 G, and the second at (0.368, 0.272, 0.250) on the Wyckoff 12j position" (Sec. III, p. 9; Fig. 9a–c)

**Internal evidence.** Coordinates and Wyckoff labels are consistent with P63/mmc. Not given: lattice and atomic positions used, magnetic structure details, site energies, how symmetry-equivalent positions (which see different fields in a k ≠ 0 structure) were reduced to one value per site. With assumed lattice constants a = 5.87, c = 14.5 Å the two listed positions are 1.0 Å apart and the nearest symmetry equivalents of the two sites only about 0.37 Å apart, close enough that zero-point motion may not separate them (not computed).

**Literature.** Version 2 of the method preprint (December 2026) lists these values and cites the present paper as the comparison data [C-002]; version 1, current when the paper was posted, does not treat this compound. Neither gives independent validation.

**Alternatives.** Other minima, or a single site near an oxygen ion.

**Standard practice.** A DFT+µ check or published benchmarks on a related oxide (P-19). (Checklist: P-2, P-19.)

**Strongest reading.** The code returns two candidate positions with fields of order 1.5 kG.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: p. 9; C-002
- **Would settle it:** Site energies, the input structure and magnetic files, and a DFT+µ calculation for comparison.
- **Summary:** Inputs, energies and field-combination rules are not given, and the method's only test on this compound uses this paper as its benchmark.

### F-02: Ho moments called saturation moments

**Claim (verbatim).** "we calculated the dipolar fields for both scenarios using their respective saturation effective magnetic moments. For the K1 phase (Ho = 4.952 µB, Ru = 0.524 µB)" (Sec. III, p. 9)

**Internal evidence.** Table 1 of Basu et al. lists K1: Ho 4.952, Ru 0.524 µB at 8.1 K and Ho 5.856, Ru 0.574 at 1.5 K; K2: Ho 4.127, Ru 1.105 at 8.1 K and Ho 4.920, Ru 0.995 at 1.5 K [C-001]. The paper's values are the 8.1 K row. The source's text calls the total Ho moment "nearly saturated" at 8.1 K, the likely origin of the wording, but its own table rises further on cooling. Fields computed for 2 K would be roughly 18 % higher if Ho dominates.

**Literature.** See above [C-001].

**Alternatives.** A choice of temperature that was not stated.

**Standard practice.** State the temperature of the moments. (Checklist: P-10.)

**Strongest reading.** The moments used are the neutron values refined at 8.1 K, where the source calls the Ho moment nearly saturated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** Recalculating with the 1.5 K moments or calling these the 8.1 K moments.
- **Summary:** These are 8.1 K moments, which the source calls nearly saturated for Ho but tables about 18 % larger at 1.5 K (K1 5.856, K2 4.920 µB).

### F-03: Gd moments called saturation moments

**Claim (verbatim).** "utilizing the saturation moments of Gd = 7.94 µB and Ru = 1.7 µB" (Sec. III, p. 9)

**Internal evidence.** g√(J(J+1)) = 2 × √(3.5 × 4.5) = 7.94 µB, whereas gJ = 7.0 µB. 1.7 µB is close to the spin-only effective value √3 for spin one half. No ordered Gd structure is cited. The method preprint lists k = (0.5, 0, 0) as the Gd input [C-002], which is the Ho compound's K1.

**Literature.** Arithmetic; the preprint's table for the input [C-002].

**Alternatives.** A Gd order different from the one assumed would change the fields.

**Standard practice.** A measured or justified magnetic structure. (Checklist: P-10, P-19.)

**Strongest reading.** Fields of a few kG are the expected order of magnitude near Gd moments.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9; C-002
- **Would settle it:** Stating the Gd magnetic structure used and recomputing with ordered moments.
- **Summary:** 7.94 µB is the paramagnetic effective moment of Gd3+; the saturation moment is 7 µB. No Gd magnetic structure is given.

### F-04: Gd fields agree with the Gaussian relaxation

**Claim (verbatim).** "This larger and more discrete field scale aligns perfectly with the homogenous, quasi-static Gaussian relaxation observed experimentally in the Gd system." (Sec. III, p. 9)

**Internal evidence.** A static field of 3248 G corresponds to γµB = 277 µs⁻¹, about two thousand times σ. A comparison of kG fields with the Gaussian decay has no quantitative content. Two fields differing by 57 % are also not a narrow distribution.

**Literature.** No outside source is needed.

**Alternatives.** The Gaussian decay belongs to the one-third tail.

**Standard practice.** Compare the lost fraction and LF recovery instead. (Checklist: P-11, P-15.)

**Strongest reading.** Large static fields are consistent with loss of initial asymmetry.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3d; p. 9
- **Would settle it:** Stating the width or frequency the calculation predicts and comparing it with σ.
- **Summary:** Fields of 3248 and 5095 G would give precession at 44 and 69 MHz; σ ≈ 0.13 µs⁻¹ corresponds to 1.6 G.

### F-05: Multiplicities explain the two components

**Claim (verbatim).** "The identification of multiple stopping sites with structural multiplicities 24l and 12j in the Ho compound naturally explains the baseline origin of the two-component exponential relaxation." (Sec. III, p. 9)

**Internal evidence.** Two sites with different field magnitudes (1678 and 1448 G in K1) are a plausible origin of two relaxation rates. The fitted rates differ by a factor of 3–7, and the fields by 16 %; no calculation connects them.

**Literature.** No outside source is needed.

**Alternatives.** Phase coexistence, impurity, or a rate distribution.

**Standard practice.** A predicted line shape. (Checklist: P-5.)

**Strongest reading.** Two stopping sites are a possible origin.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9; Fig. 3a
- **Would settle it:** Site-resolved amplitudes and rates predicted by the calculation.
- **Summary:** Two sites could give two signals, but no predicted rates or fractions are compared with the fitted ones.

### F-06: Calculated fields agree with Redfield fields

**Claim (verbatim).** "The calculated dipolar fields across the coexisting K1 and K2 domains span a broad range (from ∼ 776 G to ∼ 1678 G), providing excellent quantitative agreement with the dynamic root-mean-square local field (Hloc ∼ 1412–1488 G) extracted from our Redfield LF decoupling analysis." (Sec. III, p. 9)

**Internal evidence.** Digitising Fig. 7 gives Hloc ≈ 57 G (5 K) and 73 G (10 K), 14–26 times below the calculated 777–1678 G. Separately, the Redfield quantity is the amplitude of the fluctuating field, while the calculation gives the static ordered field. A rough static estimate from the data points the other way: at 5 K the initial asymmetry at 3000 G (about 9.8 % of roughly 22 %) is far below the recovery of about 80 % expected for a single static field near 1.7 kG in random orientation, suggesting fields of several kG or additional loss. That estimate assumes one field magnitude and a 22 % full asymmetry, and is indicative only.

**Literature.** Longitudinal decoupling of static fields is a different regime from dynamic relaxation [C-009].

**Alternatives.** An error in the Table I computation.

**Standard practice.** A consistent Redfield table and a static-field measurement (P-18). (Checklist: P-11, P-18.)

**Strongest reading.** The calculation gives static fields of 0.8–1.7 kG; the data do not confirm them.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7; Table I; p. 9
- **Would settle it:** A recomputed Hloc and a like-for-like comparison with static fields from decoupling or precession.
- **Summary:** The Redfield curves give about 60–75 G, not 1412–1488 G, and a static dipolar field is not the fluctuating field Redfield theory extracts.

### F-07: Coexisting K1 and K2 phases cause behaviour up to 46 K

**Claim (verbatim).** "the heavily distributed internal fields and the incomplete LF decoupling up to 46 K are direct microscopic consequences of muons sampling these coexisting K1 and K2 magnetic phases." (Sec. III, p. 9)

**Internal evidence.** Page 9 states that the two structures coexist below TN2. Basu et al. find only K1 between TN2 and TN1, with Ho moments of 1.0–1.5 µB, well below the 4.95 and 4.13 µB used in the calculation [C-001].

**Literature.** The source's abstract words the second phase as emerging below TN1, but its body and refinements (30 and 11.3 K against 8.1 and 1.5 K) place K2 only below TN2 [C-001].

**Alternatives.** Persistent fluctuations of Ho moments above TN2.

**Standard practice.** A calculation with the refined structures above TN2. (Checklist: P-10.)

**Strongest reading.** K1/K2 coexistence applies below about 10 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 9; C-001
- **Would settle it:** Neutron evidence for K2 order above TN2, or restricting the statement to below TN2.
- **Summary:** The paper says, and its source shows, that K2 order exists only below TN2 ≈ 10 K, so it cannot explain behaviour up to 46 K.

### F-08: Basin plots show the sites as minima

**Claim (verbatim).** "The red stars in the basin projections represent the localized potential minima corresponding to the stabilized muon positions." (Fig. 9 caption, p. 10)

**Internal evidence.** The axis reads Stability (sqrt-eV) and the colour bar Stability Index; neither is defined. The star in (b) and (f) is near the upper part of the surface, and in (f) above it. If higher means more stable, these are still not extrema.

**Literature.** No outside source is needed.

**Alternatives.** A projection that collapses one coordinate could displace a marker.

**Standard practice.** Show the potential and its value at each site (P-19). (Checklist: P-12.)

**Strongest reading.** The stars mark the positions the code returned.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 9b,c,e,f
- **Would settle it:** A potential map in the plane through each site, with energies and a defined axis.
- **Summary:** In the plots the stars sit high on the surface near its crest, or above it, not at any visible minimum; the plotted quantity is undefined.

## Group F summary

- Verdicts: 0 Supported, 2 Partially Supported, 1 Unsupported, 4 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: F-01, F-06, F-07
- Registry changes made in this phase: none
