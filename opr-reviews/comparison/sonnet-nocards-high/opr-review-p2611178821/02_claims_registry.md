# Phase 2: Claims registry

Claims are numbered by group. Quotes are verbatim from the paper (arXiv:2611.17882v1), trimmed with an ellipsis only where marked; the extraction has the abstract in full. The paper has no numbered equations or tables; figure panels are cited as in the paper.


## Group A: Device, superconducting state and phase diagram (Fig. 1a-e, Fig. 3a)

### A-01
- **Text (verbatim):** "It reveals a robust superconducting state with zero resistance between v = 2 and v = 3 at T = 60 mK and its transition to a resistive state with a peak at v = 2.5 at high temperatures T > 2 K."
- **Location:** Sec. II.A, p. 3; Fig. 1a
- **Type:** observation
- **Tier:** 1, A directly measured resistance curve; ordinary evidence suffices.
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1a (rho_xx vs nu, 7.5 K to 60 mK at D = -0.6 V/nm); Fig. 1d.
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-19

### A-02
- **Text (verbatim):** "The observed Tc agrees with the Berezinskii–Kosterlitz–Thouless (BKT) transition temperature [52,53] TBKT = 1.05 K in Fig. 1(e)"
- **Location:** Sec. II.A, pp. 3-4; Fig. 1e
- **Type:** observation
- **Tier:** 2, Identifying a BKT transition is a standard result that needs the V-I exponent jump or a Halperin-Nelson fit.
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1e (V-I curves 60 mK-6.5 K; inset log-log with V ~ I^3 guide at T_BKT = 1.05 K); Tc = 1.2 K at 20% of the normal-state resistance (Fig. 1b, 1d).
- **References cited for it:** [52], [53]
- **Supplementary material:** partly needed; not available (Note 1 gives the Tc extraction)
- **Checklist items:** P-2, P-3, P-9, P-11, P-18

### A-03
- **Text (verbatim):** "In the underdoped regime (v < 2), it shows a direct evolution from a metallic state with Fermi liquid behavior, ρxx ∝ T 2 at T > T*, to the onset of superconductivity when cooled down to T = T* (T*~ 0.35 K for v = 1.62)."
- **Location:** Sec. II.A, p. 3; Fig. 1b
- **Type:** observation
- **Tier:** 1, A fit of a resistance curve to a standard form.
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b: dashed line rho_xx = aT^2 + b on the nu = 1.62 curve.
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-11

### A-04
- **Text (verbatim):** "Superconductivity is optimal near half-filling of the moiré flatband"
- **Location:** Abstract; Sec. II.A, Intro p. 3
- **Type:** quantity
- **Tier:** 1, Location of the Tc maximum in filling is a direct read-out; the label 'half filling' needs the filling-factor convention.
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1d (Tc dome), Fig. 1a; 'v = 2.5' called half filling of the conduction flatband in Sec. II.A.
- **References cited for it:** [16], [48]
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-16

### A-05
- **Text (verbatim):** "Being a flatband system in the intermediate coupling regime with U/t ~1, where U and t denote the Coulomb interaction and kinetic energy, respectively, ATTG with a small twist angle could host a rich phase diagram"
- **Location:** Introduction, pp. 2-3
- **Type:** model
- **Tier:** 1, A parameter estimate that would normally be taken from the literature.
- **Headline:** no
- **Evidence offered in the paper:** Asserted without evidence.
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-5

### A-06
- **Text (verbatim):** "the displacement field hybridizes the two bands and leads to enhanced superconductivity at finite D."
- **Location:** Sec. II.A, p. 3; Fig. 1c
- **Type:** interpretation
- **Tier:** 1, Reported in earlier ATTG work.
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1c (rho_xx(nu, D) and Tc vs D at nu = 2.5); refs [48]-[51].
- **References cited for it:** [48]-[51]
- **Supplementary material:** not needed
- **Checklist items:** P-18

### A-07
- **Text (verbatim):** "At B = 0, it features a zero dV/dI at small current and a sharp dV/dI peak at a critical current Ic ~ 85 nA"
- **Location:** Sec. II.C, p. 6; Fig. 3a, 3d
- **Type:** quantity
- **Tier:** 1, A value read from a plotted curve.
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a (0 T curve), Fig. 3d, Fig. 4b.
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-17


## Group B: Temperature scales, resistance peak and the pairing interpretation (Fig. 1)

### B-01
- **Text (verbatim):** "The resistivity peak near ν = 2.5 can be attributed to symmetry breaking at half filling of the moiré conduction flatband [30], or equivalently to a metallic density wave commensurate with the moiré superlattice [54,55] that signals electronic reconstruction or competing correlated order [5]."
- **Location:** Sec. II.A, p. 4
- **Type:** interpretation
- **Tier:** 2, A new assignment of a transport feature to an ordered state, within established ideas about moiré graphene.
- **Headline:** no
- **Evidence offered in the paper:** Only the resistance bump of Fig. 1a, 1d; refs [30], [54], [55], [5].
- **References cited for it:** [30], [54], [55], [5]
- **Depends on:** A-01
- **Supplementary material:** partly needed (Note 2: D = 0 and a second device); not available
- **Checklist items:** P-8, P-12, P-13

### B-02
- **Text (verbatim):** "Similar resistance peaks also appear at D = 0 and in a separate device (Supplemental Material Note 2 [47])."
- **Location:** Sec. II.A, p. 4
- **Type:** observation
- **Tier:** 1, A repeat of a measured feature.
- **Headline:** no
- **Evidence offered in the paper:** Supplemental Material Note 2 only.
- **References cited for it:** [47]
- **Depends on:** A-01
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-20

### B-03
- **Text (verbatim):** "In the optimally doped regime (v ~ 2.5), it shows metallic behavior at T > T*~ 6 K and then a plateau or weak insulating behavior before entering the superconducting regime at T < Tc ~ 1.2 K."
- **Location:** Sec. II.A, p. 3; Fig. 1b, 1d
- **Type:** quantity
- **Tier:** 1, Description of a measured resistance curve.
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b (nu = 2.5 curve), Fig. 1d, Fig. 3e inset.
- **Supplementary material:** partly needed (T* extraction criterion in Note 1); not available
- **Checklist items:** P-3, P-9, P-11

### B-04
- **Text (verbatim):** "in which we observe distinct temperature scales for the pairing (~6 K) and the condensation (~1 K)."
- **Location:** Abstract; Sec. II.A p. 4; Sec. II.C p. 7
- **Type:** interpretation
- **Tier:** 3, Claims pair formation far above Tc, as in the cuprate pseudogap, which would change the picture of moiré superconductors.
- **Headline:** yes
- **Evidence offered in the paper:** T* in Fig. 1b, 1d; Fig. 3e inset; the analogy to the pseudogap [59]-[61]; the 6.8 kOhm saturation.
- **References cited for it:** [59], [60], [61], [2]
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-13

### B-05
- **Text (verbatim):** "This separation between T ∗ and Tc establishes the central phase-fluctuation premise of our study: the fragile low-energy degree of freedom is the global phase coherence of preformed pairs, rather than the local pairing amplitude itself."
- **Location:** Sec. II.A, p. 4
- **Type:** interpretation
- **Tier:** 3, Selects phase over amplitude fluctuations as the dominant mechanism, a strong statement about the superconducting state.
- **Headline:** no
- **Evidence offered in the paper:** The T*-Tc separation (Fig. 1d); Emery-Kivelson [2] is cited elsewhere for phase fluctuations.
- **References cited for it:** [2]
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12

### B-06
- **Text (verbatim):** "Such a scenario is further supported by the observation of a saturated sheet resistance of 6.8 kΩ at ν = 2.5 when superconductivity breaks down under finite magnetic fields [Fig.1(f)]. Strikingly, the saturated ρxx is close to RQ = h/4e2"
- **Location:** Sec. II.A, p. 4; Fig. 1f, 2b inset
- **Type:** quantity
- **Tier:** 1, A measured resistance compared with a constant.
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1f (2 T and 4 T curves peak at about 6.7 kOhm at nu = 2.5 against the h/4e^2 line); Fig. 2b inset (Rxx about 7 kOhm for |B| above 1 T).
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-5, P-17


## Group C: Field-driven transition: crossing, scaling, universality, in-plane field (Figs. 2, 3b)

### C-01
- **Text (verbatim):** "ρxx(B) curves intersect at one single point"
- **Location:** Sec. II.B, p. 5; Fig. 2b
- **Type:** observation
- **Tier:** 2, A crossing of isotherms is the standard first signature of a field-tuned transition, but must be shown cleanly.
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2b (isotherms 0.3-1.9 K, arrows at the crossing); Fig. 2a.
- **References cited for it:** [34], [68]
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-18, P-24

### C-02
- **Text (verbatim):** "a critical magnetic field Bc = 0.345 T and a critical resistance Rc = 3980 Ω that is insensitive to temperature changes"
- **Location:** Sec. II.B, p. 5; Fig. 2b
- **Type:** quantity
- **Tier:** 1, Two numbers read from a crossing.
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b arrows; Fig. 2c (Bc and Rc used in the collapse).
- **Depends on:** C-01
- **Supplementary material:** partly needed (fit details); not available
- **Checklist items:** P-3, P-16, P-17

### C-03
- **Text (verbatim):** "the critical sheet resistance is about 0.62RQ, of the order of the quantum resistance expected for a bosonic (dirtyboson) SIT [34,62]"
- **Location:** Sec. II.B, p. 5
- **Type:** comparison
- **Tier:** 2, A comparison with a theoretical benchmark.
- **Headline:** no
- **Evidence offered in the paper:** Rc = 3980 Ohm; h/4e^2.
- **References cited for it:** [34], [62]
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-25

### C-04
- **Text (verbatim):** "We observe compelling evidence of a bosonic superconducting quantum phase transition"
- **Location:** Abstract; Intro p. 3; Sec. II.B p. 5 ('To sum up...')
- **Type:** interpretation
- **Tier:** 3, Claims that Cooper pairs survive and localize in a moiré graphene insulator; a headline result that would change how field-driven transitions in these materials are read.
- **Headline:** yes
- **Evidence offered in the paper:** Rc = 0.62 RQ (Fig. 2b); zνB = 2.3 (Fig. 2c); R ~ ln T (Fig. 2a); Hall ~ 0 (Fig. 2b inset); zero-bias peak (Fig. 3); large-bias convergence (Fig. 3e).
- **References cited for it:** [34], [40], [62], [67], [68]
- **Depends on:** C-01, C-03, C-06, D-01, D-03, D-09
- **Supplementary material:** partly needed (Notes 3-7); not available
- **Checklist items:** P-6, P-8, P-12, P-13, P-24, P-25, P-26

### C-05
- **Text (verbatim):** "with a universal critical resistivity of Rc ≈ 0.62RQ"
- **Location:** Abstract; Sec. II.B p. 5; Sec. II.B p. 6
- **Type:** interpretation
- **Tier:** 3, Universality of a critical resistance is a strong statement that needs variation of the control parameters.
- **Headline:** yes
- **Evidence offered in the paper:** Rc in one measurement set (Fig. 2b); reproduction across contact pairs, a 1.26 deg sample, in-plane field and a doping-driven SIT only in Supplemental Material Notes 3, 4, 7.
- **References cited for it:** [40], [34]
- **Depends on:** C-02
- **Supplementary material:** partly needed (Notes 3, 4, 7); not available
- **Checklist items:** P-6, P-8, P-12, P-25

### C-06
- **Text (verbatim):** "All the data are collapsed into two distinct branches, one for B > Bc and the other B < Bc, thereby capturing the key evidence of QPT."
- **Location:** Sec. II.B, p. 5; Fig. 2c
- **Type:** observation
- **Tier:** 2, A scaling collapse is a standard test; needs the fit window and exponent uncertainty.
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2c: rho_xx/Rc against |B - Bc|/T^(1/zνB), 0.3-1.1 K, zνB = 2.3.
- **References cited for it:** [34], [62], [68]
- **Depends on:** C-01, C-02
- **Supplementary material:** not needed for the collapse; fit details in Note 3 are not available
- **Checklist items:** P-2, P-3, P-10, P-11, P-21, P-24

### C-07
- **Text (verbatim):** "finite-temperature scaling (FTS) gives a critical exponent 𝑧𝜈𝐵 = 2.3, in line with the 2D quantum percolation model"
- **Location:** Introduction, p. 3; Sec. II.B p. 5
- **Type:** comparison
- **Tier:** 2, Comparison of a fitted exponent with a theoretical value.
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c; [68], [69].
- **References cited for it:** [68], [69]
- **Depends on:** C-06
- **Supplementary material:** not needed
- **Checklist items:** P-24

### C-08
- **Text (verbatim):** "𝑧𝜈𝐵 ≃ 2.3 reflects a quantum-percolative collapse of the phase-coherent Cooper-pair transport network, where strong phase quantum fluctuations lead to localized bosons without global phase coherence [68,69]."
- **Location:** Sec. II.B, pp. 5-6; Sec. II.D p. 8
- **Type:** interpretation
- **Tier:** 3, Reads a single exponent as proof of a microscopic mechanism.
- **Headline:** no
- **Evidence offered in the paper:** zνB = 2.3 (Fig. 2c); refs [68], [69].
- **References cited for it:** [68], [69]
- **Depends on:** C-06, C-07
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-24

### C-09
- **Text (verbatim):** "We reproduce the SIT scaling behavior with the same critical exponents across different contact pairs in the same sample, as well as in a separate sample with a twist angle of 1.26°"
- **Location:** Sec. II.B, p. 6
- **Type:** observation
- **Tier:** 2, Replication of a scaling result.
- **Headline:** no
- **Evidence offered in the paper:** Supplemental Material Note 3 only.
- **References cited for it:** [47]
- **Depends on:** C-06
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-20

### C-10
- **Text (verbatim):** "FTS of dopingdriven SIT yields a critical exponent product 𝑧𝜈𝐵 = 1.5 and a critical resistivity of Rc ≈ 0.62 RQ."
- **Location:** Sec. II.B, p. 6
- **Type:** observation
- **Tier:** 2, A second scaling result.
- **Headline:** no
- **Evidence offered in the paper:** Supplemental Material Note 4 only.
- **References cited for it:** [47]
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-20

### C-11
- **Text (verbatim):** "The exponent product, which differs from 2.3 in the magnetic field-driven SIT, points to a distinct microscopic mechanism for doping-driven SIT, whereas the identical critical resistivity may signal the universality of the fluctuation-dominated QPT in this system."
- **Location:** Sec. II.B, p. 6
- **Type:** interpretation
- **Tier:** 2, Mechanism inferred from exponent values.
- **Headline:** no
- **Evidence offered in the paper:** zνB = 1.5 versus 2.3 and Rc about 0.62 RQ for both (Note 4).
- **Depends on:** C-10, C-06
- **Supplementary material:** partly needed (Note 4); not available
- **Checklist items:** P-8, P-24

### C-12
- **Text (verbatim):** "Fig. 3(b) shows typical nonlinear behaviors in the insulating state at B∥ > 4.6 T, similar to those in Fig. 3(a) under out-of-plane magnetic fields."
- **Location:** Sec. II.C, p. 7; Fig. 3b
- **Type:** observation
- **Tier:** 2, Reports a field-direction-independent transition feature.
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3b (dV/dI vs Idc, B-parallel 0-7 T at 60 mK) against Fig. 3a.
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-19

### C-13
- **Text (verbatim):** "FTS analysis reveals the identical quantum phase transition for both in-plane and out-of-plane magnetic fields, evidenced by the same critical resistance Rc and the same critical exponent 𝑧𝜈𝐵 = 2.3 (Supplemental Material Note 7 [47])"
- **Location:** Sec. II.C, p. 7
- **Type:** observation
- **Tier:** 2, A second scaling analysis for a different field direction.
- **Headline:** yes
- **Evidence offered in the paper:** Supplemental Material Note 7 only.
- **References cited for it:** [47]
- **Depends on:** C-06
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-2, P-20

### C-14
- **Text (verbatim):** "The identical scaling and nonlinear evolution indicate that both field directions flow to the same low-energy phasefluctuation regime."
- **Location:** Sec. II.C, p. 7
- **Type:** interpretation
- **Tier:** 3, Claims a common low-energy fixed point for orbital and Zeeman coupling.
- **Headline:** no
- **Evidence offered in the paper:** Note 7 (scaling) and Fig. 3b.
- **Depends on:** C-13
- **Supplementary material:** partly needed (Note 7); not available
- **Checklist items:** P-8, P-12


## Group D: The insulating state: Hall, logarithm, zero-bias anomaly, quantization (Figs. 2, 3)

### D-01
- **Text (verbatim):** "the Hall resistance is around zero during the magnetic field-induced phase transition [inset of Fig. 2(b)]"
- **Location:** Sec. II.B, p. 5; Fig. 2b inset
- **Type:** observation
- **Tier:** 2, A measured transverse resistance.
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2b inset (Rxx and Rxy vs B_perp at 60 mK).
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-5, P-9

### D-02
- **Text (verbatim):** "which further supports the scenario of localized bosons"
- **Location:** Sec. II.B, p. 5
- **Type:** interpretation
- **Tier:** 2, Reads a vanishing Hall signal as evidence for localized pairs.
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b inset only.
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12

### D-03
- **Text (verbatim):** "the resistivity at zero bias follows a logarithmic decay with temperature, i.e., ρxx ∝ -lnT [inset of Fig. 2(a)], unlike the thermally activated behavior [65]"
- **Location:** Sec. II.B, p. 5; Fig. 2a inset, Fig. 3e
- **Type:** observation
- **Tier:** 2, A functional form fitted to a resistance curve.
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2a inset (semi-log, B_perp from 0.6 to 1 T); Fig. 3e (green points with dashed line).
- **References cited for it:** [65]
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-11, P-21, P-26

### D-04
- **Text (verbatim):** "the persistence of logarithmic dependence at B⊥ = 1 T therefore rules out WL as the origin of the insulating state"
- **Location:** Sec. II.B, p. 5
- **Type:** interpretation
- **Tier:** 2, Excludes one ordinary alternative to the central interpretation.
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a (R ~ ln T up to 1 T); [66].
- **References cited for it:** [66]
- **Depends on:** D-03
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-26

### D-05
- **Text (verbatim):** "phase fluctuations can logarithmically renormalize the inter-puddle tunneling conductance [67], which appears as an approximately logarithmic increase of resistance over a finite temperature window"
- **Location:** Sec. II.B, p. 5
- **Type:** citation
- **Tier:** 2, Imports a mechanism from a cited theory to explain the logarithm.
- **Headline:** no
- **Evidence offered in the paper:** Ref. [67] only.
- **References cited for it:** [67]
- **Supplementary material:** not needed
- **Checklist items:** P-26, P-28

### D-06
- **Text (verbatim):** "the logarithmic dependence can persist up to T = T∆ ~ 6 K, above which metallic behavior is observed, which matches well with T* ~6 K under zero magnetic fields, indicative of the same origin"
- **Location:** Sec. II.B, p. 5; Fig. 3e
- **Type:** observation
- **Tier:** 2, A temperature coincidence offered as evidence of a shared origin.
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3e and its inset; Fig. 1b.
- **Depends on:** D-03, B-03
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-11

### D-07
- **Text (verbatim):** "the zero-bias resistivity of the insulator is saturated at around 6.8 kΩ, close to the quantum resistance for bosons RQ = h/4e2"
- **Location:** Sec. II.C, p. 6; Fig. 2a, 3e
- **Type:** quantity
- **Tier:** 1, A measured value compared with a constant.
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a inset (flattening at 0.1-0.3 K); Fig. 3e (1.65-1.72 Rc at 0.06-0.3 K); Supplemental Material Note 6.
- **Supplementary material:** partly needed (Note 6); not available
- **Checklist items:** P-3, P-17

### D-08
- **Text (verbatim):** "the observed bosonic insulator shows a nearly quantized resistivity of RQ that saturates at low temperatures and high magnetic fields"
- **Location:** Abstract; Sec. II.A, II.C
- **Type:** interpretation
- **Tier:** 3, Presents a quantized insulator resistance as a signature of a bosonic insulator.
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1f; Fig. 2a, 2b inset; Fig. 3e.
- **References cited for it:** [34], [67]
- **Depends on:** D-07, B-06, C-04
- **Supplementary material:** partly needed (Note 6); not available
- **Checklist items:** P-3, P-8, P-12, P-17

### D-09
- **Text (verbatim):** "The emergence of a narrow zero-bias resistivity peak for 𝐵 > 𝐵𝑐"
- **Location:** Sec. II.C, p. 6; Fig. 3a, 3c
- **Type:** observation
- **Tier:** 1, A measured feature in dV/dI.
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3a (B_perp 0.6-1 T), Fig. 3c (1 T, 60 mK-6 K).
- **Supplementary material:** not needed
- **Checklist items:** P-18

### D-10
- **Text (verbatim):** "this feature is naturally interpreted as a zero-bias anomaly (ZBA) produced by phase fluctuations in a phase-disordered localized-pair state [67]"
- **Location:** Sec. II.C, p. 6; Sec. II.D p. 9
- **Type:** interpretation
- **Tier:** 2, Assigns the zero-bias peak to a specific mechanism.
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a, 3c; Fig. 4b-c (model); [67].
- **References cited for it:** [67]
- **Depends on:** D-09, D-05
- **Supplementary material:** partly needed (fitting details); not available
- **Checklist items:** P-8, P-26, P-27, P-28

### D-11
- **Text (verbatim):** "the zero-bias anomaly is strongest near the displacement field with the highest Tc and Ic and the shortest coherence length ξ (Supplemental Material Note 5 [47])"
- **Location:** Sec. II.C, p. 6
- **Type:** observation
- **Tier:** 2, A correlation across displacement field.
- **Headline:** no
- **Evidence offered in the paper:** Supplemental Material Note 5 only.
- **References cited for it:** [47]
- **Depends on:** D-09
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-20

### D-12
- **Text (verbatim):** "The lowtemperature saturation of the zero-bias resistivity, as shown in Supplemental Material Note 6 [47], indicates that the insulating branch remains close to a quantum-critical localized-pair regime with finite inter-puddle tunneling"
- **Location:** Sec. II.C, p. 6
- **Type:** interpretation
- **Tier:** 2, Assigns a low-temperature plateau to a quantum-critical regime.
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a inset, Fig. 3e; Note 6.
- **References cited for it:** [47]
- **Depends on:** D-07
- **Supplementary material:** partly needed (Note 6); not available
- **Checklist items:** P-8, P-12


## Group E: Large-bias convergence (Fig. 3e)

### E-01
- **Text (verbatim):** "for both the superconductor and the insulator subjected to sufficiently large DC currents, dV/dI is saturated at 0.62RQ, and it remains unchanged until reaching a critical temperature of ~6 K, above which it recovers a metallic behavior"
- **Location:** Sec. II.C, p. 7; Fig. 3e
- **Type:** observation
- **Tier:** 2, A measured high-bias resistance common to two states.
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a-e (Idc = 200 nA points, red and purple triangles).
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-19

### E-02
- **Text (verbatim):** "Both the superconductor and the bosonic insulator could be driven into the same critical quantum fluctuation regime dynamically under a large bias."
- **Location:** Abstract; Sec. II.C p. 7
- **Type:** interpretation
- **Tier:** 3, Claims a bias-induced common quantum-critical state.
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3e (200 nA points) and Fig. 3a-d.
- **Depends on:** E-01, C-04
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-13, P-27

### E-03
- **Text (verbatim):** "The convergence of the superconducting and insulating branches at large bias indicates that the two sides share the same paired microscopic degrees of freedom."
- **Location:** Sec. II.C, p. 7
- **Type:** interpretation
- **Tier:** 3, Infers shared Cooper-pair degrees of freedom from equal resistance.
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3e.
- **Depends on:** E-01, E-02
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12


## Group F: Microscopic model (Fig. 4)

### F-01
- **Text (verbatim):** "the system should not be viewed as a structurally granular film, but as an emergent moiré network of local paired puddles embedded in a conducting background"
- **Location:** Sec. II.D, p. 8; Fig. 4a
- **Type:** model
- **Tier:** 2, Assumes a spatial structure of paired regions in a flatband superconductor.
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a (schematic); no spatial measurement.
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-28

### F-02
- **Text (verbatim):** "In the Larkin-Feigel’man picture [71], this dissipative protection renormalizes the bare charging energy into an effective value"
- **Location:** Sec. II.D, p. 8; Fig. 4a caption
- **Type:** citation
- **Tier:** 2, A theoretical result imported from the literature.
- **Headline:** no
- **Evidence offered in the paper:** Refs [71], [72] (cited); Fig. 4a caption formula E_C* = E_C exp(-pi G_A/4).
- **References cited for it:** [71], [72]
- **Supplementary material:** not needed
- **Checklist items:** P-28

### F-03
- **Text (verbatim):** "Microscopically, increasing magnetic field collapses a coherent Josephson network by weakening inter-puddle coherence and Andreev dissipation, thereby restoring the effective charging energy and enhancing quantum phase fluctuations."
- **Location:** Sec. II.D, p. 8; Conclusions p. 9
- **Type:** interpretation
- **Tier:** 2, A mechanism for the field-driven transition.
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b-c; Supplemental Material fits.
- **References cited for it:** [71], [72]
- **Depends on:** F-01, F-02
- **Supplementary material:** partly needed (fit procedure); not available
- **Checklist items:** P-8, P-21, P-28

### F-04
- **Text (verbatim):** "The simulation results are shown in Fig. 4(c), exhibiting a qualitative agreement with the experimental data."
- **Location:** Sec. II.D, p. 8; Fig. 4b-c
- **Type:** comparison
- **Tier:** 1, A modest comparison of curve shapes.
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b (experiment, 0.2-1 T), Fig. 4c (theory vs energy).
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-21, P-23

### F-05
- **Text (verbatim):** "the increase of the zero-bias anomaly strength coefficient 𝐶 ∗ (defined in Supplemental Material [47]) with magnetic field shows that phase fluctuations and the ZBA become stronger as the system moves deeper into the localized-pair regime"
- **Location:** Sec. II.D, p. 8
- **Type:** model
- **Tier:** 2, A fitted coefficient interpreted physically.
- **Headline:** no
- **Evidence offered in the paper:** Supplemental Material fits only.
- **References cited for it:** [47]
- **Depends on:** F-01
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-2, P-20

### F-06
- **Text (verbatim):** "The nonlinear response, together with the twoprocess analysis, provides powerful evidence for phase fluctuation-driven SIT in ATTG system."
- **Location:** Sec. II.D, p. 9
- **Type:** interpretation
- **Tier:** 3, Claims the model comparison is strong evidence for the mechanism.
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3, Fig. 4b-c.
- **Depends on:** F-01, F-04
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-8, P-12, P-21


## Group G: Overall interpretation, novelty, significance and availability

### G-01
- **Text (verbatim):** "Here, we establish quantum phase fluctuations as the organizing principle linking superconductivity and Bose-insulating quantum criticality in a moiré flatband superconductor of alternating twisted trilayer graphene (ATTG)."
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 3, Claims a unifying principle for a superconductor and an insulator in a new material class.
- **Headline:** yes
- **Evidence offered in the paper:** The whole paper: Figs. 1-4.
- **References cited for it:** [2], [34], [67], [71], [72]
- **Depends on:** B-04, B-05, C-04, C-05, D-08, E-02
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-8, P-12, P-13, P-14

### G-02
- **Text (verbatim):** "Our results establish moiré flatband as a clean platform for studying unconventional superconductivity and bosonic quantum criticality governed by quantum fluctuations."
- **Location:** Abstract; Conclusions p. 9
- **Type:** significance
- **Tier:** 2, A significance claim on platform quality.
- **Headline:** no
- **Evidence offered in the paper:** No disorder measurement; 'pristine' and 'clean' asserted (Introduction, Conclusions).
- **Depends on:** C-04
- **Supplementary material:** partly needed (Note 1 sample information); not available
- **Checklist items:** P-5, P-8, P-14

### G-03
- **Text (verbatim):** "Note that SITs were reported in graphene-based moiré superlattices [63,64]; however, the transitions are either obscured by the strong Mott-like gap at half filling or strongly influenced by the fermionic conduction, leaving the bosonic SIT unexplored."
- **Location:** Sec. II.B, p. 5
- **Type:** comparison
- **Tier:** 2, Positions the work against prior reports.
- **Headline:** no
- **Evidence offered in the paper:** Refs [63], [64].
- **References cited for it:** [63], [64]
- **Supplementary material:** not needed
- **Checklist items:** P-14

### G-04
- **Text (verbatim):** "The near-linear 𝑅 –ln𝑇 dependence, zero-bias anomaly, suppressed Hall response, and large-bias convergence of the superconducting and insulating branches are consistently explained by a localizedpair Bose-insulating transport regime."
- **Location:** Conclusions, p. 9
- **Type:** interpretation
- **Tier:** 3, Claims that one regime explains four distinct features.
- **Headline:** no
- **Evidence offered in the paper:** Figs. 2a, 2b inset, 3, 4.
- **Depends on:** D-02, D-03, D-10, E-02
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-8, P-12, P-13

### G-05
- **Text (verbatim):** "The data that support the findings of this study are openly available."
- **Location:** Data Availability Statement, p. 9
- **Type:** method
- **Tier:** 1, A statement about data availability.
- **Headline:** no
- **Evidence offered in the paper:** Asserted without evidence: no repository, identifier or URL; Supplemental Material is '[URL will be inserted by publisher]'.
- **References cited for it:** [47]
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-2

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Quantum fluctuations play a central role in superconductors by..." | none: background statement of established physics, not tested by the paper |
| Abstract 2: "Thus far, understanding the interplay between quantum fluctuations..." | none: motivation |
| Abstract 3: "Here, we establish quantum phase fluctuations as the organizing principle..." | G-01 |
| Abstract 4: "Superconductivity is optimal near half-filling of the moiré flatband and gives way to a density-wave-like resistance peak..." | A-01, A-04, B-01, B-03, B-04 |
| Abstract 5: "We observe compelling evidence of a bosonic superconducting quantum phase transition, driven by both out-of-plane and in-plane magnetic fields..." | C-01, C-02, C-03, C-04, C-05, C-06, C-07, C-12, C-13 |
| Abstract 6: "Strikingly, the observed bosonic insulator shows a nearly quantized resistivity of RQ..." | D-01, D-03, D-07, D-08, D-09 |
| Abstract 7: "Both the superconductor and the bosonic insulator could be driven into the same critical quantum fluctuation regime..." | E-01, E-02 |
| Abstract 8: "Our results establish moiré flatband as a clean platform..." | G-02 |
| Conclusions 1: "In conclusion, our work identifies the importance of quantum fluctuations..." | G-01 |
| Conclusions 2: "We extract Rc = 0.62RQ and zνB = 2.3 from finite-temperature scaling, supporting a quantumpercolative collapse..." | C-02, C-03, C-06, C-08 |
| Conclusions 3: "The near-linear R–lnT dependence, zero-bias anomaly, suppressed Hall response..." | D-01, D-03, D-09, E-01, G-04 |
| Conclusions 4: "Microscopically, increasing magnetic field collapses a coherent Josephson network..." | F-01, F-02, F-03 |
| Conclusions 5: "Above the critical field, local pairs survive but lose global coherence..." | D-05, D-10, F-01 |
| Conclusions 6: "These results establish ATTG as a pristine platform for realizing bosonic quantum criticality..." | C-04, G-02 |

Claims taken from other parts of the paper and not in the abstract or conclusions: A-02, A-03, A-05, A-06, A-07, B-02, B-05, B-06, C-09 to C-11, C-14, D-02, D-04, D-06, D-11, D-12, E-03, F-04 to F-06, G-03, G-05.

## Reading list for Phase 4

High priority from Phase 1, or the main outside support for a headline or tier-3 claim:

- [64] Mahapatra et al. (C-04, C-05, D-10, E-02, G-01, G-03).
- [67] Efetov and Tschersich (D-05, D-10, C-04).
- [68] Steiner, Breznay, Kapitulnik (C-04, C-05, C-06, C-07, C-08).
- [72] Feigel'man and Larkin and [71] Feigel'man, Larkin, Skvortsov (F-01, F-02, F-03).
- [34] Fisher, Weichman, Grinstein, Fisher (C-03, C-04; paywalled, expected metadata only).
- [69] Lee, Wang, Kivelson (C-08; paywalled, expected metadata only).
- Added after Phase 3 reading: [16] Hao et al. and [48] Khalaf et al. (A-04; band-structure basis), [63] Cao et al. (G-03).

Not on the list: [2] (Emery-Kivelson), [52], [53], [54], [55], [30], [59]-[61], [65], [66] and the background references. Their records match; none was opened, so statements that lean on them are marked unverified or are judged from the paper's own data.

## Registry changes made in Phase 3

None: no claim was split or merged.
