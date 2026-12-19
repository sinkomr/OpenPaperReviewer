# Phase 2: Claims registry

Quotes are verbatim from arXiv:2611.17882v1. Mathematical italic glyphs in the PDF text (for example the italic R and Q of Rc and RQ) are written as plain letters; subscripts and Greek symbols are kept. Evidence column cites the paper's own figures or the Supplement ([47], not supplied).

## Group A: Samples, device and basic superconducting properties

### A-01
- **Text (verbatim):** "in which we observe clean and robust 2D superconductivity with the Berezinskii-Kosterlitz-Thouless (BKT) transition"
- **Location:** Introduction, p. 2; Fig. 1e
- **Type:** observation
- **Tier:** 2, a standard 2D superconductor claim, but 'clean' needs evidence beyond a resistance drop
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1a, 1e (V ~ I^3 line, TBKT ~ 1.05 K); 'clean' is asserted
- **References cited for it:** [52,53]
- **Supplementary material:** partly needed (SM Note 1); not available
- **Checklist items:** P-23, P-24, P-27, P-37, P-38, P-39

### A-02
- **Text (verbatim):** "It reveals a robust superconducting state with zero resistance between v = 2 and v = 3 at T = 60 mK"
- **Location:** Sec. II.A, p. 3; Fig. 1a
- **Type:** observation
- **Tier:** 1, routine measurement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1a (60 mK curve), Fig. 1c
- **Supplementary material:** not needed
- **Checklist items:** P-23

### A-03
- **Text (verbatim):** "The observed Tc agrees with the Berezinskii-Kosterlitz-Thouless (BKT) transition temperature [52,53] TBKT = 1.05 K in Fig. 1(e)"
- **Location:** Sec. II.A, pp. 3-4; Fig. 1c, 1e
- **Type:** comparison
- **Tier:** 2, consistency check of two criteria
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b (Tc ~ 1.2 K), Fig. 1c (Tc at 20% of normal-state resistance, error from 10-30%), Fig. 1e (TBKT)
- **References cited for it:** [52,53]
- **Depends on:** A-02
- **Supplementary material:** partly needed (Tc criterion in SM Note 1)
- **Checklist items:** P-24, P-27

### A-04
- **Text (verbatim):** "The data that support the findings of this study are openly available."
- **Location:** Data Availability Statement, p. 9
- **Type:** method
- **Tier:** 1, availability statement
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence: no repository, DOI or URL
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-2

### A-05
- **Text (verbatim):** "We focus on alternating twisted trilayer graphene (ATTG) with θ ≈ 1.3°"
- **Location:** Introduction, p. 2; Fig. 1c label
- **Type:** method
- **Tier:** 1, device parameter
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1c label 'theta = 1.30 deg'; determination method only in SM Note 1
- **Supplementary material:** fully needed (SM Note 1); not available
- **Checklist items:** P-37

## Group B: Phase diagram, resistance peak and the two temperature scales

### B-01
- **Text (verbatim):** "superconductivity is observed optimally doped with the highest Tc at half filling of the flatband"
- **Location:** Introduction, p. 3; Fig. 1c, 1d
- **Type:** observation
- **Tier:** 1, location of a Tc maximum
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1c (Tc(D) at v = 2.5), Fig. 1d (Tc dome)
- **References cited for it:** [30]
- **Supplementary material:** not needed
- **Checklist items:** P-19, P-42

### B-02
- **Text (verbatim):** "The resistivity peak near ν = 2.5 can be attributed to symmetry breaking at half filling of the moiré conduction flatband [30], or equivalently to a metallic density wave commensurate with the moiré superlattice [54,55]"
- **Location:** Sec. II.A, p. 4; Abstract ('density-wave-like resistance peak')
- **Type:** interpretation
- **Tier:** 2, attributes a transport feature to a named order, within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1a (peak 'OP' at v = 2.5, T > 2 K); similar peaks 'at D = 0 and in a separate device' only in SM Note 2
- **References cited for it:** [30], [54,55], [5]
- **Depends on:** B-01
- **Supplementary material:** partly needed (SM Note 2); not available
- **Checklist items:** P-7, P-26, P-40

### B-03
- **Text (verbatim):** "The observation of two characteristic temperatures, T* and Tc, suggests a scenario of pairing and condensation at high and low temperatures, respectively"
- **Location:** Sec. II.A, p. 4; Abstract ('distinct temperature scales for the pairing (~6 K) and the condensation (~1 K)')
- **Type:** interpretation
- **Tier:** 3, asserts preformed pairs in a graphene moire superconductor, which would change how the material is understood
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1b, 1d (T* from deviation of rho_xx(T) from metallic behaviour); Fig. 2a; analogy to cuprate pseudogap [59-61]
- **References cited for it:** [59,60,61]
- **Depends on:** B-05
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-8, P-9

### B-04
- **Text (verbatim):** "This separation between T* and Tc establishes the central phase-fluctuation premise of our study: the fragile low-energy degree of freedom is the global phase coherence of preformed pairs, rather than the local pairing amplitude itself."
- **Location:** Sec. II.A, p. 4
- **Type:** interpretation
- **Tier:** 3, the premise the paper builds on
- **Headline:** no
- **Evidence offered in the paper:** asserted; rests on B-03
- **Depends on:** B-03, B-05
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-8

### B-05
- **Text (verbatim):** "In the optimally doped regime (v ~ 2.5), it shows metallic behavior at T > T*~ 6 K and then a plateau or weak insulating behavior before entering the superconducting regime at T < Tc ~ 1.2 K."
- **Location:** Sec. II.A, p. 3; Fig. 1b
- **Type:** observation
- **Tier:** 1, routine resistance-versus-temperature observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b (v = 2.5 curve), Fig. 2a (B = 0 curve)
- **Supplementary material:** not needed
- **Checklist items:** P-19, P-24

### B-06
- **Text (verbatim):** "a saturated sheet resistance of 6.8 kΩ at ν = 2.5 when superconductivity breaks down under finite magnetic fields [Fig.1(f)]"
- **Location:** Sec. II.A, p. 4; Fig. 1f
- **Type:** quantity
- **Tier:** 1, a value read from a curve
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1f (B = 2 and 4 T, 60 mK)
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-19, P-32

### B-07
- **Text (verbatim):** "the saturated ρxx is close to RQ = h/4e2, consistent with transport dominated by quantum fluctuations of paired bosons"
- **Location:** Sec. II.A, p. 4
- **Type:** interpretation
- **Tier:** 3, reads a coincidence of a resistance value with RQ as evidence of bosonic transport
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1f; RQ = h/4e^2 = 6.45 kOhm
- **Depends on:** B-06
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-11, P-20, P-54

### B-08
- **Text (verbatim):** "suggesting an intimate correlation between superconductivity and density wave"
- **Location:** Introduction, p. 3
- **Type:** interpretation
- **Tier:** 2, links two orders by proximity in filling
- **Headline:** no
- **Evidence offered in the paper:** Co-location of the resistance peak and the Tc maximum at v = 2.5 (Fig. 1a, 1d)
- **References cited for it:** [5]
- **Depends on:** B-02, B-01
- **Supplementary material:** partly needed (SM Note 2)
- **Checklist items:** P-7, P-26, P-40

## Group C: Magnetic-field-driven transition, scaling and the insulating state

### C-01
- **Text (verbatim):** "ρxx(B) curves intersect at one single point, corresponding to a critical magnetic field Bc = 0.345 T and a critical resistance Rc = 3980 Ω that is insensitive to temperature changes."
- **Location:** Sec. II.B, p. 5; Fig. 2b
- **Type:** observation
- **Tier:** 2, a crossing point is the entry evidence for a field-tuned SIT
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b (isotherms 0.3-1.9 K, arrows at the crossing)
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-19, P-25, P-28

### C-02
- **Text (verbatim):** "the critical sheet resistance is about 0.62RQ, of the order of the quantum resistance expected for a bosonic (dirty-boson) SIT [34,62]"
- **Location:** Sec. II.B, p. 5
- **Type:** comparison
- **Tier:** 2, a comparison of a value with a theoretical expectation
- **Headline:** no
- **Evidence offered in the paper:** Rc = 3980 Ohm; RQ = h/4e^2
- **References cited for it:** [34,62]
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-20, P-54

### C-03
- **Text (verbatim):** "with a universal critical resistivity of Rc ≈ 0.62RQ"
- **Location:** Abstract; Sec. II.B, p. 5
- **Type:** interpretation
- **Tier:** 3, universality of a critical resistance would identify the universality class of the transition
- **Headline:** yes
- **Evidence offered in the paper:** One device in the main text (Fig. 2b); other contact pairs, a second sample and the doping-driven SIT only in SM Notes 3-4
- **References cited for it:** [34,62], [40]
- **Depends on:** C-01, C-02, C-14, C-15
- **Supplementary material:** partly needed (SM Notes 3-4); not available
- **Checklist items:** P-15, P-51, P-52, P-54

### C-04
- **Text (verbatim):** "All the data are collapsed into two distinct branches, one for B > Bc and the other B < Bc"
- **Location:** Sec. II.B, p. 5; Fig. 2c
- **Type:** observation
- **Tier:** 2, scaling collapse is the usual evidence for criticality
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c (0.3-1.1 K)
- **References cited for it:** [34,62,68]
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-28

### C-05
- **Text (verbatim):** "finite-temperature scaling of zνB ≈ 2.3"
- **Location:** Abstract; Sec. II.B, p. 5; Fig. 2c
- **Type:** quantity
- **Tier:** 2, a critical exponent from a fit in an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2c; fitting procedure, window selection and uncertainty not given in the main text
- **References cited for it:** [34,62,68]
- **Depends on:** C-01, C-04
- **Supplementary material:** partly needed
- **Checklist items:** P-3, P-4, P-12, P-14, P-16, P-28

### C-06
- **Text (verbatim):** "zνB ≃ 2.3 reflects a quantum-percolative collapse of the phase-coherent Cooper-pair transport network, where strong phase quantum fluctuations lead to localized bosons without global phase coherence [68,69]."
- **Location:** Sec. II.B, pp. 5-6; Sec. II.D
- **Type:** interpretation
- **Tier:** 3, assigns a microscopic universality class from a single exponent value
- **Headline:** no
- **Evidence offered in the paper:** Numerical value of zvB only; Refs. [68,69]
- **References cited for it:** [68,69]
- **Depends on:** C-05
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-28, P-55

### C-07
- **Text (verbatim):** "We observe compelling evidence of a bosonic superconducting quantum phase transition, driven by both out-of-plane and in-plane magnetic fields"
- **Location:** Abstract; Sec. II.B, p. 5 ('To sum up...'); Sec. II.C
- **Type:** interpretation
- **Tier:** 3, asserts bosonic character of a graphene moire SIT, a result that would settle a long-standing question for the platform
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2, 3: crossing, scaling, R ~ ln T, Hall, zero-bias peak; in-plane scaling only in SM Note 7
- **References cited for it:** [34,40,62]
- **Depends on:** C-01, C-04, C-08, C-10, C-12, D-05, D-06
- **Supplementary material:** partly needed (SM Note 7 for in-plane); not available
- **Checklist items:** P-6, P-7, P-8, P-9, P-53, P-57

### C-08
- **Text (verbatim):** "the Hall resistance is around zero during the magnetic field-induced phase transition [inset of Fig. 2(b)]"
- **Location:** Sec. II.B, p. 5; Fig. 2b inset; Abstract ('a nearly zero Hall resistance')
- **Type:** observation
- **Tier:** 2, a Hall measurement across an SIT
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2b inset (Rxx and Rxy vs B_perp, 60 mK)
- **Supplementary material:** not needed
- **Checklist items:** P-33, P-34

### C-09
- **Text (verbatim):** "which further supports the scenario of localized bosons"
- **Location:** Sec. II.B, p. 5 (following the Hall statement)
- **Type:** interpretation
- **Tier:** 2, inference from a small Hall signal to boson localisation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b inset
- **Depends on:** C-08
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-34, P-56

### C-10
- **Text (verbatim):** "the resistivity at zero bias follows a logarithmic decay with temperature, i.e., ρxx ∝ -lnT [inset of Fig. 2(a)], unlike the thermally activated behavior [65]"
- **Location:** Sec. II.B, p. 5; Fig. 2a inset; Fig. 3e
- **Type:** observation
- **Tier:** 1, a functional form read from a plot
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2a inset (semi-log), Fig. 3e (green points, dashed ln T line)
- **References cited for it:** [65]
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-14, P-18

### C-11
- **Text (verbatim):** "the persistence of logarithmic dependence at B⊥ = 1 T therefore rules out WL as the origin of the insulating state."
- **Location:** Sec. II.B, p. 5
- **Type:** interpretation
- **Tier:** 1, standard exclusion of weak localisation by a field
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a (B = 1 T curve)
- **References cited for it:** [66]
- **Depends on:** C-10
- **Supplementary material:** not needed
- **Checklist items:** P-41

### C-12
- **Text (verbatim):** "phase fluctuations can logarithmically renormalize the inter-puddle tunneling conductance [67], which appears as an approximately logarithmic increase of resistance over a finite temperature window."
- **Location:** Sec. II.B, p. 5
- **Type:** interpretation
- **Tier:** 2, applies a Coulomb-effects result to a paired-boson picture
- **Headline:** no
- **Evidence offered in the paper:** Ref. [67]; Fig. 2a inset
- **References cited for it:** [67], [66]
- **Depends on:** C-10
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-53

### C-13
- **Text (verbatim):** "the logarithmic dependence can persist up to T = T∆ ~ 6 K, above which metallic behavior is observed, which matches well with T* ~6 K under zero magnetic fields, indicative of the same origin."
- **Location:** Sec. II.B, p. 5; Fig. 2a, 3e inset
- **Type:** observation
- **Tier:** 2, links two temperature scales
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a (curves merge near 4 kOhm at 3-6 K), Fig. 3e inset
- **Depends on:** B-05, C-10
- **Supplementary material:** not needed
- **Checklist items:** P-19

### C-14
- **Text (verbatim):** "We reproduce the SIT scaling behavior with the same critical exponents across different contact pairs in the same sample, as well as in a separate sample with a twist angle of 1.26°, demonstrating the universality of the SIT transition in small-angle ATTG"
- **Location:** Sec. II.B, p. 6 (SM Note 3)
- **Type:** observation
- **Tier:** 2, reproducibility across contacts and samples
- **Headline:** no
- **Evidence offered in the paper:** Supplemental Material Note 3 only
- **Depends on:** C-04, C-05
- **Supplementary material:** fully needed (SM Note 3); not available
- **Checklist items:** P-15, P-35, P-51, P-52

### C-15
- **Text (verbatim):** "FTS of doping-driven SIT yields a critical exponent product zνB = 1.5 and a critical resistivity of Rc ≈ 0.62 RQ."
- **Location:** Sec. II.B, p. 6 (SM Note 4)
- **Type:** quantity
- **Tier:** 2, second transition in the same device
- **Headline:** no
- **Evidence offered in the paper:** Supplemental Material Note 4 only
- **Supplementary material:** fully needed (SM Note 4); not available
- **Checklist items:** P-28, P-51

### C-16
- **Text (verbatim):** "The exponent product, which differs from 2.3 in the magnetic field-driven SIT, points to a distinct microscopic mechanism for doping-driven SIT, whereas the identical critical resistivity may signal the universality of the fluctuation-dominated QPT in this system."
- **Location:** Sec. II.B, p. 6
- **Type:** interpretation
- **Tier:** 2, reads exponent and Rc as independent diagnostics
- **Headline:** no
- **Evidence offered in the paper:** Numbers quoted in the text (1.5 vs 2.3; Rc = 0.62 RQ for both)
- **Depends on:** C-15, C-05, C-03
- **Supplementary material:** partly needed (SM Note 4)
- **Checklist items:** P-8, P-54, P-55

### C-17
- **Text (verbatim):** "under high magnetic fields and low temperatures, the zero-bias resistivity of the insulator is saturated at around 6.8 kΩ, close to the quantum resistance for bosons RQ = h/4e2"
- **Location:** Sec. II.C, p. 6; Fig. 2b inset, 3a, 3e; SM Note 6
- **Type:** quantity
- **Tier:** 2, a saturation value in one device
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b inset (Rxx flat at ~7 kOhm at 60 mK for |B| > 0.7 T), Fig. 3a (1 T peak ~6.7 kOhm), Fig. 3e; low-T saturation detail in SM Note 6
- **Supplementary material:** partly needed (SM Note 6); not available
- **Checklist items:** P-3, P-19, P-32

### C-18
- **Text (verbatim):** "the observed bosonic insulator shows a nearly quantized resistivity of RQ that saturates at low temperatures and high magnetic fields"
- **Location:** Abstract; Sec. II.A, II.C
- **Type:** interpretation
- **Tier:** 3, a quantised resistance of an insulator would be a strong, specific signature
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1f, 2b inset, 3a, 3e
- **References cited for it:** [34]
- **Depends on:** C-17, B-06, E-07
- **Supplementary material:** partly needed (SM Note 6)
- **Checklist items:** P-8, P-11, P-20, P-51, P-54

## Group D: Nonlinear transport, in-plane field and large-bias behaviour

### D-01
- **Text (verbatim):** "it features a zero dV/dI at small current and a sharp dV/dI peak at a critical current Ic ~ 85 nA"
- **Location:** Sec. II.C, p. 6; Fig. 3a, 3d, 4b
- **Type:** observation
- **Tier:** 1, routine nonlinear transport reading
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a (B = 0 T curve), Fig. 3d
- **Supplementary material:** not needed
- **Checklist items:** P-19, P-21

### D-02
- **Text (verbatim):** "The emergence of a narrow zero-bias resistivity peak for B > Bc indicates a strong suppression of low-energy tunneling."
- **Location:** Sec. II.C, p. 6; Fig. 3a, 3c; Abstract ('a zero-bias peak')
- **Type:** observation
- **Tier:** 2, a nonlinear transport feature used as evidence on the insulating side
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3a (0.4-1 T), Fig. 3c (1 T, temperature series), Fig. 4b
- **Supplementary material:** not needed
- **Checklist items:** P-21, P-53

### D-03
- **Text (verbatim):** "Rather than a hard single-particle gap, this feature is naturally interpreted as a zero-bias anomaly (ZBA) produced by phase fluctuations in a phase-disordered localized-pair state [67]."
- **Location:** Sec. II.C, p. 6; Sec. II.D
- **Type:** interpretation
- **Tier:** 2, attributes a zero-bias anomaly to a particular state
- **Headline:** no
- **Evidence offered in the paper:** Ref. [67]; Fig. 3, Fig. 4b-c
- **References cited for it:** [67], [71]
- **Depends on:** D-02, C-12
- **Supplementary material:** partly needed (SM Note 5-6, fitting)
- **Checklist items:** P-7, P-44, P-53

### D-04
- **Text (verbatim):** "Notably, the zero-bias anomaly is strongest near the displacement field with the highest Tc and Ic and the shortest coherence length ξ (Supplemental Material Note 5 [47])."
- **Location:** Sec. II.C, p. 6
- **Type:** observation
- **Tier:** 2, a correlation across displacement field
- **Headline:** no
- **Evidence offered in the paper:** Supplemental Material Note 5 only
- **Supplementary material:** fully needed (SM Note 5); not available
- **Checklist items:** P-51

### D-05
- **Text (verbatim):** "Fig. 3(b) shows typical nonlinear behaviors in the insulating state at B∥ > 4.6 T, similar to those in Fig. 3(a) under out-of-plane magnetic fields."
- **Location:** Sec. II.C, p. 7; Fig. 3b
- **Type:** observation
- **Tier:** 2, in-plane counterpart of the out-of-plane data
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b (0-7 T), Fig. 3a
- **Supplementary material:** not needed
- **Checklist items:** P-21

### D-06
- **Text (verbatim):** "FTS analysis reveals the identical quantum phase transition for both in-plane and out-of-plane magnetic fields, evidenced by the same critical resistance Rc and the same critical exponent zνB = 2.3 (Supplemental Material Note 7 [47])"
- **Location:** Sec. II.C, p. 7
- **Type:** comparison
- **Tier:** 2, identity of two transitions from exponent and Rc
- **Headline:** no
- **Evidence offered in the paper:** Supplemental Material Note 7 only
- **Depends on:** C-05, C-03
- **Supplementary material:** fully needed (SM Note 7); not available
- **Checklist items:** P-28, P-57

### D-07
- **Text (verbatim):** "The identical scaling and nonlinear evolution indicate that both field directions flow to the same low-energy phase-fluctuation regime."
- **Location:** Sec. II.C, p. 7
- **Type:** interpretation
- **Tier:** 3, asserts a common mechanism for two very different couplings of the field
- **Headline:** no
- **Evidence offered in the paper:** D-05, D-06; no further evidence
- **Depends on:** D-05, D-06, E-06
- **Supplementary material:** partly needed (SM Note 7)
- **Checklist items:** P-7, P-8, P-57

### D-08
- **Text (verbatim):** "for both the superconductor and the insulator subjected to sufficiently large DC currents, dV/dI is saturated at 0.62RQ, and it remains unchanged until reaching a critical temperature of ~6 K, above which it recovers a metallic behavior."
- **Location:** Sec. II.C, p. 7; Fig. 3e
- **Type:** observation
- **Tier:** 2, a convergence of two branches at high bias
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c, 3d, 3e (Idc = 200 nA triangles)
- **Supplementary material:** not needed
- **Checklist items:** P-19, P-36

### D-09
- **Text (verbatim):** "The convergence of the superconducting and insulating branches at large bias indicates that the two sides share the same paired microscopic degrees of freedom."
- **Location:** Sec. II.C, p. 7
- **Type:** interpretation
- **Tier:** 3, infers shared pairing from equal resistance at large bias
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3e
- **Depends on:** D-08
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-8, P-36, P-48

### D-10
- **Text (verbatim):** "Both the superconductor and the bosonic insulator could be driven into the same critical quantum fluctuation regime dynamically under a large bias."
- **Location:** Abstract; Sec. II.C, p. 7
- **Type:** interpretation
- **Tier:** 3, asserts a distinct dynamical critical regime reached by bias
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3e
- **Depends on:** D-08, D-09, C-18
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-9, P-36, P-48

## Group E: Microscopic mechanism: Josephson network, Andreev dissipation and Bose-Hubbard model

### E-01
- **Text (verbatim):** "We describe the transition as a magnetic field-driven collapse of a phase-coherent Josephson network where the competition of Josephson coupling and Coulomb interaction is essential in the Bose-Hubbard model [44-46]."
- **Location:** Introduction, p. 3; Sec. II.D; Fig. 4a
- **Type:** model
- **Tier:** 3, proposes the microscopic mechanism of the transition
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4 (qualitative comparison); model details and fits in the Supplement
- **References cited for it:** [44-46], [71,72]
- **Depends on:** E-02, E-03
- **Supplementary material:** partly needed (SM fitting procedure); not available
- **Checklist items:** P-7, P-44, P-45, P-46, P-47

### E-02
- **Text (verbatim):** "Magnetic field therefore drives the SIT … through two cooperative effects: it weakens the coherent inter-puddle coupling … and, at the same time, suppresses the Andreev dissipative protection … thereby restoring … and enhancing quantum phase fluctuations."
- **Location:** Sec. II.D, p. 8; Fig. 4a
- **Type:** model
- **Tier:** 3, assigns two specific microscopic parameters to the field
- **Headline:** no
- **Evidence offered in the paper:** Supplemental Material (fitting procedure); formula E_C* = E_C exp(-pi G_A/4)
- **References cited for it:** [71,72]
- **Depends on:** E-01
- **Supplementary material:** fully needed (SM); not available
- **Checklist items:** P-44, P-45, P-47

### E-03
- **Text (verbatim):** "The simulation results are shown in Fig. 4(c), exhibiting a qualitative agreement with the experimental data."
- **Location:** Sec. II.D, p. 8; Fig. 4c
- **Type:** comparison
- **Tier:** 2, a modest comparison of model with data
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b vs 4c
- **Supplementary material:** partly needed (SM)
- **Checklist items:** P-46

### E-04
- **Text (verbatim):** "The nonlinear response, together with the two-process analysis, provides powerful evidence for phase fluctuation-driven SIT in ATTG system."
- **Location:** Sec. II.D, p. 9
- **Type:** interpretation
- **Tier:** 3, states the strength of evidence for the central mechanism
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3, 4; E-01, E-03
- **Depends on:** E-01, E-03
- **Supplementary material:** partly needed
- **Checklist items:** P-7, P-8, P-9

### E-05
- **Text (verbatim):** "the system should not be viewed as a structurally granular film, but as an emergent moiré network of local paired puddles embedded in a conducting background."
- **Location:** Sec. II.D, p. 8
- **Type:** interpretation
- **Tier:** 2, chooses between two physical pictures
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence (no imaging of puddles)
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-37, P-38, P-39

### E-06
- **Text (verbatim):** "for in-plane fields, the Zeeman effect provides a different microscopic route to the same low-energy outcome."
- **Location:** Sec. II.D, p. 8; also Sec. II.C, p. 7
- **Type:** interpretation
- **Tier:** 3, claims Zeeman coupling gives a phase-driven rather than pair-breaking transition
- **Headline:** no
- **Evidence offered in the paper:** asserted; rests on D-06, D-07
- **Depends on:** D-06, D-07
- **Supplementary material:** partly needed (SM Note 7)
- **Checklist items:** P-11, P-57

### E-07
- **Text (verbatim):** "Above the critical field, local pairs survive but lose global coherence, and their transport is governed by Coulomb-renormalized tunneling and low-energy suppression."
- **Location:** Conclusions, p. 9; Sec. II.D
- **Type:** interpretation
- **Tier:** 3, central premise of the 'Bose insulator': pairs exist in the insulating state
- **Headline:** no
- **Evidence offered in the paper:** Indirect: R ~ ln T, zero-bias peak, small Hall, large-bias convergence (C-09, C-12, D-03, D-09); no direct pair probe
- **References cited for it:** [67]
- **Depends on:** C-09, C-12, D-03, D-09
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7, P-8, P-9, P-53

## Group F: Overarching claims, significance and context

### F-01
- **Text (verbatim):** "we establish quantum phase fluctuations as the organizing principle linking superconductivity and Bose-insulating quantum criticality in a moiré flatband superconductor of alternating twisted trilayer graphene (ATTG)"
- **Location:** Abstract; Conclusions
- **Type:** interpretation
- **Tier:** 3, proposes a unifying principle for a class of moire superconductors
- **Headline:** yes
- **Evidence offered in the paper:** All of Figs. 1-4; depends on B-03, B-04, C-07, E-07
- **Depends on:** B-03, B-04, C-07, E-01, E-07
- **Supplementary material:** partly needed
- **Checklist items:** P-7, P-8, P-9, P-10, P-57

### F-02
- **Text (verbatim):** "Our results establish moiré flatband as a clean platform for studying unconventional superconductivity and bosonic quantum criticality governed by quantum fluctuations."
- **Location:** Abstract; Conclusions ('pristine platform')
- **Type:** significance
- **Tier:** 2, a statement of significance depending on other claims
- **Headline:** yes
- **Evidence offered in the paper:** A-01, C-07; no disorder or homogeneity characterisation
- **Depends on:** A-01, C-07, F-01
- **Supplementary material:** partly needed
- **Checklist items:** P-37, P-38, P-39, P-51, P-57

### F-03
- **Text (verbatim):** "SITs were reported in graphene-based moiré superlattices [63,64]; however, the transitions are either obscured by the strong Mott-like gap at half filling or strongly influenced by the fermionic conduction, leaving the bosonic SIT unexplored."
- **Location:** Sec. II.B, p. 5
- **Type:** citation
- **Tier:** 2, a novelty claim by characterisation of prior work
- **Headline:** no
- **Evidence offered in the paper:** Refs. [63,64]
- **References cited for it:** [63,64]
- **Supplementary material:** not needed
- **Checklist items:** P-57

### F-04
- **Text (verbatim):** "Quantum fluctuations play a central role in superconductors by mediating the interactions that promote electron pairing and controlling the phase coherence required for macroscopic condensation."
- **Location:** Abstract, first sentence
- **Type:** citation
- **Tier:** 1, general background
- **Headline:** no
- **Evidence offered in the paper:** Background; refs [1,2,33] in the introduction
- **References cited for it:** [1,2,33]
- **Supplementary material:** not needed
- **Checklist items:** P-10

### F-05
- **Text (verbatim):** "Thus far, understanding the interplay between quantum fluctuations and superconductivity remains challenging in unconventional superconductors."
- **Location:** Abstract, second sentence
- **Type:** significance
- **Tier:** 1, motivation statement
- **Headline:** no
- **Evidence offered in the paper:** Background
- **Supplementary material:** not needed
- **Checklist items:** P-10

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Quantum fluctuations play a central role in superconductors…" | F-04 |
| Abstract 2: "Thus far, understanding the interplay between quantum fluctuations…" | F-05 |
| Abstract 3: "Here, we establish quantum phase fluctuations as the organizing principle…" | F-01 |
| Abstract 4: "Superconductivity is optimal near half-filling of the moiré flatband…" | B-01, B-02, B-03, B-04, B-05, B-08 |
| Abstract 5: "We observe compelling evidence of a bosonic superconducting quantum phase transition…" | C-01, C-02, C-03, C-04, C-05, C-06, C-07, C-14, C-15, C-16, D-05, D-06, D-07 |
| Abstract 6: "Strikingly, the observed bosonic insulator shows a nearly quantized resistivity…" | B-06, B-07, C-08, C-09, C-10, C-12, C-13, C-17, C-18, D-01, D-02 |
| Abstract 7: "Both the superconductor and the bosonic insulator could be driven…" | D-08, D-09, D-10 |
| Abstract 8: "Our results establish moiré flatband as a clean platform…" | A-01, A-02, A-03, F-02 |
| Conclusions 1: "In conclusion, our work identifies the importance of quantum fluctuations…" | F-01 |
| Conclusions 2: "We extract Rc = 0.62RQ and zνB = 2.3 from finite-temperature scaling…" | C-02, C-05, C-06 |
| Conclusions 3: "The near-linear R–lnT dependence, zero-bias anomaly, suppressed Hall response…" | C-08, C-09, C-10, C-11, C-12, D-02, D-03, D-08, D-09 |
| Conclusions 4: "Microscopically, increasing magnetic field collapses a coherent Josephson network…" | E-01, E-02, E-03, E-05 |
| Conclusions 5: "Above the critical field, local pairs survive but lose global coherence…" | E-07, D-03 |
| Conclusions 6: "These results establish ATTG as a pristine platform…" | F-02 |
| Introduction (novelty): "SITs were reported in graphene-based moiré superlattices…" | F-03 |
| Introduction (device, data, mechanism asides) | A-04, A-05, D-04, D-06, E-04, E-06 |

## Reading list for Phase 4

High priority from Phase 1 and the main outside support for headline or tier-3 claims: [64] (C-03, C-05, C-07, D-07, E-06, F-02, F-03), [68] (C-03, C-05, C-06), [67] (C-12, D-03, E-07), [62] (C-09, C-07), [69] (C-06), [71] (D-03, E-01, E-02), [72] (E-02), and [40] (C-03, B-03, benchmark review). [34] and [66] are recorded from abstracts or not opened (see Phase 4).
