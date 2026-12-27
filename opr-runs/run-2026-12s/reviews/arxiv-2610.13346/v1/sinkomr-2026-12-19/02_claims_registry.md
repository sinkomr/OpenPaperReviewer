# Phase 2: Claims registry

54 claims in six groups (A-F), 7 of them headline (B-02, B-07, B-10, C-03, D-10, F-01, F-02). Citation ids used in the review: C-001 = Ref. 16 (Bag et al.), C-002 = Ref. 18 (Wu et al.), C-003 = Ref. 19 (Zhao et al.), C-004 = Ref. 32 (Keren et al.), C-005 = Ref. 37 (Shimokawa et al.).


## Group A: Samples and measurement conditions

### A-01
- **Text (verbatim):** "conducted on single crystals originating from the same growth batch as Ref. 16"
- **Location:** Sec. I, p. 2
- **Type:** method
- **Tier:** 1, a statement of provenance
- **Headline:** no
- **Evidence offered in the paper:** none shown; refers to Ref. 16
- **References cited for it:** [16]
- **Supplementary material:** not needed
- **Checklist items:** P-20

### A-02
- **Text (verbatim):** "The repetition time was adjusted at each temperature to ensure that the spin lattice relaxation time would not affect the signal intensity."
- **Location:** Sec. II, p. 2
- **Type:** method
- **Tier:** 1, routine NMR practice
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence (no saturation test shown)
- **Supplementary material:** not needed
- **Checklist items:** P-24

### A-03
- **Text (verbatim):** "We checked that two other crystals from the same batch have the same spectra around 80 K and therefore the same intensity ratio for the two lines."
- **Location:** Sec. II, p. 2
- **Type:** observation
- **Tier:** 1, a replication statement for one temperature
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence (spectra of the two crystals not shown)
- **Supplementary material:** not needed
- **Checklist items:** P-20, P-24

### A-04
- **Text (verbatim):** "Implanted muons can detect internal field as low as 10 µT and represent highly sensitive probes of magnetic order (or the absence of it)."
- **Location:** Sec. III, p. 4
- **Type:** method
- **Tier:** 1, standard muSR statement
- **Headline:** no
- **Evidence offered in the paper:** none needed; standard
- **References cited for it:** [24]
- **Supplementary material:** not needed
- **Checklist items:** P-28


## Group B: NMR spectra and Ga/Zn site mixing

### B-01
- **Text (verbatim):** "As we cool down, the single line splits into two distinct peaks that shift differently, depending on the orientation of the external field."
- **Location:** Sec. II, p. 2; Fig. 1a-b
- **Type:** observation
- **Tier:** 1, direct spectral observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1a, 1b, 1d
- **Supplementary material:** not needed
- **Checklist items:** P-18

### B-02
- **Text (verbatim):** "This observation shows the existence of two inequivalent 71 Ga crystallographic sites, at variance with what is expected based on the ideal crystal structure reported in Ref. 16."
- **Location:** Sec. II, p. 2; abstract
- **Type:** interpretation
- **Tier:** 2, a new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1a-d (two lines, different K-chi slopes, different T1)
- **References cited for it:** [16]
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-24

### B-03
- **Text (verbatim):** "The fits yield a fraction Ileft /Itotal ≈ 1/3 for the left peak and, thus, Iright /Itotal ≈ 2/3 for the right peak"
- **Location:** Sec. II, p. 2; Fig. 1b-c
- **Type:** quantity
- **Tier:** 2, a derived value on which the composition rests
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1c (about 0.30-0.35 and 0.64-0.69 over 9-281 K)
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-9, P-23, P-24

### B-04
- **Text (verbatim):** "ALhf = −6 mT/µB and AR hf = 78 mT/µB"
- **Location:** Sec. II, p. 2; Fig. 1d; Table S1
- **Type:** quantity
- **Tier:** 2, derived from a linear K-chi fit with a demagnetisation correction
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1d, Fig. S1-S2, Table S1; no uncertainties
- **Supplementary material:** partly needed (demagnetisation correction, Table S1); available
- **Checklist items:** P-3, P-4, P-17

### B-05
- **Text (verbatim):** "the right line can be assigned to gallium atoms occupying the (4f) Wyckoff site"
- **Location:** Sec. II, p. 4
- **Type:** interpretation
- **Tier:** 2, site assignment rests on a hyperfine argument
- **Headline:** no
- **Evidence offered in the paper:** hyperfine couplings (Fig. 1d) and the structure of Ref. 16
- **References cited for it:** [16]
- **Depends on:** B-02, B-04
- **Supplementary material:** not needed
- **Checklist items:** P-24

### B-06
- **Text (verbatim):** "with x = 0.68 ± 0.02, while the ideal structure would correspond to x = 0"
- **Location:** Sec. II, p. 4; Fig. 1c
- **Type:** quantity
- **Tier:** 2, derived composition; depends on line weights and assignment
- **Headline:** no (the number x is not in the abstract; the abstract's claim is the site mixing, B-10)
- **Evidence offered in the paper:** Fig. 1c intensities, Eq. in text (formula garbled in extraction)
- **Depends on:** B-03, B-05
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-24

### B-07
- **Text (verbatim):** "where only a broad quadrupolar background is observed beyond the central transition lines, thus signaling a large distribution of quadrupolar frequencies."
- **Location:** Sec. II, p. 3; Fig. 1e
- **Type:** observation
- **Tier:** 2, abstract-level observation
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1e (H || c, 20 K)
- **Supplementary material:** not needed
- **Checklist items:** P-25

### B-08
- **Text (verbatim):** "νQ = 1.7(2) MHz and wQ"
- **Location:** Sec. II, p. 3 (nuQ(L) = 3.8(5) MHz, wQ(L) = 4.2 MHz, nuQ(R) = 1.7(2) MHz, wQ(R) = 2.7 MHz; superscripts lost in the text extraction)
- **Type:** quantity
- **Tier:** 2, model parameters on which the width claim rests
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1e fit; no uncertainty on wQ
- **Depends on:** B-07
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-25

### B-09
- **Text (verbatim):** "Such a broad distribution of quadrupolar frequencies reflects an intrinsic random charge distribution within the single crystal."
- **Location:** Sec. II, p. 3
- **Type:** interpretation
- **Tier:** 2, mechanism for the broadening
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1e, point-charge argument
- **Depends on:** B-07, B-08
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-25

### B-10
- **Text (verbatim):** "providing clear evidence of Ga3+ /Zn2+ site mixing"
- **Location:** Abstract; Sec. I; Sec. II summary
- **Type:** interpretation
- **Tier:** 2, identifies the chemical origin of two lines and broad EFG
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1; Ref. 19 neutron refinement
- **References cited for it:** [16], [19]
- **Depends on:** B-02, B-05, B-06, B-09
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-13, P-24

### B-11
- **Text (verbatim):** "clear evidence of Ga3+ /Zn2+ site mixing and local CEF randomness"
- **Location:** Abstract; Sec. I ("static site disorder and CEF randomness")
- **Type:** interpretation
- **Tier:** 2, extends a Ga-probe result to the CEF at Yb
- **Headline:** no (the abstract names it, but as a corollary of the site mixing (B-10); settled in Phase 3 as not headline)
- **Evidence offered in the paper:** Fig. 1e (EFG at Ga); Ref. 19 for CEF broadening
- **References cited for it:** [9], [19]
- **Depends on:** B-09, B-10
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-13


## Group C: NMR spin-lattice relaxation

### C-01
- **Text (verbatim):** "Our measurements at 9 T show that the left- and the right peak exhibit the same 1/T1 temperature dependence"
- **Location:** Sec. II, p. 4; Fig. 1f
- **Type:** observation
- **Tier:** 1, a comparison of two curves
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1f (right peak only for T >= 7 K at 9 T)
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-23

### C-02
- **Text (verbatim):** "1/T1 increases as a power law with an exponent 0.58(3)"
- **Location:** Sec. II, p. 4; Fig. 1f
- **Type:** quantity
- **Tier:** 2, a fitted exponent over a limited range
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1f (1.3-30 K)
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-11, P-21, P-22

### C-03
- **Text (verbatim):** "a power-law temperature dependence, consistent with persisting spin dynamics below the exchange energy scale in a frustrated magnet"
- **Location:** Abstract; Sec. II
- **Type:** interpretation
- **Tier:** 2, link between a power law and low-energy dynamics
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1f; fields 1.85-9 T
- **References cited for it:** [18]
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-26, P-27

### C-04
- **Text (verbatim):** "yields an activation energy EA = 19(1) meV"
- **Location:** Sec. II, p. 4; Eq. (3)
- **Type:** quantity
- **Tier:** 1, fit parameter, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1f; Eq. (3)
- **References cited for it:** [18]
- **Supplementary material:** not needed
- **Checklist items:** P-3

### C-05
- **Text (verbatim):** "so we can rule out a field induced mechanism, as confirmed by the comparatively small Zeeman energy ≈ 1.6 meV at 9 T"
- **Location:** Sec. II, p. 4
- **Type:** interpretation
- **Tier:** 2, argument that the high-T relaxation is not field induced
- **Headline:** no
- **Evidence offered in the paper:** comparison with Ref. 18 (0.01 T) and a Zeeman estimate
- **References cited for it:** [18], [16]
- **Depends on:** C-04
- **Supplementary material:** not needed
- **Checklist items:** P-27

### C-06
- **Text (verbatim):** "likely results from a Raman-like multi-phonon relaxation process involving the first excited CEF level at 38 meV"
- **Location:** Sec. II, p. 4
- **Type:** interpretation
- **Tier:** 1, hedged assignment of a high-T process
- **Headline:** no
- **Evidence offered in the paper:** E_A versus the 38 meV level of Ref. 16 only
- **References cited for it:** [16]
- **Depends on:** C-04
- **Supplementary material:** not needed
- **Checklist items:** P-8

### C-07
- **Text (verbatim):** "The low-field measurements show no clear field dependence, indicating the absence of saturation effects"
- **Location:** Sec. II, p. 4; Fig. 1f
- **Type:** observation
- **Tier:** 1, three low-field points at 1.3, 2 and 4.2 K
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1f (1.85, 3.62, 5.24 T)
- **Supplementary material:** not needed
- **Checklist items:** P-23


## Group D: Zero-field muSR

### D-01
- **Text (verbatim):** "Muon asymmetry spectra show a smooth, continuous decrease in polarization down to 30 mK, with no evidence of coherent oscillations."
- **Location:** Sec. III, p. 5; Fig. 2a
- **Type:** observation
- **Tier:** 1, direct observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a
- **Supplementary material:** not needed
- **Checklist items:** P-10

### D-02
- **Text (verbatim):** "This behavior indicates the absence of static, uniformly ordered local magnetic fields, which rules out long-range magnetic order"
- **Location:** Sec. III, p. 5
- **Type:** interpretation
- **Tier:** 1, standard ZF muSR inference
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a
- **References cited for it:** [24]
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-28

### D-03
- **Text (verbatim):** "The absence of such a 1/3-tail in our 30-mK dataset suggests the absence of spin freezing in this system, even at the lowest temperatures"
- **Location:** Sec. III, p. 5
- **Type:** interpretation
- **Tier:** 2, exclusion of freezing from a long-time level
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a; A_b fixed at 0.07 (Eq. 4)
- **References cited for it:** [25], [26]
- **Depends on:** D-01, D-04
- **Supplementary material:** not needed
- **Checklist items:** P-22, P-28

### D-04
- **Text (verbatim):** "and Ab ≈ 0.07 represents the non-relaxing background contribution from muons stopping in the sample holder."
- **Location:** Sec. III, p. 5
- **Type:** method
- **Tier:** 1, background assignment; the paper hedges it in the next sentences
- **Headline:** no
- **Evidence offered in the paper:** stated; no calibration run shown
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-6, P-22

### D-05
- **Text (verbatim):** "both λ and β saturate at approximately λ ≃ 0.3 µs−1 and β ≃ 0.85"
- **Location:** Sec. III, p. 5; Fig. 2b-c
- **Type:** quantity
- **Tier:** 1, read from Fig. 2b-c
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b, 2c
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-18

### D-06
- **Text (verbatim):** "The absence of any further suppression of λ at low temperatures argues against a fully gapped ground state and indicates a persistent, gapless spin dynamics"
- **Location:** Sec. III, p. 5
- **Type:** interpretation
- **Tier:** 2, gaplessness inferred from a saturated relaxation rate
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b
- **References cited for it:** [25], [30], [31]
- **Depends on:** D-05
- **Supplementary material:** not needed
- **Checklist items:** P-8

### D-07
- **Text (verbatim):** "the fluctuating field distribution width is estimated to be ∆ ∼ 2.75(1) × 108 s−1 , validating the fast fluctuation regime ν ≫ ∆."
- **Location:** Sec. III, p. 6
- **Type:** quantity
- **Tier:** 1, back-of-envelope estimate
- **Headline:** no
- **Evidence offered in the paper:** Eq. (5) with nu from J1 (Ref. 16)
- **References cited for it:** [16]
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-15, P-17, P-31

### D-08
- **Text (verbatim):** "whereas our data show β < 1 at all temperatures, indicating a persistent distribution of relaxation rates."
- **Location:** Sec. III, p. 6; Fig. 2c
- **Type:** comparison
- **Tier:** 2, a difference from Ref. 18 asserted on stretched fits
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c (beta 0.9-0.98 above 6 K); Fig. S4; Fig. S5
- **References cited for it:** [18]
- **Depends on:** D-05
- **Supplementary material:** partly needed (Fig. S4, S5); available
- **Checklist items:** P-3, P-11, P-18

### D-09
- **Text (verbatim):** "This latter distribution can be understood in terms of Zn/Ga site disorder."
- **Location:** Sec. III, p. 6
- **Type:** interpretation
- **Tier:** 2, link of beta < 1 to disorder
- **Headline:** no
- **Evidence offered in the paper:** qualitative argument; Fig. S5
- **References cited for it:** [18]
- **Depends on:** D-08, B-10
- **Supplementary material:** not needed
- **Checklist items:** P-8

### D-10
- **Text (verbatim):** "Complementary µSR measurements further show that the spin dynamics persist down to 30 mK, with no signs of spin freezing."
- **Location:** Abstract; Sec. III
- **Type:** observation
- **Tier:** 2, abstract-level result
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2a-e
- **References cited for it:** [18]
- **Depends on:** D-01, D-03, D-06
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-28


## Group E: Longitudinal-field muSR and the dynamical model

### E-01
- **Text (verbatim):** "the persistence of relaxation up to longitudinal fields of ∼ 3.5 T indicates that the dominant contribution arises from fluctuating electronic moments."
- **Location:** Sec. III, p. 6; Fig. 2d
- **Type:** interpretation
- **Tier:** 1, standard LF decoupling argument
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2d, 2e
- **References cited for it:** [24]
- **Supplementary material:** not needed
- **Checklist items:** P-28

### E-02
- **Text (verbatim):** "We find that a two-component additive form is the only consistent way to describe data across the entire field range"
- **Location:** Sec. III, p. 6; Fig. 2e, Suppl. Fig. S6
- **Type:** model
- **Tier:** 2, model comparison
- **Headline:** no (Sec. III detail, not in the abstract)
- **Evidence offered in the paper:** Fig. 2e, Fig. S6a-c; chi2_red in Suppl.
- **References cited for it:** [18], [32]
- **Depends on:** D-05
- **Supplementary material:** partly needed (Suppl. Sec. II B, Fig. S6); available
- **Checklist items:** P-21, P-22, P-29, P-30

### E-03
- **Text (verbatim):** "The fit yields x1 = 0.54(11)"
- **Location:** Sec. III, p. 7; Fig. 2e
- **Type:** quantity
- **Tier:** 1, fit parameter with 20 % uncertainty
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2e
- **References cited for it:** [32]
- **Depends on:** E-02
- **Supplementary material:** partly needed (Suppl. Fig. S6 for fit alternatives); available
- **Checklist items:** P-3, P-29

### E-04
- **Text (verbatim):** "The second component yields ∆2 /2π = 0.73(11) MHz, corresponding to an effective local field of ∼ 5.4(8) mT"
- **Location:** Sec. III, p. 7; Fig. 2e
- **Type:** quantity
- **Tier:** 1, fit parameter
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2e
- **Depends on:** E-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-15, P-31

### E-05
- **Text (verbatim):** "Both fluctuation rates are significantly reduced compared to the high-temperature limit (∼ 9.3 × 1011 s−1 ), pointing to a pronounced slowing down of spin dynamics upon cooling."
- **Location:** Sec. III, p. 7
- **Type:** interpretation
- **Tier:** 2, quantitative slowing inferred across two analyses
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b, 2e; D-07
- **Depends on:** D-07, E-03, E-04
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-31

### E-06
- **Text (verbatim):** "which collapse onto a universal curve when plotted"
- **Location:** Sec. III, p. 7; Fig. 2f (scaling variable t/B_LF^0.3)
- **Type:** observation
- **Tier:** 2, scaling collapse with gamma = 0.3
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2f
- **References cited for it:** [32]
- **Depends on:** E-02
- **Supplementary material:** not needed
- **Checklist items:** P-29

### E-07
- **Text (verbatim):** "Such scaling indicates non-exponential spin correlations arising from a broad distribution of fluctuation timescales, consistent with a distributed spin dynamics."
- **Location:** Sec. III, p. 7
- **Type:** interpretation
- **Tier:** 2, meaning of the scaling
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2f
- **References cited for it:** [32]
- **Depends on:** E-06
- **Supplementary material:** not needed
- **Checklist items:** P-29

### E-08
- **Text (verbatim):** "This model provides a satisfactory description of the data, comparable to that obtained from the two-component [Eq. (7)] analysis."
- **Location:** Sec. III, p. 7; Suppl. Sec. II B
- **Type:** comparison
- **Tier:** 1, alternative fit
- **Headline:** no
- **Evidence offered in the paper:** Fig. S6c; chi2_red about 0.92
- **References cited for it:** [18]
- **Supplementary material:** fully needed (Suppl. Sec. II B, Eqs. S9-S13, Fig. S6c); available
- **Checklist items:** P-21, P-30

### E-09
- **Text (verbatim):** "the spin dynamics cannot be described by a single characteristic timescale, but instead arises from the coexistence of spatially extended, slow correlated dynamics and a faster, non-diffusive (Redfield-like) contribution"
- **Location:** Sec. III, p. 7
- **Type:** interpretation
- **Tier:** 2, a two-channel picture of the dynamics
- **Headline:** no (Sec. III interpretation, not in the abstract)
- **Evidence offered in the paper:** Fig. 2e, Fig. S6
- **References cited for it:** [18], [32]
- **Depends on:** E-02, E-08
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-30, P-31

### E-10
- **Text (verbatim):** "the observed distributed dynamics can be naturally linked to Zn/Ga site disorder, as shown by our 71 Ga-NMR measurements."
- **Location:** Sec. III, p. 7
- **Type:** interpretation
- **Tier:** 2, links dynamics to disorder (the title's interplay)
- **Headline:** no (the abstract only says 'may indicate'; the link to disorder is a Sec. III suggestion)
- **Evidence offered in the paper:** NMR site mixing (Fig. 1); LF-muSR (Fig. 2e-f)
- **References cited for it:** [18], [33], [34], [35]
- **Depends on:** B-10, E-09
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-13

### E-11
- **Text (verbatim):** "The difference should primarily be attributed to strong field effects"
- **Location:** Sec. III, p. 7
- **Type:** interpretation
- **Tier:** 2, explanation of why NMR and muSR rates have opposite trends below about 10 K
- **Headline:** no
- **Evidence offered in the paper:** comparison with Ref. 18 only
- **References cited for it:** [18]
- **Depends on:** C-02, D-05
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-13, P-27


## Group F: Interpretation and significance

### F-01
- **Text (verbatim):** "Together, these results establish that YbZn2 GaO5 presents substantial structural disorder"
- **Location:** Abstract; Sec. IV
- **Type:** interpretation
- **Tier:** 2, summary conclusion
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1; Ref. 19
- **References cited for it:** [19]
- **Depends on:** B-10, B-11
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-14

### F-02
- **Text (verbatim):** "the persistence of dynamic spin fluctuations down to the lowest temperatures may indicate the survival of QSL-like excitations despite such disorder"
- **Location:** Abstract; Sec. IV
- **Type:** interpretation
- **Tier:** 2, a hedged ("may indicate") interpretation of persistent dynamics in a disordered magnet (Phase 2 rated it 3; changed in Phase 7 with the verdict, see the F-02 block)
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1f, 2b, 2e; heat capacity from Ref. 16
- **References cited for it:** [16], [18], [37]
- **Depends on:** C-03, D-10, E-09, F-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-14

### F-03
- **Text (verbatim):** "In our case, however, the spin-glass scenario is ruled out by µSR (this study and [18]) as well as AC-susceptibility measurements [16]."
- **Location:** Sec. IV, p. 8
- **Type:** interpretation
- **Tier:** 2, excludes a competing ground state
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a-c; Ref. 16 AC susceptibility
- **References cited for it:** [12], [16], [18]
- **Depends on:** D-03, D-10
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-28

### F-04
- **Text (verbatim):** "Instead, a quantum Fisher information (QFI) study based on the µSR data in [18] supports a QSL phase in YbZn2 GaO5 ."
- **Location:** Sec. IV, p. 8
- **Type:** citation
- **Tier:** 1, takes a result from another work
- **Headline:** no
- **Evidence offered in the paper:** none in this paper
- **References cited for it:** [18], [37]
- **Supplementary material:** not needed

### F-05
- **Text (verbatim):** "and in agreement with a recent neutron study [19], our results can be interpreted as Ga3+ /Zn2+ site mixing"
- **Location:** Sec. II, p. 3
- **Type:** citation
- **Tier:** 1, agreement with an independent source
- **Headline:** no
- **Evidence offered in the paper:** none in this paper
- **References cited for it:** [19]
- **Depends on:** B-10
- **Supplementary material:** not needed
- **Checklist items:** P-13

### F-06
- **Text (verbatim):** "Given the weak contrast ≈ 25% between Zn and Ga in neutron diffraction, the refinement of powder data [16] does not allow us to reliably determine their site occupancies."
- **Location:** Sec. I, p. 2
- **Type:** citation
- **Tier:** 1, limitation of Ref. 16
- **Headline:** no
- **Evidence offered in the paper:** none in this paper
- **References cited for it:** [16]
- **Supplementary material:** not needed

### F-07
- **Text (verbatim):** "From these results alone, it is difficult to determine the extent to which disorder influences the low-energy dynamics"
- **Location:** Sec. IV, p. 7-8
- **Type:** interpretation
- **Tier:** 1, limitation the paper states
- **Headline:** no
- **Evidence offered in the paper:** none needed
- **Depends on:** E-10
- **Supplementary material:** not needed
- **Checklist items:** P-14

### F-08
- **Text (verbatim):** "Experimentally, site mixing that is now clearly established and the spin liquid fingerprints from heat capacity and µSR are prominent constraints for further models."
- **Location:** Sec. IV, p. 8
- **Type:** significance
- **Tier:** 2, significance statement
- **Headline:** no
- **Evidence offered in the paper:** B-10, D-10
- **References cited for it:** [16]
- **Depends on:** B-10, D-10
- **Supplementary material:** not needed
- **Checklist items:** P-14

### F-09
- **Text (verbatim):** "Together, these results demonstrate that YbZn2 GaO5 hosts a magnetically disordered, dynamically fluctuating ground state with substantial disorder."
- **Location:** Sec. I, p. 2
- **Type:** interpretation
- **Tier:** 2, summary statement in the introduction
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1, 2
- **Depends on:** F-01, D-10
- **Supplementary material:** not needed
- **Checklist items:** P-14

### F-10
- **Text (verbatim):** "initially proposed to be free of any structural disorder [16]"
- **Location:** Sec. I, p. 1
- **Type:** citation
- **Tier:** 1, takes a statement from another work
- **Headline:** no
- **Evidence offered in the paper:** none in this paper
- **References cited for it:** [16]
- **Supplementary material:** not needed

### F-11
- **Text (verbatim):** "This suggests that the physics of the Dirac cones is being probed within this temperature range."
- **Location:** Sec. IV, p. 7-8
- **Type:** citation
- **Tier:** 2, an interpretation imported from earlier heat-capacity work, offered as context for the new data
- **Headline:** no
- **Evidence offered in the paper:** none in this paper (heat capacity of Ref. 16)
- **References cited for it:** [16]
- **Depends on:** F-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-14

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "YbZn2GaO5 has recently emerged as a structurally ideal..." | F-10 |
| Abstract 2: "However, signatures of broadened crystal electric field (CEF) excitations..." | F-05, F-06 |
| Abstract 3: "In this study, we employ 71Ga nuclear magnetic resonance..." | A-01, A-04 |
| Abstract 4: "NMR spectra reveal two inequivalent 71Ga sites..." | B-01, B-02, B-07, B-10, B-11 |
| Abstract 5: "The NMR spin-lattice relaxation rate exhibits, down to 1.3 K..." | C-02, C-03 |
| Abstract 6: "Complementary muSR measurements further show..." | D-05, D-06, D-10 |
| Abstract 7: "Together, these results establish that YbZn2GaO5 presents substantial structural disorder..." | F-01, F-02 |
| Sec. II summary: "In summary, our NMR spectral analysis clearly shows..." | B-10, C-03 |
| Sec. II: composition and site assignment ("we conclude that the single crystal is best described...") | B-05, B-06 |
| Sec. III: "Below 0.3 K ... argues against a fully gapped ground state" | D-05, D-06 |
| Sec. III: two-channel LF analysis and 2D+0D comparison | E-02 to E-09 |
| Sec. III: "Remarkably, while the muSR and NMR relaxation rates..." | E-11 |
| Sec. IV 1: "our combined NMR and muSR results support a spin-fluctuating ground state..." | D-10, E-09, F-07 |
| Sec. IV 2: "Previously reported heat-capacity measurements..." | F-11 |
| Sec. IV 3: "Our muSR measurements likewise detect neither long-range magnetic order nor spin freezing..." | D-02, D-03, F-04 |
| Sec. IV 4: "Since our NMR results reveal a substantial site mixing..." and the spin-glass sentence | B-10, F-03 |
| Sec. IV 5: theory paragraphs (disorder-induced mimicry, random singlet, bond randomness) | cited theory, background: not registered (no claim of the paper's own) |
| Sec. IV 6: "Experimentally, site mixing that is now clearly established..." | F-08 |
| Sec. IV 7: "Whether the behavior observed in YbZn2GaO5 is likewise disorder-induced remains an open question..." | F-07 |

## Reading list for Phase 4

References [16] (C-001), [18] (C-002), [19] (C-003), [32] (C-004) from Phase 1 (high or medium priority, and the main outside support of B-10, E-02, F-03, F-04, F-05), and [37] (C-005) as the support of the QFI statement (F-04). All five were opened in this run.
