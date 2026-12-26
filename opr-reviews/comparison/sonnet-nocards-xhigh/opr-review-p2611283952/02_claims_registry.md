# Phase 2: Claims registry

Paper: arXiv:2611.28395v2. The registry holds 51 claims in six groups, ordered so that foundations come first: the specimens and set-up (A), the resonant diffraction results (B), the structural results and the coupling inferred from them (C), the XPCS dynamics (D), the model arguments (E), and the mechanism and significance statements (F). Observations are separated from their interpretations (for example B-02 the value of the exponent, B-07 its meaning; C-03 the structural change, C-08 and C-09 what it means). Headline claims are those the title and abstract depend on: B-02 and B-03 (the 2D and 3D decomposition, on which the dimensional labels rest), C-08 and C-09 (the abstract's two structural claims), D-01, D-03, D-04 and D-05 (the abstract's XPCS sentence), and F-02 and F-03 (the mechanism and imprinting statements of the abstract and conclusions). Claim ids look like `C-01`; source ids of the citations table look like `C-001` (three digits), so "claim C-08" and "source C-008" are different things; the text says which where it could be confused.

Quotations are verbatim from the paper's text as extracted from the PDF; where a figure caption interrupts a sentence in the extraction, the two parts are joined without the caption. Symbols are reproduced as extracted (for example (3 2 4̄) means (3 2 -4)). Supplementary material was available as an ancillary file on the arXiv page and was read in full.


## Group A: Material, samples and measurement set-up

### A-01
- **Text (verbatim):** "using finely ground Sr2 IrO4 powder (particle size < 20 µm) from the same sample batch used for the RXD and XPCS measurements"
- **Location:** Sec. II (Methods), p. 3
- **Type:** method
- **Tier:** 1, a statement of provenance
- **Headline:** no
- **Evidence offered in the paper:** asserted in the Methods; room-temperature Rietveld pattern in Fig. 1(f); transition temperatures in Tables I and II
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-20

### A-02
- **Text (verbatim):** "Using complementary resonant X-ray diffraction and high-energy total scattering measurements on single crystals of Sr2 IrO4"
- **Location:** Abstract; Sec. II
- **Type:** method
- **Tier:** 1, description of what was measured
- **Headline:** no
- **Evidence offered in the paper:** Sec. II (powder from ground crystals; Rietveld); Figs. 2(c,d), 3; SM Table I, SM Fig. 5
- **References cited for it:** [37]
- **Supplementary material:** partly needed; available
- **Checklist items:** P-14, P-16

### A-03
- **Text (verbatim):** "The (1 2 0) magnetic Bragg reflection is predominantly sensitive to in-plane antiferromagnetic (AFM) ordering periodicity [18, 31]. In contrast, the (3 2 4̄) magnetic reflection is sensitive to the three-dimensional antiferromagnetic ordering periodicity"
- **Location:** Sec. IV.A, p. 3
- **Type:** method
- **Tier:** 2, every 2D/3D assignment in the paper rests on it
- **Headline:** no
- **Evidence offered in the paper:** asserted with [18, 31]; SM Figs. 2, 3 (energy scans)
- **References cited for it:** [18], [31]
- **Supplementary material:** partly needed; available
- **Checklist items:** P-6, P-8, P-18

### A-04
- **Text (verbatim):** "At each measurement temperature, the sample was allowed to thermally equilibrate for 1 h after reaching the target temperature before XPCS data acquisition."
- **Location:** Sec. II, pp. 2-3
- **Type:** method
- **Tier:** 1, a procedural statement
- **Headline:** no
- **Evidence offered in the paper:** asserted in the Methods; ISF lag axes in Fig. 4(e-h)
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-9

### A-05
- **Text (verbatim):** "Room-temperature powder X-ray diffraction pattern confirming the I41 /acd space group."
- **Location:** Fig. 1(f) caption, p. 2
- **Type:** observation
- **Tier:** 1, standard, well-established structure
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(f); SM Table I
- **References cited for it:** [15-18]
- **Supplementary material:** not needed
- **Checklist items:** P-18

### A-06
- **Text (verbatim):** "a staggered ∼ 13◦ canting of the Jeff = 1/2 pseudospins along alternating clockwise and counterclockwise directions"
- **Location:** Sec. I, p. 1
- **Type:** citation
- **Tier:** 1, standard literature value
- **Headline:** no
- **Evidence offered in the paper:** cited [12-14]; Fig. 1(b)
- **References cited for it:** [12], [13], [14]
- **Supplementary material:** not needed
- **Checklist items:** P-18

## Group B: Resonant X-ray diffraction: magnetic order and dimensionality

### B-01
- **Text (verbatim):** "Above T3D ≈ 226 K, the bulk 3D long-range order collapses, causing the (3 2 4̄) reflection to vanish. In contrast, a robust component of the (1 2 0) reflection persists up to ∼ 240 K [14, 24]."
- **Location:** Sec. IV.A.1, p. 3; Fig. 2(a); SM Fig. 4
- **Type:** observation
- **Tier:** 2, a new measurement within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(a) and inset; SM Fig. 4(a,b)
- **References cited for it:** [14], [24]
- **Depends on:** A-03
- **Supplementary material:** partly needed; available
- **Checklist items:** P-9, P-11, P-15

### B-02
- **Text (verbatim):** "Remarkably, the (1 2 0) component (orange dashed fit in Fig 2(a)) that persists above T3D is well described by an exponent of β1 ≈ 0.25."
- **Location:** Sec. IV.A.1, p. 4; Fig. 2(a); Table I
- **Type:** quantity
- **Tier:** 2, a new exponent from a composite fit
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2(a); Table I (0.25 +/- 0.06, TN = 244 +/- 0.8 K); Eq. 3
- **References cited for it:** [24], [30], [33]
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-11, P-22, P-23

### B-03
- **Text (verbatim):** "Fitting the (1 2 0) integrated intensity profile (Fig. 2(a)) via Eq. 3 accurately decouples the quasi-2D-like and 3D-like magnetic correlations of the bulk system [25]"
- **Location:** Sec. IV.A.1, p. 4; Fig. 2(a,b)
- **Type:** interpretation
- **Tier:** 2, the basis of the 2D/3D labelling used throughout
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2(a) (summed area), Fig. 2(b) (widths of Pk1, Pk2), Fig. 1(g), SM Fig. 4(a)
- **References cited for it:** [25]
- **Depends on:** A-03, B-02
- **Supplementary material:** partly needed; available
- **Checklist items:** P-6, P-8, P-9, P-11

### B-04
- **Text (verbatim):** "yielding TN ≈ 240 K and T3D ≈ 225 K"
- **Location:** Sec. IV.A.1, p. 4; Table I; Fig. 3 caption
- **Type:** quantity
- **Tier:** 1, values compared with established ones
- **Headline:** no
- **Evidence offered in the paper:** Table I; Fig. 2(a); Fig. 3 caption; Table II
- **References cited for it:** [14], [24]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-16, P-17

### B-05
- **Text (verbatim):** "The temperature-dependent (3 2 4̄) integrated intensity (Fig. 2(a)-inset) yields a critical exponent consistent with the 3D XY universality class."
- **Location:** Sec. IV.A.1, p. 4; Table I; Fig. 2(a) inset
- **Type:** quantity
- **Tier:** 2, a new exponent compared with published values
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(a) inset; Table I (0.334 +/- 0.007, T3D = 227 K)
- **References cited for it:** [30], [32]
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-11, P-23

### B-06
- **Text (verbatim):** "Our analysis identifies a crossover temperature (T2D−3D ≈ 210 K), below which enhanced interlayer magnetic coupling favors predominantly 3D correlations [14, 24]."
- **Location:** Sec. IV.A.1, p. 4; Table I; Fig. 2(a,b)
- **Type:** interpretation
- **Tier:** 2, a new scale inferred from widths
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(b) (Pk2 width jump); Fig. 2(a) dashed line; Fig. 3(b) inset
- **References cited for it:** [14], [24]
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-11, P-22

### B-07
- **Text (verbatim):** "Near TN ≈ 240 K, the observed 2D XY -like behavior indicates that the effective dimensionality of magnetic interactions is predominantly two-dimensional (d = 2), with pseudospins exhibiting easyplane anisotropy (XY ) within the IrO2 layers."
- **Location:** Sec. IV.A.1, p. 4
- **Type:** interpretation
- **Tier:** 2, a universality-class identification from one exponent
- **Headline:** no
- **Evidence offered in the paper:** Table I (beta1 = 0.25 +/- 0.06)
- **References cited for it:** [24], [30], [33]
- **Depends on:** B-02, B-03
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-14

### B-08
- **Text (verbatim):** "The power-law critical exponent ν ≈ 0.69, extracted from the temperature-dependent FWHM of the fluctuating magnetic domains near the critical temperature TN (Fig. 2(b)), lies between the theoretical 3D XY (ν ≈ 0.67) and 3D Heisenberg (ν ≈ 0.71) values."
- **Location:** Sec. V, p. 9; Fig. 2(b)
- **Type:** quantity
- **Tier:** 2, a new exponent used to characterise the transition
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(b) (blue curve, nu = 0.691); no fit function or uncertainty given
- **References cited for it:** [30], [34]
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-9, P-11, P-23

### B-09
- **Text (verbatim):** "A similar temperature-independent narrow FWHM component coexisting with a temperature-dependent broader component was previously reported by Vale et al. [25] and attributed to extrinsic structural defects."
- **Location:** Sec. IV.A.1, p. 5
- **Type:** citation
- **Tier:** 1, a statement taken from another work
- **Headline:** no
- **Evidence offered in the paper:** cited [25]
- **References cited for it:** [25]
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8

### B-10
- **Text (verbatim):** "Pronounced quasi-2D critical fluctuations persist well into the paramagnetic (PM) regime (T > TN ), driven by strong XY anisotropy within the Jeff = 1/2 manifold (Fig. 1(e)) [24, 25]."
- **Location:** Sec. I, p. 1
- **Type:** citation
- **Tier:** 1, a statement taken from other works
- **Headline:** no
- **Evidence offered in the paper:** cited [24], [25]
- **References cited for it:** [24], [25]
- **Supplementary material:** not needed
- **Checklist items:** P-8

## Group C: Structure and magneto-structural coupling (powder diffraction)

### C-01
- **Text (verbatim):** "both the in-plane (a) and out-of-plane (c) lattice parameters evolve continuously from 375 down to 15 K."
- **Location:** Sec. IV.B, p. 5; Fig. 2(c,d)
- **Type:** observation
- **Tier:** 1, a plain observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(c,d); SM Fig. 5(a,b)
- **Supplementary material:** partly needed; available
- **Checklist items:** P-3, P-18

### C-02
- **Text (verbatim):** "The c-axis lattice parameter exhibits a distinct anomalous response within the 200–240 K range, which coincides with the onset of antiferromagnetic (AFM) order at TN [38, 39]."
- **Location:** Sec. IV.B.1, p. 5; Fig. 2(d); Fig. 3(c) inset
- **Type:** observation
- **Tier:** 2, a small anomaly offered as evidence of coupling
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(d); Fig. 3(c) inset; SM Fig. 5(a)
- **References cited for it:** [38], [39]
- **Supplementary material:** partly needed; available
- **Checklist items:** P-3, P-11, P-18

### C-03
- **Text (verbatim):** "Below ∼ 250 K, the in-plane basal Ir − O1 − Ir bond angle drops sharply untill 150 K, signaling enhanced staggered octahedral rotations (Fig. 3(a)-inset)."
- **Location:** Sec. IV.B.1, p. 5; Fig. 3(a,b)
- **Type:** observation
- **Tier:** 2, the structural evidence for the headline coupling
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(a) and inset, Fig. 3(b); SM Table I, SM Fig. 5
- **Supplementary material:** partly needed; available
- **Checklist items:** P-3, P-4, P-15, P-18, P-23

### C-04
- **Text (verbatim):** "The extracted αIr−O1 (see Fig. 3(b)-inset) exhibit a sharp negative drop to its absolute minimum precisely at TN = 240 K."
- **Location:** Sec. IV.B.1, p. 5; Fig. 3(b) inset
- **Type:** observation
- **Tier:** 2, a derivative feature offered as a transition marker
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(b) inset
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-9, P-17

### C-05
- **Text (verbatim):** "Crucially, this structural leveling directly matches the crossover to the 3D long-range antiferromagnetic interaction driven by the interlayer coupling."
- **Location:** Sec. IV.B.1, p. 6; Fig. 3(b) inset
- **Type:** interpretation
- **Tier:** 2, links a lattice feature to a magnetic crossover
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(b) inset; Ehrenfest argument in the text
- **References cited for it:** [16], [27], [30], [34]
- **Depends on:** B-06, C-03
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-8, P-13, P-18

### C-06
- **Text (verbatim):** "The intrinsic geometric locking between the in-plane pseudospin-canting angle (ϕ) and the structural octahedral rotation angle (θoct) establishes θoct as a direct structural indicator for the magnetic configuration [14, 20, 40]."
- **Location:** Sec. IV.B.2, p. 6
- **Type:** citation
- **Tier:** 2, a literature result used to justify a method
- **Headline:** no
- **Evidence offered in the paper:** cited [14, 20, 40]
- **References cited for it:** [14], [20], [40]
- **Supplementary material:** not needed
- **Checklist items:** P-8

### C-07
- **Text (verbatim):** "The fit yields TN = 243 K and β = 0.186, consistent with the critical exponent associated with the 2D XY h4 universality class."
- **Location:** Sec. IV.B.2, p. 6; Fig. 3(a); Table II
- **Type:** quantity
- **Tier:** 2, a fitted exponent compared with a universality class
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(a); Table II (0.186 +/- 0.022, TN = 243.26 +/- 2.26 K)
- **References cited for it:** [24], [25], [33]
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-11, P-22, P-23

### C-08
- **Text (verbatim):** "we observe that spontaneous structural distortions scale quadratically with the magnetic order parameter"
- **Location:** Abstract, p. 1; Sec. IV.B.2, p. 6 (fits); Fig. 3; Table II
- **Type:** interpretation
- **Tier:** 2, a new coupling relation within the Landau framework
- **Headline:** yes
- **Evidence offered in the paper:** Fits of Delta-theta (Fig. 3(a)) and Delta-c (Fig. 3(c)) with (TN-T)^(2 beta); Table II; Eqs. 1-2
- **References cited for it:** [25], [41], [42]
- **Depends on:** C-03, C-07, B-02, B-05
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-13, P-14

### C-09
- **Text (verbatim):** "the lattice distortion inherits the characteristic 2D XY -like critical behavior of the underlying antiferromagnetic order"
- **Location:** Abstract; Sec. IV.B.2; Table II
- **Type:** interpretation
- **Tier:** 2, a universality-class transfer from magnetic order to lattice
- **Headline:** yes
- **Evidence offered in the paper:** Table II (Delta-theta: beta = 0.186 +/- 0.022; Delta-c: 0.258 +/- 0.11); Table I
- **References cited for it:** [24], [25], [33]
- **Depends on:** B-02, B-07, C-07, C-08
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-11, P-12, P-13, P-14

### C-10
- **Text (verbatim):** "This behavior is consistent with a quadratic dependence on the AFM order parameter (∆cmag ∝ M 2 ), providing further complementary evidence of magnetostructural coupling in Sr2 IrO4 ."
- **Location:** Sec. IV.B.2, p. 6; Fig. 3(c); Table II
- **Type:** interpretation
- **Tier:** 2, a second line of evidence for the coupling
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(c) and inset; Table II (0.258 +/- 0.11, TN = 240.38 +/- 1.87 K)
- **References cited for it:** [37]
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-9, P-11, P-18, P-23

### C-11
- **Text (verbatim):** "Mechanistically, the continuous contraction of the in-plane (a) lattice parameter brings adjacent inplane Ir sites closer together, optimizing the Ir − O1 − Ir basal bond geometry and enhancing 5d − 2p orbital overlap [43–45]."
- **Location:** Sec. IV.B.2, p. 6
- **Type:** interpretation
- **Tier:** 2, a mechanistic claim for the coupling
- **Headline:** no
- **Evidence offered in the paper:** asserted with [43-45]
- **References cited for it:** [43], [44], [45]
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-14, P-18

### C-12
- **Text (verbatim):** "Moreover, the co-evolving octahedral rotation and tetragonal distortion (apical to basal bond length ratio) places this system near the phase boundary separating the ab-canted and c-collinear magnetic regimes (blue box in Fig. 1(e))."
- **Location:** Sec. IV.B.2, p. 6; Fig. 1(e)
- **Type:** interpretation
- **Tier:** 2, a placement on a calculated phase diagram
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(e) (from [13]); SM Fig. 5(d)
- **References cited for it:** [13]
- **Depends on:** C-03
- **Supplementary material:** partly needed; available
- **Checklist items:** P-15, P-18

## Group D: XPCS dynamics

### D-01
- **Text (verbatim):** "At 100 K and across the Q-regions, the dynamics exhibit two distinct characteristic timescales for the (1 2 0) peak, indicating the coexistence of more than one dynamical processes."
- **Location:** Sec. IV.C, p. 6; Fig. 4(e-g,i); SM Figs. 6-8
- **Type:** observation
- **Tier:** 2, a new dynamical result needing instrumental controls
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4(e-g,i) (double stretched-exponential fits at three Q regions); SM Figs. 6-8
- **References cited for it:** [48]
- **Depends on:** A-03, B-03
- **Supplementary material:** partly needed; available
- **Checklist items:** P-3, P-6, P-7, P-8, P-9, P-10, P-11, P-22

### D-02
- **Text (verbatim):** "The extracted compressed exponents γ at 100 K exhibit values between ∼1.3 and ∼2.4."
- **Location:** Sec. IV.C.1, p. 8; Fig. 4(j)
- **Type:** quantity
- **Tier:** 1, a report of fitted values
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(j)
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-17

### D-03
- **Text (verbatim):** "A slow relaxation channel (∼ 103 s) predominantly associated with 3D magnetic correlations, whereas a faster channel (∼ 101 s) is likely associated with correlations exhibiting 2D XY -like critical behavior."
- **Location:** Sec. I, p. 2; Sec. IV.C.1, pp. 7-8; Fig. 4(c-g)
- **Type:** interpretation
- **Tier:** 2, assigns dynamical channels to magnetic correlation types
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4(c-g) (fast fraction 0.2, 0.5, 0.6 across Q1-Q3); Fig. 4(i)
- **References cited for it:** [50]
- **Depends on:** A-03, B-03, D-01
- **Supplementary material:** partly needed; available
- **Checklist items:** P-8, P-12, P-14

### D-04
- **Text (verbatim):** "The value of the exponent (γ) was found to be > 1 for all the cases, indicating a compressed exponential function."
- **Location:** Sec. IV.C, p. 7; Fig. 4(j)
- **Type:** observation
- **Tier:** 2, a shape of the ISF that underlies the collective-dynamics argument
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4(j); SM Figs. 6-9
- **References cited for it:** [49]
- **Depends on:** D-01
- **Supplementary material:** partly needed; available
- **Checklist items:** P-3, P-9, P-11, P-17, P-22

### D-05
- **Text (verbatim):** "Above 200 K, τF increases systematically toward T3D ≈ 225 K, indicating a progressive slowing of magnetic fluctuations consistent with critical slowing down near the three-dimensional magnetic ordering transition."
- **Location:** Sec. IV.C.2, p. 8; Fig. 4(h,i)
- **Type:** interpretation
- **Tier:** 2, a dynamical critical result from four temperatures
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4(h,i) (tau_F 217.5, 361, 400, 658 s at 200, 210, 215, 220 K)
- **Depends on:** D-01, B-04
- **Supplementary material:** partly needed; available
- **Checklist items:** P-3, P-9, P-11, P-12, P-13, P-23

### D-06
- **Text (verbatim):** "The characteristic relaxation times (τF ) and compressed-exponential exponents (γ) extracted from the (3 2 4̄) reflection are comparable in magnitude to those associated with the predominantly 3D-like correlations of the (1 2 0) reflection"
- **Location:** Sec. IV.C.2, p. 8; Fig. 4(i,j)
- **Type:** comparison
- **Tier:** 2, a cross-reflection comparison that supports a common mechanism
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(i,j)
- **Depends on:** D-03, D-05
- **Supplementary material:** not needed
- **Checklist items:** P-16

### D-07
- **Text (verbatim):** "A compressed exponential shape (γ > 1) represents collective relaxation or pinning-induced jamming behavior, where local magnetic stress fields or domain boundary constraints yield long-range spatial inhomogeneities [49, 51]."
- **Location:** Sec. IV.C.1, p. 8
- **Type:** interpretation
- **Tier:** 2, interprets a fit exponent as a physical mechanism
- **Headline:** no
- **Evidence offered in the paper:** asserted with [49, 51]
- **References cited for it:** [47], [49], [51]
- **Depends on:** D-04
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-14

### D-08
- **Text (verbatim):** "Across all measured dynamical channels and antiferromagnetic reflections, the average value of the stretched exponent is ⟨γ⟩ ≈ 1.8, indicating predominantly compressed-exponential dynamics."
- **Location:** Sec. V.2, p. 9; Fig. 4(j)
- **Type:** quantity
- **Tier:** 1, an arithmetic mean of plotted values
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(j)
- **Depends on:** D-02, D-04
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-21

### D-09
- **Text (verbatim):** "This interpretation is consistent with previous time-resolved resonant inelastic X-ray scattering (RIXS) studies on Sr2 IrO4 , which revealed faster recovery timescales for (2D) in-plane correlations than (3D) long-range magnetic order [50]."
- **Location:** Sec. IV.C.1, p. 8
- **Type:** citation
- **Tier:** 1, a statement taken from another work
- **Headline:** no
- **Evidence offered in the paper:** cited [50]
- **References cited for it:** [50]
- **Depends on:** D-03
- **Supplementary material:** not needed
- **Checklist items:** P-8

## Group E: Theory and model arguments

### E-01
- **Text (verbatim):** "the equilibrium strain ϵ and magnetic order parameter M are obtained by minimizing the Landau free energy with respect to the corresponding thermodynamic variables [29], and one obtains: ϵ = N M 2"
- **Location:** Sec. III, p. 3; Eqs. 1-2; SM Sec. II
- **Type:** model
- **Tier:** 1, a standard textbook result
- **Headline:** no
- **Evidence offered in the paper:** Eqs. 1-2; SM Sec. II (derivation)
- **References cited for it:** [28], [29]
- **Supplementary material:** partly needed; available
- **Checklist items:** P-17

### E-02
- **Text (verbatim):** "In Sr2 IrO4 , the tight coupling between the Jeff = 1/2 magnetic moments and the tetragonal lattice symmetry makes this magnetostriction highly anisotropic [27, 30]."
- **Location:** Sec. III, p. 3
- **Type:** citation
- **Tier:** 1, a statement taken from other works
- **Headline:** no
- **Evidence offered in the paper:** cited [27, 30]
- **References cited for it:** [27], [30]
- **Supplementary material:** not needed
- **Checklist items:** P-8

### E-03
- **Text (verbatim):** "Within this perturbative framework, Eq. (4) demonstrates how a finite pseudospin-lattice coupling (g ̸= 0) generates correlated dynamical fluctuations whose amplitude and frequency dependencies are governed by the intrinsic response functions of the coupled subsystems [56, 57]."
- **Location:** Sec. V.1, p. 9; Eq. 4; SM Sec. III
- **Type:** model
- **Tier:** 1, a first-order linear-response result
- **Headline:** no
- **Evidence offered in the paper:** Eq. 4; SM Sec. III
- **References cited for it:** [56], [57]
- **Supplementary material:** partly needed; available
- **Checklist items:** P-17

### E-04
- **Text (verbatim):** "This formalism provides a rigorous theoretical foundation for interpreting the dynamics resolved via steady-state XPCS measurements, mapping the relative weight of competing structural and magnetic modes to their temporal evolution via characteristic timescales"
- **Location:** Sec. V.1, p. 9
- **Type:** interpretation
- **Tier:** 2, a claim that theory explains the measured dynamics
- **Headline:** no
- **Evidence offered in the paper:** Eq. 4 and SM Sec. III only
- **Depends on:** E-03
- **Supplementary material:** partly needed; available
- **Checklist items:** P-8, P-12, P-14

### E-05
- **Text (verbatim):** "In the uncoupled limit (g = 0), the subsystems fluctuate independently via classical thermodynamics, mathematically restricting the decay profile to the classical Brownian/Debye limit (γ = 1) [56], whereas independent parallel relaxation pathways yield a stretched-exponential line shape (γ < 1) [58]."
- **Location:** Sec. V.1, p. 9
- **Type:** model
- **Tier:** 2, a mathematical claim that is the basis of the coupling interpretation
- **Headline:** no
- **Evidence offered in the paper:** asserted with [56], [58]; Eq. 4 is not used
- **References cited for it:** [56], [58]
- **Depends on:** E-03
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-14

### E-06
- **Text (verbatim):** "Conversely, when g > 0, localized microscopic spin reorientation act as elastic dipoles that generate long-range elastic strain fields, creating a jammed, collective network."
- **Location:** Sec. V.1, p. 9
- **Type:** model
- **Tier:** 2, a physical mechanism asserted without calculation
- **Headline:** no
- **Evidence offered in the paper:** asserted; Eq. 4 is not used
- **Depends on:** E-05
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-14

### E-07
- **Text (verbatim):** "According to the canonical Cipelletti-Bouchaud model for stressed networks, the collective, ballistic-like relaxation and dissipation of internal structural stresses across the heterogeneous domain network mathematically force the system into a compressed exponential profile (γ > 1) with the characteristic signature of γ ≈ 1.5 for strongly cooperative dynamics [48, 51, 59–63]."
- **Location:** Sec. V.1, p. 9
- **Type:** citation
- **Tier:** 1, a statement taken from other works
- **Headline:** no
- **Evidence offered in the paper:** cited [48, 51, 59-63]
- **References cited for it:** [48], [51], [59], [60], [61], [62], [63]
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-18

## Group F: Mechanism, interpretation and significance

### F-01
- **Text (verbatim):** "its manifestation within equilibrium thermodynamics, highlighting how the resulting structural and magnetic criticality transform the underlying microscopic pseudospin fluctuation landscape to dictate the dynamics of mesoscopic domain boundaries in a spin-orbit Mott insulator, remains unexplored."
- **Location:** Sec. I, pp. 1-2
- **Type:** significance
- **Tier:** 1, a statement of novelty
- **Headline:** no
- **Evidence offered in the paper:** asserted; the cited work is non-equilibrium or static
- **References cited for it:** [3], [11], [26], [27]
- **Supplementary material:** not needed
- **Checklist items:** P-14

### F-02
- **Text (verbatim):** "These findings suggest the role of spin-orbit coupling and local structural distortions as the possible mechanism orchestrating such heterogeneous magnetic dynamics."
- **Location:** Abstract, p. 1
- **Type:** interpretation
- **Tier:** 3, a mechanism that would explain the dynamics
- **Headline:** yes
- **Evidence offered in the paper:** the static magneto-structural fits (Figs. 2-3), the XPCS (Fig. 4), and Eq. 4; no measurement of lattice dynamics
- **References cited for it:** [38]
- **Depends on:** C-08, C-09, D-01, D-03, E-04, E-06
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-13, P-14

### F-03
- **Text (verbatim):** "We demonstrate through static and time-resolved measurements that local octahedral distortions are structurally locked to the canting of pseudospins, dynamically imprinting critical magnetic fluctuations onto the lattice framework."
- **Location:** Sec. VI, p. 9
- **Type:** interpretation
- **Tier:** 3, a headline claim of dynamic imprinting that goes beyond static coupling
- **Headline:** yes
- **Evidence offered in the paper:** static fits (Figs. 2-3) and XPCS (Fig. 4); no time-resolved structural measurement
- **Depends on:** C-06, C-08, C-09, D-01, D-05
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-13, P-14

### F-04
- **Text (verbatim):** "Mediated by the continuous cornersharing network of the IrO6 cages, these fluctuations manifest as a highly collective, coupled response [38]."
- **Location:** Sec. VI, p. 9
- **Type:** interpretation
- **Tier:** 2, a mechanism asserted from a structural feature
- **Headline:** no
- **Evidence offered in the paper:** cited [38]; no analysis
- **References cited for it:** [38]
- **Depends on:** F-03, D-07
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-14

### F-05
- **Text (verbatim):** "The observed dynamics shows slow-jammed fluctuations possible originating from discrete domain-wall rearrangements within the coupled pseudospin-octahedral network, rather than the spatially homogeneous, continuous motion characteristic of independent fluctuations."
- **Location:** Sec. VI, p. 10
- **Type:** interpretation
- **Tier:** 2, a microscopic picture of the dynamics
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4 only; no domain imaging, no two-time analysis
- **Depends on:** D-07, E-06
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-14

### F-06
- **Text (verbatim):** "This multicomponent and correlated dynamic landscape closely aligns with time-resolved resonant X-ray scattering (trREXS/tr-RIXS), magneto-optical, and ultrafast reflectivity measurements, which resolve a fast electronic recovery alongside a highly bottlenecked spin-lattice equilibration channel near the transition [23, 50, 64]."
- **Location:** Sec. V.2, p. 9
- **Type:** comparison
- **Tier:** 1, a comparison with other measurements
- **Headline:** no
- **Evidence offered in the paper:** cited [23, 50, 64]; no quantitative comparison
- **References cited for it:** [23], [50], [64]
- **Depends on:** D-09
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-18

### F-07
- **Text (verbatim):** "More broadly, our complementary experimental approach enables the investigation of correlated fluctuations across extended spatial and temporal scales, offering insights into the dynamical behavior of strongly correlated quantum materials."
- **Location:** Sec. VI, p. 10; Abstract (opening sentences)
- **Type:** significance
- **Tier:** 1, a general statement of significance
- **Headline:** no
- **Evidence offered in the paper:** the combination of RXD, XPD and XPCS in one study
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Correlated quantum phenomena arising from spin-orbit-coupled degrees of freedom provide foundational paradigms…" | F-07 (background framing; no checkable result) |
| Abstract 2: "Elucidating the cooperative behaviors of these systems requires a precise probing…" | F-07 (background framing; no checkable result) |
| Abstract 3: "Using complementary resonant X-ray diffraction and high-energy total scattering measurements on single crystals…" | A-02, C-08 |
| Abstract 4: "Importantly, the lattice distortion inherits the characteristic 2D XY-like critical behavior…" | C-09, B-07 |
| Abstract 5: "X-ray photon correlation spectroscopy (XPCS) reveals multiscale, temperature- and wave-vector-dependent magnetic dynamics…" | D-01, D-03, D-04, D-05 |
| Abstract 6: "These findings suggest the role of spin-orbit coupling and local structural distortions…" | F-02 |
| Introduction: "Below the Néel temperature (TN ≈ 240 K), strong anisotropic exchange interactions…" | A-06 |
| Introduction: "Pronounced quasi-2D critical fluctuations persist well into the paramagnetic (PM) regime…" | B-10 |
| Introduction: "Although static pseudospin-lattice coupling is well documented…its manifestation within equilibrium thermodynamics…remains unexplored." | F-01 |
| Introduction: "Below TN ≈ 240 K, the system establishes long-range in-plane antiferromagnetic (AFM) order, while weak interlayer coupling…" | B-01, B-04, B-06 |
| Introduction: "Our critical scaling analysis reveals that magnetically induced octahedral rotations and lattice distortions scale quadratically…" | C-08, C-09 |
| Introduction: "XPCS measurements reveal heterogeneous and compressed nature…A slow relaxation channel (~10^3 s)…" | D-01, D-03, D-04 |
| Introduction: "The compressed nature of the intermediate scattering function (ISF) provides further evidence of this coupled, collective pseudospin dynamics." | D-07, E-06 |
| Methods: "…using finely ground Sr2IrO4 powder…from the same sample batch…" | A-01 |
| Methods: "At each measurement temperature, the sample was allowed to thermally equilibrate for 1 h…" | A-04 |
| Fig. 1(f) caption: "Room-temperature powder X-ray diffraction pattern confirming the I41/acd space group." | A-05 |
| Sec. III: "…the equilibrium strain and magnetic order parameter are obtained by minimizing the Landau free energy…" | E-01 |
| Sec. III: "In Sr2IrO4, the tight coupling…makes this magnetostriction highly anisotropic" | E-02 |
| Sec. IV.A: "The (1 2 0) magnetic Bragg reflection is predominantly sensitive to in-plane…" | A-03 |
| Sec. IV.A.1: "Above T3D ≈ 226 K, the bulk 3D long-range order collapses…" | B-01 |
| Sec. IV.A.1: "Fitting the (1 2 0) integrated intensity profile…accurately decouples…yielding TN ≈ 240 K and T3D ≈ 225 K." | B-03, B-04 |
| Sec. IV.A.1: "The temperature-dependent (3 2 -4) integrated intensity…consistent with the 3D XY universality class." | B-05 |
| Sec. IV.A.1: "Remarkably, the (1 2 0) component…is well described by an exponent of beta1 ≈ 0.25." | B-02 |
| Sec. IV.A.1: "Our analysis identifies a crossover temperature (T2D-3D ≈ 210 K)…" | B-06 |
| Sec. IV.A.1: "Near TN ≈ 240 K, the observed 2D XY-like behavior indicates…" | B-07 |
| Sec. IV.A.1: "A similar temperature-independent narrow FWHM component…Vale et al. [25]…" | B-09 |
| Sec. IV.A.1: FWHM paragraph ("The quasi-2D component exhibits a sharp, nearly temperature-independent FWHM…") | B-03, B-06, B-08 |
| Sec. IV.B: "…both the in-plane (a) and out-of-plane (c) lattice parameters evolve continuously…" | C-01 |
| Sec. IV.B.1: "The c-axis lattice parameter exhibits a distinct anomalous response within the 200-240 K range…" | C-02 |
| Sec. IV.B.1: "Below ∼250 K, the in-plane basal Ir-O1-Ir bond angle drops sharply…" | C-03 |
| Sec. IV.B.1: "The extracted alpha(Ir-O1)…absolute minimum precisely at TN = 240 K." | C-04 |
| Sec. IV.B.1: "Crucially, this structural leveling directly matches the crossover…" | C-05 |
| Sec. IV.B.2: "The intrinsic geometric locking…establishes theta_oct as a direct structural indicator…" | C-06 |
| Sec. IV.B.2: "The fit yields TN = 243 K and beta = 0.186…2D XY h4 universality class." | C-07 |
| Sec. IV.B.2: "This behavior supports a quadratic coupling between the octahedral distortion and the magnetic order parameter…" | C-08 |
| Sec. IV.B.2: "…the lattice distortion inherits…" (Table II and the 2D XY h4 argument) | C-09 |
| Sec. IV.B.2: "…consistent with a quadratic dependence on the AFM order parameter (Delta c_mag ∝ M^2)…" | C-10 |
| Sec. IV.B.2: "Mechanistically, the continuous contraction of the in-plane (a) lattice parameter…" | C-11 |
| Sec. IV.B.2: "…places this system near the phase boundary separating the ab-canted and c-collinear magnetic regimes" | C-12 |
| Sec. IV.C: "At 100 K and across the Q-regions, the dynamics exhibit two distinct characteristic timescales…" | D-01 |
| Sec. IV.C: "The value of the exponent (gamma) was found to be > 1 for all the cases…" | D-04 |
| Sec. IV.C.1: "The extracted compressed exponents gamma at 100 K exhibit values between ~1.3 and ~2.4." | D-02 |
| Sec. IV.C.1: "The results indicate that slow domain-wall dynamics (~10^3 s)…" and "…remains highly suggestive rather than definitive." | D-03 |
| Sec. IV.C.1: "This interpretation is consistent with previous time-resolved RIXS studies…" | D-09 |
| Sec. IV.C.1: "A compressed exponential shape (gamma > 1) represents collective relaxation or pinning-induced jamming…" | D-07 |
| Sec. IV.C.2: "Above 200 K, tau_F increases systematically toward T3D…critical slowing down" | D-05 |
| Sec. IV.C.2: "The characteristic relaxation times…extracted from the (3 2 -4) reflection are comparable in magnitude…" | D-06 |
| Sec. V: "The power-law critical exponent nu ≈ 0.69…" | B-08 |
| Sec. V.1: "This formalism provides a rigorous theoretical foundation…" | E-04 |
| Sec. V.1: Eq. (4) "Within this perturbative framework, Eq. (4) demonstrates…" | E-03 |
| Sec. V.1: "In the uncoupled limit (g = 0)…" | E-05 |
| Sec. V.1: "Conversely, when g > 0, localized microscopic spin reorientation act as elastic dipoles…" | E-06 |
| Sec. V.1: "…the average value of the stretched exponent is <gamma> ≈ 1.8…" | D-08 |
| Sec. V.1: "According to the canonical Cipelletti-Bouchaud model…" | E-07 |
| Sec. V.2: "This multicomponent and correlated dynamic landscape closely aligns with time-resolved…" | F-06 |
| Conclusions 1: "We demonstrate through static and time-resolved measurements that local octahedral distortions are structurally locked…" | F-03, C-06 |
| Conclusions 2: "Mediated by the continuous corner-sharing network of the IrO6 cages…" | F-04 |
| Conclusions 3: "The intermediate scattering functions exhibit predominantly compressed-exponential relaxation and coexisting distinct timescales…" | D-01, D-04, D-08, F-02 |
| Conclusions 4: "The observed dynamics shows slow-jammed fluctuations possible originating from discrete domain-wall rearrangements…" | F-05, D-07 |
| Conclusions 5: "These findings suggest that spatial and temporal heterogeneities are characteristic of slow, coupled magnetostructural dynamics…" | F-02, D-03 |
| Conclusions 6: "The interplay of in-plane pseudospin exchange, weak interlayer coupling, and local structural distortions provides a framework…" | F-02 |
| Conclusions 7: "More broadly, our complementary experimental approach enables…" | F-07 |

## Reading list

References to be read in Phase 4: every reference given high priority in Phase 1, namely [13] (and the duplicate [40]), [14], [18], [24], [25], [33], [37], [38], [41], [42], [47], [48], [49], [50] and [61]. Each is also the main outside support for a headline or tier-3 claim: [25] for B-03 and C-08, [24] and [25] and [33] for C-09, [41] and [42] for C-08, [38] for F-02, [50] for D-03, [48] for D-01, [49] for D-04. Added during Phase 3 because a verdict leans on them: [20] (C-06), [45] and [43] (C-11), [32] (B-05), [23] (F-06), and [62] and [63] (E-07, record mismatch). Not on the list because they could not be opened or are only background for a minor claim: [64], [39], [44], [51] (unopened), the books [28], [30], [57], and the abstracts-only reads [54], [59], [27], [29], [31], [10], [36] recorded in the citations table.
