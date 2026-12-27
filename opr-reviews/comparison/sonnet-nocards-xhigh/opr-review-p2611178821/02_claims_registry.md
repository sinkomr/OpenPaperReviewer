# Phase 2: Claims registry

48 claims in 7 groups. Quotes are verbatim; mathematical symbols are given in plain text where the PDF typesets them as special glyphs (for example "ρxx", "zνB", "R_Q" as printed "RQ"). "SM" means the Supplemental Material, which was not supplied. Headline claims are marked yes; they map to H-1 to H-10 in `00_extraction.md`.

## Group A: Device, normal state and the superconducting phase diagram

### A-01
- **Text (verbatim):** "It reveals a robust superconducting state with zero resistance between v = 2 and v = 3 at T = 60 mK"
- **Location:** Sec. II.A, p.3; Fig. 1a, 1f
- **Type:** observation
- **Tier:** 1, routine zero-resistance measurement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1a (ρxx vs ν, 60 mK), Fig. 1f (B = 0 curve)
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-18

### A-02
- **Text (verbatim):** "In the underdoped regime (v < 2), it shows a direct evolution from a metallic state with Fermi liquid behavior, ρxx ∝ T 2 at T > T*, to the onset of superconductivity when cooled down to T = T* (T*~ 0.35 K for v = 1.62)."
- **Location:** Sec. II.A, p.3; Fig. 1b
- **Type:** observation
- **Tier:** 1, standard Fermi-liquid fit
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b (ρxx(T), ν = 1.62 to 2.5, dashed aT²+b fit)
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-9

### A-03
- **Text (verbatim):** "The observed Tc agrees with the Berezinskii–Kosterlitz–Thouless (BKT) transition temperature [52,53] TBKT = 1.05 K in Fig. 1(e), indicating a development of long‑range phase coherence of Cooper pairs in two dimensions below Tc."
- **Location:** Sec. II.A, pp.3-4; Fig. 1b, 1e
- **Type:** interpretation
- **Tier:** 2, a standard identification within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1e (V-I curves 60 mK to 6.5 K with a V ~ I³ line in a log-log inset); T_c = 1.2 K from the 20% criterion
- **References cited for it:** [52], [53]
- **Supplementary material:** partly needed (T_c extraction, SM Note 1); not available
- **Checklist items:** P-3, P-9, P-27

### A-04
- **Text (verbatim):** "In the overdoped regime (v > 3), superconductivity is suppressed upon doping, leading to a superconductor-to-insulator transition."
- **Location:** Sec. II.A, p.4; Fig. 1a, 1d
- **Type:** observation
- **Tier:** 1, routine doping dependence
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1a, Fig. 1d (ρxx rises on the high-doping side)
- **Supplementary material:** not needed (the doping-driven SIT scaling is a separate claim, C-10)
- **Checklist items:** P-18

### A-05
- **Text (verbatim):** "ATTG features a coexistence of moiré flatbands and a dispersive Dirac cone [48-51], and the displacement field hybridizes the two bands and leads to enhanced superconductivity at finite D."
- **Location:** Sec. II.A, p.3; Fig. 1c
- **Type:** citation
- **Tier:** 1, established band-structure picture
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1c (T_c(D) at ν = 2.5); theory references
- **References cited for it:** [48]-[51]
- **Supplementary material:** not needed
- **Checklist items:** P-18

### A-06
- **Text (verbatim):** "Superconductivity is optimal near half-filling of the moiré flatband and gives way to a density-wave-like resistance peak at high temperatures"
- **Location:** Abstract; Sec. II.A, pp.3-4; Fig. 1a, 1d
- **Type:** observation
- **Tier:** 2, new phase-diagram feature within a known framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1a, 1d (T_c dome and the ρxx peak at ν = 2.5)
- **References cited for it:** [30], [54], [55]
- **Supplementary material:** partly needed (resistance peaks at D = 0 and in a second device, SM Note 2); not available
- **Checklist items:** P-16, P-18

### A-07
- **Text (verbatim):** "Being a flatband system in the intermediate coupling regime with U/t ~1, where U and t denote the Coulomb interaction and kinetic energy, respectively, ATTG with a small twist angle could host a rich phase diagram with competing orders and instabilities."
- **Location:** Introduction, pp.2-3
- **Type:** method
- **Tier:** 1, a framing statement about the material
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence or citation
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Group B: Pairing scale, condensation scale and the density-wave-like peak

### B-01
- **Text (verbatim):** "it develops into a density wave state featured as a resistance peak at high temperatures, suggesting an intimate correlation between superconductivity and density wave."
- **Location:** Introduction, p.3; Sec. II.A, p.4
- **Type:** interpretation
- **Tier:** 2, identification of a competing order
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1a (a peak in ρxx at ν = 2.5 for T above about 2 K); theory and STM references
- **References cited for it:** [30], [54], [55], [5]
- **Depends on:** A-06
- **Supplementary material:** partly needed (SM Note 2); not available
- **Checklist items:** P-8, P-13

### B-02
- **Text (verbatim):** "In the optimally doped regime (v ~ 2.5), it shows metallic behavior at T > T*~ 6 K and then a plateau or weak insulating behavior before entering the superconducting regime at T < Tc ~ 1.2 K."
- **Location:** Sec. II.A, p.3; Fig. 1b, 1d
- **Type:** observation
- **Tier:** 1, a plain resistance-versus-temperature observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b; Fig. 1d (T* points with error bars of about ±1 K)
- **Supplementary material:** partly needed (T* criterion not stated; SM Note 1)
- **Checklist items:** P-3, P-9, P-11

### B-03
- **Text (verbatim):** "we observe distinct temperature scales for the pairing (~6 K) and the condensation (~1 K)"
- **Location:** Abstract; Sec. II.A, p.4; Sec. II.C, p.7
- **Type:** interpretation
- **Tier:** 3, preformed pairs at about five times T_c would change the picture of this system
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1b, 1d (T* from a shallow feature of the ρxx(T) plateau); Fig. 2a inset and Fig. 3e inset (6 K); analogy with the pseudogap [59-61]
- **References cited for it:** [59], [60], [61]
- **Depends on:** B-02
- **Supplementary material:** partly needed (SM Note 1); not available
- **Checklist items:** P-8, P-12, P-13, P-30

### B-04
- **Text (verbatim):** "This separation between T ∗ and Tc establishes the central phase-fluctuation premise of our study: the fragile low-energy degree of freedom is the global phase coherence of preformed pairs, rather than the local pairing amplitude itself."
- **Location:** Sec. II.A, p.4
- **Type:** interpretation
- **Tier:** 3, a phase-versus-amplitude conclusion
- **Headline:** no
- **Evidence offered in the paper:** the T* and T_c values of B-03; no measurement of the pairing amplitude or of the superfluid stiffness
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-13, P-30

### B-05
- **Text (verbatim):** "Bosonic electron pairing sets in at a critical temperature of ~6 K, at which the transport is in the quantum critical fluctuation regime (with a critical resistivity close to RQ) where Cooper pairing competes against the density wave"
- **Location:** Sec. II.C, p.7
- **Type:** interpretation
- **Tier:** 3, a regime assignment with a competing order
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3e (the ~4 kΩ plateau up to ~6 K); Fig. 1d regions labelled CR and QF
- **Depends on:** B-03, B-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-13

## Group C: Field-driven transition: critical point and scaling

### C-01
- **Text (verbatim):** "ρxx(B) curves intersect at one single point, corresponding to a critical magnetic field Bc = 0.345 T and a critical resistance Rc = 3980 Ω that is insensitive to temperature changes."
- **Location:** Sec. II.B, p.5; Fig. 2b
- **Type:** observation
- **Tier:** 2, new transition within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b (isotherms 0.3 to 1.9 K, arrows at the crossing)
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-16, P-18

### C-02
- **Text (verbatim):** "the critical sheet resistance is about 0.62RQ, of the order of the quantum resistance expected for a bosonic (dirty-boson) SIT [34,62]"
- **Location:** Sec. II.B, p.5; Introduction, p.3
- **Type:** quantity
- **Tier:** 1, a ratio of two stated numbers
- **Headline:** no
- **Evidence offered in the paper:** R_c = 3980 Ω (C-01) and R_Q = h/4e²
- **References cited for it:** [34], [62]
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-17

### C-03
- **Text (verbatim):** "a universal critical resistivity of Rc ≈ 0.62RQ"
- **Location:** Abstract; Sec. II.B, pp.5-6; Sec. III
- **Type:** quantity
- **Tier:** 3, universality of the critical resistance in a new system
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2b for one device, filling and field direction; replication across contacts, a second sample, in-plane field and doping in SM Notes 3, 4 and 7
- **References cited for it:** [34], [62], [40]
- **Depends on:** C-01, C-02
- **Supplementary material:** partly needed (SM Notes 3, 4, 7); not available
- **Checklist items:** P-6, P-8, P-12, P-24, P-25

### C-04
- **Text (verbatim):** "Note that SITs were reported in graphene-based moiré superlattices [63,64]; however, the transitions are either obscured by the strong Mott-like gap at half filling or strongly influenced by the fermionic conduction, leaving the bosonic SIT unexplored."
- **Location:** Sec. II.B, p.5
- **Type:** citation
- **Tier:** 1, a statement about the literature
- **Headline:** no
- **Evidence offered in the paper:** references only
- **References cited for it:** [63], [64]
- **Supplementary material:** not needed
- **Checklist items:** none

### C-05
- **Text (verbatim):** "We observe compelling evidence of a bosonic superconducting quantum phase transition, driven by both out-of-plane and in-plane magnetic fields"
- **Location:** Abstract; Sec. II.B, p.5 ("these observations systematically establish a scenario of a bosonic superconductor-insulator quantum phase transition"); Sec. II.C, p.7
- **Type:** interpretation
- **Tier:** 3, a transition class that would change how this system is understood
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2 (crossing, scaling), the Hall inset, Fig. 3 (nonlinearity); R_c ≈ 0.62 R_Q
- **References cited for it:** [34], [62], [68]
- **Depends on:** C-01, C-03, C-07, D-03, D-04
- **Supplementary material:** partly needed (in-plane FTS, SM Note 7); not available
- **Checklist items:** P-6, P-8, P-12, P-13, P-25

### C-06
- **Text (verbatim):** "All the data are collapsed into two distinct branches, one for B > Bc and the other B < Bc, thereby capturing the key evidence of QPT."
- **Location:** Sec. II.B, p.5; Fig. 2c
- **Type:** observation
- **Tier:** 2, a scaling collapse within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c (0.3 K to 1.10 K)
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-11, P-21, P-23, P-24

### C-07
- **Text (verbatim):** "finite-temperature scaling of zνB ≈ 2.3"
- **Location:** Abstract; Sec. II.B, pp.5-6; Fig. 2c
- **Type:** quantity
- **Tier:** 2, an exponent extracted by a standard method
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2c (window 0.3 to 1.1 K); no uncertainty or fit procedure
- **References cited for it:** [34], [62], [68]
- **Depends on:** C-01, C-06
- **Supplementary material:** not needed for the value; fit details not given
- **Checklist items:** P-3, P-7, P-11, P-21, P-24

### C-08
- **Text (verbatim):** "Thus, zνB ≃ 2.3 reflects a quantum-percolative collapse of the phase-coherent Cooper-pair transport network, where strong phase quantum fluctuations lead to localized bosons without global phase coherence [68,69]."
- **Location:** Sec. II.B, p.6; Sec. II.D, p.8; Sec. III, p.9
- **Type:** interpretation
- **Tier:** 3, assigns a microscopic mechanism to an exponent
- **Headline:** no
- **Evidence offered in the paper:** the value 2.3 (C-07) and its numerical coincidence with 7/3
- **References cited for it:** [68], [69]
- **Depends on:** C-07
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-24, P-25

### C-09
- **Text (verbatim):** "We reproduce the SIT scaling behavior with the same critical exponents across different contact pairs in the same sample, as well as in a separate sample with a twist angle of 1.26°, demonstrating the universality of the SIT transition in small-angle ATTG"
- **Location:** Sec. II.B, p.6
- **Type:** observation
- **Tier:** 2, replication of a result
- **Headline:** no
- **Evidence offered in the paper:** SM Note 3 only
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-20

### C-10
- **Text (verbatim):** "FTS of doping-driven SIT yields a critical exponent product zνB = 1.5 and a critical resistivity of Rc ≈ 0.62 RQ."
- **Location:** Sec. II.B, p.6
- **Type:** quantity
- **Tier:** 2, a second transition with its own exponent
- **Headline:** no
- **Evidence offered in the paper:** SM Note 4 only
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-3, P-24

## Group D: The insulating state

### D-01
- **Text (verbatim):** "the zero-bias resistivity of the insulator is saturated at around 6.8 kΩ, close to the quantum resistance for bosons RQ = h/4e2"
- **Location:** Sec. II.C, p.6; Sec. II.A, p.4; Figs. 1f, 2a, 3e
- **Type:** quantity
- **Tier:** 2, a measured value compared with a constant
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1f (B⊥ = 2, 4 T), Fig. 2a (1 T), Fig. 3e (insulating branch); SM Note 6
- **Supplementary material:** partly needed (SM Note 6); not available
- **Checklist items:** P-3, P-4, P-5, P-17

### D-02
- **Text (verbatim):** "the observed bosonic insulator shows a nearly quantized resistivity of RQ that saturates at low temperatures and high magnetic fields"
- **Location:** Abstract; Sec. II.A, p.4; Sec. II.C, p.6
- **Type:** quantity
- **Tier:** 3, a quantized resistance would be a strong claim in a moiré insulator
- **Headline:** yes
- **Evidence offered in the paper:** the same figures as D-01
- **Depends on:** D-01
- **Supplementary material:** partly needed (SM Note 6); not available
- **Checklist items:** P-3, P-4, P-6, P-12, P-13

### D-03
- **Text (verbatim):** "the resistivity at zero bias follows a logarithmic decay with temperature, i.e., ρxx ∝ -lnT [inset of Fig. 2(a)], unlike the thermally activated behavior [65]."
- **Location:** Sec. II.B, p.5; Fig. 2a inset; Fig. 3e
- **Type:** observation
- **Tier:** 1, a functional form read from a semi-log plot
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a inset, Fig. 3e
- **References cited for it:** [65]
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-11, P-23, P-26

### D-04
- **Text (verbatim):** "the Hall resistance is around zero during the magnetic field-induced phase transition [inset of Fig. 2(b)]"
- **Location:** Sec. II.B, p.5; Fig. 2b inset
- **Type:** observation
- **Tier:** 1, a measured Hall trace
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b inset (Rxx and Rxy vs B⊥, 60 mK)
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-9, P-29

### D-05
- **Text (verbatim):** "which further supports the scenario of localized bosons."
- **Location:** Sec. II.B, p.5 (after D-04)
- **Type:** interpretation
- **Tier:** 2, a signature said to discriminate bosons from fermions
- **Headline:** no
- **Evidence offered in the paper:** the single Hall trace of D-04
- **Depends on:** D-04
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-29

### D-06
- **Text (verbatim):** "the persistence of logarithmic dependence at B⊥ = 1 T therefore rules out WL as the origin of the insulating state."
- **Location:** Sec. II.B, p.5
- **Type:** interpretation
- **Tier:** 2, excludes an ordinary alternative
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a (1 T curve); reference [66]
- **References cited for it:** [66]
- **Depends on:** D-03
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-26

### D-07
- **Text (verbatim):** "In contrast, phase fluctuations can logarithmically renormalize the inter-puddle tunneling conductance [67], which appears as an approximately logarithmic increase of resistance over a finite temperature window."
- **Location:** Sec. II.B, p.5
- **Type:** citation
- **Tier:** 2, a theoretical mechanism taken from a cited work
- **Headline:** no
- **Evidence offered in the paper:** reference [67]
- **References cited for it:** [67]
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-26

### D-08
- **Text (verbatim):** "the logarithmic dependence can persist up to T∆ ~ 6 K, above which metallic behavior is observed, which matches well with T* ~6 K under zero magnetic fields, indicative of the same origin."
- **Location:** Sec. II.B, p.5; Fig. 2a inset; Fig. 3e inset
- **Type:** interpretation
- **Tier:** 2, links two temperature scales
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a inset, Fig. 3e inset
- **Depends on:** B-03, D-03
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-11, P-30

### D-09
- **Text (verbatim):** "The near-linear R–lnT dependence, zero-bias anomaly, suppressed Hall response, and large-bias convergence of the superconducting and insulating branches are consistently explained by a localizedpair Bose-insulating transport regime."
- **Location:** Sec. III, p.9; Abstract ("the observed bosonic insulator"); Introduction, p.3
- **Type:** interpretation
- **Tier:** 3, identifies the insulator as a localized-pair Bose insulator
- **Headline:** yes
- **Evidence offered in the paper:** D-03, D-04, E-03, E-08; Fig. 4
- **Depends on:** D-03, D-04, E-03, E-08
- **Supplementary material:** partly needed (SM Notes 5, 6 and the model fit); not available
- **Checklist items:** P-6, P-8, P-12, P-13, P-14

## Group E: Nonlinear transport, in-plane field and large bias

### E-01
- **Text (verbatim):** "At B = 0, it features a zero dV/dI at small current and a sharp dV/dI peak at a critical current Ic ~ 85 nA"
- **Location:** Sec. II.C, p.6; Fig. 3a, 3d
- **Type:** observation
- **Tier:** 1, a value read from a plotted curve
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a, Fig. 3d
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-17, P-18

### E-02
- **Text (verbatim):** "With the increase of B approaching Bc, the amplitude of dV/dI peak and Ic are rapidly suppressed, while the dV/dI at I > Ic remains unchanged."
- **Location:** Sec. II.C, p.6; Fig. 3a
- **Type:** observation
- **Tier:** 1, a plotted trend
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a
- **Supplementary material:** not needed
- **Checklist items:** P-18

### E-03
- **Text (verbatim):** "Rather than a hard single-particle gap, this feature is naturally interpreted as a zero-bias anomaly (ZBA) produced by phase fluctuations in a phase-disordered localized-pair state [67]."
- **Location:** Sec. II.C, p.6; Sec. II.D, pp.8-9
- **Type:** interpretation
- **Tier:** 2, interpretation of a zero-bias peak
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a, 3c; reference [67]
- **References cited for it:** [67]
- **Supplementary material:** partly needed (SM Note 5); not available
- **Checklist items:** P-6, P-8, P-26, P-28

### E-04
- **Text (verbatim):** "Notably, the zero-bias anomaly is strongest near the displacement field with the highest Tc and Ic and the shortest coherence length ξ"
- **Location:** Sec. II.C, p.6
- **Type:** observation
- **Tier:** 2, a systematic trend with D
- **Headline:** no
- **Evidence offered in the paper:** SM Note 5 only
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-3, P-20

### E-05
- **Text (verbatim):** "Fig. 3(b) shows typical nonlinear behaviors in the insulating state at B∥ > 4.6 T, similar to those in Fig. 3(a) under out-of-plane magnetic fields."
- **Location:** Sec. II.C, p.7; Fig. 3b
- **Type:** observation
- **Tier:** 1, a plotted trend
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b
- **Supplementary material:** not needed
- **Checklist items:** P-18

### E-06
- **Text (verbatim):** "FTS analysis reveals the identical quantum phase transition for both in-plane and out-of-plane magnetic fields, evidenced by the same critical resistance Rc and the same critical exponent zνB = 2.3 (Supplemental Material Note 7 [47])"
- **Location:** Sec. II.C, p.7
- **Type:** observation
- **Tier:** 3, equivalence of two transitions with different couplings
- **Headline:** yes
- **Evidence offered in the paper:** SM Note 7 only
- **Depends on:** C-07
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-3, P-20, P-24

### E-07
- **Text (verbatim):** "The identical scaling and nonlinear evolution indicate that both field directions flow to the same low-energy phase-fluctuation regime."
- **Location:** Sec. II.C, p.7
- **Type:** interpretation
- **Tier:** 3, equates orbital and Zeeman routes
- **Headline:** no
- **Evidence offered in the paper:** E-05, E-06
- **Depends on:** E-05, E-06
- **Supplementary material:** partly needed (SM Note 7); not available
- **Checklist items:** P-8, P-12, P-15

### E-08
- **Text (verbatim):** "for both the superconductor and the insulator subjected to sufficiently large DC currents, dV/dI is saturated at 0.62RQ, and it remains unchanged until reaching a critical temperature of ~6 K, above which it recovers a metallic behavior."
- **Location:** Sec. II.C, p.7; Fig. 3e
- **Type:** observation
- **Tier:** 2, a measured plateau
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c, 3d, 3e (I_dc = 200 nA)
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-5, P-28

### E-09
- **Text (verbatim):** "Both the superconductor and the bosonic insulator could be driven into the same critical quantum fluctuation regime dynamically under a large bias."
- **Location:** Abstract; Sec. II.C, p.7
- **Type:** interpretation
- **Tier:** 3, assigns a quantum critical regime to a large-bias state
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3e
- **Depends on:** E-08
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-12, P-13, P-28

### E-10
- **Text (verbatim):** "The convergence of the superconducting and insulating branches at large bias indicates that the two sides share the same paired microscopic degrees of freedom."
- **Location:** Sec. II.C, p.7
- **Type:** interpretation
- **Tier:** 2, an inference from convergence
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3e
- **Depends on:** E-09
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-28

## Group F: Microscopic model

### F-01
- **Text (verbatim):** "The simulation results are shown in Fig. 4(c), exhibiting a qualitative agreement with the experimental data."
- **Location:** Sec. II.D, p.8; Fig. 4b, 4c
- **Type:** comparison
- **Tier:** 2, model comparison within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b vs Fig. 4c
- **Supplementary material:** partly needed (fitting procedure); not available
- **Checklist items:** P-2, P-10, P-18, P-23

### F-02
- **Text (verbatim):** "Magnetic field therefore drives the SIT through two cooperative effects: it weakens the coherent inter-puddle coupling J_ij^coh and, at the same time, suppresses the Andreev dissipative protection G_A, thereby restoring E_C* and enhancing quantum phase fluctuations."
- **Location:** Sec. II.D, p.8; Sec. III, p.9; Fig. 4a
- **Type:** interpretation
- **Tier:** 3, a microscopic mechanism
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4; references [71], [72]; no measured or fitted G_A(B), E_C or J
- **References cited for it:** [44]-[46], [71], [72]
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-2, P-8, P-12

### F-03
- **Text (verbatim):** "In the high-field insulating regime, the spectra are well fitted by the insulating channel Ginc alone"
- **Location:** Sec. II.D, p.8
- **Type:** model
- **Tier:** 2, a fit result
- **Headline:** no
- **Evidence offered in the paper:** SM only; Fig. 4c shows a simulation, not a fit
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-2, P-3, P-10, P-21, P-23

### F-04
- **Text (verbatim):** "Thus, the system should not be viewed as a structurally granular film, but as an emergent moiré network of local paired puddles embedded in a conducting background."
- **Location:** Sec. II.D, p.8; Fig. 4a
- **Type:** interpretation
- **Tier:** 3, asserts an emergent real-space structure
- **Headline:** no
- **Evidence offered in the paper:** none beyond the model picture (no spatial or spectroscopic probe)
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-13

## Group G: Overall interpretation and significance

### G-01
- **Text (verbatim):** "we establish quantum phase fluctuations as the organizing principle linking superconductivity and Bose-insulating quantum criticality in a moiré flatband superconductor of alternating twisted trilayer graphene (ATTG)"
- **Location:** Abstract; Sec. II.C, p.7; Sec. III, p.9
- **Type:** interpretation
- **Tier:** 3, a unifying principle for a new platform
- **Headline:** yes
- **Evidence offered in the paper:** all of Figs. 1-4
- **Depends on:** B-03, C-05, D-09, E-09
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-8, P-12, P-13, P-14

### G-02
- **Text (verbatim):** "Our results establish moiré flatband as a clean platform for studying unconventional superconductivity and bosonic quantum criticality governed by quantum fluctuations."
- **Location:** Abstract; Introduction, p.2; Sec. III, p.9
- **Type:** significance
- **Tier:** 2, a statement of significance for the platform
- **Headline:** no
- **Evidence offered in the paper:** asserted; no measure of disorder, mobility or inhomogeneity is given
- **Depends on:** G-01
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-6

### G-03
- **Text (verbatim):** "Quantum fluctuations play a central role in superconductors by mediating the interactions that promote electron pairing and controlling the phase coherence required for macroscopic condensation."
- **Location:** Abstract
- **Type:** citation
- **Tier:** 1, a standard background statement
- **Headline:** no
- **Evidence offered in the paper:** references [1]-[6]
- **References cited for it:** [1], [2]
- **Supplementary material:** not needed
- **Checklist items:** none

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Quantum fluctuations play a central role…" | G-03 |
| Abstract 2: "Thus far, understanding the interplay…" (motivation, no testable claim) | G-03 (framing only) |
| Abstract 3: "Here, we establish quantum phase fluctuations…" | G-01 |
| Abstract 4: "Superconductivity is optimal near half-filling…" | A-06, B-01, B-02, B-03 |
| Abstract 5: "We observe compelling evidence of a bosonic…" | C-05, C-01, C-02, C-03, C-06, C-07, E-05, E-06 |
| Abstract 6: "Strikingly, the observed bosonic insulator shows…" | D-01, D-02, D-03, D-04, D-05, E-03, D-09 |
| Abstract 7: "Both the superconductor and the bosonic insulator…" | E-08, E-09, E-10 |
| Abstract 8: "Our results establish moiré flatband as a clean platform…" | G-02 |
| Sec. III 1: "In conclusion, our work identifies the importance…" | G-01 |
| Sec. III 2: "We extract Rc = 0.62RQ and zνB = 2.3…" | C-02, C-07, C-08 |
| Sec. III 3: "The near-linear R–lnT dependence, zero-bias anomaly…" | D-03, D-04, E-03, E-08, D-09 |
| Sec. III 4: "Microscopically, increasing magnetic field collapses…" | F-02 |
| Sec. III 5: "Above the critical field, local pairs survive…" | F-04, F-03, D-09 |
| Sec. III 6: "These results establish ATTG as a pristine platform…" | G-02 |

## Reading list for Phase 4

Every reference given high priority in Phase 1 ([34], [62], [68], [67], [71], [72], [64]), plus the main outside support for a headline or tier-3 claim or for a Major verdict: [69] (C-08), [63] (C-04), [40] (C-03), [36] (E-03), [33] (G-01 framing and the R_Q precedent), [54] (B-01), [53] (A-03). Each of [34], [62], [69], [36], [33], [54] and [53] could be reached only at the level of the abstract.
