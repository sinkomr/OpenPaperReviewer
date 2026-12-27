# Phase 2: Claims registry

47 claims in 5 groups (A: 4, B: 12, C: 11, D: 11, E: 9). Headline claims are marked. Claim text is verbatim from the PDF text layer of arXiv:2611.28395v2 (line-break hyphens and ligature spacing preserved or closed up; subscripts appear flattened, for example TN for T_N).


## Group A: Samples, instruments and analysis methods

### A-01
- **Text (verbatim):** "Using complementary resonant X-ray diffraction and high-energy total scattering measurements on single crystals of Sr2 IrO4"
- **Location:** Abstract; Sec. II
- **Type:** method
- **Tier:** 1 (routine)
- **Headline:** no
- **Evidence offered in the paper:** Sec. II: RXD and XPCS on a single crystal; XPD on ground powder from the same batch; SM Table I (Rietveld only).
- **Supplementary material:** partly needed; available (SM Table I)
- **Checklist items:** P-2, P-9

### A-02
- **Text (verbatim):** "The integrated intensity variation with temperature as plotted in Fig. 2(a) is subtracted from the integrated intensity at the highest measured temperature for each of these magnetic reflections at all temperature points"
- **Location:** Sec. IV.A.1, p. 4
- **Type:** method
- **Tier:** 1 (routine)
- **Headline:** no
- **Evidence offered in the paper:** Text only; SM Fig. 4 shows rocking curves.
- **Supplementary material:** partly needed; available
- **Checklist items:** P-9, P-11, P-17

### A-03
- **Text (verbatim):** "For intensity autocorrelation functions g2 (τ ) that do not reach a well-defined long-time plateau within the experimental time frame, the asymptotic baseline g∞ is taken to be unity for simplicity"
- **Location:** Sec. IV.C, p. 6
- **Type:** method
- **Tier:** 2 (substantial)
- **Headline:** no
- **Evidence offered in the paper:** Asserted; SM Fig. 7-9 show g2 curves.
- **Supplementary material:** partly needed; available
- **Checklist items:** P-9, P-11, P-16, P-29

### A-04
- **Text (verbatim):** "Time resolved x-ray speckle patterns at different temperatures were captured for a total time of 30 min at a frame rate of 1 Hz."
- **Location:** Sec. II, p. 3; Sec. IV.C (10^0-10^3 s)
- **Type:** method
- **Tier:** 1 (routine)
- **Headline:** no
- **Evidence offered in the paper:** Methods text; ISF plotted to 10^3 s.
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-29


## Group B: Resonant diffraction: magnetic order and critical scaling

### B-01
- **Text (verbatim):** "The integrated magnetic Bragg scattering intensity (I) is proportional to the square of the staggered magnetization (M ), which serves as the antiferromagnetic order parameter"
- **Location:** Sec. IV.A, p. 3
- **Type:** model
- **Tier:** 1 (routine)
- **Headline:** no
- **Evidence offered in the paper:** Standard kinematic relation; asserted.
- **Supplementary material:** not needed
- **Checklist items:** P-9

### B-02
- **Text (verbatim):** "a low-angle peak (Pk2) that disappears above 225 K and the high-angle peak (Pk1) that survives to 240 K."
- **Location:** Sec. IV.A.1, p. 3; Fig. 1g, Fig. 2a-b, SM Fig. 4a
- **Type:** observation
- **Tier:** 1 (routine)
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1g (110 K, two-component fit); SM Fig. 4a rocking curves 110-243 K.
- **Supplementary material:** partly needed; available
- **Checklist items:** P-18, P-19

### B-03
- **Text (verbatim):** "Fitting the (1 2 0) integrated intensity profile (Fig. 2(a)) via Eq. 3 accurately decouples the quasi-2D-like and 3D-like magnetic correlations of the bulk system [25], yielding TN ≈ 240 K and T3D ≈ 225 K."
- **Location:** Sec. IV.A.1, p. 4; Fig. 2a; Table I
- **Type:** model
- **Tier:** 2 (substantial)
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a: about 17 data points from 110 to 243 K, fitted with Eq. 3 (C, A, B, TN, T3D, beta1, beta2: seven parameters); Table I.
- **References cited for it:** [25]
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-16, P-22, P-25, P-26

### B-04
- **Text (verbatim):** "Remarkably, the (1 2 0) component (orange dashed fit in Fig 2(a)) that persists above T3D is well described by an exponent of β1 ≈ 0.25. This value is close to the 2D XY (β ≈ 0.26) universality class [24, 30, 33]."
- **Location:** Sec. IV.A.1, p. 4; Table I
- **Type:** comparison
- **Tier:** 2 (substantial)
- **Headline:** yes
- **Evidence offered in the paper:** Table I: beta1 = 0.25 +/- 0.06; Fig. 2a.
- **References cited for it:** [24], [30], [33]
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-21, P-24, P-26

### B-05
- **Text (verbatim):** "The critical exponent β2 extracted from this analysis falls within the standard limits of 3D XY (β ≈ 0.345), and 3D Heisenberg (β ≈ 0.365) behaviors, essentially confirming 3D criticality [30, 32]."
- **Location:** Sec. IV.A.1, p. 4; Table I
- **Type:** comparison
- **Tier:** 1 (routine)
- **Headline:** no
- **Evidence offered in the paper:** Table I: beta2 = 0.36 +/- 0.08.
- **References cited for it:** [30], [32]
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-21, P-26

### B-06
- **Text (verbatim):** "The temperature-dependent (3 2 4̄) integrated intensity (Fig. 2(a)-inset) yields a critical exponent consistent with the 3D XY universality class."
- **Location:** Sec. IV.A.1, p. 4; Table I; Fig. 2a inset
- **Type:** comparison
- **Tier:** 1 (routine)
- **Headline:** no
- **Evidence offered in the paper:** Table I: beta2 = 0.334 +/- 0.007, T3D = 227 +/- 0.03 K; inset shows about 10 points from 100 to 220 K.
- **References cited for it:** [30]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-25

### B-07
- **Text (verbatim):** "Our analysis identifies a crossover temperature (T2D−3D ≈ 210 K), below which enhanced interlayer magnetic coupling favors predominantly 3D correlations [14, 24]."
- **Location:** Sec. IV.A.1, p. 4; Table I
- **Type:** interpretation
- **Tier:** 2 (substantial)
- **Headline:** no
- **Evidence offered in the paper:** Table I lists T2D-3D = 210 K with no uncertainty or fit; Fig. 2b FWHM changes near 210 K.
- **References cited for it:** [14], [24]
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-16

### B-08
- **Text (verbatim):** "Near TN ≈ 240 K, the observed 2D XY -like behavior indicates that the effective dimensionality of magnetic interactions is predominantly two-dimensional (d = 2), with pseudospins exhibiting easyplane anisotropy (XY ) within the IrO2 layers."
- **Location:** Sec. IV.A.1, p. 4
- **Type:** interpretation
- **Tier:** 2 (substantial)
- **Headline:** no
- **Evidence offered in the paper:** Table I beta1; Fig. 1g; Fig. 2a-b.
- **References cited for it:** [24], [25]
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-24

### B-09
- **Text (verbatim):** "The power-law critical exponent ν ≈ 0.69, extracted from the temperature-dependent FWHM of the fluctuating magnetic domains near the critical temperature TN (Fig. 2(b)), lies between the theoretical 3D XY (ν ≈ 0.67) and 3D Heisenberg (ν ≈ 0.71) values."
- **Location:** Sec. V, p. 9; Fig. 2b
- **Type:** quantity
- **Tier:** 2 (substantial)
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b: nu = 0.691 fit to about six Pk2 points from 210 to 237 K; no uncertainty.
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-17, P-26

### B-10
- **Text (verbatim):** "In contrast, Peak 2 shows a pronounced reduction in the Qx correlation length above ∼ 180 K, coinciding with the onset of FWHM broadening (black dashed line in Fig. 2(b)), consistent with a gradual weakening of inter-layer magnetic coupling."
- **Location:** Sec. IV.A.1, p. 4; Fig. 2b insets
- **Type:** observation
- **Tier:** 1 (routine)
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b insets (xi vs T for Pk1, Pk2).
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-18

### B-11
- **Text (verbatim):** "while weak interlayer coupling drives a subsequent bulk 3D AFM order below T3D ≈ 225 K"
- **Location:** Sec. I, p. 2
- **Type:** interpretation
- **Tier:** 2 (substantial)
- **Headline:** no
- **Evidence offered in the paper:** (3 2 4̄) intensity vanishing near 227 K (Fig. 2a inset, SM Fig. 4b); Table I.
- **Depends on:** B-06
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-19

### B-12
- **Text (verbatim):** "Pronounced quasi2D critical fluctuations persist well into the paramagnetic (PM) regime (T > TN ), driven by strong XY anisotropy within the Jeff = 1/2 manifold (Fig. 1(e)) [24, 25]."
- **Location:** Sec. I, p. 2
- **Type:** citation
- **Tier:** 1 (routine)
- **Headline:** no
- **Evidence offered in the paper:** Cited to [24], [25].
- **References cited for it:** [24], [25]
- **Supplementary material:** not needed
- **Checklist items:** P-14


## Group C: Structure and magneto-structural coupling

### C-01
- **Text (verbatim):** "The c-axis lattice parameter exhibits a distinct anomalous response within the 200–240 K range, which coincides with the onset of antiferromagnetic (AFM) order at TN [38, 39]."
- **Location:** Sec. IV.B.1, p. 5; Fig. 2d, Fig. 3c inset
- **Type:** observation
- **Tier:** 1 (routine)
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2d: c vs T with error bars; SM Table I (c = 25.8095 A at 200 K, 25.8073 A at 300 K).
- **References cited for it:** [38], [39]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-18

### C-02
- **Text (verbatim):** "Below ∼ 250 K, the in-plane basal Ir − O1 − Ir bond angle drops sharply untill 150 K, signaling enhanced staggered octahedral rotations (Fig. 3(a)-inset). Concurrently, the basal bond length increases abruptly below ∼ 250 K before plateauing below ∼ 200 K (Fig. 3(b))."
- **Location:** Sec. IV.B.1, p. 5; Fig. 3a-b; SM Table I
- **Type:** quantity
- **Tier:** 2 (substantial)
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a inset, 3b; SM Table I (positions, Uiso, GOF, Rwp).
- **Supplementary material:** partly needed; available
- **Checklist items:** P-3, P-4, P-15, P-27, P-28

### C-03
- **Text (verbatim):** "Crucially, this structural leveling directly matches the crossover to the 3D long-range antiferromagnetic interaction driven by the interlayer coupling."
- **Location:** Sec. IV.B.1, pp. 5-6; Fig. 3b inset
- **Type:** interpretation
- **Tier:** 2 (substantial)
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b inset: alpha_Ir-O1 = d(d_Ir-O1)/dT.
- **References cited for it:** [16], [27], [30], [34]
- **Depends on:** C-02, B-07
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-16, P-18, P-23

### C-04
- **Text (verbatim):** "In the vicinity of the continuous magnetic transition (TC ), the equilibrium strain ϵ and magnetic order parameter M are obtained by minimizing the Landau free energy with respect to the corresponding thermodynamic variables [29], and one obtains: ϵ = N M 2 , (1) M = A0 (TC − T )β , (2)"
- **Location:** Sec. III, p. 3; SM Sec. II
- **Type:** model
- **Tier:** 1 (routine)
- **Headline:** no
- **Evidence offered in the paper:** SM Sec. II derives epsilon = -(lambda/C_EL) M^2 and beta = 1/2.
- **References cited for it:** [28], [29]
- **Supplementary material:** fully needed for the derivation; available
- **Checklist items:** P-17, P-32

### C-05
- **Text (verbatim):** "The intrinsic geometric locking between the in-plane pseudospin-canting angle (ϕ) and the structural octahedral rotation angle (θoct ) establishes θoct as a direct structural indicator for the magnetic configuration [14, 20, 40]."
- **Location:** Sec. IV.B.2, p. 6
- **Type:** citation
- **Tier:** 1 (routine)
- **Headline:** no
- **Evidence offered in the paper:** Cited to [14], [20], [40].
- **References cited for it:** [14], [20], [40]
- **Supplementary material:** not needed
- **Checklist items:** P-14

### C-06
- **Text (verbatim):** "The fit yields TN = 243 K and β = 0.186, consistent with the critical exponent associated with the 2D XY h4 universality class."
- **Location:** Sec. IV.B.2, p. 6; Fig. 3a; Table II
- **Type:** comparison
- **Tier:** 2 (substantial)
- **Headline:** no
- **Evidence offered in the paper:** Table II: beta = 0.186 +/- 0.022, TN = 243.26 +/- 2.26 K; Fig. 3a.
- **References cited for it:** [24], [25], [33]
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-24, P-25

### C-07
- **Text (verbatim):** "This behavior supports a quadratic coupling between the octahedral distortion and the magnetic order parameter (∆θoct ∝ M 2 ), as expected from minimizing the magnetoelastic free energy within Ginzburg–Landau theory [25, 41, 42]."
- **Location:** Sec. IV.B.2, p. 6; Abstract
- **Type:** interpretation
- **Tier:** 2 (substantial)
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3a power-law fit using (TN - T)^(2 beta); Table II; Table I; SM Sec. II.
- **References cited for it:** [25], [41], [42]
- **Depends on:** C-02, C-06, B-04
- **Supplementary material:** partly needed; available
- **Checklist items:** P-8, P-13, P-17, P-32

### C-08
- **Text (verbatim):** "following a critical scaling form ∆cmag ∝ (TN − T )2β with β = 0.258. This behavior is consistent with a quadratic dependence on the AFM order parameter (∆cmag ∝ M 2 ), providing further complementary evidence of magnetostructural coupling in Sr2 IrO4 ."
- **Location:** Sec. IV.B.2, p. 6; Fig. 3c; Table II
- **Type:** interpretation
- **Tier:** 2 (substantial)
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c (y-axis 'Delta(dc/dT)' in A/K, 0.9-1.3); Table II: beta = 0.258 +/- 0.11, TN = 240.38 +/- 1.87 K; inset: baseline from T > 340 K.
- **References cited for it:** [37]
- **Depends on:** C-04
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-17, P-18, P-22, P-23

### C-09
- **Text (verbatim):** "Importantly, the lattice distortion inherits the characteristic 2D XY -like critical behavior of the underlying antiferromagnetic order."
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 2 (substantial)
- **Headline:** yes
- **Evidence offered in the paper:** Table I beta1 = 0.25 +/- 0.06; Table II beta = 0.186 +/- 0.022 and 0.258 +/- 0.11; Fig. 2a, 3a, 3c.
- **References cited for it:** [24], [25], [33]
- **Depends on:** B-04, C-06, C-07, C-08
- **Supplementary material:** partly needed; available
- **Checklist items:** P-8, P-12, P-13, P-14, P-24, P-26

### C-10
- **Text (verbatim):** "The 2D XY h4 model is highly relevant here, as strong pseudospin-lattice coupling introduces a fourfold anisotropy breaking symmetry (h4 ) term that locks spin orientations along specific crystallographic axes, lifting the continuous in-plane spin-rotational symmetry [24, 25, 33]."
- **Location:** Sec. IV.B.2, p. 6
- **Type:** interpretation
- **Tier:** 1 (routine)
- **Headline:** no
- **Evidence offered in the paper:** Cited to [24], [25], [33].
- **References cited for it:** [24], [25], [33]
- **Supplementary material:** not needed
- **Checklist items:** P-14

### C-11
- **Text (verbatim):** "Mechanistically, the continuous contraction of the in-plane (a) lattice parameter brings adjacent inplane Ir sites closer together, optimizing the Ir − O1 − Ir basal bond geometry and enhancing 5d − 2p orbital overlap [43–45]."
- **Location:** Sec. IV.B.2, p. 6
- **Type:** interpretation
- **Tier:** 1 (routine)
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c (a vs T, smooth); SM Fig. 5; Fig. 3a inset.
- **References cited for it:** [43], [44], [45]
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-14


## Group D: XPCS dynamics

### D-01
- **Text (verbatim):** "XPCS measurements reveal heterogeneous and compressed nature of the underlying magnetic domain-wall dynamics."
- **Location:** Sec. I, p. 2; Abstract (multiscale, temperature- and wave-vector-dependent dynamics)
- **Type:** observation
- **Tier:** 2 (substantial)
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4e-j; SM Fig. 6-9, 11; SM Sec. I.
- **References cited for it:** [47], [48]
- **Depends on:** A-03, A-04
- **Supplementary material:** partly needed; available
- **Checklist items:** P-6, P-9, P-11, P-20, P-23, P-29, P-30

### D-02
- **Text (verbatim):** "Modeling the corresponding |F (q, τ )|2 curves using a double-stretched-exponential function reveals a systematic redistribution of the relative contributions of the two relaxation channels, with the fast component becoming increasingly dominant over the slow component as the wave vector shifts from Q1 to Q3"
- **Location:** Sec. IV.C.1, p. 8; Fig. 4e-g
- **Type:** observation
- **Tier:** 2 (substantial)
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4e-g (ISF at 100 K); Fig. 4c-d (ROI positions); no table of amplitudes.
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-11, P-22, P-23

### D-03
- **Text (verbatim):** "A slow relaxation channel (∼ 103 s) predominantly associated with 3D magnetic correlations, whereas a faster channel (∼ 101 s) is likely associated with correlations exhibiting 2D XY -like critical behavior."
- **Location:** Sec. I, p. 2; Abstract (heterogeneous dynamics)
- **Type:** interpretation
- **Tier:** 3 (exceptional)
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4c-g, 4i; SM Fig. 6-7; Sec. IV.C.1.
- **References cited for it:** [50]
- **Depends on:** B-08, D-01, D-02
- **Supplementary material:** partly needed; available
- **Checklist items:** P-8, P-12, P-24, P-30, P-31

### D-04
- **Text (verbatim):** "A common feature of all measured |F (q, τ )|2 curves is their compressed-exponential relaxation, quantitatively characterized by a relaxation exponent γ > 1."
- **Location:** Sec. IV.C.2, p. 8; Fig. 4j
- **Type:** observation
- **Tier:** 2 (substantial)
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4h-j; SM Fig. 11 (single stretched exponential, alpha = 1.95, 1.97, 1.72, 2.09 at 200-220 K).
- **References cited for it:** [48], [54], [55]
- **Depends on:** A-03
- **Supplementary material:** partly needed; available
- **Checklist items:** P-11, P-16, P-23, P-29

### D-05
- **Text (verbatim):** "exhibit nearly static |F (q, τ )|2 at 170–190 K, with relaxation times exceeding the experimental window (∼ 103 s), followed by pronounced decorrelation upon warming toward T2D−3D"
- **Location:** Sec. IV.C.2, p. 8; Fig. 4h inset; SM Fig. 9a-c
- **Type:** observation
- **Tier:** 1 (routine)
- **Headline:** no
- **Evidence offered in the paper:** SM Fig. 9a-c: g2 at 170, 180, 190 K nearly flat.
- **Supplementary material:** partly needed; available
- **Checklist items:** P-18

### D-06
- **Text (verbatim):** "Above 200 K, τF increases systematically toward T3D ≈ 225 K"
- **Location:** Sec. IV.C.2, p. 8; Fig. 4i; SM Fig. 11
- **Type:** observation
- **Tier:** 1 (routine)
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4i: tau = 217.5, 361.3, 399.7, 658.5 s at 200, 210, 215, 220 K (SM Fig. 11).
- **Supplementary material:** partly needed; available
- **Checklist items:** P-3, P-18

### D-07
- **Text (verbatim):** "indicating a progressive slowing of magnetic fluctuations consistent with critical slowing down near the three-dimensional magnetic ordering transition."
- **Location:** Sec. IV.C.2, p. 8; Abstract
- **Type:** interpretation
- **Tier:** 3 (exceptional)
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4i (four points); SM Fig. 9-11.
- **Depends on:** D-06, D-01
- **Supplementary material:** partly needed; available
- **Checklist items:** P-6, P-12, P-29, P-30, P-31

### D-08
- **Text (verbatim):** "The compressed nature of the intermediate scattering function (ISF) provides further evidence of this coupled, collective pseudospin dynamics."
- **Location:** Sec. I, p. 2; Sec. IV.C.1 (jamming); Conclusions
- **Type:** interpretation
- **Tier:** 3 (exceptional)
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4j; text citing [47-49, 52-54].
- **References cited for it:** [47], [48], [49], [52], [53], [54]
- **Depends on:** D-04, D-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-12, P-13, P-30

### D-09
- **Text (verbatim):** "This jamming behavior (γ > 1) is often interpreted as an ultraslow, ballistic-like motion of magnetic domain boundaries or spin textures under the influence of elastic relaxation from heterogeneous local internal stresses [47, 48]."
- **Location:** Sec. IV.C.1, p. 8
- **Type:** citation
- **Tier:** 1 (routine)
- **Headline:** no
- **Evidence offered in the paper:** Cited to [47], [48].
- **References cited for it:** [47], [48]
- **Supplementary material:** not needed
- **Checklist items:** P-14

### D-10
- **Text (verbatim):** "The characteristic relaxation times (τF ) and compressedexponential exponents (γ) extracted from the (3 2 4̄) reflection are comparable in magnitude to those associated with the predominantly 3D-like correlations of the (1 2 0) reflection"
- **Location:** Sec. IV.C.2, p. 8; Fig. 4i-j
- **Type:** comparison
- **Tier:** 1 (routine)
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4i-j: (1 2 0) slow at 100 K tau = 900-2900 s, gamma 1.5-2.15; (3 2 -4) at 200-220 K tau = 217-658 s, gamma 1.7-2.1.
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-18

### D-11
- **Text (verbatim):** "This interpretation is consistent with previous time-resolved resonant inelastic X-ray scattering (RIXS) studies on Sr2 IrO4 , which revealed faster recovery timescales for (2D) in-plane correlations than (3D) long-range magnetic order [50]."
- **Location:** Sec. IV.C.1, p. 8
- **Type:** citation
- **Tier:** 1 (routine)
- **Headline:** no
- **Evidence offered in the paper:** Cited to [50].
- **References cited for it:** [50]
- **Depends on:** D-03
- **Supplementary material:** not needed
- **Checklist items:** P-14


## Group E: Mechanism, theory and significance

### E-01
- **Text (verbatim):** "Eq. (4) demonstrates how a finite pseudospin-lattice coupling (g ̸= 0) generates correlated dynamical fluctuations whose amplitude and frequency dependencies are governed by the intrinsic response functions of the coupled subsystems [56, 57]."
- **Location:** Sec. V.1, p. 9; SM Sec. III
- **Type:** model
- **Tier:** 1 (routine)
- **Headline:** no
- **Evidence offered in the paper:** SM Eqs. 15-28 (first-order linear response and FDT).
- **References cited for it:** [56], [57]
- **Supplementary material:** fully needed for the derivation; available
- **Checklist items:** P-33

### E-02
- **Text (verbatim):** "This formalism provides a rigorous theoretical foundation for interpreting the dynamics resolved via steady-state XPCS measurements, mapping the relative weight of competing structural and magnetic modes to their temporal evolution via characteristic timescales (τF )."
- **Location:** Sec. V.1, p. 9
- **Type:** model
- **Tier:** 2 (substantial)
- **Headline:** no
- **Evidence offered in the paper:** Eq. 4; SM Sec. III; no connection to Fig. 4.
- **References cited for it:** [56]
- **Depends on:** E-01
- **Supplementary material:** partly needed; available
- **Checklist items:** P-33

### E-03
- **Text (verbatim):** "In the uncoupled limit (g = 0), the subsystems fluctuate independently via classical thermodynamics, mathematically restricting the decay profile to the classical Brownian/Debye limit (γ = 1) [56], whereas independent parallel relaxation pathways yield a stretched-exponential line shape (γ < 1) [58]."
- **Location:** Sec. V.1, p. 9
- **Type:** model
- **Tier:** 2 (substantial)
- **Headline:** no
- **Evidence offered in the paper:** Asserted with citations; SM contains no calculation of the decay shape.
- **References cited for it:** [56], [58]
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-33

### E-04
- **Text (verbatim):** "According to the canonical Cipelletti-Bouchaud model for stressed networks, the collective, ballistic-like relaxation and dissipation of internal structural stresses across the heterogeneous domain network mathematically force the system into a compressed exponential profile (γ > 1) with the characteristic signature of γ ≈ 1.5 for strongly cooperative dynamics [48, 51, 59–63]."
- **Location:** Sec. V, p. 9
- **Type:** citation
- **Tier:** 1 (routine)
- **Headline:** no
- **Evidence offered in the paper:** Cited to [48], [51], [59-63]; the paper's own gamma: mean 1.8, range 1.2-2.4.
- **References cited for it:** [48], [51], [59]-[63]
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-16

### E-05
- **Text (verbatim):** "These findings suggest the role of spin-orbit coupling and local structural distortions as the possible mechanism orchestrating such heterogeneous magnetic dynamics."
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 3 (exceptional)
- **Headline:** yes
- **Evidence offered in the paper:** Sec. IV.B (static structure) and IV.C (magnetic XPCS); Sec. V.
- **Depends on:** D-03, D-08, C-09
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-13

### E-06
- **Text (verbatim):** "We demonstrate through static and time-resolved measurements that local octahedral distortions are structurally locked to the canting of pseudospins, dynamically imprinting critical magnetic fluctuations onto the lattice framework."
- **Location:** Sec. VI, p. 9
- **Type:** interpretation
- **Tier:** 3 (exceptional)
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3 (static, average structure); Fig. 4 (magnetic XPCS).
- **References cited for it:** [38]
- **Depends on:** C-09, D-08
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-13, P-14

### E-07
- **Text (verbatim):** "The observed dynamics shows slow-jammed fluctuations possible originating from discrete domain-wall rearrangements within the coupled pseudospin-octahedral network, rather than the spatially homogeneous, continuous motion characteristic of independent fluctuations."
- **Location:** Sec. VI, p. 10
- **Type:** interpretation
- **Tier:** 2 (substantial)
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4; no direct imaging of domains.
- **Depends on:** D-08
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12

### E-08
- **Text (verbatim):** "Although static pseudospin-lattice coupling is well documented [3, 11, 26, 27], its manifestation within equilibrium thermodynamics, highlighting how the resulting structural and magnetic criticality transform the underlying microscopic pseudospin fluctuation landscape to dictate the dynamics of mesoscopic domain boundaries in a spin-orbit Mott insulator, remains unexplored."
- **Location:** Sec. I, pp. 1-2
- **Type:** significance
- **Tier:** 1 (routine)
- **Headline:** no
- **Evidence offered in the paper:** Literature statement; no review of prior XPCS work.
- **References cited for it:** [3], [11], [26], [27]
- **Supplementary material:** not needed
- **Checklist items:** P-14

### E-09
- **Text (verbatim):** "More broadly, our complementary experimental approach enables the investigation of correlated fluctuations across extended spatial and temporal scales, offering insights into the dynamical behavior of strongly correlated quantum materials."
- **Location:** Sec. VI, pp. 10-11
- **Type:** significance
- **Tier:** 1 (routine)
- **Headline:** no
- **Evidence offered in the paper:** General statement.
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Correlated quantum phenomena arising from..." | none (framing statement, not testable) |
| Abstract 2: "Elucidating the cooperative behaviors..." | E-09 |
| Abstract 3: "Using complementary resonant X-ray diffraction..." | A-01, B-03, B-04, C-02, C-07 |
| Abstract 4: "Importantly, the lattice distortion inherits..." | C-09, C-06, C-08, B-04 |
| Abstract 5: "X-ray photon correlation spectroscopy (XPCS) reveals..." | D-01, D-02, D-04, D-06, D-07 |
| Abstract 6: "These findings suggest the role of spin-orbit coupling..." | E-05 |
| Intro, "Although static pseudospin-lattice coupling is well documented..." | E-08 |
| Intro, "Below TN ≈ 240 K, the system establishes long-range in-plane..." | B-11, B-12 |
| Intro, "Our critical scaling analysis reveals..." | C-07, C-09, B-08 |
| Intro, "XPCS measurements reveal heterogeneous and compressed nature..." | D-01, D-03 |
| Intro, "The compressed nature of the intermediate scattering function..." | D-08 |
| Sec. IV.A: "The integrated magnetic Bragg scattering intensity..." | B-01 |
| Sec. IV.A.1 Eq. 3 and Table I discussion | B-02, B-03, B-04, B-05, B-06, B-07, B-08, B-10, A-02 |
| Sec. IV.B.1 (c axis, Ir-O1, Ehrenfest) | C-01, C-02, C-03 |
| Sec. IV.B.2 (Landau, rotation, c strain) | C-04, C-05, C-06, C-07, C-08, C-10, C-11 |
| Sec. IV.C (methods, g_inf, ISF) | A-03, A-04, D-01, D-02, D-04 |
| Sec. IV.C.1 (1 2 0 dynamics) | D-02, D-03, D-09, D-11 |
| Sec. IV.C.2 ((3 2 -4) dynamics) | D-04, D-05, D-06, D-07, D-10 |
| Sec. V (nu, Eq. 4, gamma, Cipelletti-Bouchaud) | B-09, E-01, E-02, E-03, E-04 |
| Conclusions 1: "We demonstrate through static and time-resolved..." | E-06 |
| Conclusions 2-3: "The intermediate scattering functions exhibit..." and "The observed dynamics shows slow-jammed..." | D-04, D-08, E-07 |
| Conclusions 4: "More broadly, our complementary experimental approach..." | E-09 |

## Reading list for Phase 4

High priority in Phase 1, plus main outside support for headline or tier-3 claims: [24] Fujiyama (B-04, B-12, C-10); [25] Vale 2015 (B-03, B-04, B-08, C-06, C-10); [33] Kosterlitz (B-04, C-10); [38] Zafar (C-01, E-05, E-06); [47] Chen (D-08, D-09); [49] Kukreja (D-04); [50] Dean (D-03, D-11); [59] Cipelletti (E-04, D-08); [63] El Shawish (E-04; record not found, so no text to read). Also read as outside benchmarks: Boseggia 2013 (JPCM 25, 422202, not cited by the paper) for C-02 and C-05.
