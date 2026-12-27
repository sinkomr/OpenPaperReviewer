# Phase 2: Claims registry

Claims are quoted verbatim from arXiv:2611.28395v2 (pdftotext line breaks and hyphenation removed; superscripts written as superscripts). Groups follow the paper's logic, foundations first. 54 claims in six groups; 11 are marked headline. Date: 2026-12-15.

## Group A: Samples, structure and measurement basis

### A-01
- **Text (verbatim):** "Single crystals were grown using flux method."
- **Location:** Sec. II (Growth), p. 2
- **Type:** method
- **Tier:** 1, standard growth route for Sr2IrO4
- **Headline:** no
- **Evidence offered in the paper:** Methods text; Fig. 1(f) powder pattern of ground crystals
- **References cited for it:** [9]
- **Supplementary material:** not needed
- **Checklist items:** P-20

### A-02
- **Text (verbatim):** "Room-temperature powder X-ray diffraction pattern confirming the I41 /acd space group."
- **Location:** Fig. 1(f) caption, p. 2
- **Type:** observation
- **Tier:** 1, the accepted structure of Sr2IrO4
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(f) Rietveld fit; SM Table I
- **Supplementary material:** partly needed (SM Table I), available
- **Checklist items:** P-30

### A-03
- **Text (verbatim):** "The integrated magnetic Bragg scattering intensity (I) is proportional to the square of the staggered magnetization (M ), which serves as the antiferromagnetic order parameter"
- **Location:** Sec. IV.A, p. 3
- **Type:** method
- **Tier:** 1, standard relation for magnetic Bragg scattering
- **Headline:** no
- **Evidence offered in the paper:** asserted (standard)
- **Supplementary material:** not needed

### A-04
- **Text (verbatim):** "The (1 2 0) magnetic Bragg reflection is predominantly sensitive to in-plane antiferromagnetic (AFM) ordering … periodicity [18, 31]. In contrast, the (3 2 4̄) magnetic reflection is sensitive to the three-dimensional antiferromagnetic ordering periodicity"
- **Location:** Sec. IV.A, p. 3
- **Type:** method
- **Tier:** 2, a measurement-design premise on which the 2D/3D decomposition rests
- **Headline:** no
- **Evidence offered in the paper:** asserted with citations; no L-scan or structure-factor calculation shown
- **References cited for it:** [18], [31]
- **Supplementary material:** not needed
- **Checklist items:** P-26, P-8

### A-05
- **Text (verbatim):** "Using complementary resonant X-ray diffraction and high-energy total scattering measurements on single crystals of Sr2 IrO4"
- **Location:** Abstract
- **Type:** method
- **Tier:** 1, description of what was measured
- **Headline:** no
- **Evidence offered in the paper:** Sec. II; Fig. 2(c, d), Fig. 3
- **Supplementary material:** not needed
- **Checklist items:** P-31, P-11

## Group B: Resonant diffraction: magnetic order and critical exponents

### B-01
- **Text (verbatim):** "As illustrated in Fig. 1(g), the (1 2 0) rocking curve comprises two distinct components"
- **Location:** Sec. IV.A.1, p. 3; Fig. 1(g)
- **Type:** observation
- **Tier:** 1, directly visible in the raw scans
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(g); SM Fig. 4(a)
- **Supplementary material:** partly needed (SM Fig. 4), available
- **Checklist items:** P-18

### B-02
- **Text (verbatim):** "a low-angle peak (Pk2) that disappears above 225 K and the high-angle peak (Pk1) that survives to 240 K."
- **Location:** Sec. IV.A.1, p. 3
- **Type:** observation
- **Tier:** 1, read from raw scans
- **Headline:** no
- **Evidence offered in the paper:** SM Fig. 4(a); Fig. 2(a)
- **Depends on:** B-01
- **Supplementary material:** partly needed (SM Fig. 4), available
- **Checklist items:** P-13, P-15

### B-03
- **Text (verbatim):** "Fitting the (1 2 0) integrated intensity profile (Fig. 2(a)) via Eq. 3 … yielding TN ≈ 240 K and T3D ≈ 225 K."
- **Location:** Sec. IV.A.1, p. 4; Table I
- **Type:** quantity
- **Tier:** 2, fitted transition temperatures and exponents
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(a); Table I; Eq. (3)
- **References cited for it:** [25]
- **Depends on:** B-01
- **Supplementary material:** partly needed (SM Fig. 4), available
- **Checklist items:** P-3, P-4, P-13, P-19, P-24

### B-04
- **Text (verbatim):** "Fitting the (1 2 0) integrated intensity profile (Fig. 2(a)) via Eq. 3 accurately decouples the quasi-2D-like and 3D-like magnetic correlations of the bulk system [25]"
- **Location:** Sec. IV.A.1, p. 4
- **Type:** method
- **Tier:** 2, an analysis choice that defines the 2D and 3D components used throughout
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(a); Eq. (3)
- **References cited for it:** [25]
- **Depends on:** A-04, B-01
- **Supplementary material:** partly needed (SM Fig. 4), available
- **Checklist items:** P-8, P-19, P-24

### B-05
- **Text (verbatim):** "The temperature-dependent (3 2 4̄) integrated intensity (Fig. 2(a)-inset) yields a critical exponent consistent with the 3D XY universality class."
- **Location:** Sec. IV.A.1, p. 4; Table I
- **Type:** comparison
- **Tier:** 2, assignment of a universality class
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(a) inset; Table I (β2 = 0.334 ± 0.007)
- **References cited for it:** [30], [32]
- **Depends on:** B-03
- **Supplementary material:** partly needed (SM Fig. 4(b)), available
- **Checklist items:** P-21, P-24, P-25

### B-06
- **Text (verbatim):** "The critical exponent β2 extracted from this analysis falls within the standard limits of 3D XY (β ≈ 0.345), and 3D Heisenberg (β ≈ 0.365) behaviors, essentially confirming 3D criticality [30, 32]."
- **Location:** Sec. IV.A.1, p. 4
- **Type:** interpretation
- **Tier:** 2, dimensional assignment from an exponent
- **Headline:** no
- **Evidence offered in the paper:** Table I (β2 = 0.36 ± 0.08)
- **References cited for it:** [30], [32]
- **Depends on:** B-03, B-04
- **Supplementary material:** not needed
- **Checklist items:** P-21, P-25

### B-07
- **Text (verbatim):** "Remarkably, the (1 2 0) component (orange dashed fit in Fig 2(a)) that persists above T3D is well described by an exponent of β1 ≈ 0.25. This value is close to the 2D XY (β ≈ 0.26) universality class [24, 30, 33]."
- **Location:** Sec. IV.A.1, p. 4; Table I
- **Type:** comparison
- **Tier:** 2, a central assignment of a universality class
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2(a); Table I (β1 = 0.25 ± 0.06)
- **References cited for it:** [24], [30], [33]
- **Depends on:** B-03, B-04
- **Supplementary material:** partly needed (SM Fig. 4), available
- **Checklist items:** P-21, P-24, P-25, P-10

### B-08
- **Text (verbatim):** "Below TN ≈ 240 K, the system establishes long-range in-plane antiferromagnetic (AFM) order, while weak interlayer coupling drives a subsequent bulk 3D AFM order below T3D ≈ 225 K."
- **Location:** Sec. I, p. 2; Sec. IV.A.1, p. 4
- **Type:** interpretation
- **Tier:** 3, departs from the single 3D ordering transition reported for Sr2IrO4 in the cited literature
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1(g); Fig. 2(a, b); Table I; SM Fig. 4
- **References cited for it:** [14], [24], [25]
- **Depends on:** A-04, B-02, B-04
- **Supplementary material:** partly needed (SM Fig. 4), available
- **Checklist items:** P-8, P-9, P-10, P-20, P-26

### B-09
- **Text (verbatim):** "Our analysis identifies a crossover temperature (T2D−3D ≈ 210 K), below which enhanced interlayer magnetic coupling favors predominantly 3D correlations [14, 24]."
- **Location:** Sec. IV.A.1, p. 4; Table I
- **Type:** quantity
- **Tier:** 2, a new characteristic temperature
- **Headline:** no
- **Evidence offered in the paper:** Table I ("210 K", no uncertainty); Fig. 2(b) dashed line; Fig. 3(b) inset
- **References cited for it:** [14], [24]
- **Depends on:** B-04, B-08
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-13

### B-10
- **Text (verbatim):** "The quasi-2D component exhibits a sharp, nearly temperature-independent, FWHM with negligible broadening up to TN ."
- **Location:** Sec. IV.A.1, p. 4; Fig. 2(b)
- **Type:** observation
- **Tier:** 1, read from a plotted fit result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(b) orange squares
- **Depends on:** B-01
- **Supplementary material:** not needed

### B-11
- **Text (verbatim):** "The power-law critical exponent ν ≈ 0.69, extracted from the temperature-dependent FWHM of the fluctuating magnetic domains near the critical temperature TN (Fig. 2(b)), lies between the theoretical 3D XY (ν ≈ 0.67) and 3D Heisenberg (ν ≈ 0.71) values."
- **Location:** Sec. V, p. 9; Fig. 2(b)
- **Type:** quantity
- **Tier:** 2, a critical exponent compared with universality classes
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(b) ("ν=0.691", Pk2 above 210 K)
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-13, P-15, P-25

### B-12
- **Text (verbatim):** "In contrast, Peak 2 shows a pronounced reduction in the Qx correlation length above ∼ 180 K, coinciding with the onset of FWHM broadening (black dashed line in Fig. 2(b)), consistent with a gradual weakening of inter-layer magnetic coupling."
- **Location:** Sec. IV.A.1, p. 4; Fig. 2(b) inset
- **Type:** interpretation
- **Tier:** 2, interpretation of a correlation length
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(b) lower inset
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4

## Group C: Powder diffraction: magnetostructural coupling

### C-01
- **Text (verbatim):** "both the in-plane (a) and out-of-plane (c) lattice parameters evolve continuously from 375 down to 15 K."
- **Location:** Sec. IV.B, p. 5; Fig. 2(c, d)
- **Type:** observation
- **Tier:** 1, read from refined lattice parameters
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(c, d); SM Fig. 5(a, b)
- **Supplementary material:** partly needed (SM Fig. 5), available

### C-02
- **Text (verbatim):** "The c-axis lattice parameter exhibits a distinct anomalous response within the 200–240 K range, which coincides with the onset of antiferromagnetic (AFM) order at TN [38, 39]."
- **Location:** Sec. IV.B.1, p. 5; Fig. 2(d)
- **Type:** observation
- **Tier:** 2, a small structural anomaly at the magnetic transition
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(d)
- **References cited for it:** [38], [39]
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-23

### C-03
- **Text (verbatim):** "As shown in Fig. 3(a), θoct remains nearly constant upon cooling until it undergoes an abrupt, continuous expansion below ∼ 245 K."
- **Location:** Sec. IV.B.2, p. 6; Fig. 3(a)
- **Type:** observation
- **Tier:** 2, a magnetoelastic change of a structural parameter
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(a) and inset; SM Table I
- **Supplementary material:** partly needed (SM Table I), available
- **Checklist items:** P-3, P-12, P-13, P-23, P-30

### C-04
- **Text (verbatim):** "The extracted αIr−O1 (see Fig. 3(b)-inset) exhibit a sharp negative drop to its absolute minimum precisely at TN = 240 K."
- **Location:** Sec. IV.B.1, pp. 5–6; Fig. 3(b) inset
- **Type:** observation
- **Tier:** 1, read from a derivative of plotted data
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(b) and inset
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-13, P-23

### C-05
- **Text (verbatim):** "the derivative increases before showing a second pronounced dip around T2D−3D = 210 K. Crucially, this structural leveling directly matches the crossover to the 3D long-range antiferromagnetic interaction driven by the interlayer coupling."
- **Location:** Sec. IV.B.1, p. 6; Fig. 3(b) inset
- **Type:** interpretation
- **Tier:** 2, links a structural feature to a magnetic crossover
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(b) inset
- **Depends on:** B-09, C-04
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-23

### C-06
- **Text (verbatim):** "The fit yields TN = 243 K and β = 0.186, consistent with the critical exponent associated with the 2D XY h4 universality class."
- **Location:** Sec. IV.B.2, p. 6; Fig. 3(a); Table II
- **Type:** comparison
- **Tier:** 2, universality-class assignment of a structural exponent
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(a); Table II (0.186 ± 0.022, 243.26 ± 2.26 K)
- **References cited for it:** [25], [41], [42]
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-23, P-24, P-25

### C-07
- **Text (verbatim):** "we observe that spontaneous structural distortions scale quadratically with the magnetic order parameter."
- **Location:** Abstract; Sec. IV.B.2, p. 6
- **Type:** interpretation
- **Tier:** 2, a headline magnetostructural relation
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3(a, c); Tables I–II; Eq. (1)
- **References cited for it:** [25], [41], [42]
- **Depends on:** C-03, C-06, C-09, B-03
- **Supplementary material:** partly needed (SM Sec. II), available
- **Checklist items:** P-8, P-10, P-20

### C-08
- **Text (verbatim):** "Importantly, the lattice distortion inherits the characteristic 2D XY -like critical behavior of the underlying antiferromagnetic order."
- **Location:** Abstract; Sec. IV.B.2, p. 6
- **Type:** interpretation
- **Tier:** 2, a headline statement about structural criticality
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3(a, c); Table II
- **References cited for it:** [24], [25], [33]
- **Depends on:** B-07, B-08, C-06, C-07, C-09
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-21, P-25

### C-09
- **Text (verbatim):** "As shown in Fig. 3(c), ∆cmag develops near TN and increases upon cooling, following a critical scaling form ∆cmag ∝ (TN − T )2β with β = 0.258."
- **Location:** Sec. IV.B.2, p. 6; Fig. 3(c); Table II
- **Type:** quantity
- **Tier:** 2, a fitted structural exponent
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(c) and inset; Table II (0.258 ± 0.11, 240.38 ± 1.87 K)
- **References cited for it:** [37]
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-15, P-17, P-19, P-23

### C-10
- **Text (verbatim):** "This behavior is consistent with a quadratic dependence on the AFM order parameter (∆cmag ∝ M 2 ), providing further complementary evidence of magnetostructural coupling in Sr2 IrO4 ."
- **Location:** Sec. IV.B.2, p. 6
- **Type:** interpretation
- **Tier:** 2, second leg of the M² claim
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(c); Table II
- **Depends on:** C-09
- **Supplementary material:** not needed
- **Checklist items:** P-8

### C-11
- **Text (verbatim):** "Moreover, the co-evolving octahedral rotation and tetragonal distortion (apical to basal bond length ratio) places this system near the phase boundary separating the ab-canted and c-collinear magnetic regimes (blue box in Fig. 1(e))."
- **Location:** Sec. IV.B.2, p. 6; Fig. 1(e)
- **Type:** comparison
- **Tier:** 2, placement on a theoretical phase diagram
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(e); Fig. 3(a); SM Fig. 5(d)
- **References cited for it:** [13]
- **Depends on:** C-03
- **Supplementary material:** partly needed (SM Fig. 5), available
- **Checklist items:** P-12, P-13

## Group D: XPCS: magnetic dynamics

### D-01
- **Text (verbatim):** "At 100 K and across the Q-regions, the dynamics exhibit two distinct characteristic timescales for the (1 2 0) peak, indicating the coexistence of more than one dynamical processes."
- **Location:** Sec. IV.C, p. 6; Fig. 4(e–g)
- **Type:** observation
- **Tier:** 2, observation from XPCS fits
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(e–g); SM Fig. 7
- **Supplementary material:** partly needed (SM Fig. 7), available
- **Checklist items:** P-18, P-27, P-28

### D-02
- **Text (verbatim):** "X-ray photon correlation spectroscopy (XPCS) reveals multiscale, temperature- and wave-vector-dependent magnetic dynamics"
- **Location:** Abstract; Sec. IV.C; Fig. 4(i)
- **Type:** observation
- **Tier:** 2, headline XPCS result
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4(e–j); SM Figs. 6–9
- **Depends on:** D-01, D-03, D-08
- **Supplementary material:** partly needed (SM Figs. 6–9), available
- **Checklist items:** P-19, P-20, P-27, P-28

### D-03
- **Text (verbatim):** "with the fast component becoming increasingly dominant over the slow component as the wave vector shifts from Q1 to Q3"
- **Location:** Sec. IV.C.1, p. 8; Fig. 4(e–g)
- **Type:** observation
- **Tier:** 1, read from fitted amplitudes
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(e–g)
- **Depends on:** D-01
- **Supplementary material:** not needed

### D-04
- **Text (verbatim):** "A slow relaxation channel (∼ 10³ s) predominantly associated with 3D magnetic correlations, whereas a faster channel (∼ 10¹ s) is likely associated with correlations exhibiting 2D XY -like critical behavior."
- **Location:** Sec. I, p. 2; Sec. IV.C.1, p. 8
- **Type:** interpretation
- **Tier:** 2, headline assignment of the dynamics
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4(c–g); SM Fig. S6
- **References cited for it:** [50]
- **Depends on:** A-04, B-04, B-08, D-01, D-03
- **Supplementary material:** partly needed (SM Fig. 6), available
- **Checklist items:** P-8, P-26

### D-05
- **Text (verbatim):** "The value of the exponent (γ) was found to be > 1 for all the cases, indicating a compressed exponential function."
- **Location:** Sec. IV.C, p. 7; Fig. 4(j)
- **Type:** observation
- **Tier:** 2, headline lineshape result
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4(h, j); SM Figs. 6, 11
- **References cited for it:** [48]
- **Supplementary material:** partly needed (SM Fig. 11), available
- **Checklist items:** P-19, P-28

### D-06
- **Text (verbatim):** "exhibit nearly static |F (q, τ )|2 at 170–190 K, with relaxation times exceeding the experimental window (∼ 10³ s)"
- **Location:** Sec. IV.C.2, p. 8; Fig. 4(h) inset
- **Type:** observation
- **Tier:** 1, read from plotted data
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(h) inset; SM Fig. 9(a–c)
- **Supplementary material:** partly needed (SM Fig. 9), available
- **Checklist items:** P-29

### D-07
- **Text (verbatim):** "The ISF associated with the (3 2 4̄) magnetic reflection exhibits complete decorrelation within the experimental observation window at temperatures between 190 and 200 K"
- **Location:** Sec. IV.C.2, p. 8; Fig. 4(h)
- **Type:** observation
- **Tier:** 2, a qualitative change in the dynamics
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(h); SM Fig. 9(d)
- **Supplementary material:** partly needed (SM Fig. 9), available
- **Checklist items:** P-15, P-28

### D-08
- **Text (verbatim):** "Above 200 K, τF increases systematically toward T3D ≈ 225 K"
- **Location:** Sec. IV.C.2, p. 8; Fig. 4(i)
- **Type:** observation
- **Tier:** 2, temperature dependence of a fitted time
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(i); SM Fig. 11
- **Supplementary material:** partly needed (SM Figs. 9, 11), available
- **Checklist items:** P-20, P-23

### D-09
- **Text (verbatim):** "indicating a progressive slowing of magnetic fluctuations consistent with critical slowing down near the three-dimensional magnetic ordering transition."
- **Location:** Sec. IV.C.2, p. 8; Abstract ("signatures of critical slowing down near the magnetic transition")
- **Type:** interpretation
- **Tier:** 2, headline interpretation of D-08
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4(i)
- **Depends on:** D-07, D-08
- **Supplementary material:** partly needed (SM Fig. 9), available
- **Checklist items:** P-8, P-19, P-20, P-21

### D-10
- **Text (verbatim):** "The correlation curves are characterized by a compressed exponential with γ ≈ 1.7–2.1"
- **Location:** Sec. IV.C.2, p. 8; Fig. 4(j)
- **Type:** quantity
- **Tier:** 1, read from fitted values
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(j)
- **Supplementary material:** not needed

### D-11
- **Text (verbatim):** "Across all measured dynamical channels and antiferromagnetic reflections, the average value of the stretched exponent is ⟨γ⟩ ≈ 1.8, indicating predominantly compressed-exponential dynamics."
- **Location:** Sec. V.1, p. 9
- **Type:** quantity
- **Tier:** 1, an average of plotted values
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(j)
- **Depends on:** D-05
- **Supplementary material:** not needed
- **Checklist items:** P-14

### D-12
- **Text (verbatim):** "The characteristic relaxation times (τF ) and compressed-exponential exponents (γ) extracted from the (3 2 4̄) reflection are comparable in magnitude to those associated with the predominantly 3D-like correlations of the (1 2 0) reflection"
- **Location:** Sec. IV.C.2, p. 8
- **Type:** comparison
- **Tier:** 2, comparison across reflections
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(i, j)
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-13

## Group E: Interpretation and theory of the dynamics

### E-01
- **Text (verbatim):** "A compressed exponent, γ > 1, is generally associated with non-diffusive, spatially correlated relaxation and is often observed in systems where relaxation proceeds through cooperative rearrangements, internal stress relaxation, or strain-mediated dynamics."
- **Location:** Sec. IV.C, p. 7
- **Type:** citation
- **Tier:** 1, a textbook-level statement of the XPCS literature
- **Headline:** no
- **Evidence offered in the paper:** citations [48], [49] nearby
- **References cited for it:** [48], [49]
- **Supplementary material:** not needed

### E-02
- **Text (verbatim):** "The observation of exponents γ > 1 indicates that the measured magnetic fluctuations cannot be described by independent, localized diffusive processes, but instead signify correlated collective dynamics [47, 49]."
- **Location:** Sec. IV.C.1, p. 8
- **Type:** interpretation
- **Tier:** 2, interpretation of a lineshape
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(j)
- **References cited for it:** [47], [49]
- **Depends on:** D-05
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-29

### E-03
- **Text (verbatim):** "Eq. (4) demonstrates how a finite pseudospin-lattice coupling (g ≠ 0) generates correlated dynamical fluctuations whose amplitude and frequency dependencies are governed by the intrinsic response functions of the coupled subsystems"
- **Location:** Sec. V.1, p. 9; SM Sec. III
- **Type:** model
- **Tier:** 1, standard first-order linear response
- **Headline:** no
- **Evidence offered in the paper:** SM Sec. III, Eqs. (15)–(28)
- **References cited for it:** [56], [57]
- **Supplementary material:** fully needed (SM Sec. III), available

### E-04
- **Text (verbatim):** "This formalism provides a rigorous theoretical foundation for interpreting the dynamics resolved via steady-state XPCS measurements"
- **Location:** Sec. V.1, p. 9
- **Type:** model
- **Tier:** 2, claims the theory accounts for the measurements
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **References cited for it:** [56], [57]
- **Depends on:** E-03
- **Supplementary material:** partly needed (SM Sec. III), available
- **Checklist items:** P-11

### E-05
- **Text (verbatim):** "In the uncoupled limit (g = 0), the subsystems fluctuate independently via classical thermodynamics, mathematically restricting the decay profile to the classical Brownian/Debye limit (γ = 1) [56]"
- **Location:** Sec. V.1, p. 9
- **Type:** model
- **Tier:** 2, a statement about what the model implies
- **Headline:** no
- **Evidence offered in the paper:** asserted; Eq. (4)
- **References cited for it:** [56]
- **Depends on:** E-03
- **Supplementary material:** not needed

### E-06
- **Text (verbatim):** "According to the canonical Cipelletti-Bouchaud model for stressed networks, the collective, ballistic-like relaxation and dissipation of internal structural stresses across the heterogeneous domain network mathematically force the system into a compressed exponential profile (γ > 1) with the characteristic signature of γ ≈ 1.5"
- **Location:** Sec. V.1, p. 9
- **Type:** citation
- **Tier:** 1, a result taken from the cited literature
- **Headline:** no
- **Evidence offered in the paper:** citations [48], [51], [59]–[63]
- **References cited for it:** [48], [51], [59], [60], [61], [62], [63]
- **Supplementary material:** not needed

### E-07
- **Text (verbatim):** "This interpretation is consistent with previous time-resolved resonant inelastic X-ray scattering (RIXS) studies on Sr2 IrO4 , which revealed faster recovery timescales for (2D) in-plane correlations than (3D) long-range magnetic order [50]."
- **Location:** Sec. IV.C.1, p. 8
- **Type:** comparison
- **Tier:** 2, outside support for the channel assignment
- **Headline:** no
- **Evidence offered in the paper:** citation [50]
- **References cited for it:** [50]
- **Depends on:** D-04
- **Supplementary material:** not needed

### E-08
- **Text (verbatim):** "Conversely, for the (3 2 4̄) reflection, the 3D correlation results in only one dynamical channel in the intermediate scattering function."
- **Location:** Sec. V.2, p. 9
- **Type:** interpretation
- **Tier:** 2, causal reading of a fit choice
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(h); Sec. IV.C.2 (single-component fit with a = 1)
- **Depends on:** D-07
- **Supplementary material:** not needed
- **Checklist items:** P-8

### E-09
- **Text (verbatim):** "The observed dynamics shows slow-jammed fluctuations possible originating from discrete domain-wall rearrangements within the coupled pseudospin-octahedral network, rather than the spatially homogeneous, continuous motion characteristic of independent fluctuations."
- **Location:** Sec. VI, p. 10
- **Type:** interpretation
- **Tier:** 2, mechanistic conclusion
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4; Sec. V
- **Depends on:** D-05, E-02
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-10, P-11

### E-10
- **Text (verbatim):** "These findings suggest the role of spin-orbit coupling and local structural distortions as the possible mechanism orchestrating such heterogeneous magnetic dynamics."
- **Location:** Abstract; Sec. VI
- **Type:** interpretation
- **Tier:** 2, headline mechanism, stated as a suggestion
- **Headline:** yes
- **Evidence offered in the paper:** Secs. IV–V as a whole
- **Depends on:** A-05, C-07, E-04, E-09
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-10, P-11, P-31

## Group F: Conclusions and significance

### F-01
- **Text (verbatim):** "Intertwined Magneto-Structural Criticality Driving Heterogeneous Collective-Pseudospin Dynamics in Sr2 IrO4"
- **Location:** Title
- **Type:** interpretation
- **Tier:** 3, a causal claim linking two sets of measurements
- **Headline:** yes
- **Evidence offered in the paper:** whole paper
- **Depends on:** B-08, C-07, C-08, D-04, D-09, E-10
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-11

### F-02
- **Text (verbatim):** "We demonstrate through static and time-resolved measurements that local octahedral distortions are structurally locked to the canting of pseudospins, dynamically imprinting critical magnetic fluctuations onto the lattice framework."
- **Location:** Sec. VI, p. 9
- **Type:** interpretation
- **Tier:** 2, headline conclusion
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3, 4
- **References cited for it:** [38]
- **Depends on:** A-05, C-07, E-09
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-11, P-31

### F-03
- **Text (verbatim):** "Although static pseudospin-lattice coupling is well documented [3, 11, 26, 27] … to dictate the dynamics of mesoscopic domain boundaries in a spin-orbit Mott insulator, remains unexplored."
- **Location:** Sec. I, pp. 1–2
- **Type:** significance
- **Tier:** 2, novelty claim
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [3], [11], [26], [27]
- **Supplementary material:** not needed

### F-04
- **Text (verbatim):** "More broadly, our complementary experimental approach enables the investigation of correlated fluctuations across extended spatial … and temporal scales"
- **Location:** Sec. VI, p. 10
- **Type:** significance
- **Tier:** 1, a description of the method combination
- **Headline:** no
- **Evidence offered in the paper:** Secs. II, IV
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Title: "Intertwined Magneto-Structural Criticality Driving…" | F-01 |
| Abstract 1: "Correlated quantum phenomena arising from spin-orbit-coupled…" | none: motivational background about the field, not a claim of this paper's results |
| Abstract 2: "Elucidating the cooperative behaviors of these systems…" | none: statement of motivation, not a result |
| Abstract 3: "Using complementary resonant X-ray diffraction and high-energy total scattering…" | A-05, C-07 (with C-03, C-06, C-09, C-10) |
| Abstract 4: "Importantly, the lattice distortion inherits…" | C-08 (with B-07, B-08, C-06) |
| Abstract 5: "X-ray photon correlation spectroscopy (XPCS) reveals multiscale…" | D-02, D-05, D-09 (with D-01, D-03, D-08, D-10, D-11) |
| Abstract 6: "These findings suggest the role of spin-orbit coupling…" | E-10 |
| Introduction summary: "Below TN ≈ 240 K, the system establishes…" | B-08 |
| Introduction summary: "Our critical scaling analysis reveals that magnetically induced octahedral rotations…" | C-07, C-08, B-07 |
| Introduction summary: "XPCS measurements reveal heterogeneous and compressed nature…" | D-01, D-05 |
| Introduction summary: "A slow relaxation channel (∼ 10³ s)…" | D-02, D-04 |
| Introduction summary: "The compressed nature of the intermediate scattering function (ISF) provides further evidence…" | E-02, E-09 |
| Conclusion 1: "We demonstrate through static and time-resolved measurements…" | F-02 |
| Conclusion 2: "Mediated by the continuous corner-sharing network of the IrO6 cages…" | E-09, F-02 |
| Conclusion 3: "The intermediate scattering functions exhibit predominantly compressed-exponential relaxation…" | D-01, D-05, D-11, E-09 |
| Conclusion 4: "The observed dynamics shows slow-jammed fluctuations…" | E-09 |
| Conclusion 5: "These findings suggest that spatial and temporal heterogeneities…" | E-09, E-10 |
| Conclusion 6: "The interplay of in-plane pseudospin exchange, weak interlayer coupling…" | B-08, E-10 |
| Conclusion 7: "More broadly, our complementary experimental approach…" | F-04 |
| Introduction: "…its manifestation within equilibrium thermodynamics… remains unexplored." | F-03 |

## Reading list for Phase 4

High priority from Phase 1: [24] Fujiyama 2012, [25] Vale 2015, [33] Kosterlitz 1974, [38] Zafar 2026, [39] Crawford 1994, [48] Shpyrko 2007, [50] Dean 2016, [59] Cipelletti 2000.
Added here as main outside support of a headline or tier-3 claim, or of a Major verdict: [37] Abeykoon 2013 (baseline of C-09), [47] Chen 2013 (D-09, E-01, E-02).

## Note to the user after Phase 2 (automated run: no reply awaited)

54 claims in six groups (A 5, B 12, C 11, D 12, E 10, F 4); 11 headline claims. Cards: the seven core cards only (no technique cards installed, ablation), plus eight ad hoc items (P-24 to P-31). Reading list as above. Supplementary material: supplied as an arXiv ancillary file and read; nothing a headline claim depends on is missing.
