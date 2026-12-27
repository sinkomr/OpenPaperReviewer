# Phase 2: Claims registry

The registry has 48 claims in six groups. Quotations are verbatim from `paper.txt` (pdftotext of arXiv:2609.06927v1); an ellipsis marks a trim. Reference numbers [n] are the paper's; `C-nnn` ids appear from Phase 3 on.

Headline claims: A-02, B-04, B-05, C-04, D-07, D-10. Two items listed as headline in `00_extraction.md` are carried here as non-headline supporting claims, settled now: the maximum PLQY of 65.3% (B-06) is one extreme value that restates B-04's calibration and no conclusion rests on it; the momentum-relaxation mechanism (D-03) is how D-10 is argued, and the abstract itself states D-10 as a hypothesis ("We suggest").


## Group A: The sample and the assignment of the 1.45 eV band

### A-01
- **Text (verbatim):** "the MoSe2/PEA heterostructure exhibits a type-II band alignment, with the valence band maximum originating from the Γ valley of PEA and the conduction band minimum located at the K valley of MoSe2"
- **Location:** p. 3, Fig. 1c
- **Type:** model
- **Tier:** 2, a standard calculation for a new interface; the type-II result must agree with the cited perovskite/TMD work
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1c; Methods p. 8 (PBE, D3, supercell)
- **References cited for it:** [14], [15], [20]
- **Supplementary material:** partly needed; Supp. Note 4 not supplied
- **Checklist items:** P-2, P-5

### A-02
- **Text (verbatim):** "a broad emission peak centered around 1.45 eV on the lower energy side of intralayer exciton emission peak of monolayer MoSe2 is observed, which is attributed to IX emission according to previous reports"
- **Location:** p. 3, Figs. 1d, 2a
- **Type:** interpretation
- **Tier:** 2, the assignment repeats prior work in the same class of heterostructure
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1d to g, Fig. 2a, b; Figs. S2 to S4
- **References cited for it:** [14], [6]
- **Depends on:** A-01, A-03, A-05, A-06, A-07
- **Supplementary material:** partly needed; Figs. S2 to S4 not supplied
- **Checklist items:** P-25, P-6

### A-03
- **Text (verbatim):** "PLE spectrum (Fig. S2) shows that three resonance-enhanced peaks at approximately 1.6 eV, 1.85 eV, and 2.4 eV correspond to the A exciton and B exciton of the monolayer MoSe2 and the free exciton of PEA, respectively"
- **Location:** p. 3, Fig. S2
- **Type:** observation
- **Tier:** 1, a routine spectrum
- **Headline:** no
- **Evidence offered in the paper:** Fig. S2 only
- **References cited for it:** [6]
- **Supplementary material:** fully needed; not supplied
- **Checklist items:** P-25

### A-04
- **Text (verbatim):** "The PL mapping of IX (~1.45 eV) in Fig. 1b (right) indicates that IX emission is rather uniform across the entire heterostructure region, excluding defect-related localized emission as its origin"
- **Location:** p. 3, Fig. 1b
- **Type:** interpretation
- **Tier:** 2, a claim of exclusion needs a test aimed at the alternative
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b (right): one PL map; spot size ≈ 1.2 µm
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-25

### A-05
- **Text (verbatim):** "The excitation power-dependent PL spectra show that the IX emission peak undergoes a continuous blueshift, which is attributed to the dipole-dipole repulsion resulting from the permanent vertical dipole moment of the IX"
- **Location:** p. 3, Figs. 2b, S3
- **Type:** interpretation
- **Tier:** 1, the standard assignment for IX
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b; Fig. S3
- **References cited for it:** [19]
- **Depends on:** A-02
- **Supplementary material:** partly needed; Fig. S3 not supplied
- **Checklist items:** P-25

### A-06
- **Text (verbatim):** "the TRPL measurements reveal a significantly long PL decay time of up to 43 ± 2 ns, which is typical for IXs"
- **Location:** p. 3, Fig. 1e
- **Type:** observation
- **Tier:** 1, a routine decay measurement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1e: τ1 = 4.2 ± 0.3 ns, τ2 = 43 ± 2 ns
- **References cited for it:** [7]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-9

### A-07
- **Text (verbatim):** "Under 633 nm pumping, a PEA ground-state bleaching at ~2.4 eV appears exclusively in the heterostructure region, but is absent in monolayer MoSe2"
- **Location:** p. 3, Fig. 1f, Fig. S4
- **Type:** observation
- **Tier:** 2, the evidence for charge transfer
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1f (faint feature); Fig. S4 (control)
- **References cited for it:** [20]
- **Depends on:** A-02
- **Supplementary material:** partly needed; Fig. S4 and Note 1 not supplied
- **Checklist items:** P-6, P-28

### A-08
- **Text (verbatim):** "the PEA bleaching observed in the heterostructure can only arise from the transfer of photogenerated holes"
- **Location:** p. 3
- **Type:** interpretation
- **Tier:** 2, an exclusive attribution
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1f, g
- **References cited for it:** [20]
- **Depends on:** A-07
- **Supplementary material:** partly needed
- **Checklist items:** P-8, P-28

### A-09
- **Text (verbatim):** "the heterostructure exhibits a faster initial decay, consistent with ultrafast hole transfer from MoSe2 to PEA driven by the type-II alignment"
- **Location:** p. 4, Fig. 1g
- **Type:** observation
- **Tier:** 1, a hedged consistency statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1g: τ1 = 0.33 ± 0.05 ps against 0.61 ± 0.04 ps
- **References cited for it:** [20]
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-3

### A-10
- **Text (verbatim):** "The IX peak (blue) exhibits a FWHM of approximately 150 meV, whereas intralayer excitons (XA), including the neutral exciton (X0, orange) and charged exciton (X-, pink), display a narrower FWHM of ~20 meV"
- **Location:** p. 4, Fig. 2a
- **Type:** observation
- **Tier:** 1, read directly from a spectrum
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a
- **Supplementary material:** not needed
- **Checklist items:** P-3

### A-11
- **Text (verbatim):** "Regardless of the twist-angle, stable IX emission can be achieved in dry-transferred 2D"
- **Location:** p. 2 to 3
- **Type:** observation
- **Tier:** 2, a robustness claim that needs the angles
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2f (34 devices); no twist angles reported
- **References cited for it:** [14], [15]
- **Supplementary material:** not needed
- **Checklist items:** P-19, P-21

### A-12
- **Text (verbatim):** "which can protect the 2D perovskite from exposure to oxygen and moisture"
- **Location:** p. 3
- **Type:** method
- **Tier:** 1, an incidental statement
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-6


## Group B: Photoluminescence quantum yield

### B-01
- **Text (verbatim):** "The PLQY of monolayer MoSe2 is below 1%, consistent with the previous reports"
- **Location:** p. 4, Fig. 2c
- **Type:** citation
- **Tier:** 1, a value in the usual range
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c, f: ≈ 0.5 to 0.7%, mean 0.6%
- **References cited for it:** [21], [22]
- **Supplementary material:** partly needed; Note 2
- **Checklist items:** P-23, P-24

### B-02
- **Text (verbatim):** "the PLQY of IX emission is much higher, reaching ~38% at low excitation power"
- **Location:** p. 4, Fig. 2c
- **Type:** quantity
- **Tier:** 3, an absolute PLQY of tens of percent for an interlayer exciton is far above the usual values
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c; Supp. Note 2
- **References cited for it:** [21]
- **Depends on:** A-02
- **Supplementary material:** fully needed for the method; not supplied
- **Checklist items:** P-3, P-4, P-5, P-23

### B-03
- **Text (verbatim):** "the PLQY of IX emission decreases faster than that of intralayer exciton with increasing excitation power, which can be readily understood by considering the much longer lifetime of IXs, making them more susceptible to high-density accumulation that induces nonradiative processes such as exciton–exciton annihilation"
- **Location:** p. 4, Fig. 2c
- **Type:** interpretation
- **Tier:** 1, a common explanation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c; Fig. 1e
- **References cited for it:** [23]
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-8

### B-04
- **Text (verbatim):** "The quantum yield of IX emission reaches 35.2% on average"
- **Location:** Abstract; p. 5, Fig. 2f
- **Type:** quantity
- **Tier:** 3, an average of tens of percent is far above published IX values
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2f (34 devices); Supp. Note 2
- **References cited for it:** [21], [22]
- **Depends on:** A-02, B-02
- **Supplementary material:** fully needed for the method; not supplied
- **Checklist items:** P-3, P-4, P-5, P-19, P-20, P-21, P-23, P-24

### B-05
- **Text (verbatim):** "over 50 times higher than that of the corresponding constituent TMD monolayer"
- **Location:** Abstract; p. 3, p. 5
- **Type:** comparison
- **Tier:** 3, a ratio of about 60 depends on both PLQYs
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2a, c, f; Supp. Note 2
- **References cited for it:** [21], [22]
- **Depends on:** B-01, B-04
- **Supplementary material:** partly needed; Note 2 not supplied
- **Checklist items:** P-23, P-24, P-16

### B-06
- **Text (verbatim):** "13 devices exhibit PLQYs exceeding 40%, with the highest value reaching 65.3%"
- **Location:** p. 5, Abstract ("the highest value exceeding 60%"), Fig. S11
- **Type:** quantity
- **Tier:** 3, an extreme value
- **Headline:** no (a single maximum restating B-04's calibration; no conclusion rests on it)
- **Evidence offered in the paper:** Fig. 2f; Fig. S11
- **Depends on:** B-04
- **Supplementary material:** fully needed; Fig. S11 not supplied
- **Checklist items:** P-3, P-14

### B-07
- **Text (verbatim):** "the IX PLQYs in MoSe2/PEA heterostructures remain consistently high and exhibit a narrower sample-to-sample distribution on the logarithmic scale than those of monolayer MoSe2"
- **Location:** p. 5, Fig. 2f
- **Type:** observation
- **Tier:** 1, read off a plot
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2f
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-19, P-22

### B-08
- **Text (verbatim):** "the majority of WSe2/MoSe2 heterostructures exhibit extremely weak IX emission that is not detectable under ~1 μW excitation; therefore, the reported average PLQY of 0.5% is obtained from the nine devices with detectable IX emission"
- **Location:** p. 5, Fig. 2f
- **Type:** method
- **Tier:** 1, a disclosure of selection
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2f: nine grey points
- **Supplementary material:** partly needed
- **Checklist items:** P-21


## Group C: Comparison with momentum-direct interlayer excitons

### C-01
- **Text (verbatim):** "allows us to simultaneously observe the momentum-indirect IX emission in the MoSe2/PEA heterostructure (denoted as IXT/P) and the momentum-direct IX emission in the WSe2/MoSe2 heterostructure"
- **Location:** p. 4, Fig. 2d
- **Type:** method
- **Tier:** 2, the comparison rests on the alignment of the WSe2/MoSe2 reference
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2d; no twist angle or SHG
- **References cited for it:** [24], [25]
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-12

### C-02
- **Text (verbatim):** "the PL intensity of the momentum-indirect IXT/P is significantly stronger than that of the momentum-direct IXT/T"
- **Location:** p. 4, Fig. 2d
- **Type:** observation
- **Tier:** 1, read from spectra
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2d (12.5 µW)
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-18

### C-03
- **Text (verbatim):** "the effective radiative efficiency ratio of IXT/P to IXT/T reaches a maximum of approximately 300"
- **Location:** p. 5, Fig. 2e, Figs. S9, S10
- **Type:** quantity
- **Tier:** 3, a ratio of about 300 from a modelled correction
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2e; Supp. Note 3
- **Depends on:** C-01, C-02
- **Supplementary material:** fully needed for the method; not supplied
- **Checklist items:** P-3, P-4, P-9, P-16

### C-04
- **Text (verbatim):** "the radiative recombination efficiency of this momentum-indirect IX exceeds that of momentum-direct IXs in monolayer TMD/TMD heterostructures by two orders of magnitude"
- **Location:** Abstract; p. 4 to 5; Fig. 2e, f
- **Type:** comparison
- **Tier:** 3, it asserts a general comparison against a class of heterostructures
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2d, e, f; Supp. Note 3; Fig. S10
- **References cited for it:** [8], [10], [12]
- **Depends on:** B-04, C-01, C-02, C-03
- **Supplementary material:** partly needed
- **Checklist items:** P-6, P-7, P-11, P-21, P-23

### C-05
- **Text (verbatim):** "IX emission peaks in all three regions show a blueshift and a sublinear increase with increasing excitation power, agreeing well with the behavior of the IX emission"
- **Location:** p. 4, Fig. S8
- **Type:** observation
- **Tier:** 1, a routine power series
- **Headline:** no
- **Evidence offered in the paper:** Fig. S8 only
- **References cited for it:** [6]
- **Supplementary material:** fully needed; not supplied
- **Checklist items:** P-25

### C-06
- **Text (verbatim):** "strong IX emission dominates the PL spectra of the WSe2/MoSe2 region, suggesting efficient interlayer coupling and favorable momentum alignment between MoSe2 and WSe2 layers"
- **Location:** p. 4, Fig. 2d
- **Type:** interpretation
- **Tier:** 1, an ordinary reading of a spectrum
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2d
- **References cited for it:** [10]
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-6


## Group D: Self-trapping and exciton–phonon coupling

### D-01
- **Text (verbatim):** "The self-trapped states can strongly suppress nonradiative recombination pathways, thereby significantly enhancing the PLQY"
- **Location:** p. 5
- **Type:** citation
- **Tier:** 1, a textbook statement
- **Headline:** no
- **Evidence offered in the paper:** none, cited to [30]
- **References cited for it:** [28], [29], [30]
- **Supplementary material:** not needed
- **Checklist items:** P-8

### D-02
- **Text (verbatim):** "self-trapped excitons can exhibit broadband and highly efficient radiative emission even in systems where conventional excitonic transitions are optically forbidden"
- **Location:** p. 5
- **Type:** citation
- **Tier:** 2, it supports the mechanism of the paper
- **Headline:** no
- **Evidence offered in the paper:** none, cited to [28]
- **References cited for it:** [28], [29]
- **Supplementary material:** not needed
- **Checklist items:** P-8

### D-03
- **Text (verbatim):** "Such real-space localization of the self-trapped IX inevitably introduces a strong delocalization of the wavefunction in momentum- … enabling quasi-direct radiative recombination of our momentum-indirect IX"
- **Location:** p. 5 to 6, Fig. 3a, b
- **Type:** interpretation
- **Tier:** 3, a new radiative mechanism for interlayer excitons
- **Headline:** no (the title-level claim is D-10; this is its mechanism)
- **Evidence offered in the paper:** Fig. 3a, b are schematics; no calculation of momentum-space weight or oscillator strength
- **References cited for it:** [31], [27]
- **Depends on:** D-04
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-27

### D-04
- **Text (verbatim):** "the IXs in the MoSe2/PEA heterostructure are much more localized in real space, indicating the formation of self-trapped IXs, while the IXs in the WSe2/MoSe2 heterostructure behave more like delocalized free excitons"
- **Location:** p. 6, Fig. 3c
- **Type:** model
- **Tier:** 2, a calculation within an established framework, but a new application
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c; Methods p. 8; Supp. Note 4
- **References cited for it:** [32]
- **Depends on:** A-01
- **Supplementary material:** partly needed; Note 4 not supplied
- **Checklist items:** P-2, P-27

### D-05
- **Text (verbatim):** "The self-trapping energy Est and … deformation energy Ed were calculated to be 70.9 meV and 401 meV"
- **Location:** p. 6, Fig. 3d
- **Type:** quantity
- **Tier:** 2, a calculated pair of energies
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3d; Supp. Note 4
- **References cited for it:** [32]
- **Depends on:** D-04
- **Supplementary material:** partly needed; Note 4 not supplied
- **Checklist items:** P-2, P-3, P-27

### D-06
- **Text (verbatim):** "a Huang–Rhys factor of S = 18.3 confirms the strong exciton–phonon coupling in the MoSe2/PEA heterostructure"
- **Location:** p. 6, Fig. 3d
- **Type:** model
- **Tier:** 2, a calculated factor
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3d; Supp. Note 4
- **References cited for it:** [17], [33]
- **Depends on:** D-04, D-05
- **Supplementary material:** partly needed
- **Checklist items:** P-3, P-16, P-27

### D-07
- **Text (verbatim):** "Both experiment and calculation reveal a Huang–Rhys factor exceeding 18 for the IX, evidencing strong exciton–phonon coupling"
- **Location:** p. 3, p. 6, Fig. 3d, e
- **Type:** quantity
- **Tier:** 2, a model fit with a calculated counterpart
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3e (fit S = 18.1 ± 2.6); equation p. 6; Fig. S12; Fig. 3d (S = 18.3)
- **References cited for it:** [29], [17], [35], [36]
- **Depends on:** D-06
- **Supplementary material:** partly needed; Fig. S12 not supplied
- **Checklist items:** P-3, P-4, P-9, P-10, P-16, P-26

### D-08
- **Text (verbatim):** "the same fitting of IXs in the WSe2/MoSe2 heterostructure gives a much smaller Huang–Rhys factor of 0.4, consistent with previously reported values and validating its weak exciton–phonon coupling nature"
- **Location:** p. 6, Fig. 3e
- **Type:** comparison
- **Tier:** 2, a comparison with cited values
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3e (S = 0.4 ± 0.05); refs. [35], [36]
- **References cited for it:** [35], [36]
- **Depends on:** D-07
- **Supplementary material:** partly needed
- **Checklist items:** P-26

### D-09
- **Text (verbatim):** "the average phonon energy obtained from the fitting for IXs in the MoSe2/PEA heterostructure is 11.3 meV (91 cm-1), matching the inorganic octahedral distortion modes of PEA, particularly the out-of-plane Pb–I bond stretching mode"
- **Location:** p. 6
- **Type:** interpretation
- **Tier:** 2, an assignment of a fitted energy to a mode
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3e fit; ħω given without uncertainty
- **References cited for it:** [37], [12]
- **Depends on:** D-07
- **Supplementary material:** partly needed
- **Checklist items:** P-3, P-26

### D-10
- **Text (verbatim):** "the remarkably bright IX emission in our heterostructure originates from IX self-trapping, induced by strong exciton–phonon coupling arising from the soft lattice nature of the 2D perovskite"
- **Location:** Abstract; pp. 5 to 6; Fig. 3
- **Type:** interpretation
- **Tier:** 3, a new mechanism for interlayer exciton emission
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3c, d, e; Figs. 1d, 2a, b
- **References cited for it:** [18], [26], [27], [28], [29]
- **Depends on:** A-02, B-04, D-03, D-04, D-06, D-07
- **Supplementary material:** partly needed
- **Checklist items:** P-8, P-11, P-12, P-14, P-26, P-27

### D-11
- **Text (verbatim):** "both the theoretical calculations and experimental observations consistently support the self-trapped IX picture in the MoSe2/PEA heterostructure"
- **Location:** p. 6
- **Type:** interpretation
- **Tier:** 3, the summary of the mechanism
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **Depends on:** D-04, D-06, D-07, D-09
- **Supplementary material:** partly needed
- **Checklist items:** P-13, P-16

### D-12
- **Text (verbatim):** "this Huang–Rhys factor is favorable for efficient broadband self-trapped exciton emission, whereas excessively large S values can induce nonradiative transitions and reduce the PLQY"
- **Location:** p. 6
- **Type:** interpretation
- **Tier:** 1, a general statement
- **Headline:** no
- **Evidence offered in the paper:** asserted; cited to [34]
- **References cited for it:** [34]
- **Depends on:** D-06
- **Supplementary material:** not needed
- **Checklist items:** P-13


## Group E: Other combinations of perovskite and TMD

### E-01
- **Text (verbatim):** "indirect IXs is broadly observed across various TMD and 2D perovskite combinations, including WSe2/EA, WSe2/BA, WSe2/HA, WSe2/PEA, MoSe2/BA and WS2/PEA"
- **Location:** p. 7, Fig. 4a
- **Type:** observation
- **Tier:** 1, an extension of earlier observations
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a
- **References cited for it:** [14], [15], [16]
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-18

### E-02
- **Text (verbatim):** "high PLQY IX emission is consistently observed across all heterostructures, with PLQYs exceeding those of intralayer XA emission from the corresponding monolayer TMDs"
- **Location:** p. 7, Fig. 4b
- **Type:** quantity
- **Tier:** 2, the same quantity as B-04 in new combinations
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b (one value per combination)
- **Depends on:** B-04
- **Supplementary material:** partly needed; Note 2 not supplied
- **Checklist items:** P-3, P-19, P-23

### E-03
- **Text (verbatim):** "they all exhibit similar broadband emission characteristics, indicating the formation of self-trapped IXs in all these heterostructures"
- **Location:** p. 7
- **Type:** interpretation
- **Tier:** 2, an inference of mechanism from lineshape
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a only
- **Depends on:** D-10
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12

### E-04
- **Text (verbatim):** "our results nevertheless suggest that high PLQY IX emission formed between 2D perovskites and TMD monolayers is universal"
- **Location:** p. 7
- **Type:** significance
- **Tier:** 2, a generality claim
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4 (six combinations, one device each, all lead-iodide n = 1 perovskites)
- **Depends on:** E-01, E-02
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-13, P-19


## Group F: Novelty and significance

### F-01
- **Text (verbatim):** "the emission efficiency of IXs in these heterostructures and the mechanism underlying such robust momentum-indirect IX emission remain elusive"
- **Location:** p. 2
- **Type:** significance
- **Tier:** 1, a statement of the state of the field
- **Headline:** no
- **Evidence offered in the paper:** none, cited to [14] to [16]
- **References cited for it:** [14], [15], [16]
- **Supplementary material:** not needed
- **Checklist items:** P-13

### F-02
- **Text (verbatim):** "Our findings, to some extent, overcome the limitations of conventional TMD/TMD heterostructures, where low-oscillator-strength IX emission typically requires careful momentum matching and complex heterostructure design"
- **Location:** p. 7; Abstract sentence 3
- **Type:** significance
- **Tier:** 2, a hedged statement of benefit
- **Headline:** no
- **Evidence offered in the paper:** Figs. 2f, 4
- **References cited for it:** [8], [12]
- **Depends on:** B-04, C-04
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-13

### F-03
- **Text (verbatim):** "By significantly enhancing the PLQY of momentum-indirect IXs, we demonstrate a new material platform and radiative mechanism for IXs"
- **Location:** p. 7
- **Type:** significance
- **Tier:** 3, a claim of a new mechanism
- **Headline:** no
- **Evidence offered in the paper:** Figs. 2 to 4
- **References cited for it:** [14], [15], [16]
- **Depends on:** B-04, D-10
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-13

### F-04
- **Text (verbatim):** "Our study provides new insights into IX emission, paving the way for future high-quality … light-emitting devices"
- **Location:** p. 3, Abstract ("open new avenues for exploring long-lifetime excitonic devices")
- **Type:** significance
- **Tier:** 1, a forward-looking statement
- **Headline:** no
- **Evidence offered in the paper:** none; all data at 77 K, no device
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-13

### F-05
- **Text (verbatim):** "the spatially separated electron–hole nature of IXs reduces their oscillator strength by two orders of magnitude compared to intralayer excitons"
- **Location:** Abstract; p. 2 ("two to three orders")
- **Type:** citation
- **Tier:** 1, a background statement
- **Headline:** no
- **Evidence offered in the paper:** none, cited to [8], [9]
- **References cited for it:** [8], [9]
- **Supplementary material:** not needed
- **Checklist items:** P-15

### F-06
- **Text (verbatim):** "Interlayer excitons (IXs) in two-dimensional (2D) material heterostructures exhibit large exciton binding energies and long lifetimes"
- **Location:** Abstract
- **Type:** citation
- **Tier:** 1, a background statement
- **Headline:** no
- **Evidence offered in the paper:** none, cited to [6], [7]
- **References cited for it:** [6], [7]
- **Supplementary material:** not needed
- **Checklist items:** P-13


## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Interlayer excitons (IXs) in two-dimensional (2D) material heterostructures exhibit…" | F-06 |
| Abstract 2: "However, the spatially separated electron–hole nature of IXs reduces their oscillator strength…" | F-05 |
| Abstract 3: "Achieving high-efficiency IX emission remains challenging and requires optimal material selection…" | F-02 |
| Abstract 4: "Here we demonstrate a highly bright momentum-indirect IX emission within heterostructures…" | A-01, A-02, B-04 |
| Abstract 5: "The quantum yield of IX emission reaches 35.2% on average, over 50 times higher…" | B-04, B-05, B-06 |
| Abstract 6: "Notably, the radiative recombination efficiency of this momentum-indirect IX exceeds…" | C-01, C-02, C-03, C-04 |
| Abstract 7: "We suggest that the remarkably bright IX emission in our heterostructure originates…" | D-10 |
| Abstract 8: "Our findings provide new insights into achieving high IX emission efficiency…" | F-03, F-04 |
| Intro p. 3: "Both experiment and calculation reveal a Huang–Rhys factor exceeding 18 for the IX…" | D-06, D-07 |
| Intro p. 3: "Regardless of the twist-angle, stable IX emission can be achieved…" | A-11 |
| Intro p. 3: "In addition, we show that such high-PLQY IX emission can be achieved in diverse combinations…" | E-01, E-02, E-04 |
| Results "Momentum-indirect IX emission": band alignment, PL band, PLE, map, blueshift, TRPL | A-01 to A-06 |
| Results: transient absorption | A-07, A-08, A-09 |
| Results "High PLQY of IX emission" (a to c) | A-10, B-01, B-02, B-03 |
| Results: trilayer comparison (d, e) | C-01 to C-06 |
| Results: statistics over 34 and 27 devices | B-04 to B-08 |
| Results "Self-trapped IXs": background | D-01, D-02, D-03 |
| Results "Self-trapped IXs": calculation | D-04, D-05, D-06 |
| Results "Self-trapped IXs": linewidth fit and phonon energies | D-07, D-08, D-09, D-12 |
| Results: "Taken together, both the theoretical calculations and experimental observations…" | D-11 |
| Results "Universality…" | E-01 to E-04 |
| Intro p. 2: "…the emission efficiency of IXs in these heterostructures and the mechanism … remain elusive" | F-01 |
| Discussion: "Our findings, to some extent, overcome the limitations…" | F-02 |
| Discussion: "By significantly enhancing the PLQY … we demonstrate a new material platform and radiative mechanism" | F-03 |
| Discussion: "Our results offer new insights into the study of excitonic many-body effects, and open up opportunities…" | F-04 |
| Discussion: "…our work motivates the exploration of new soft-lattice hybrid heterostructures guided by the self-trapped IX mechanism" | F-03 (a statement of direction that rests on D-10) |
| Fig. 1 caption and Methods statements about devices and instruments | A-12 and Phase 5 (methods), no separate claim |

## Reading list for Phase 4

References 14, 36, 35, 28, 29, 31, 21, 22, 37, 32 (all high priority in Phase 1) and 15 (added by this registry: the diffusion coefficient it reports bears on D-10 and D-03). References 31, 22 and 37 could be reached at the record level only.
