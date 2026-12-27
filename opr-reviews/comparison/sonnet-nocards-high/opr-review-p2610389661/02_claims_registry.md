# Phase 3 input: Claims registry

37 claims in 6 groups (A: 7, B: 4, C: 4, D: 5, E: 10, F: 7). Quotes are verbatim from the extracted text of the PDF (superscript reference numbers appear glued to the preceding word, as in the extraction); `...` joins two quoted passages. Headline claims are those the title and abstract depend on.


## Group A: Samples and crystal structure under pressure (single-crystal x-ray diffraction)

### A-01
- **Text (verbatim):** "Phase purity was confirmed by powder x-ray diffraction, and the chemical composition was verified by energy-dispersive x-ray spectroscopy (SEM/EDX) and scanning transmission electron microscopy (STEM/EDX)23 ... All measurements reported here were performed on samples from the same synthesis batch."
- **Location:** Methods, Sample synthesis (p. 6); also Results, Transport (p. 3)
- **Type:** method
- **Tier:** 1, routine sample characterisation statement
- **Headline:** no
- **Evidence offered in the paper:** asserted; characterisation data are in ref 23, not shown here
- **References cited for it:** [23]
- **Supplementary material:** not needed for the statement, but its evidence lies in ref 23, which was not available
- **Checklist items:** P-1, P-16

### A-02
- **Text (verbatim):** "the presence of reflections violating the C-centering extinction conditions (h + k ̸= 2n) of the higher-symmetry Cmcm group confirms the low symmetry of the ambient-pressure phase [Fig. 1(a)] ... Upon increasing pressure to 1.5 GPa, these specific reflections vanish completely [Fig. 1(b)]"
- **Location:** Results, Low-pressure structural transition (p. 2); Fig. 1
- **Type:** observation
- **Tier:** 2, a symmetry change under pressure, standard evidence is a reciprocal-space map plus refinement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1a,b; Table S1 (Pb21m refinement at 0.3 GPa, Cmcm at 1.5 GPa and above)
- **References cited for it:** [23]
- **Supplementary material:** partly needed (Table S1, available)
- **Checklist items:** P-18, P-19, P-6

### A-03
- **Text (verbatim):** "Our data reveal a clear structural phase transition near 1 GPa."
- **Location:** Results, Low-pressure structural transition (p. 2)
- **Type:** interpretation
- **Tier:** 2, a structural transition in a compound whose ambient low-temperature symmetry is stated in the authors' own earlier paper
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1 and Table S1 (only 0.3 and 1.5 GPa bracket it)
- **References cited for it:** [23], [24]
- **Depends on:** A-02
- **Supplementary material:** partly needed (available)
- **Checklist items:** P-12, P-22

### A-04
- **Text (verbatim):** "our measurements confirm that the Cmcm symmetry remains stable upon further compression, with no further structural transitions observed up to the highest investigated pressure of 16.5 GPa"
- **Location:** Results, Low-pressure structural transition (p. 2); Table S1
- **Type:** observation
- **Tier:** 1, absence of further transitions, consistent with earlier room-temperature powder diffraction
- **Headline:** no
- **Evidence offered in the paper:** Table S1: Cmcm refined at 1.5, 5.5, 10, 12.5 and 16.5 GPa
- **Depends on:** A-02
- **Supplementary material:** partly needed (available)
- **Checklist items:** P-22

### A-05
- **Text (verbatim):** "First, the transition pressure (∼ 1 GPa) coincides remarkably well with the previously reported anomaly in the pressure dependence of the Néel temperature TN and a localized jump in the ordered magnetic moment24"
- **Location:** Results, Low-pressure structural transition (p. 2)
- **Type:** comparison
- **Tier:** 2, comparison with a single prior report whose anomaly was not reproduced by a later study
- **Headline:** no
- **Evidence offered in the paper:** comparison with ref 24 only; the paper's own neutron data start at 2 GPa
- **References cited for it:** [24]
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-12

### A-06
- **Text (verbatim):** "This transition corresponds to a straightening of the Fe-ladder framework and an increase in the overall symmetry of the Fe-S coordination environment."
- **Location:** Results, Low-pressure structural transition (p. 2); Fig. S1
- **Type:** observation
- **Tier:** 1, description of refined geometry
- **Headline:** no
- **Evidence offered in the paper:** Fig. S1 (bond-angle variance and Fe-Fe distances against pressure); Table S1
- **Depends on:** A-02
- **Supplementary material:** needed (Fig. S1, available)
- **Checklist items:** P-18

### A-07
- **Text (verbatim):** "The transition to the Cmcm phase thus provides a natural structural basis for the reinforcement of magnetic correlations observed in this pressure range, as the straightening of the Fe-S-Fe angle enhances superexchange interactions"
- **Location:** Results, Low-pressure structural transition (p. 2)
- **Type:** interpretation
- **Tier:** 2, causal link between a structural change and magnetic reinforcement
- **Headline:** no
- **Evidence offered in the paper:** asserted; no exchange calculation, no measured angle dependence of the exchange
- **Depends on:** A-03, A-05
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-14


## Group B: Long-range magnetic order under pressure (powder neutron diffraction)

### B-01
- **Text (verbatim):** "The pressure uncertainty for each data point is smaller than 0.3 GPa"
- **Location:** Results, Persistence of long-range magnetic order (p. 2); SI Note 2; Methods (p. 6)
- **Type:** method
- **Tier:** 1, a stated measurement uncertainty
- **Headline:** no
- **Evidence offered in the paper:** Pb lattice parameter with the EOS of ref 40; SI gives 2 +/- 0.3, 5.5 +/- 0.3, 7.7 +/- 0.2, 9.9 +/- 0.2 GPa
- **References cited for it:** [40]
- **Supplementary material:** partly needed (SI, available)
- **Checklist items:** P-3, P-4, P-5, P-25

### B-02
- **Text (verbatim):** "Our results show that the stripe-type AFM structure remains remarkably robust up to 7.7 GPa (Fig. 2)."
- **Location:** Results, Persistence of long-range magnetic order (p. 2); Fig. 2; Fig. S2
- **Type:** observation
- **Tier:** 2, a new high-pressure magnetic result needing diffraction evidence at several pressures
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2, Fig. S2, Table S2: magnetic (1/2,1/2,1) peak present at 2, 5.5 and 7.7 GPa, absent at 9.9 GPa
- **References cited for it:** [16], [24]
- **Depends on:** B-01
- **Supplementary material:** partly needed (Fig. S2, Table S2, available)
- **Checklist items:** P-27, P-3, P-9, P-19

### B-03
- **Text (verbatim):** "the long-range ordered moment, µord , remains nearly constant at 1.4 ± 0.2 µB until it is abruptly suppressed between 7.7 and 9.9 GPa."
- **Location:** Results, Persistence of long-range magnetic order (p. 2); Table S2; Fig. 3b
- **Type:** quantity
- **Tier:** 2, a derived moment from a single reflection in a pressure cell
- **Headline:** no
- **Evidence offered in the paper:** Table S2 (1.4(2), 1.4(2), 1.3(2), none); Fig. 3b
- **Depends on:** B-02, B-01
- **Supplementary material:** partly needed (Table S2, available)
- **Checklist items:** P-3, P-4, P-21, P-27

### B-04
- **Text (verbatim):** "Surprisingly, the magnetic reflections do not show significant broadening or a gradual decrease in intensity that would suggest simple melting of the magnetic order."
- **Location:** Results, Persistence of long-range magnetic order (p. 2); Fig. 2
- **Type:** observation
- **Tier:** 2, comparison of peak shape and intensity across patterns from two instruments
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2 (patterns rescaled to a common wavelength, offset, no stated intensity normalisation); SI text 'nearly constant intensity'
- **Depends on:** B-02
- **Supplementary material:** partly needed (available)
- **Checklist items:** P-9, P-18, P-23


## Group C: Local magnetic moment (Fe Kbeta x-ray emission spectroscopy)

### C-01
- **Text (verbatim):** "XES is an element-selective local probe that measures the local magnetic moment via the exchange interaction between the Fe 3p core hole and the entire 3d valence shell25–29"
- **Location:** Results, Pressure evolution of the local magnetic moment (p. 3); Methods (p. 7)
- **Type:** method
- **Tier:** 1, standard use of Fe Kbeta emission as a local-spin probe
- **Headline:** no
- **Evidence offered in the paper:** citations only (refs 25-29)
- **References cited for it:** [25]-[29]
- **Supplementary material:** not needed
- **Checklist items:** P-26

### C-02
- **Text (verbatim):** "By 5 GPa, the local moment is already reduced to half its ambient-pressure value, and at 8 GPa it falls to 30% of its initial value ... Above 10 GPa, the local moment reaches a plateau at approximately 20% of its ambient-pressure value."
- **Location:** Results, Pressure evolution of the local magnetic moment (p. 3); Fig. 3b
- **Type:** quantity
- **Tier:** 2, numbers read from an IAD analysis normalised to ambient pressure
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b (S/S0 about 0.55 at 5.3 GPa, 0.30 at 7.1 GPa, 0.43 at 9.4 GPa, 0.13-0.25 at 12-20 GPa)
- **References cited for it:** [28]
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-23, P-26

### C-03
- **Text (verbatim):** "the XES spectra reveal a dramatic and continuous suppression of the local magnetic moment ... decreases steadily from ambient pressure"
- **Location:** Results, Pressure evolution of the local magnetic moment (p. 3); Fig. 3b
- **Type:** observation
- **Tier:** 1, description of a trend in the plotted points
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-23

### C-04
- **Text (verbatim):** "the local iron magnetic moment is suppressed by nearly 80%"
- **Location:** Abstract; Results, Pressure evolution of the local magnetic moment (p. 3); Fig. 3b
- **Type:** quantity
- **Tier:** 2, a headline number from a normalised quantity at 300 K
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3b: S/S0 about 0.13-0.25 above 12 GPa
- **References cited for it:** [28], [29]
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-26, P-17, P-14


## Group D: Transport and superconductivity

### D-01
- **Text (verbatim):** "Around 7 GPa, a high-temperature metallic response develops while a low-temperature semiconducting behavior persists, indicating incomplete metallization."
- **Location:** Results, Transport and superconductivity (p. 3); Fig. 4a
- **Type:** observation
- **Tier:** 1, description of resistivity curves
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a (7.5 GPa: weakly temperature-dependent above 100 K, rise on cooling below about 50 K)
- **References cited for it:** [9], [11]
- **Supplementary material:** not needed
- **Checklist items:** P-18

### D-02
- **Text (verbatim):** "Superconductivity emerges from this anomalous normal state with an onset Tc ≈ 10 K at 7.5 GPa, strongly enhanced to approximately 22 K at 8.2 GPa."
- **Location:** Results, Transport and superconductivity (p. 3); Fig. 4b
- **Type:** observation
- **Tier:** 2, a new superconducting window at lower pressure than earlier reports
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4b only: rho drops from 1.58 to about 0.67 mOhm cm below 22 K at 8.2 GPa, and from 2.27 to about 2.2 below 10 K at 7.5 GPa; no zero resistance, field, current or susceptibility data
- **References cited for it:** [9], [10]
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-24, P-15, P-20, P-25

### D-03
- **Text (verbatim):** "Notably, superconductivity is observed at 7.5 and 8.2 GPa and is absent at 5.5 and 9.8 GPa. ... Taking the midpoints between these pressures as bounds, the superconducting range extends from 6.5 ± 1 GPa to 9.0 ± 0.8 GPa"
- **Location:** Results, Transport and superconductivity (p. 5); Fig. 4
- **Type:** quantity
- **Tier:** 2, derived range from four pressures
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a (7 pressures; 5.5, 7.5, 8.2, 9.8 GPa bear on the range); arithmetic from midpoints
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-17, P-22, P-25

### D-04
- **Text (verbatim):** "At higher pressures (9.8 and 12 GPa), the low-temperature resistivity follows Fermi-liquid behavior (ρ ∝ AT 2 ), with the quadratic coefficient A increasing from 9.3 × 10−6 mΩ cm K−2 at 9.8 GPa to 12.7 × 10−6 mΩ cm K−2 at 12 GPa"
- **Location:** Results, Transport and superconductivity (p. 5); Fig. S3; Methods (p. 7)
- **Type:** quantity
- **Tier:** 1, a standard quadratic fit of low-temperature resistivity
- **Headline:** no
- **Evidence offered in the paper:** Fig. S3 (A = 9.29e-6 and 1.27e-5 mOhm cm K^-2 printed; fit over 2-40 K)
- **Supplementary material:** needed (Fig. S3, available)
- **Checklist items:** P-3, P-17, P-22, P-23

### D-05
- **Text (verbatim):** "Although Daphne 7373 undergoes a liquid-to-solid transition near 2.2 GPa at room temperature44 , it maintains a quasi-hydrostatic environment well into the GPa range."
- **Location:** Methods, Electrical resistivity under pressure (p. 7)
- **Type:** method
- **Tier:** 1, a pressure-medium statement supported by one citation
- **Headline:** no
- **Evidence offered in the paper:** cites ref 44, whose abstract does not list Daphne 7373
- **References cited for it:** [44]
- **Supplementary material:** not needed
- **Checklist items:** P-25, P-5


## Group E: Coexistence, decoupling and the orbital-selective interpretation

### E-01
- **Text (verbatim):** "and overlaps with the pressure range in which neutron diffraction still detects long-range antiferromagnetic order."
- **Location:** Results, Transport and superconductivity (p. 5)
- **Type:** comparison
- **Tier:** 2, a comparison across separate experiments on the central question
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2 (order at 7.7, none at 9.9 GPa) and Fig. 4 (SC at 7.5, 8.2 GPa); different cells, media, temperatures and pressure gauges
- **Depends on:** B-02, B-03, D-02, D-03
- **Supplementary material:** not needed
- **Checklist items:** P-25, P-13, P-28, P-16

### E-02
- **Text (verbatim):** "Superconductivity therefore sets in while long-range antiferromagnetic order is still present, showing that the two phases coexist."
- **Location:** Abstract; Results, Transport and superconductivity (p. 5); Discussion (p. 6)
- **Type:** interpretation
- **Tier:** 3, coexistence of superconductivity and static stripe order would change the accepted picture for this compound (order lost before superconductivity)
- **Headline:** yes
- **Evidence offered in the paper:** inference from E-01; no measurement of both in one sample, no superconducting volume fraction, no test of phase separation
- **References cited for it:** [33]
- **Depends on:** D-02, E-01, B-02
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-13, P-8, P-28, P-20

### E-03
- **Text (verbatim):** "This striking decoupling — the collapse of the total local moment probed by XES against the constant ordered moment"
- **Location:** Abstract; Results, Pressure evolution of the local magnetic moment (p. 3); Fig. 3b
- **Type:** observation
- **Tier:** 2, comparison of two probes measured at different temperatures, in different cells
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3b (two vertical axes; XES at 300 K, neutrons at 10-20 K)
- **Depends on:** B-03, C-02
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-18, P-26, P-8

### E-04
- **Text (verbatim):** "This dichotomy points to an orbital-selective mechanism, where specific Fe 3d electrons remain localized to sustain magnetism while others delocalize to form the itinerant and superconducting state."
- **Location:** Abstract; Results (p. 3); Discussion (pp. 5-6)
- **Type:** interpretation
- **Tier:** 2, a new interpretation inside the established orbital-selective Mott framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3b and Fig. 2 read as an orbital-selective picture; the Discussion states that no probe is orbital-resolved and that the picture is 'the most natural interpretation'
- **References cited for it:** [17]-[22], [32]
- **Depends on:** E-03, B-03
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-13, P-26

### E-05
- **Text (verbatim):** "This persistence suggests that the localized electrons responsible for the magnetic order are shielded from the initial effects of metallization reported in the literature9 , maintaining a stable magnetic skeleton even as the system approaches superconductivity."
- **Location:** Results, Persistence of long-range magnetic order (p. 2)
- **Type:** interpretation
- **Tier:** 2, a mechanistic reading of the neutron result
- **Headline:** no
- **Evidence offered in the paper:** inference from B-02, B-03; no orbital information
- **References cited for it:** [9]
- **Depends on:** B-03, E-04
- **Supplementary material:** not needed
- **Checklist items:** P-8

### E-06
- **Text (verbatim):** "enhancing the density of states at the Fermi level ... Once a sufficient density of itinerant states is achieved, superconductivity emerges."
- **Location:** Discussion (pp. 5-6)
- **Type:** interpretation
- **Tier:** 2, a proposed route to superconductivity
- **Headline:** no
- **Evidence offered in the paper:** asserted; no density-of-states measurement or calculation for BaFe2S3
- **References cited for it:** [32]
- **Depends on:** E-04
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-14

### E-07
- **Text (verbatim):** "This orbital-selective framework can reconcile the persistence of magnetism with the emergence of superconductivity, without the need to invoke phase separation33 or fine-tuned magnetic quantum criticality34–36 ."
- **Location:** Discussion (p. 6)
- **Type:** interpretation
- **Tier:** 3, a claim to exclude the ordinary explanation of coexistence
- **Headline:** no
- **Evidence offered in the paper:** asserted; refs 33-36 concern other compounds; no test for phase separation (no volume fractions, no spatially resolved or single-sample probe)
- **References cited for it:** [33]-[36]
- **Depends on:** E-02
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-28

### E-08
- **Text (verbatim):** "In the selenide, the ordered moment under pressure stabilizes at a higher value of about 2.8 µB 22 , which may indicate a larger fraction of localized electrons."
- **Location:** Discussion (p. 6)
- **Type:** citation
- **Tier:** 1, a number taken from a cited work
- **Headline:** no
- **Evidence offered in the paper:** cites ref 22 only
- **References cited for it:** [22]
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-14

### E-09
- **Text (verbatim):** "Conversely, the higher Tc of BaFe2 S3 could reflect a larger proportion of itinerant electrons and a higher density of states at the Fermi level."
- **Location:** Discussion (p. 6)
- **Type:** interpretation
- **Tier:** 1, a hedged speculation the authors call tentative
- **Headline:** no
- **Evidence offered in the paper:** asserted; 'tentative correlation, based on only two compounds'
- **Depends on:** E-08
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-8

### E-10
- **Text (verbatim):** "This makes BaFe2 S3 a model system for orbital-selective physics in low-dimensional correlated materials, and more broadly a rare example in which superconductivity and magnetism coexist through the selective evolution of multiorbital electronic states."
- **Location:** Discussion (p. 6)
- **Type:** significance
- **Tier:** 2, a significance claim resting on the coexistence and orbital-selective claims
- **Headline:** no
- **Evidence offered in the paper:** rests on E-02 and E-04
- **Depends on:** E-02, E-04
- **Supplementary material:** not needed
- **Checklist items:** P-14


## Group F: Statements imported from the literature, and novelty

### F-01
- **Text (verbatim):** "At ambient pressure, it is a Mott insulator displaying stripe-type antiferromagnetic order below TN ≈ 120 K, with an ordered moment of about 1.3–1.5 µB per Fe16"
- **Location:** Introduction (p. 1); Fig. 3b (point at 0 GPa)
- **Type:** citation
- **Tier:** 1, a background value attributed to a reference
- **Headline:** no
- **Evidence offered in the paper:** cites ref 16, whose cited record is a paper on Ba1-xKxFe2Se3
- **References cited for it:** [16]
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-1

### F-02
- **Text (verbatim):** "Applying pressure drives BaFe2 S3 through an insulator-to-metal transition and into a superconducting state with Tc ≈ 24 K9"
- **Location:** Introduction (p. 1)
- **Type:** citation
- **Tier:** 1, a background value attributed to a reference
- **Headline:** no
- **Evidence offered in the paper:** cites ref 9
- **References cited for it:** [9]
- **Supplementary material:** not needed
- **Checklist items:** P-16

### F-03
- **Text (verbatim):** "These materials are the first iron-based superconductors lacking a two-dimensional square lattice"
- **Location:** Introduction (p. 1)
- **Type:** citation
- **Tier:** 1, a background statement of priority
- **Headline:** no
- **Evidence offered in the paper:** cites refs 9-11
- **References cited for it:** [9]-[11]
- **Supplementary material:** not needed
- **Checklist items:** P-14

### F-04
- **Text (verbatim):** "theoretical studies to predict that BaFe2 X3 lies close to an orbital-selective Mott phase, in which some 3d orbitals are Mott localized while others remain metallic17–20 , with supporting spectroscopic evidence21"
- **Location:** Introduction (pp. 1-2)
- **Type:** citation
- **Tier:** 1, background statement of the theoretical framework
- **Headline:** no
- **Evidence offered in the paper:** cites refs 17-21
- **References cited for it:** [17]-[21]
- **Supplementary material:** not needed
- **Checklist items:** P-14

### F-05
- **Text (verbatim):** "Multiorbital Hubbard and density-matrix renormalization group calculations show that Hund’s coupling and anisotropic hopping can stabilize a state where stripe magnetism coexists with partially itinerant carriers20"
- **Location:** Introduction (p. 2)
- **Type:** citation
- **Tier:** 1, a background statement attributed to one reference
- **Headline:** no
- **Evidence offered in the paper:** cites ref 20 (an LDA+DMFT paper on the paramagnetic Mott transition)
- **References cited for it:** [20]
- **Supplementary material:** not needed
- **Checklist items:** P-14

### F-06
- **Text (verbatim):** "In the related compound BaFe2 Se3 , resonant inelastic x-ray scattering and neutron experiments suggest a reduction of the local moment under pressure without a proportional suppression of magnetic order22"
- **Location:** Introduction (p. 2)
- **Type:** citation
- **Tier:** 1, a background statement attributed to one reference
- **Headline:** no
- **Evidence offered in the paper:** cites ref 22
- **References cited for it:** [22]
- **Supplementary material:** not needed
- **Checklist items:** P-16

### F-07
- **Text (verbatim):** "Previous studies were limited to low pressure16, 24"
- **Location:** Results, Persistence of long-range magnetic order (p. 2)
- **Type:** citation
- **Tier:** 1, a statement of the state of the field, bearing on novelty
- **Headline:** no
- **Evidence offered in the paper:** cites refs 16 and 24
- **References cited for it:** [16], [24]
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Understanding how superconductivity emerges..." | none (motivation, no testable claim) |
| Abstract 2: "The quasi-one-dimensional spin-ladder compound BaFe2 S3 serves as..." | F-03, E-10 |
| Abstract 3: "Here, we combine high-pressure x-ray and neutron diffraction..." | A-02, A-04, B-02, C-02, D-01 |
| Abstract 4: "We observe a striking pressure-induced decoupling..." | B-02, B-03, C-04, E-03 |
| Abstract 5: "This dichotomy points to an orbital-selective mechanism..." | E-04 |
| Abstract 6: "Superconductivity emerges while long-range magnetic order is still present..." | D-02, D-03, E-01, E-02, E-04 |
| Introduction: "At ambient pressure, it is a Mott insulator..." | F-01, F-02 |
| Introduction: "These materials are the first iron-based superconductors..." | F-03 |
| Introduction: "...theoretical studies to predict that BaFe2 X3 lies close to an orbital-selective Mott phase..." and "Multiorbital Hubbard and density-matrix..." | F-04, F-05 |
| Introduction: "In the related compound BaFe2 Se3 , resonant inelastic x-ray scattering..." | F-06 |
| Results, structure: "Our data reveal a clear structural phase transition near 1 GPa." and following | A-02, A-03, A-04, A-05, A-06, A-07 |
| Results, neutrons: "Our results show that the stripe-type AFM structure remains..." and "Previous studies were limited..." | B-01, B-02, B-03, B-04, E-05, F-07 |
| Results, XES: "As shown in Fig. 3, the XES spectra reveal..." | C-01, C-02, C-03, C-04, E-03, E-04 |
| Results, transport: "To ensure the validity of the comparison..." | A-01, D-01, D-02 |
| Results: "Notably, superconductivity is observed at 7.5 and 8.2 GPa..." | D-03, D-04, E-01, E-02 |
| Discussion 1: "Our results support a scenario in which orbital-selective correlations..." | E-04, E-05, E-06 |
| Discussion 2: "This orbital-selective framework can reconcile..." | E-07 |
| Discussion 3: "A comparison with BaFe2 Se3 is instructive." | E-08, E-09 |
| Discussion 4: "We note that none of our probes is orbital-resolved..." | E-04 |
| Discussion 5: "Our results thus indicate that the coexistence of magnetism and superconductivity..." | E-02, E-03, E-04, E-07, E-10 |
| Methods, pressure media and gauges | B-01, D-05 |
| Methods, sample | A-01 |

## Reading list for Phase 4

Fixed at the end of Phase 2: refs 9, 11, 16, 22, 24 (high priority in Phase 1), plus the main outside support for headline or tier-3 claims: refs 28 and 29 (XES method, E-04, C-04), 20 (F-05), 40 and 44 (pressure gauge and medium behind B-01, D-05, E-01). Ref 18 (record not found) gets a record-check file. Uncited literature opened as checks on E-01, E-02, E-07, A-05 and F-07: Zheng et al. 2018 (SI ref [6]), Materne et al. 2019, Sun et al. 2020. Ref 23 cannot be opened and is not on the list.
