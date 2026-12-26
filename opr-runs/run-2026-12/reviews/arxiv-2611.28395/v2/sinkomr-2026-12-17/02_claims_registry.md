# Phase 2: Claims registry

Page numbers refer to the PDF of arXiv:2611.28395v2; SM is the ancillary file `Supplemental_Sr2IrO4.pdf` (found on the arXiv listing and read in this run). Quotes are verbatim from the PDF text; an ellipsis joins two stretches of one passage. Claim ids are grouped by the paper's own logic: premises and samples, static magnetic order, lattice, magneto-structural coupling, XPCS observations, interpretation, framing.

## Group A: Sample, structure and premises taken from the literature

### A-01
- **Text (verbatim):** "Room-temperature powder X-ray diffraction pattern confirming the I41 /acd space group."
- **Location:** Fig. 1(f) caption, p. 2
- **Type:** method
- **Tier:** 1, standard structure for this compound
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(f); SM Table I (Rwp 14 to 15.5 %)
- **References cited for it:** [15–18]
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-31

### A-02
- **Text (verbatim):** "finely ground Sr2 IrO4 powder (particle size < 20 µm) from the same sample batch used for the RXD and XPCS measurements"
- **Location:** Methods, p. 3
- **Type:** method
- **Tier:** 1, a statement about the samples
- **Headline:** no
- **Evidence offered in the paper:** asserted; indirectly, the powder TN from the rotation fit (243 K) agrees with the RXD TN
- **Supplementary material:** not needed
- **Checklist items:** P-20

### A-03
- **Text (verbatim):** "Pronounced quasi2D critical fluctuations persist well into the paramagnetic (PM) regime (T > TN ), driven by strong XY anisotropy within the Jeff = 1/2 manifold (Fig. 1(e)) [24, 25]."
- **Location:** Introduction, p. 1
- **Type:** citation
- **Tier:** 1, taken from earlier work
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(e) (phase diagram from [13]); citations only
- **References cited for it:** [24], [25]
- **Supplementary material:** not needed
- **Checklist items:** P-25

### A-04
- **Text (verbatim):** "the 2D XY (β ≈ 0.26) universality class [24, 30, 33]"
- **Location:** Sec. IV A 1, p. 4
- **Type:** citation
- **Tier:** 1, a benchmark value taken from the literature
- **Headline:** no
- **Evidence offered in the paper:** citations only
- **References cited for it:** [24], [30], [33]
- **Supplementary material:** not needed
- **Checklist items:** P-25

### A-05
- **Text (verbatim):** "The (1 2 0) magnetic Bragg reflection is predominantly sensitive to in-plane antiferromagnetic (AFM) ordering … periodicity [18, 31]. In contrast, the (3 2 4̄) magnetic reflection is sensitive to the three-dimensional antiferromagnetic ordering periodicity"
- **Location:** Sec. IV A, pp. 3 to 4
- **Type:** citation
- **Tier:** 1, standard assignment of magnetic reflections
- **Headline:** no
- **Evidence offered in the paper:** citations [18, 31]; SM Figs. 2 to 4
- **References cited for it:** [18], [31]
- **Supplementary material:** not needed
- **Checklist items:** P-25

## Group B: Static magnetic order from resonant X-ray diffraction

### B-01
- **Text (verbatim):** "The integrated magnetic Bragg scattering intensity (I) is proportional to the square of the staggered magnetization (M ), which serves as the antiferromagnetic order parameter"
- **Location:** Sec. IV A, p. 4
- **Type:** method
- **Tier:** 1, standard relation for magnetic Bragg scattering
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-9

### B-02
- **Text (verbatim):** "the (1 2 0) rocking curve comprises two distinct components: a lowangle peak (Pk2) that disappears above 225 K and the high-angle peak (Pk1) that survives to 240 K"
- **Location:** Sec. IV A 1, p. 3; Fig. 1(g)
- **Type:** observation
- **Tier:** 2, a new observation within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(g); SM Fig. 4a
- **References cited for it:** [14], [24]
- **Supplementary material:** partly needed; SM Fig. 4a available
- **Checklist items:** P-18

### B-03
- **Text (verbatim):** "yielding TN ≈ 240 K and T3D ≈ 225 K"
- **Location:** Sec. IV A 1, p. 4; Table I
- **Type:** quantity
- **Tier:** 1, close to earlier single-crystal values
- **Headline:** no
- **Evidence offered in the paper:** Table I; Fig. 2a
- **References cited for it:** [25]
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-16

### B-04
- **Text (verbatim):** "accurately decouples the quasi-2D-like and 3D-like magnetic correlations of the bulk system [25]"
- **Location:** Sec. IV A 1, p. 4
- **Type:** method
- **Tier:** 2, the 2D/3D separation underlies several later claims
- **Headline:** no
- **Evidence offered in the paper:** Eq. (3); Fig. 2a; Fig. 1(g); SM Fig. 4a
- **References cited for it:** [25]
- **Depends on:** B-02
- **Supplementary material:** partly needed; SM Fig. 4a available
- **Checklist items:** P-9, P-11, P-22, P-24

### B-05
- **Text (verbatim):** "Remarkably, the (1 2 0) component (orange dashed fit in Fig 2(a)) that persists above T3D is well described by an exponent of β1 ≈ 0.25."
- **Location:** Sec. IV A 1, p. 4; Table I
- **Type:** quantity
- **Tier:** 2, a fitted exponent
- **Headline:** no
- **Evidence offered in the paper:** Table I (0.25 ± 0.06); Fig. 2a
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-24

### B-06
- **Text (verbatim):** "This value is close to the 2D XY (β ≈ 0.26) universality class … the observed 2D XY -like behavior indicates that the effective dimensionality of magnetic interactions is predominantly twodimensional (d = 2)"
- **Location:** Sec. IV A 1, p. 4
- **Type:** interpretation
- **Tier:** 2, assigns a universality class to a component of the order
- **Headline:** yes
- **Evidence offered in the paper:** Table I; Fig. 2a; Fig. 2b (Pk1 width)
- **References cited for it:** [24], [30], [33]
- **Depends on:** A-04, B-05
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-25

### B-07
- **Text (verbatim):** "The critical exponent β2 extracted from this analysis falls within the standard limits of 3D XY (β ≈ 0.345), and 3D Heisenberg (β ≈ 0.365) behaviors, essentially confirming 3D criticality [30, 32]."
- **Location:** Sec. IV A 1, p. 4; Table I
- **Type:** interpretation
- **Tier:** 2, assigns a universality class to the 3D order
- **Headline:** no
- **Evidence offered in the paper:** Table I (0.36 ± 0.08 and 0.334 ± 0.007); Fig. 2a inset
- **References cited for it:** [30], [32]
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-24, P-25

### B-08
- **Text (verbatim):** "Our analysis identifies a crossover temperature (T2D−3D ≈ 210 K), below which enhanced interlayer magnetic coupling favors predominantly 3D correlations"
- **Location:** Sec. IV A 1, p. 4; Table I
- **Type:** interpretation
- **Tier:** 2, a new characteristic temperature
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a (dashed line at 210 K); Fig. 2b
- **References cited for it:** [14], [24]
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-22

### B-09
- **Text (verbatim):** "The quasi-2D component exhibits a sharp, nearly temperature-independent, FWHM with negligible broadening up to TN ."
- **Location:** Sec. IV A 1, p. 4; Fig. 2b
- **Type:** observation
- **Tier:** 1, read directly from a plot
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b (Pk1 squares); SM Fig. 4a
- **Depends on:** B-02
- **Supplementary material:** partly needed; SM Fig. 4a available
- **Checklist items:** P-18

### B-10
- **Text (verbatim):** "The power-law critical exponent ν ≈ 0.69, extracted from the temperature-dependent FWHM of the fluctuating magnetic domains near the critical temperature TN (Fig. 2(b)), lies between the theoretical 3D XY (ν ≈ 0.67) and 3D Heisenberg (ν ≈ 0.71) values."
- **Location:** Sec. V, p. 9; Fig. 2b
- **Type:** quantity
- **Tier:** 2, a fitted exponent used to say which 3D class applies
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b (ν = 0.691 label; power-law fit over about 7 points)
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-18, P-24

### B-11
- **Text (verbatim):** "We speculate that the persistence of 2D XY domain behavior even below 210 K may be associated with local strain, local structural distortions, or interstitial defects that modify the interlayer exchange pathways by altering local bond lengths."
- **Location:** Sec. IV A 1, p. 4
- **Type:** interpretation
- **Tier:** 2, a proposed origin of the narrow component
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **References cited for it:** [25]
- **Depends on:** B-06
- **Supplementary material:** not needed
- **Checklist items:** P-8

## Group C: Lattice and local structure from X-ray powder diffraction

### C-01
- **Text (verbatim):** "both the in-plane (a) and out-of-plane (c) lattice parameters evolve continuously from 375 down to 15 K"
- **Location:** Sec. IV B, p. 5; Fig. 2c, 2d
- **Type:** observation
- **Tier:** 1, read directly from a plot
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c, 2d; SM Table I; SM Fig. 5
- **Supplementary material:** partly needed; SM available
- **Checklist items:** P-3, P-18

### C-02
- **Text (verbatim):** "The c-axis lattice parameter exhibits a distinct anomalous response within the 200–240 K range, which coincides with the onset of antiferromagnetic (AFM) order at TN [38, 39]."
- **Location:** Sec. IV B 1, p. 5; Fig. 2d, Fig. 3c inset
- **Type:** observation
- **Tier:** 2, a small anomaly read from a plot
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2d; Fig. 3c inset
- **References cited for it:** [38], [39]
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-23

### C-03
- **Text (verbatim):** "Below ∼ 250 K, the in-plane basal Ir − O1 − Ir bond angle drops sharply untill 150 K, signaling enhanced staggered octahedral rotations (Fig. 3(a)-inset)."
- **Location:** Sec. IV B 1, p. 5; Fig. 3a inset
- **Type:** observation
- **Tier:** 2, a derived angle from refined oxygen positions
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a inset (160 to 350 K)
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-23, P-31

### C-04
- **Text (verbatim):** "Concurrently, the basal bond length increases abruptly below ∼ 250 K before plateauing below ∼ 200 K (Fig. 3(b))."
- **Location:** Sec. IV B 1, p. 5; Fig. 3b
- **Type:** observation
- **Tier:** 2, a derived bond length from refined oxygen positions
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b (no error bars); SM Table I
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-23, P-31

### C-05
- **Text (verbatim):** "a sharp negative drop to its absolute minimum precisely at TN = 240 K … a second pronounced dip around T2D−3D = 210 K"
- **Location:** Sec. IV B 1, pp. 5 to 6; Fig. 3b inset
- **Type:** observation
- **Tier:** 2, features of a numerical derivative of 5 K data
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b inset
- **Depends on:** C-04
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-23

### C-06
- **Text (verbatim):** "Crucially, this structural leveling directly matches the crossover to the 3D long-range antiferromagnetic interaction driven by the interlayer coupling."
- **Location:** Sec. IV B 1, p. 6
- **Type:** interpretation
- **Tier:** 2, links a lattice feature to a magnetic crossover
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b inset; Fig. 2a
- **Depends on:** B-08, C-05
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-16

### C-07
- **Text (verbatim):** "The fit yields TN = 243 K and β = 0.186"
- **Location:** Sec. IV B 2, p. 6; Fig. 3a; Table II
- **Type:** quantity
- **Tier:** 2, a fitted exponent
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a; Table II (0.186 ± 0.022; TN = 243.26 ± 2.26 K)
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-23, P-24

### C-08
- **Text (verbatim):** "consistent with the critical exponent associated with the 2D XY h4 universality class"
- **Location:** Sec. IV B 2, p. 6
- **Type:** comparison
- **Tier:** 2, assigns a class to a lattice exponent
- **Headline:** no
- **Evidence offered in the paper:** Table II; Fig. 3a
- **References cited for it:** [24], [25], [33]
- **Depends on:** C-07
- **Supplementary material:** not needed
- **Checklist items:** P-25

### C-09
- **Text (verbatim):** "following a critical scaling form ∆cmag ∝ (TN − T )2β with β = 0.258"
- **Location:** Sec. IV B 2, p. 6; Fig. 3c; Table II
- **Type:** quantity
- **Tier:** 2, a fitted exponent
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c; Table II (0.258 ± 0.11; TN = 240.38 ± 1.87 K); Fig. 3c inset
- **References cited for it:** [37]
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-18, P-24

### C-10
- **Text (verbatim):** "Mechanistically, the continuous contraction of the in-plane (a) lattice parameter brings adjacent inplane Ir sites closer together, optimizing the Ir − O1 − Ir basal bond geometry and enhancing 5d − 2p orbital overlap [43–45]."
- **Location:** Sec. IV B 2, p. 6
- **Type:** interpretation
- **Tier:** 2, a proposed microscopic consequence
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c; citations only
- **References cited for it:** [43], [44], [45]
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-8

## Group D: Magneto-structural coupling and criticality

### D-01
- **Text (verbatim):** "the equilibrium strain ϵ and magnetic order parameter M are obtained by minimizing the Landau free energy with respect to the corresponding thermodynamic variables [29]"
- **Location:** Sec. III, p. 3; Eqs. (1), (2); SM Sec. II
- **Type:** model
- **Tier:** 2, a mean-field model used to read the exponents
- **Headline:** no
- **Evidence offered in the paper:** Eqs. (1), (2); SM Sec. II (mean-field, β = 1/2)
- **References cited for it:** [28], [29]
- **Supplementary material:** needed; SM Sec. II available
- **Checklist items:** P-8, P-12

### D-02
- **Text (verbatim):** "This behavior supports a quadratic coupling between the octahedral distortion and the magnetic order parameter"
- **Location:** Sec. IV B 2, p. 6
- **Type:** interpretation
- **Tier:** 2, turns a fitted exponent into a statement about coupling
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a; Table II
- **References cited for it:** [25], [41], [42]
- **Depends on:** C-07, D-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-26

### D-03
- **Text (verbatim):** "we observe that spontaneous structural distortions scale quadratically with the magnetic order parameter"
- **Location:** Abstract; Sec. IV B 2, p. 6
- **Type:** interpretation
- **Tier:** 2, a quantitative relation between two order parameters
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3a, 3c; Tables I, II; Eqs. (1), (2)
- **References cited for it:** [25], [29], [41], [42]
- **Depends on:** C-07, C-09, D-01, D-02, B-05, B-07
- **Supplementary material:** partly needed; SM available
- **Checklist items:** P-8, P-13, P-24, P-26

### D-04
- **Text (verbatim):** "the lattice distortion inherits the characteristic 2D XY -like critical behavior of the underlying antiferromagnetic order"
- **Location:** Abstract; Sec. IV B 2, p. 6
- **Type:** interpretation
- **Tier:** 2, a class assignment shared between lattice and magnetism
- **Headline:** yes
- **Evidence offered in the paper:** Table I; Table II; Figs. 2a, 3a, 3c
- **References cited for it:** [24], [25], [33]
- **Depends on:** D-03, B-06, C-08, C-09
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-13, P-25

## Group E: XPCS dynamics: observations

### E-01
- **Text (verbatim):** "the asymptotic baseline g∞ is taken to be unity for simplicity"
- **Location:** Sec. IV C, p. 6; SM Sec. I; SM Fig. 9
- **Type:** method
- **Tier:** 1, a processing choice
- **Headline:** no
- **Evidence offered in the paper:** text; SM Fig. 9 shows baselines 1.002 to 1.085
- **References cited for it:** [46], [47]
- **Supplementary material:** needed; SM available
- **Checklist items:** P-9, P-11, P-28

### E-02
- **Text (verbatim):** "At 100 K and across the Q-regions, the dynamics exhibit two distinct characteristic timescales for the (1 2 0) peak, indicating the coexistence of more than one dynamical processes."
- **Location:** Sec. IV C, p. 6; Fig. 4e to 4g
- **Type:** observation
- **Tier:** 2, a new observation within an established method
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4e to 4g; SM Fig. 7
- **References cited for it:** [48]
- **Depends on:** E-01
- **Supplementary material:** partly needed; SM available
- **Checklist items:** P-6, P-23, P-27, P-28

### E-03
- **Text (verbatim):** "with the fast component becoming increasingly dominant over the slow component as the wave vector shifts from Q1 to Q3"
- **Location:** Sec. IV C 1, p. 8; Fig. 4e to 4g
- **Type:** observation
- **Tier:** 2, read from fitted amplitudes
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4e to 4g
- **Depends on:** E-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-23

### E-04
- **Text (verbatim):** "the low-Q region (Q1 ) is primarily sensitive to 3D correlations … captures more 2D-like correlations, and the center (Q2 ) represents a mixed regime"
- **Location:** Sec. IV C 1, p. 8; Fig. 4c, 4d
- **Type:** method
- **Tier:** 2, assigns the detector regions to 2D and 3D components
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c, 4d; Fig. 1(g); SM Fig. S6 as cited
- **Depends on:** B-02, B-04
- **Supplementary material:** needed; the cited SM figure is a 200/205 K figure
- **Checklist items:** P-8, P-11, P-22

### E-05
- **Text (verbatim):** "A slow relaxation channel (∼ 103 s) … a faster channel (∼ 101 s)"
- **Location:** Introduction, p. 2; Sec. IV C 1, p. 8; Fig. 4i
- **Type:** quantity
- **Tier:** 2, fitted time constants
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4i (slow about 950 to 2900 s; fast about 13 to 16 s)
- **Depends on:** E-02, E-01
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-28

### E-06
- **Text (verbatim):** "The value of the exponent (γ) was found to be > 1 for all the cases, indicating a compressed exponential function."
- **Location:** Sec. IV C, p. 6; Fig. 4j
- **Type:** observation
- **Tier:** 2, a new fitted shape parameter used as a headline result
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4j; Fig. 4e to 4h; SM Figs. 9, 11
- **References cited for it:** [48], [49]
- **Depends on:** E-01
- **Supplementary material:** partly needed; SM available
- **Checklist items:** P-3, P-6, P-9, P-11, P-27, P-28

### E-07
- **Text (verbatim):** "Across all measured dynamical channels and antiferromagnetic reflections, the average value of the stretched exponent is ⟨γ⟩ ≈ 1.8, indicating predominantly compressed-exponential dynamics."
- **Location:** Sec. V, p. 9; Fig. 4j
- **Type:** quantity
- **Tier:** 1, an average of the plotted values
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4j
- **Depends on:** E-06
- **Supplementary material:** not needed
- **Checklist items:** P-17

### E-08
- **Text (verbatim):** "The observation of exponents γ > 1 indicates that the measured magnetic fluctuations cannot be described by independent, localized diffusive processes, but instead signify correlated collective dynamics"
- **Location:** Sec. IV C 1, p. 8
- **Type:** interpretation
- **Tier:** 2, gives a physical meaning to the exponent
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4j; citations
- **References cited for it:** [47], [49]
- **Depends on:** E-06
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-27, P-30

### E-09
- **Text (verbatim):** "exhibit nearly static |F (q, τ )|2 at 170–190 K, with relaxation times exceeding the experimental window (∼ 103 s)"
- **Location:** Sec. IV C 2, p. 9; Fig. 4h inset
- **Type:** observation
- **Tier:** 1, read directly from a plot
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4h inset; SM Fig. 9a to 9c
- **Supplementary material:** partly needed; SM available
- **Checklist items:** P-23

### E-10
- **Text (verbatim):** "The correlation curves are characterized by a compressed exponential with γ ≈ 1.7–2.1"
- **Location:** Sec. IV C 2, p. 9; Fig. 4j
- **Type:** quantity
- **Tier:** 1, fitted values read from a plot
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4h, 4j; SM Fig. 11 (α = 1.72 to 2.09)
- **References cited for it:** [48], [54], [55]
- **Depends on:** E-01
- **Supplementary material:** partly needed; SM available
- **Checklist items:** P-3, P-17

### E-11
- **Text (verbatim):** "Above 200 K, τF increases systematically toward T3D ≈ 225 K, indicating a progressive slowing of magnetic fluctuations consistent with critical slowing down near the three-dimensional magnetic ordering transition."
- **Location:** Sec. IV C 2, p. 9; Fig. 4i
- **Type:** interpretation
- **Tier:** 2, names a critical dynamical phenomenon
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4h, 4i (four temperatures: 200, 210, 215, 220 K)
- **References cited for it:** [34], [35]
- **Depends on:** E-09, E-10, B-03
- **Supplementary material:** partly needed; SM available
- **Checklist items:** P-8, P-12, P-13

### E-12
- **Text (verbatim):** "The characteristic relaxation times (τF ) and compressedexponential exponents (γ) extracted from the (3 2 4̄) reflection are comparable in magnitude to those associated with the predominantly 3D-like correlations of the (1 2 0) reflection"
- **Location:** Sec. IV C 2, p. 9
- **Type:** comparison
- **Tier:** 2, compares dynamics at different temperatures and reflections
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4i, 4j
- **Depends on:** E-05, E-10
- **Supplementary material:** not needed
- **Checklist items:** P-17

### E-13
- **Text (verbatim):** "X-ray photon correlation spectroscopy (XPCS) reveals multiscale, temperature- and wave-vector-dependent magnetic dynamics"
- **Location:** Abstract
- **Type:** observation
- **Tier:** 2, summary of the XPCS results
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4; SM Figs. 6 to 11
- **Depends on:** E-03, E-05, E-11
- **Supplementary material:** partly needed; SM available
- **Checklist items:** P-13, P-14

### E-14
- **Text (verbatim):** "This interpretation is consistent with previous time-resolved resonant inelastic X-ray scattering (RIXS) studies on Sr2 IrO4 , which revealed faster recovery timescales for (2D) in-plane correlations than (3D) long-range magnetic order [50]."
- **Location:** Sec. IV C 1, p. 8
- **Type:** citation
- **Tier:** 2, supports the 2D/3D assignment with an outside result
- **Headline:** no
- **Evidence offered in the paper:** citation [50]
- **References cited for it:** [50]
- **Depends on:** F-01
- **Supplementary material:** not needed
- **Checklist items:** P-13

## Group F: Interpretation, mechanism and title claims

### F-01
- **Text (verbatim):** "A slow relaxation channel (∼ 103 s) predominantly associated with 3D magnetic correlations, whereas a faster channel (∼ 101 s) is likely associated with correlations exhibiting 2D XY -like critical behavior."
- **Location:** Introduction, p. 2; Sec. IV C 1, p. 8; Sec. V, p. 9
- **Type:** interpretation
- **Tier:** 2, assigns two dynamical channels to two kinds of order
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4c to 4g; Fig. 1(g); Fig. 2
- **References cited for it:** [50]
- **Depends on:** E-03, E-04, E-05, B-04, B-06
- **Supplementary material:** partly needed; SM available
- **Checklist items:** P-6, P-8, P-13, P-27

### F-02
- **Text (verbatim):** "The observed dynamics shows slow-jammed fluctuations possible originating from discrete domain-wall rearrangements within the coupled pseudospin-octahedral network"
- **Location:** Conclusions, p. 10
- **Type:** interpretation
- **Tier:** 3, a mechanism for the dynamics that involves the lattice
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4; Sec. V
- **References cited for it:** [47], [48]
- **Depends on:** E-06, E-08
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-30

### F-03
- **Text (verbatim):** "This formalism provides a rigorous theoretical foundation for interpreting the dynamics resolved via steady-state XPCS measurements"
- **Location:** Sec. V, p. 9; Eq. (4); SM Sec. III
- **Type:** model
- **Tier:** 2, a derivation offered as a foundation for the interpretation
- **Headline:** no
- **Evidence offered in the paper:** Eq. (4); SM Sec. III
- **References cited for it:** [56], [57]
- **Supplementary material:** needed; SM Sec. III available
- **Checklist items:** P-8, P-12

### F-04
- **Text (verbatim):** "In the uncoupled limit (g = 0), the subsystems fluctuate independently via classical thermodynamics, mathematically restricting the decay profile to the classical Brownian/Debye limit (γ = 1)"
- **Location:** Sec. V, p. 9
- **Type:** model
- **Tier:** 2, a mathematical statement about decay shapes
- **Headline:** no
- **Evidence offered in the paper:** asserted; SM Sec. III has no derivation of a decay shape
- **References cited for it:** [56], [58]
- **Depends on:** F-03
- **Supplementary material:** needed; SM Sec. III available
- **Checklist items:** P-8, P-12

### F-05
- **Text (verbatim):** "the collective, ballistic-like relaxation and dissipation of internal structural stresses across the heterogeneous domain network mathematically force the system into a compressed exponential profile (γ > 1) with the characteristic signature of γ ≈ 1.5 for strongly cooperative dynamics"
- **Location:** Sec. V, p. 9
- **Type:** citation
- **Tier:** 2, states what an outside model predicts
- **Headline:** no
- **Evidence offered in the paper:** citations [48, 51, 59–63]
- **References cited for it:** [48], [51], [59]–[63]
- **Supplementary material:** not needed
- **Checklist items:** P-8

### F-06
- **Text (verbatim):** "These findings suggest the role of spin-orbit coupling and local structural distortions as the possible mechanism orchestrating such heterogeneous magnetic dynamics."
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 3, proposes the cause of the dynamics
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2 to 4; Sec. V
- **Depends on:** D-03, D-04, F-01, F-02
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-12, P-13

### F-07
- **Text (verbatim):** "Intertwined Magneto-Structural Criticality Driving Heterogeneous Collective-Pseudospin Dynamics in Sr2 IrO4"
- **Location:** Title
- **Type:** interpretation
- **Tier:** 3, states that critical coupling of lattice and magnetism drives the dynamics
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2 to 4
- **Depends on:** D-03, D-04, E-11, F-01, F-02
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-12, P-13

### F-08
- **Text (verbatim):** "We demonstrate through static and time-resolved measurements that local octahedral distortions are structurally locked to the canting of pseudospins, dynamically imprinting critical magnetic fluctuations onto the lattice framework."
- **Location:** Conclusions, p. 9
- **Type:** interpretation
- **Tier:** 3, claims that magnetic fluctuations are imprinted on the lattice dynamically
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3, 4
- **References cited for it:** [14], [20], [38], [40]
- **Depends on:** D-03, D-04, F-02
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-12, P-14

## Group G: Framing and significance

### G-01
- **Text (verbatim):** "Although static pseudospin-lattice coupling is well documented [3, 11, 26, 27] … to dictate the dynamics of mesoscopic domain boundaries in a spin-orbit Mott insulator, remains unexplored."
- **Location:** Introduction, p. 2
- **Type:** significance
- **Tier:** 2, a claim of novelty
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [3], [11], [26], [27]
- **Supplementary material:** not needed
- **Checklist items:** P-14

### G-02
- **Text (verbatim):** "More broadly, our complementary experimental approach enables the investigation of correlated fluctuations across extended spatial and temporal scales, offering insights into the dynamical behavior of strongly correlated quantum materials."
- **Location:** Conclusions, p. 10
- **Type:** significance
- **Tier:** 1, a general statement of use
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-14

### G-03
- **Text (verbatim):** "Elucidating the cooperative behaviors of these systems requires a precise probing of their intertwined magnetic and structural configurations."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 1, a general framing statement
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-14

### G-04
- **Text (verbatim):** "Correlated quantum phenomena arising from spin-orbit-coupled degrees of freedom provide foundational paradigms in emerging quantum technologies and spin-based functionalities."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 1, a general framing statement
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Correlated quantum phenomena arising from…" | G-04 |
| Abstract 2: "Elucidating the cooperative behaviors…" | G-03 |
| Abstract 3: "Using complementary resonant X-ray diffraction…" | A-01, A-02, C-07, C-09, D-03 |
| Abstract 4: "Importantly, the lattice distortion inherits…" | D-04, B-06, C-08 |
| Abstract 5: "X-ray photon correlation spectroscopy (XPCS) reveals…" | E-13, E-06, E-07, E-11 |
| Abstract 6: "These findings suggest the role of spin-orbit coupling…" | F-06 |
| Introduction p. 1 to 2: "Pronounced quasi2D critical fluctuations…" | A-03 |
| Introduction p. 2: "Although static pseudospin-lattice coupling is well documented…" | G-01 |
| Introduction p. 2: "Our critical scaling analysis reveals that magnetically induced octahedral rotations…" | D-03, D-04, B-06 |
| Introduction p. 2: "XPCS measurements reveal heterogeneous and compressed nature…" | E-06, F-01, E-05 |
| Sec. III: "In the vicinity of the continuous magnetic transition…" | D-01 |
| Sec. IV A 1: the (1 2 0) and (3 2 4̄) assignments and I proportional to M squared | A-05, B-01 |
| Sec. IV A 1: two components of the (1 2 0) profile | B-02 |
| Sec. IV A 1: "Fitting the (1 2 0) integrated intensity profile…" | B-03, B-04 |
| Sec. IV A 1: "The critical exponent β2 extracted from this analysis…" | B-07 |
| Sec. IV A 1: "Remarkably, the (1 2 0) component…" and "This value is close to the 2D XY…" | B-05, B-06, A-04 |
| Sec. IV A 1: "Our analysis identifies a crossover temperature…" | B-08 |
| Sec. IV A 1: FWHM of the two components | B-09, B-10 |
| Sec. IV A 1: "We speculate that the persistence of 2D XY domain behavior…" | B-11 |
| Sec. IV B: lattice parameters evolve continuously | C-01 |
| Sec. IV B 1: c-axis anomaly; bond angle; bond length | C-02, C-03, C-04 |
| Sec. IV B 1: α(Ir–O1) minima and the match to the crossover | C-05, C-06 |
| Sec. IV B 2: octahedral rotation fit and class | C-07, C-08, D-02 |
| Sec. IV B 2: c-axis strain fit | C-09 |
| Sec. IV B 2: "Mechanistically, the continuous contraction…" | C-10 |
| Sec. IV C: ISF definition and g∞ | E-01 |
| Sec. IV C: two timescales at 100 K; γ > 1 | E-02, E-06 |
| Sec. IV C 1: Q-region assignment and amplitudes | E-03, E-04, E-05, E-14 |
| Sec. IV C 1: "The observation of exponents γ > 1 indicates…" | E-08 |
| Sec. IV C 2: (3 2 4̄) static at 170 to 190 K; γ ≈ 1.7 to 2.1; slowing toward T3D | E-09, E-10, E-11 |
| Sec. IV C 2: comparison with the (1 2 0) slow channel | E-12 |
| Sec. V: competing mechanisms and "Such dynamical heterogeneity is consistent…" | F-01 |
| Sec. V, Theoretical Framework: Eq. (4) and "rigorous theoretical foundation" | F-03 |
| Sec. V: g = 0 gives γ = 1; ⟨γ⟩ ≈ 1.8 | F-04, E-07 |
| Sec. V: Cipelletti-Bouchaud model | F-05 |
| Sec. V: "Nature and Origin of the Dynamic Behavior" | F-01, E-14 |
| Conclusions 1: "We demonstrate through static and time-resolved measurements…" | F-08 |
| Conclusions 2: "The intermediate scattering functions exhibit predominantly compressed-exponential…" | E-06, E-02, F-08 |
| Conclusions 3: "The observed dynamics shows slow-jammed fluctuations…" | F-02 |
| Conclusions 4: "These findings suggest that spatial and temporal heterogeneities…" | F-06, F-08 |
| Conclusions 5: "The interplay of in-plane pseudospin exchange…" | F-06, F-03 |
| Conclusions 6: "More broadly, our complementary experimental approach…" | G-02 |
| Title | F-07 |

## Reading list for Phase 4

Fixed from the Phase 1 priorities and from the main outside support of headline claims:

- [25] Vale et al. 2015 (opened): the exponents and the 2D/3D decomposition that B-04, B-06, D-04 lean on; also the source named for the defect-related narrow component.
- [24] Fujiyama et al. 2012 (opened): cited for XY anisotropy and for the 2D XY class (A-03, A-04, B-06).
- [48] Shpyrko et al. 2007 (opened): basis of the double stretched-exponential form and of the compressed-exponential reading (E-06, E-08); also the benchmark for stability controls.
- [61] Bouchaud and Pitard 2001 (opened): the model behind the "γ ≈ 1.5" statement (F-05).
- [18] Ye et al. 2013 (opened): the structure benchmark for the refined rotation and bond length (C-03, C-04, D-03).
- [50] Dean et al. 2016: the only outside support for the 2D-fast and 3D-slow assignment (E-14, F-01); abstract read in Phase 7.
- [49] and [63]: share one journal volume and page (record check); [49] was matched to Kukreja et al. at that page.
- [38] Zafar et al. 2026 and [37] Abeykoon et al. 2013: record check only (background for C-02 and C-09).
