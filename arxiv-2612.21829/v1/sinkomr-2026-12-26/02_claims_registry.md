# Claims registry

## Group A: Measurement and tracking

### A-01
- **Text (verbatim):** "its kinetics are hard to isolate because the standard readout, photoluminescence (PL) imaging, requires above-bandgap excitation that itself drives degradation"
- **Location:** Abstract, p. 1
- **Type:** citation
- **Tier:** 1, established concern in the field
- **Headline:** no
- **Evidence offered in the paper:** asserted; cites [17], [18] in the Introduction
- **References cited for it:** [17], [18]
- **Supplementary material:** not needed

### A-02
- **Text (verbatim):** "Because iSCAT relies on elastic scattering of below-bandgap light rather than above-bandgap absorption [28][29]. it probes the sample without photoexciting it"
- **Location:** Introduction, p. 3
- **Type:** method
- **Tier:** 1, standard optics
- **Headline:** no
- **Evidence offered in the paper:** probe wavelength 760 nm (p. 5)
- **References cited for it:** [28], [29]
- **Supplementary material:** not needed
- **Checklist items:** P-11

### A-03
- **Text (verbatim):** "together with simultaneous PL to track degradation fronts in (PEA)2PbI4 flakes with superresolution precision"
- **Location:** Abstract, p. 1
- **Type:** method
- **Tier:** 1, edge localization below the diffraction limit is routine with good signal
- **Headline:** yes
- **Evidence offered in the paper:** SI jitter estimate, p. 21
- **Supplementary material:** partly needed, available (in the PDF)
- **Checklist items:** P-9

### A-04
- **Text (verbatim):** "We therefore base the kinetic analysis on the iSCAT data, which we find more reliable thanks to its higher SNR and acquisition speed"
- **Location:** Results, p. 6-7
- **Type:** method
- **Tier:** 1, routine instrument comparison
- **Headline:** no
- **Evidence offered in the paper:** 10x longer PL exposure (Methods); SI jitter
- **Supplementary material:** partly needed, available (in the PDF)
- **Checklist items:** P-9

### A-05
- **Text (verbatim):** "Both iSCAT and PL images confirm that perovskite degradation is localized at the edges of the material, where it is exposed to oxygen and moisture"
- **Location:** Results, p. 5
- **Type:** observation
- **Tier:** 1, known for layered perovskites
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1
- **References cited for it:** [34]
- **Supplementary material:** not needed
- **Checklist items:** P-4

### A-06
- **Text (verbatim):** "while the PL front position still agrees with iSCAT throughout the experiment"
- **Location:** Results, p. 6-7
- **Type:** comparison
- **Tier:** 1, consistency between two channels
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-5

## Group B: Edge kinetics under LED illumination

### B-01
- **Text (verbatim):** "Under uniform 385 nm illumination, degradation advances from the flake edges at 80–100 nm/s and slows to below 50 nm/s as the front progresses"
- **Location:** Abstract, p. 1
- **Type:** quantity
- **Tier:** 1, a measured rate for stated conditions
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2a,b
- **Supplementary material:** not needed
- **Checklist items:** P-13

### B-02
- **Text (verbatim):** "for both PL and iSCAT, the front does not advance at constant velocity (r ∝ t; Figure 2b) but rather shows a monotonically decreasing average speed"
- **Location:** Results, p. 5
- **Type:** observation
- **Tier:** 1, directly visible
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a,b
- **Supplementary material:** not needed
- **Checklist items:** P-5

### B-03
- **Text (verbatim):** "this model does not reproduce the measured slowdown and clearly overestimates the initial speed of the iSCAT front (Figure 2a,b, dashed lines)"
- **Location:** Results, p. 5
- **Type:** model
- **Tier:** 1, a fit comparison
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a,b dashed lines
- **Supplementary material:** not needed
- **Checklist items:** P-7

### B-04
- **Text (verbatim):** "a behavior captured by a Deal–Grove model of oxidation limited by transport through the degraded layer"
- **Location:** Abstract, p. 1
- **Type:** interpretation
- **Tier:** 2, assigns a mechanism to a curve shape
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2a,b solid lines; fitted τ
- **References cited for it:** [35], [36]
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7

### B-05
- **Text (verbatim):** "We attribute this to the lower signal-to-noise ratio of the PL channel (10× longer exposure, Methods) and to PL changes that are not tied to the structural front"
- **Location:** Results, p. 6
- **Type:** interpretation
- **Tier:** 1, explanation of a fit discrepancy
- **Headline:** no
- **Evidence offered in the paper:** exposure ratio
- **Supplementary material:** not needed
- **Checklist items:** P-8

### B-06
- **Text (verbatim):** "DP L = 0.17 ± .02 µm2 s−1 , and Discat = 0.25 ± 0.03 µm2 s−1 ) which can be used to estimate a lower bound for the diffusion of the reactive species as D = B/2"
- **Location:** Results, p. 7
- **Type:** quantity
- **Tier:** 2, a transport coefficient drawn from one fit
- **Headline:** no
- **Evidence offered in the paper:** Deal-Grove fit
- **References cited for it:** [35]
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-8

### B-07
- **Text (verbatim):** "It exceeds reported ionic diffusion in M AP bI3 [37] by more than three orders of magnitude"
- **Location:** Results, p. 7
- **Type:** comparison
- **Tier:** 1, an arithmetic comparison
- **Headline:** no
- **Evidence offered in the paper:** D value against [37]
- **References cited for it:** [37]
- **Depends on:** B-06
- **Supplementary material:** not needed

### B-08
- **Text (verbatim):** "This suggests that reactive species transport occurs through the degraded, more porous, regions rather than through the perovksite lattice"
- **Location:** Results, p. 7
- **Type:** interpretation
- **Tier:** 2, structural inference
- **Headline:** no
- **Evidence offered in the paper:** size of D
- **Depends on:** B-06
- **Supplementary material:** not needed
- **Checklist items:** P-6

## Group C: Point-source (laser) experiments

### C-01
- **Text (verbatim):** "Outside the laser spot, the sample is illuminated only by the iSCAT probe, so degradation is confined to the vicinity of the spot"
- **Location:** Results, p. 8
- **Type:** method
- **Tier:** 1, description of the excitation geometry
- **Headline:** no
- **Evidence offered in the paper:** asserted; SI Fig. S7 shows the measured pump
- **Supplementary material:** partly needed, available (in the PDF)
- **Checklist items:** P-13

### C-02
- **Text (verbatim):** "with a spot width of FWHM = 250 nm measured directly from raw, unfiltered images"
- **Location:** Results, p. 8
- **Type:** quantity
- **Tier:** 1, instrument parameter
- **Headline:** no
- **Evidence offered in the paper:** asserted; SI Fig. S7
- **Supplementary material:** partly needed, available (in the PDF)
- **Checklist items:** P-17

### C-03
- **Text (verbatim):** "Under localized excitation, degradation proceeds considerably more slowly than observed previously at the edge, with the front propagating less than 2 µm in about 3 min"
- **Location:** Results, p. 8
- **Type:** observation
- **Tier:** 1, directly measured
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a,b,e
- **Supplementary material:** not needed

### C-04
- **Text (verbatim):** "These preferred directions are not reproducible across datasets but differ from flake to flake, indicating that they originate from the local structure of each crystal"
- **Location:** Results, p. 8-9
- **Type:** interpretation
- **Tier:** 1, modest inference
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3e, Fig. S4
- **Supplementary material:** partly needed, available (in the PDF)
- **Checklist items:** P-6

### C-05
- **Text (verbatim):** "The two-step model describes the data better than the DG model for all directions and datasets measured"
- **Location:** Results, p. 9
- **Type:** comparison
- **Tier:** 1, a fit comparison
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c, Figs. S2, S5, S6
- **Supplementary material:** not needed
- **Checklist items:** P-7

### C-06
- **Text (verbatim):** "Specifically, the double-linear model fits the data with an rms deviation of 22 nm, against 126 nm for DG, thus ∆ BIC = +955 in favour of the double-linear model"
- **Location:** Results, p. 9
- **Type:** quantity
- **Tier:** 1, fit statistics
- **Headline:** no
- **Evidence offered in the paper:** stated; Figs. 3c, S2, S6
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-8

### C-07
- **Text (verbatim):** "followed by a slow (∼1–3 nm/s), linear and anisotropic expansion of the degraded region"
- **Location:** Abstract, p. 1
- **Type:** observation
- **Tier:** 2, the central observation of the interior experiment
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3b-d, S1, S2
- **Supplementary material:** not needed
- **Checklist items:** P-1

### C-08
- **Text (verbatim):** "a fast, power-dependent initial stage near the laser spot"
- **Location:** Abstract, p. 1
- **Type:** observation
- **Tier:** 2, a dependence on a control variable
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3c insets, Fig. 4b
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-5

### C-09
- **Text (verbatim):** "whereas the fast velocity varies by less than a factor of 2 (47.2–74.7 nm s−1 ), as expected for a component driven directly by the laser"
- **Location:** Results, p. 10
- **Type:** quantity
- **Tier:** 1, a number read from a fit
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3d
- **Supplementary material:** not needed
- **Checklist items:** P-2

### C-10
- **Text (verbatim):** "the crossover occurs at a radius where the accumulated dose reaches approximately 1 µJ µm−2 in all datasets, indicating that it is driven directly by excitation within the laser spot"
- **Location:** Results, p. 10
- **Type:** quantity
- **Tier:** 2, the quantitative support for a dose mechanism
- **Headline:** no
- **Evidence offered in the paper:** SI Fig. S7
- **Depends on:** C-08
- **Supplementary material:** partly needed, available (in the PDF)
- **Checklist items:** P-8

### C-11
- **Text (verbatim):** "The slow stage, which proceeds outside the directly illuminated region, does not depend on the power: the mean vs stays at 1–2.6 nm s−1 between 1.3 and 18µW"
- **Location:** Results, p. 10
- **Type:** observation
- **Tier:** 2, a null dependence
- **Headline:** no
- **Evidence offered in the paper:** SI Fig. S1
- **Supplementary material:** partly needed, available (in the PDF)
- **Checklist items:** P-1

### C-12
- **Text (verbatim):** "the slow velocity varies by nearly a factor of 5 between directions (0.39– 1.9 nm s−1 )"
- **Location:** Results, p. 10
- **Type:** quantity
- **Tier:** 1, read from a fit
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3d
- **Supplementary material:** not needed

### C-13
- **Text (verbatim):** "For the most part, the slow component of the fit remains mostly unaffected by the threshold level"
- **Location:** SI, p. 22
- **Type:** method
- **Tier:** 1, a robustness check
- **Headline:** no
- **Evidence offered in the paper:** Fig. S3
- **Supplementary material:** partly needed, available (in the PDF)

### C-14
- **Text (verbatim):** "As a first approximation, the Gaussian profile does a good job at estimating the crossover (final) radius for the two lower powers, but fails at the highest power"
- **Location:** SI, p. 23
- **Type:** model
- **Tier:** 1, a modelling remark
- **Headline:** no
- **Evidence offered in the paper:** Fig. S7
- **Supplementary material:** partly needed, available (in the PDF)
- **Checklist items:** P-2

## Group D: Encapsulation and environment

### D-01
- **Text (verbatim):** "single-point-source experiments already probe the interior of the flake which is shielded from the environment by the surrounding material"
- **Location:** Results, p. 10
- **Type:** interpretation
- **Tier:** 2, premise of the intrinsic pathway
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-12

### D-02
- **Text (verbatim):** "we repeat the LED measurements on flakes isolated from the atmosphere by encapsulation"
- **Location:** Results, p. 10
- **Type:** method
- **Tier:** 2, the control on which the environmental argument rests
- **Headline:** no
- **Evidence offered in the paper:** drop-cast PMMA A2, 100 °C, 5 min
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-12

### D-03
- **Text (verbatim):** "In contrast to the unencapsulated samples, the DG model no longer describes the data; instead, both PL and iSCAT show a linear advance of the front"
- **Location:** Results, p. 10-11
- **Type:** observation
- **Tier:** 2, a change of kinetic law
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a
- **Supplementary material:** not needed
- **Checklist items:** P-7

### D-04
- **Text (verbatim):** "Edges of PMMA-encapsulated flakes also show linear propagation at 1–10 nm/s, matching the slow interior stage"
- **Location:** Abstract, p. 1
- **Type:** quantity
- **Tier:** 1, measured rates
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4a,b
- **Supplementary material:** not needed
- **Checklist items:** P-1

### D-05
- **Text (verbatim):** "with the slow component in the laser experiments and the edge velocity in the encapsulated samples (1 − 10 cm2 s−1 ) overlaps with the slow component of the laser experiments (0 − 2.6 cm2 s−1 )"
- **Location:** Results, p. 11
- **Type:** quantity
- **Tier:** 1, stated values
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b
- **Supplementary material:** not needed
- **Checklist items:** P-2

### D-06
- **Text (verbatim):** "and an over an order of magnitude below air-exposed edges"
- **Location:** Abstract, p. 1; Conclusion, p. 11
- **Type:** comparison
- **Tier:** 1, a ratio
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b
- **Supplementary material:** not needed
- **Checklist items:** P-8

### D-07
- **Text (verbatim):** "Perovskites, however, also degrade under inert atmospheres [38][39], suggesting that diffusion-like processes may contribute as well"
- **Location:** Results, p. 8
- **Type:** citation
- **Tier:** 1, background from literature
- **Headline:** no
- **Evidence offered in the paper:** [38], [39]
- **References cited for it:** [38], [39]
- **Supplementary material:** not needed

## Group E: Conclusions and availability

### E-01
- **Text (verbatim):** "These results show that exposure to the atmosphere sets the degradation dynamics at flake edges"
- **Location:** Abstract, p. 1
- **Type:** interpretation
- **Tier:** 2, causal statement from a two-group comparison
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2, Fig. 4
- **Depends on:** D-02, D-03, D-06
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-13

### E-02
- **Text (verbatim):** "we attribute to defect-assisted degradation within the material, independent of environmental species"
- **Location:** Conclusion, p. 11
- **Type:** interpretation
- **Tier:** 2, the intrinsic pathway named in the title
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3, Fig. 4
- **References cited for it:** [40]
- **Depends on:** C-07, D-01, D-02
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-6, P-12

### E-03
- **Text (verbatim):** "they establish iSCAT as a spatially resolved probe of degradation kinetics that complements PL"
- **Location:** Abstract, p. 1
- **Type:** significance
- **Tier:** 1, iSCAT is an established technique applied to a new use
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1-3
- **Supplementary material:** not needed
- **Checklist items:** P-14

### E-04
- **Text (verbatim):** "These results show that encapsulation fundamentally changes the degradation kinetics of perovskites"
- **Location:** Conclusion, p. 11
- **Type:** significance
- **Tier:** 2, generalizes beyond the material
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **Depends on:** D-03
- **Supplementary material:** not needed
- **Checklist items:** P-3

### E-05
- **Text (verbatim):** "Codes to load and analyze the data and produce all figures contained in the manuscript are available at https://github.com/EaRodriguez3/iSCAT_degradation"
- **Location:** Data availability, p. 14
- **Type:** method
- **Tier:** 1, availability statement
- **Headline:** no
- **Evidence offered in the paper:** repository link
- **Supplementary material:** not needed
- **Checklist items:** P-10

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Light-induced degradation is a major barrier…" | A-01 |
| Abstract 2: "Here we use interferometric scattering…" | A-02, A-03 |
| Abstract 3: "Under uniform 385 nm illumination…" | B-01, B-04 |
| Abstract 4: "Away from the edges, a focused 405 nm laser…" | C-07, C-08, E-02 |
| Abstract 5: "Edges of PMMA-encapsulated flakes…" | D-04, D-06 |
| Abstract 6: "These results show that exposure to the atmosphere…" | E-01, E-03 |
| Conclusion 1: "we have used iSCAT … complementary techniques" | E-03 |
| Conclusion 2: "both techniques show that degradation starts at the flake edges and follows Deal-Grove kinetics…" | A-05, B-04 |
| Conclusion 3: "both encapsulated flakes and the flake interior show a linear front propagation…" | C-07, D-03, D-06, E-02 |
| Conclusion 4: "encapsulation fundamentally changes…" | E-04, E-03 |
| Conclusion 5-6: "this paper aims to position iSCAT… well positioned to study phase transitions" | E-03 (statement of aim and outlook) |

## Reading list for Phase 4

[34], [18], [38], [36], [37], [35], [39], [29], [40], [19].
