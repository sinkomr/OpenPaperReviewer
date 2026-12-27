# Phase 2: Claims registry

Claim texts are verbatim from the paper (page numbers are PDF pages). Headline claims are those the title and abstract depend on.

## Group A: Samples, structure and Tc

### A-01
- **Text (verbatim):** "Only the 122 and 90 Å films become superconducting above 1.9 K, the lowest temperature of our measurements."
- **Location:** Sec. II, p. 2; Table I
- **Type:** observation
- **Tier:** 1, routine statement of what was measured
- **Headline:** no
- **Evidence offered in the paper:** Table I (Tc < 1.9 K for 49, 58, 75 Å); Fig. 1b
- **Supplementary material:** not needed

### A-02
- **Text (verbatim):** "The measured Tc lies 41% (122 Å) and 61% (90 Å) below the bulk value of 5.4 K [50]."
- **Location:** Sec. IV, p. 7; Table I
- **Type:** quantity
- **Tier:** 1, routine value from a standard fit
- **Headline:** no
- **Evidence offered in the paper:** Table I Tc = 3.189(3) and 2.125(1) K; S3
- **References cited for it:** [50]
- **Supplementary material:** partly needed, available

### A-03
- **Text (verbatim):** "The 122 Å film has this value within 0.002 Å [Table I and Fig. 1(b)], whereas the measured c of the 90 Å film exceeds it by 0.021 Å, and that of the thinner films by up to 0.124 Å."
- **Location:** Sec. IV, p. 7; Table I; Fig. 1b; Abstract (last sentence)
- **Type:** observation
- **Tier:** 2, a new structural result within a standard framework
- **Headline:** yes
- **Evidence offered in the paper:** Table I (c values, no uncertainty); the underlying XRD data are in Ref. [1]
- **References cited for it:** [1], [51]
- **Depends on:** A-04
- **Supplementary material:** partly needed (S8 available; Ref. [1] not available)
- **Checklist items:** P-3, P-5, P-28

### A-04
- **Text (verbatim):** "For a film that is fully strained to the substrate and deforms elastically, we calculate from the elastic constants of V [51] an out-of-plane lattice parameter c = 3.078 Å [29]."
- **Location:** Sec. IV, p. 7; S8, Eq. (S4)
- **Type:** model
- **Tier:** 1, standard elasticity calculation
- **Headline:** no
- **Evidence offered in the paper:** Eq. (S4) with C11 = 231.0 GPa, C12 = 120.2 GPa
- **References cited for it:** [51], [55]
- **Supplementary material:** needed, available
- **Checklist items:** P-17, P-28

### A-05
- **Text (verbatim):** "...the Laue oscillations of the V(002) reflection, clear up to 122 Å and absent at 197 Å and above, are evidence of coherent growth below a critical thickness of 122–197 Å [1]."
- **Location:** Sec. IV, p. 7
- **Type:** citation
- **Tier:** 2, structural inference taken from an inaccessible source
- **Headline:** no
- **Evidence offered in the paper:** Ref. [1] only; "The in-plane lattice parameter was not measured"
- **References cited for it:** [1]
- **Depends on:** A-03
- **Supplementary material:** fully needed (Ref. [1]), not available
- **Checklist items:** P-1, P-28

## Group B: Upper critical field and normal-state parameters

### B-01
- **Text (verbatim):** "The two films have nearly the same extrapolated resistive upper critical field but exhibit a different response."
- **Location:** Abstract; Table II; Sec. III A
- **Type:** quantity
- **Tier:** 2, rests on extrapolation to T = 0 of a model-dependent fit
- **Headline:** yes
- **Evidence offered in the paper:** Table II (μ0H50(0) linear 0.655(2) and 0.666(5) T; WHH 0.489(4) and 0.470(4) T; ξ(0) ≈ 22 nm); Fig. 2
- **References cited for it:** [28]
- **Supplementary material:** partly needed, available (S3)
- **Checklist items:** P-3, P-11, P-24

### B-02
- **Text (verbatim):** "The 122 Å data follow the linear GL form down to t = T/Tc = 0.6."
- **Location:** Sec. III A, p. 3; Fig. 2c
- **Type:** observation
- **Tier:** 1, routine observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c; S3 (WHH 7.5% lower at t = 0.6; RMS 2.4–3.6 times larger)
- **References cited for it:** [28]
- **Supplementary material:** partly needed, available
- **Checklist items:** P-24

### B-03
- **Text (verbatim):** "...we use the dirty-limit relation between the slope and an effective electron diffusion constant D of the bilayer [28, 34], ... from which we obtain the values of D in Table II."
- **Location:** Sec. III A, p. 3; Eq. (2); Table II
- **Type:** quantity
- **Tier:** 1, standard relation
- **Headline:** no
- **Evidence offered in the paper:** Eq. (2); D = 5.34(2) and 3.50(3) cm²/s
- **References cited for it:** [28], [34]
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-17

### B-04
- **Text (verbatim):** "Because the Pd cap conducts in parallel, ρ = R□ dV, 3.8 and 9.0 µΩ cm for the 122 and 90 Å films, is a lower bound for the resistivity of the V layer [29, 30]."
- **Location:** Sec. III A, p. 3; S1, S2
- **Type:** quantity
- **Tier:** 1, follows from parallel conduction
- **Headline:** no
- **Evidence offered in the paper:** R□ of Table II; S2
- **References cited for it:** [29], [30]
- **Supplementary material:** partly needed, available
- **Checklist items:** P-5, P-17

### B-05
- **Text (verbatim):** "If the coherence length normal to the film is comparable, as expected for cubic V, the vortices are straight across the thickness, and the fluctuations near Tc are two-dimensional (2D) (Sec. III D)."
- **Location:** Sec. III A, p. 3
- **Type:** interpretation
- **Tier:** 1, routine consequence of d_V < ξ
- **Headline:** no
- **Evidence offered in the paper:** ξ(0) ≈ 22 nm against d_V = 12.2 and 9.0 nm
- **Depends on:** B-01
- **Supplementary material:** not needed

## Group C: Field-induced shift and broadening

### C-01
- **Text (verbatim):** "In the thicker film, the field mainly shifts the transition to lower temperatures, and after correction for this shift the low-resistance parts of the curves approximately coincide."
- **Location:** Abstract; Sec. III B; Fig. 3a,c
- **Type:** observation
- **Tier:** 2, central result of a new analysis
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3a and 3c; S4
- **Depends on:** B-01
- **Supplementary material:** partly needed, available (S4)
- **Checklist items:** P-9, P-11, P-19, P-23

### C-02
- **Text (verbatim):** "Up to 0.27 T their width increases by about 20 mK or less."
- **Location:** Sec. III B, p. 3; Fig. 3c; S4
- **Type:** quantity
- **Tier:** 2, a resolution-limited number
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c; S4 (widths 81–97 mK with linear and 65–83 mK with ln R interpolation)
- **Supplementary material:** partly needed, available
- **Checklist items:** P-11, P-21

### C-03
- **Text (verbatim):** "The upper half of the transition widens from 29 to 223 mK with increasing field, as expected for flux flow [23]."
- **Location:** Sec. III B, p. 4; Fig. 3c
- **Type:** interpretation
- **Tier:** 1, qualitative attribution
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c
- **References cited for it:** [23]
- **Supplementary material:** not needed
- **Checklist items:** P-8

### C-04
- **Text (verbatim):** "The lower half, in contrast, widens from 27 to 109 mK as µ0H50 increases from 0.01 to 0.07 T. ... The lower half of this transition cannot be described by a common shift of Tc."
- **Location:** Sec. III B, p. 4; Fig. 3b,c; Fig. 2b
- **Type:** observation
- **Tier:** 2, central result
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3b,c; Fig. 2b (1% line slope 0.19 T/K against S = 0.313 T/K)
- **Depends on:** B-01
- **Supplementary material:** partly needed, available (S4)
- **Checklist items:** P-9, P-11, P-23

### C-05
- **Text (verbatim):** "The field affects the two films differently, although they have nearly the same µ0H50(0) and ξ(0) (Table II)."
- **Location:** Sec. III B, p. 4
- **Type:** comparison
- **Tier:** 2, comparison of single films
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3c; Table II
- **Depends on:** B-01, C-01, C-04
- **Supplementary material:** partly needed, available
- **Checklist items:** P-6, P-20

### C-06
- **Text (verbatim):** "No such correlation is found in the 122 Å film, but one cannot be excluded in the 90 Å film [29]."
- **Location:** Sec. III B, p. 4; S4
- **Type:** interpretation
- **Tier:** 2, an alternative explanation for C-04
- **Headline:** no
- **Evidence offered in the paper:** S4 (g = 0.009 ± 0.010 and 0.045 ± 0.006 T/K² for the 122 Å film)
- **References cited for it:** [29], [35]
- **Depends on:** C-01
- **Supplementary material:** needed, available
- **Checklist items:** P-26

## Group D: Arrhenius analysis and vortex motion

### D-01
- **Text (verbatim):** "In Fig. 4(a), ln R is approximately linear in 1/T."
- **Location:** Sec. III C, p. 5; Fig. 4a; Abstract ("approximately Arrhenius")
- **Type:** observation
- **Tier:** 2, a shape of a curve over 0.7–1.9 decades
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4a (3–6 points per field)
- **Depends on:** C-04
- **Supplementary material:** partly needed, available (S5)
- **Checklist items:** P-23, P-26

### D-02
- **Text (verbatim):** "U0/kB decreases from 319 K at 5 mT to 140 K at 45 mT [Fig. 4(b)]. ... Between 10 and 45 mT, the apparent activation energy obtained from Eq. (5) decreases by 9%, while the measured U0 decreases by 41% [Fig. 4(b)]."
- **Location:** Sec. III C, p. 5; Fig. 4b; S5
- **Type:** quantity
- **Tier:** 2, quantity from a model-dependent fit
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4; S5 (window dependence ≤ 3%)
- **Depends on:** D-01
- **Supplementary material:** partly needed, available
- **Checklist items:** P-3, P-11, P-25

### D-03
- **Text (verbatim):** "In the thinner film, the field also broadens the low-resistance tail, which is approximately Arrhenius, consistent with thermally activated vortex motion."
- **Location:** Abstract; Sec. III C; Sec. V
- **Type:** interpretation
- **Tier:** 2, a mechanism within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4; Eq. (4); S5
- **References cited for it:** [21], [22], [38]
- **Depends on:** C-04, D-01, D-02
- **Supplementary material:** partly needed, available
- **Checklist items:** P-8, P-25, P-26

### D-04
- **Text (verbatim):** "Because the vortex spacing, a0 ≈ (Φ0/B)1/2 = 0.64–0.20 µm between 5 and 50 mT, is much smaller than the Pearl length of about 10 µm [39], the vortices are expected to form a 2D lattice [Fig. 1(c)]."
- **Location:** Sec. III C, p. 5; S5
- **Type:** model
- **Tier:** 1, standard estimate
- **Headline:** no
- **Evidence offered in the paper:** Pearl length from the dirty-limit λ and the lower-bound resistivity (S5)
- **References cited for it:** [39], [40]
- **Depends on:** B-04
- **Supplementary material:** partly needed, available
- **Checklist items:** P-17

### D-05
- **Text (verbatim):** "For the 90 Å film, the estimated barrier, 70–200 K, is of the same order as the measured U0/kB = 140–320 K [29]."
- **Location:** Sec. III C, p. 5; S5
- **Type:** comparison
- **Tier:** 2, supports the vortex interpretation quantitatively
- **Headline:** no
- **Evidence offered in the paper:** S5 (ε0d/16π with a numerical prefactor "of the order of")
- **References cited for it:** [40], [41], [42]
- **Depends on:** D-02, D-04
- **Supplementary material:** needed, available
- **Checklist items:** P-4, P-17, P-25

### D-06
- **Text (verbatim):** "The data are described equally well by a power law, U0 ∝ H−α with α ≈ 0.37. Each Arrhenius fit is based on 3–6 temperatures, and the fields cover less than one decade, so the logarithmic form is not established by these data alone."
- **Location:** S5, p. 12 (main text Fig. 4b fits U0 = U* ln(H0/H))
- **Type:** model
- **Tier:** 1, fit form
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b; S5 (U*/kB = 78 K, μ0H0 = 0.23 T)
- **Depends on:** D-02
- **Supplementary material:** needed, available
- **Checklist items:** P-11, P-21

### D-07
- **Text (verbatim):** "In zero field, the response of the 90 Å film at this current is nonlinear in the lower part of the transition, V ∝ I a with a up to 2, and linear above 2.2 K (Fig. 5) [29]."
- **Location:** Sec. III C, p. 5; Fig. 5; S5
- **Type:** observation
- **Tier:** 1, direct measurement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5b (a = 1.98 from the 0.1 and 1 mA points only)
- **Supplementary material:** partly needed, available
- **Checklist items:** P-23, P-25

### D-08
- **Text (verbatim):** "Because of the 3 times higher sheet resistance and the lower Tc of this film, its estimated vortex-lattice energy is at least 4 times smaller."
- **Location:** Sec. V, pp. 7–8; Sec. III C; S2, S5; Abstract ("hence a softer vortex lattice")
- **Type:** comparison
- **Tier:** 2, estimate from scaling
- **Headline:** yes
- **Evidence offered in the paper:** S2 (ratio of ε0d ∝ Tc/R from 4.9 to 11, or 4.3 to 6.0 with diagonal rows)
- **References cited for it:** [40]
- **Depends on:** D-04, B-04
- **Supplementary material:** needed, available
- **Checklist items:** P-4, P-17

### D-09
- **Text (verbatim):** "...the 122 Å film has an estimated ε0d at least 4 times larger [29], which agrees with the weak field-induced broadening of its tail [Fig. 3(a)]."
- **Location:** Sec. III C, p. 5
- **Type:** comparison
- **Tier:** 2, links the estimate to the data
- **Headline:** no
- **Evidence offered in the paper:** D-08 and Fig. 3a
- **Depends on:** C-01, D-08
- **Supplementary material:** needed, available
- **Checklist items:** P-6, P-20

## Group E: Resistance above Tc

### E-01
- **Text (verbatim):** "With the sheet resistances of Table II, AL fluctuations lower the resistance by more than 1% only within 15 mK (122 Å) and 32 mK (90 Å) of Tc."
- **Location:** Sec. III D, p. 6; S6
- **Type:** model
- **Tier:** 1, standard formula
- **Headline:** no
- **Evidence offered in the paper:** Eq. (6); S6
- **References cited for it:** [43], [44]
- **Supplementary material:** partly needed, available
- **Checklist items:** P-17

### E-02
- **Text (verbatim):** "The Berezinskii-Kosterlitz-Thouless transition, which broadens the resistive transition of films with high sheet resistance [45, 46], lies within about 1 mK of Tc [29]."
- **Location:** Sec. III D, p. 6; S6
- **Type:** model
- **Tier:** 1, standard estimate
- **Headline:** no
- **Evidence offered in the paper:** S6
- **References cited for it:** [45], [46]
- **Supplementary material:** needed, available
- **Checklist items:** P-17

### E-03
- **Text (verbatim):** "Between 10 mK above Tc and R ≈ Rn, its median ratio to σAL is about 40 for the 122 Å film and about 7 for the 90 Å film."
- **Location:** Sec. III D, p. 6; Fig. 6a
- **Type:** comparison
- **Tier:** 1, direct comparison with a standard formula
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6a
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-18

### E-04
- **Text (verbatim):** "We attribute the rounding to regions whose Tc lies up to several tenths of a kelvin above the midpoint, further in the 122 Å film than in the 90 Å film."
- **Location:** Sec. III D, p. 6; S6
- **Type:** interpretation
- **Tier:** 2, attribution by elimination, described by the paper as tentative
- **Headline:** no
- **Evidence offered in the paper:** E-01 to E-03; onset 3.66 and 2.36 K from H99 extrapolation; S6 (0.35–0.72 and 0.08–0.28 K)
- **References cited for it:** [49]
- **Depends on:** E-01, E-02, E-03
- **Supplementary material:** needed, available
- **Checklist items:** P-8, P-26

## Group F: Suppression of Tc and the lattice

### F-01
- **Text (verbatim):** "Neither fluctuations nor homogeneous disorder can account for this. Fluctuations shift Tc by only about 1 mK (Sec. III D), and for R□ ≤ 10 Ω the enhanced Coulomb repulsion in a disordered film lowers Tc by at most about 1% [18, 29]."
- **Location:** Sec. IV, p. 7; S8
- **Type:** interpretation
- **Tier:** 2, exclusion of alternatives
- **Headline:** no
- **Evidence offered in the paper:** E-01, E-02; S8 Finkel'stein estimate
- **References cited for it:** [18]
- **Depends on:** E-01, E-02
- **Supplementary material:** needed, available
- **Checklist items:** P-8, P-17

### F-02
- **Text (verbatim):** "With η = 1 and bulk values, ... the Tc calculated with Eq. (7) is 1.0 K for the 122 Å film and 0.6 K for the 90 Å film, far below the measured values. The measured Tc are reproduced with η = 0.32 (122 Å) and 0.43 (90 Å)."
- **Location:** Sec. IV, p. 7
- **Type:** model
- **Tier:** 1, evaluation of a standard formula
- **Headline:** no
- **Evidence offered in the paper:** Eq. (7); Fig. 1b
- **References cited for it:** [6], [15], [50]
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-17, P-27

### F-03
- **Text (verbatim):** "If the uncapped V had the bulk Tc, the proximity effect of the Pd cap would account for the Tc of the thicker film."
- **Location:** Abstract; Sec. V ("with about one third of the Cooper-limit coupling")
- **Type:** model
- **Tier:** 2, a fitted-parameter model result
- **Headline:** yes
- **Evidence offered in the paper:** Eq. (7) with η = 0.32 fitted to the 122 Å film; Fig. 1b
- **References cited for it:** [14]–[17]
- **Depends on:** F-02
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-27

### F-04
- **Text (verbatim):** "The thinner film has an additional suppression of Tc, together with an out-of-plane expansion of its V lattice beyond the elastic prediction."
- **Location:** Abstract; Sec. IV (0.3–0.6 K); Sec. V
- **Type:** comparison
- **Tier:** 2, model-dependent comparison from two superconducting films
- **Headline:** yes
- **Evidence offered in the paper:** Sec. IV (Tc = 2.7 K calculated against 2.1 K measured with η = 0.32; 2.2 K calculated for the 75 Å film, measured < 1.9 K); S8 (inverse-thickness law, 0.3 K)
- **Depends on:** F-02, F-03, A-03
- **Supplementary material:** partly needed, available
- **Checklist items:** P-8, P-13, P-20, P-27

### F-05
- **Text (verbatim):** "From the pressure dependence of Tc in bulk V [10], we estimate a change of about 0.1 K for this volume change [29], an order of magnitude less than required."
- **Location:** Sec. IV, p. 7; S8
- **Type:** model
- **Tier:** 2, hydrostatic estimate used to dismiss a mechanism
- **Headline:** no
- **Evidence offered in the paper:** S8 (ΔV/V = 0.6%, B = 157 GPa, 0.1 K/GPa)
- **References cited for it:** [10]
- **Depends on:** A-03, A-04
- **Supplementary material:** needed, available
- **Checklist items:** P-8, P-17

### F-06
- **Text (verbatim):** "The residual resistance ratio decreases monotonically with the excess expansion, c − 3.078 Å, across all five films (Table I)."
- **Location:** Sec. IV, p. 7; Table I
- **Type:** observation
- **Tier:** 1, a rank ordering of five values
- **Headline:** no
- **Evidence offered in the paper:** Table I
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-20, P-21

### F-07
- **Text (verbatim):** "Hydrogen dissolved in V would produce both, because it expands the lattice and scatters electrons, but no hydrogen was found by nuclear reaction analysis in a 73 Å film of this series [1]."
- **Location:** Sec. IV, p. 7
- **Type:** citation
- **Tier:** 2, exclusion of a known alternative on one unmeasured film
- **Headline:** no
- **Evidence offered in the paper:** Ref. [1] only
- **References cited for it:** [1]
- **Depends on:** F-06
- **Supplementary material:** fully needed (Ref. [1]), not available
- **Checklist items:** P-8, P-16

### F-08
- **Text (verbatim):** "The higher sheet resistance of the 90 Å film comes mostly from a higher resistivity of its V layer rather than from its smaller thickness, even when the parallel conduction of a comparable Pd cap is taken into account [29]."
- **Location:** Sec. IV, p. 7; S2
- **Type:** interpretation
- **Tier:** 2, depends on the assumed Pd resistivity
- **Headline:** no
- **Evidence offered in the paper:** S2 (V resistivity ratio 2.4 to 5.4)
- **Depends on:** B-04
- **Supplementary material:** needed, available
- **Checklist items:** P-4, P-5

### F-09
- **Text (verbatim):** "We find no sign of a stronger coupling to the Pd in the effective density of states of this film, inferred from R□ and S [29], although such a coupling cannot be excluded, because the density of states is a property of the bilayer."
- **Location:** Sec. IV, p. 7; S7
- **Type:** interpretation
- **Tier:** 2, absence statement from a derived quantity
- **Headline:** no
- **Evidence offered in the paper:** S7 (d* = 6.3 nm, 0.70 d_V; 9.0 nm with the diagonal row)
- **Depends on:** B-03, F-08
- **Supplementary material:** needed, available
- **Checklist items:** P-4, P-5, P-15

### F-10
- **Text (verbatim):** "The extra suppression is described equally well by a stronger coupling and by a lower Tc of the V layer, and separating the two requires data beyond transport."
- **Location:** Sec. V, p. 8
- **Type:** interpretation
- **Tier:** 1, a statement of underdetermination
- **Headline:** no
- **Evidence offered in the paper:** Sec. IV
- **Depends on:** F-04
- **Supplementary material:** not needed

### F-11
- **Text (verbatim):** "...the Tc of thinner V layers decreases faster than predicted for the proximity effect of the cap alone."
- **Location:** Sec. V, p. 8
- **Type:** interpretation
- **Tier:** 2, general conclusion from two films
- **Headline:** no
- **Evidence offered in the paper:** Sec. IV
- **Depends on:** F-04, F-10
- **Supplementary material:** not needed
- **Checklist items:** P-14

### F-12
- **Text (verbatim):** "For junction electrodes, the Tc of the 122 Å film remains more than twice that of aluminum..."
- **Location:** Sec. V, p. 8
- **Type:** comparison
- **Tier:** 1, comparison with a well-known value (Al about 1.2 K; not cited)
- **Headline:** no
- **Evidence offered in the paper:** Table I; no aluminium value is cited
- **Supplementary material:** not needed

## Group G: Context and significance

### G-01
- **Text (verbatim):** "Josephson tunneling has been demonstrated in epitaxial Au/V heterostructures [9]."
- **Location:** Sec. I, p. 1
- **Type:** citation
- **Tier:** 1, routine background
- **Headline:** no
- **References cited for it:** [9]
- **Supplementary material:** not needed

### G-02
- **Text (verbatim):** "...the transition temperature Tc depends on the lattice: it increases when bulk V is compressed [10]."
- **Location:** Sec. I, p. 1
- **Type:** citation
- **Tier:** 1, routine background
- **Headline:** no
- **References cited for it:** [10]
- **Supplementary material:** not needed

### G-03
- **Text (verbatim):** "In V-based multilayers, Tc decreases as the V layers become thinner [13, 14]."
- **Location:** Sec. I, p. 1
- **Type:** citation
- **Tier:** 1, routine background
- **Headline:** no
- **References cited for it:** [13], [14]
- **Supplementary material:** not needed

### G-04
- **Text (verbatim):** "In bulk V, vortex motion has been studied through flux-flow resistance and noise [24, 25], and the vortex lattice by neutron scattering [26]."
- **Location:** Sec. I, p. 1
- **Type:** citation
- **Tier:** 1, routine background
- **Headline:** no
- **References cited for it:** [24], [25], [26]
- **Supplementary material:** not needed

### G-05
- **Text (verbatim):** "In 1000–3000 Å V films, steps in R(H) have been attributed to a surface layer with different superconducting properties [49]."
- **Location:** Sec. III D, p. 6
- **Type:** citation
- **Tier:** 1, background used to support E-04
- **Headline:** no
- **References cited for it:** [49]
- **Depends on:** none
- **Supplementary material:** not needed

### G-06
- **Text (verbatim):** "For thin V electrodes, the onset of dissipation cannot be inferred from the critical field alone."
- **Location:** Sec. V, p. 8
- **Type:** significance
- **Tier:** 2, a generalization to electrodes from two unpatterned films
- **Headline:** yes
- **Evidence offered in the paper:** C-05
- **Depends on:** C-04, C-05, B-01
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-14, P-20

### G-07
- **Text (verbatim):** "Vanadium films are candidates for superconducting electrodes in Josephson junctions, where any finite resistance of the electrodes causes dissipation."
- **Location:** Abstract; Sec. I
- **Type:** significance
- **Tier:** 1, motivation
- **Headline:** no
- **References cited for it:** [6], [7], [8]
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Vanadium films are candidates for superconducting electrodes…" | G-07 |
| Abstract 2: "We measure the resistive transition of two Pd-capped epitaxial V films…" | A-01 |
| Abstract 3: "The two films have nearly the same extrapolated resistive upper critical field…" | B-01, C-05 |
| Abstract 4: "In the thicker film, the field mainly shifts the transition…" | C-01, C-02 |
| Abstract 5: "In the thinner film, the field also broadens the low-resistance tail…" | C-04, D-01, D-02, D-03 |
| Abstract 6: "This film has a higher sheet resistance and a lower transition temperature Tc, and hence a softer vortex lattice." | D-08, D-09 |
| Abstract 7: "If the uncapped V had the bulk Tc, the proximity effect of the Pd cap would account…" | F-02, F-03 |
| Abstract 8: "The thinner film has an additional suppression of Tc, together with an out-of-plane expansion…" | F-04, A-03, A-04 |
| Conclusions 1: "The two V/Pd bilayers have nearly the same extrapolated midpoint field…" | B-01, C-05 |
| Conclusions 2: "In the 122 Å film, the field mainly shifts the transition…" | C-01, C-02 |
| Conclusions 3: "In the 90 Å film, the field also broadens the low-resistance tail…" | C-04, D-01, D-02, D-03 |
| Conclusions 4: "Because of the 3 times higher sheet resistance…" | D-08, D-09 |
| Conclusions 5: "For thin V electrodes, the onset of dissipation cannot be inferred…" | G-06 |
| Conclusions 6: "If the uncapped V layer had the bulk Tc, the proximity effect…" | F-03 |
| Conclusions 7: "The Tc of the 90 Å film then lies 0.3–0.6 K below…" | F-04 |
| Conclusions 8: "In the same film, the out-of-plane lattice parameter exceeds…" | A-03, F-08, F-09 |
| Conclusions 9: "The extra suppression is described equally well…" | F-10 |
| Conclusions 10: "For junction electrodes, the Tc of the 122 Å film remains more than twice…" | F-12, F-11 |
| Conclusions 11: "In future work, the two contributions could be separated…" | (proposal, no claim) |

## Reading list for Phase 4

[1] (sole source of the lattice, thickness and NRA data; access expected to be none), [10], [15], [17], [22], [34], [50], [51] (high priority in Phase 1); [26], [49], [13], [14] (main outside support for the citation claims G-03 to G-05); [6] (source of the numbers in F-02, S7; textbook, expected not openable).
