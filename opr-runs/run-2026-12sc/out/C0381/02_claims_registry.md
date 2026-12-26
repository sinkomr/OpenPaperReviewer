# 02 Claims registry

## Group A: Context and significance

### A-01
- **Text (verbatim):** "The Superconducting Waveguide Integrated Submillimeter Spectrometer (SWISS) promises significant improvements in spectral resolution, optical efficiency, and frequency coverage over current mm-wave spectrometers by using a free-space rectangular waveguide architecture."
- **Location:** Abstract, p. 1
- **Type:** significance
- **Tier:** 3, claims to exceed current instruments on three counts
- **Headline:** yes
- **Evidence offered in the paper:** design argument, Fig. 3, Fig. 4 (simulations)
- **References cited for it:** [4]–[7]
- **Depends on:** A-02, C-01, C-03
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-9

### A-02
- **Text (verbatim):** "Several mm-wave spectrometers exist (DESHIMA, SuperSpec, SPT-SLIM, µ-Spec), but they are fundamentally limited in optical efficiency and spectral resolution due to their planar microstrip architecture."
- **Location:** §1, p. 1
- **Type:** citation
- **Tier:** 1, background
- **Headline:** no
- **Evidence offered in the paper:** citations
- **References cited for it:** [4], [5], [6], [7]
- **Supplementary material:** not needed

### A-03
- **Text (verbatim):** "Vacuum waveguides potentially solve these problems, and several groups have developed prototype vacuum waveguide spectrometers (W-Spec, Raxdex, NIST)."
- **Location:** §1, p. 1
- **Type:** citation
- **Tier:** 1, record of prior work
- **Headline:** no
- **Evidence offered in the paper:** citations
- **References cited for it:** [8], [9], [10]
- **Supplementary material:** not needed

### A-04
- **Text (verbatim):** "We present the design and development of a novel, compact integrated on-chip spectrometer operating at millimeter (mm) and submillimeter (sub-mm) wavelengths."
- **Location:** Abstract, p. 1
- **Type:** significance
- **Tier:** 2, novelty of an architecture
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2 (concept)
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-5

### A-05
- **Text (verbatim):** "SWISS's architecture would enable an order of magnitude improvement in sensitivity and a wider frequency range than current on-chip spectrometers like SPT-SLIM, SuperSpec, and µ-Spec."
- **Location:** Fig. 1 caption, p. 2
- **Type:** significance
- **Tier:** 3, a factor of ten over current instruments
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence (Fig. 1 shows curves for a different, hypothetical instrument)
- **References cited for it:** [11], [12]
- **Supplementary material:** not needed
- **Checklist items:** P-5

## Group B: Design

### B-01
- **Text (verbatim):** "Light is coupled in through the antenna front end, which separates the two polarizations and passes them to the waveguide spectrometer through a contactless metamaterial transition."
- **Location:** Abstract; §2.1, Fig. 2b,c
- **Type:** method
- **Tier:** 1, design description
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2
- **Supplementary material:** not needed

### B-02
- **Text (verbatim):** "To maximize packing density, the filterbanks are oriented out of the focal plane, and an E-plane bend in the output from the cavity filters enables a planar and scalable construction."
- **Location:** Abstract; §2, Fig. 2a,d,f
- **Type:** method
- **Tier:** 2, design property not yet built
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2 (concept), Fig. 3a
- **Supplementary material:** not needed
- **Checklist items:** P-5

### B-03
- **Text (verbatim):** "We designed a contactless choke to prevent signal leakage between two waveguides even if they are misaligned or present a gap."
- **Location:** §2.1, p. 3
- **Type:** method
- **Tier:** 2, performance of a new part
- **Headline:** yes
- **Evidence offered in the paper:** §3, Fig. 5 (gap only)
- **References cited for it:** [13]
- **Depends on:** D-03
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-8

### B-04
- **Text (verbatim):** "When a PEC surface is placed on top of the AMC surface with a height less than λ/4 , no waves can propagate in the gap between the two."
- **Location:** §2.1, p. 3
- **Type:** citation
- **Tier:** 1, established gap-waveguide principle
- **Headline:** no
- **Evidence offered in the paper:** stated; design follows [13]
- **References cited for it:** [13]
- **Supplementary material:** not needed

### B-05
- **Text (verbatim):** "The dominant resonant mode is the TE101 mode, since b < a < d."
- **Location:** §2.2, Eq. 1, p. 4
- **Type:** model
- **Tier:** 1, textbook cavity theory
- **Headline:** no
- **Evidence offered in the paper:** Eq. 1
- **References cited for it:** [14]
- **Supplementary material:** not needed
- **Checklist items:** P-6

### B-06
- **Text (verbatim):** "SWISS detectors will be Al direct-absorbing lumped-element KIDs … The inductor in the KID also serves as a tuned mm/sub-mm absorber … SWISS detectors will be similar to those designed for the original SPT-3G+."
- **Location:** §2.3, pp. 4–5
- **Type:** method
- **Tier:** 1, adopts a published detector design
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [15]
- **Supplementary material:** not needed

## Group C: Simulations

### C-01
- **Text (verbatim):** "…the wafers will be metallized with superconducting Nb, which significantly improves Q compared to Au, even with more surface roughness."
- **Location:** §2.2, p. 4; Fig. 3b
- **Type:** model
- **Tier:** 2, simulated design result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-11

### C-02
- **Text (verbatim):** "Resonator Q as coupler length l is varied, for superconducting Nb and room-temperature Au. The Nb surface roughness is varied 0–60 nm."
- **Location:** Fig. 3b caption, p. 4
- **Type:** model
- **Tier:** 2, quantitative simulation of loss
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b curves
- **Supplementary material:** not needed
- **Checklist items:** P-11

### C-03
- **Text (verbatim):** "Figure 4 shows an HFSS simulation of a SWISS filterbank prototype containing 10 resonators."
- **Location:** §2.2, Fig. 4, p. 4
- **Type:** model
- **Tier:** 1, a simulation shown as such
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-11

## Group D: Contactless flange measurement

### D-01
- **Text (verbatim):** "We manufactured and tested a prototype contactless waveguide flange for the WR6 band to test the designed transition between the AFE and WGS."
- **Location:** §3, Fig. 5b,c, p. 5
- **Type:** method
- **Tier:** 1, a fabrication and test statement
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5
- **Supplementary material:** not needed

### D-02
- **Text (verbatim):** "The wall acts as an impedance transformer, transforming an open circuit to a short circuit and preventing reflections between the waveguide and the device to be measured."
- **Location:** §3, p. 5
- **Type:** interpretation
- **Tier:** 2, function of a specific feature
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-8

### D-03
- **Text (verbatim):** "With the pin flange (blue lines), transmission is significantly improved across the band, compared to transmission without the pin flange (red lines)."
- **Location:** §3, Fig. 5a, p. 5
- **Type:** comparison
- **Tier:** 2, main measured result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5a
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-4, P-5, P-7, P-8

### D-04
- **Text (verbatim):** "As expected, a larger air gap results in a more lossy transmission profile."
- **Location:** §3, p. 5
- **Type:** observation
- **Tier:** 1, expected behaviour
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5a
- **Supplementary material:** not needed
- **Checklist items:** P-4

### D-05
- **Text (verbatim):** "With the flange, there is a dip in transmission of 0.1–2.5 dB around 160 GHz…"
- **Location:** §3, Fig. 5a, p. 5
- **Type:** observation
- **Tier:** 2, measured defect of the part
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5a
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-7

### D-06
- **Text (verbatim):** "…which matches a dip we found in simulation."
- **Location:** §3, p. 5
- **Type:** comparison
- **Tier:** 2, agreement of measurement and model
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** D-05
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-11

### D-07
- **Text (verbatim):** "This dip is an artifact of the pin dimensions and can be adjusted outside of the band."
- **Location:** §3, p. 5; Fig. 5 caption
- **Type:** interpretation
- **Tier:** 2, cause and remedy
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Depends on:** D-06
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-5

## Group E: Fabrication

### E-01
- **Text (verbatim):** "Building on the work from Raxdex, we fabricated WR3 and WR6 Si-etched waveguides. The fabrication process consists of etching … metallizing the etched surfaces, and subsequently bonding two identical wafers together to form an enclosed hollow waveguide."
- **Location:** §4, p. 6
- **Type:** method
- **Tier:** 1, fabrication statement
- **Headline:** no (the abstract statement on fabrication is carried by E-09)
- **Evidence offered in the paper:** Fig. 6, Fig. 8a,b
- **References cited for it:** [9]
- **Supplementary material:** not needed

### E-02
- **Text (verbatim):** "The Bosch process was optimized to produce 400 µm deep Si cavities with near-vertical sidewalls (∼ 90◦ ), an etch rate of approximately 9 µm min−1 , and a Si-to-mask selectivity exceeding 100:1."
- **Location:** §4.1, p. 6
- **Type:** method
- **Tier:** 1, routine process values
- **Headline:** no
- **Evidence offered in the paper:** stated
- **Supplementary material:** not needed
- **Checklist items:** P-6

### E-03
- **Text (verbatim):** "Scallop size of the optimized DRIE recipe, measurements show a surface roughness of ∼ 140 nm."
- **Location:** Fig. 6a caption, p. 6
- **Type:** quantity
- **Tier:** 1, routine SEM metrology
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6a
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-7

### E-04
- **Text (verbatim):** "For room-temperature Au in the WR3 band, the minimum thickness required is δAu (220 GHz) = 160 nm." 
- **Location:** §4.1; App. A.1
- **Type:** quantity
- **Tier:** 1, standard formula
- **Headline:** no
- **Evidence offered in the paper:** Eq. 2
- **Supplementary material:** not needed
- **Checklist items:** P-6

### E-05
- **Text (verbatim):** "For superconducting Nb, we find the skin depth is δNb,SC = 129 nm. As a more conservative estimate … we used the room-temperature conductivity of Nb to find δNb (220 GHz) = 415 nm."
- **Location:** §4.1; App. A.2, Eqs. 3–7
- **Type:** quantity
- **Tier:** 1, standard electrodynamics
- **Headline:** no
- **Evidence offered in the paper:** Eqs. 3–7
- **References cited for it:** [17]–[23]
- **Supplementary material:** not needed
- **Checklist items:** P-6

### E-06
- **Text (verbatim):** "As shown in Figure 6(b), the electroplating process successfully achieved metallization of the trench sidewalls."
- **Location:** §4.1, p. 7
- **Type:** observation
- **Tier:** 1, seen in cross-section
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6b
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-10

### E-07
- **Text (verbatim):** "Both Au and Nb metallization approaches exceed the minimum required deposition thickness and provide coverage of the waveguide surfaces."
- **Location:** §4.1, p. 7
- **Type:** interpretation
- **Tier:** 2, central fabrication result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6b,c
- **Depends on:** E-04, E-05, E-06
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7, P-10

### E-08
- **Text (verbatim):** "These results demonstrate the feasibility of the proposed fabrication approach and provide confidence for the development of metal-coated vacuum waveguide structures."
- **Location:** §4.1, p. 7
- **Type:** interpretation
- **Tier:** 2, process feasibility
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6
- **Depends on:** E-07
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-10

### E-09
- **Text (verbatim):** "In parallel to the WR3 WGS prototype, we fabricated a one-resonator WGS prototype in the WR6 band for room temperature testing."
- **Location:** §4.2, Fig. 8a, p. 7
- **Type:** method
- **Tier:** 1, fabrication statement
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 8
- **Supplementary material:** not needed

### E-10
- **Text (verbatim):** "…there are also scallops on the vertical sidewalls, with a depth of ∼ 300 nm here, preventing complete Au coverage (Figure 7(a))."
- **Location:** §4.2, p. 7
- **Type:** observation
- **Tier:** 1, stated limitation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7a
- **Supplementary material:** not needed
- **Checklist items:** P-10

### E-11
- **Text (verbatim):** "Compared to the previous image, the scalloping here is significantly reduced, allowing for a more even Au layer."
- **Location:** Fig. 7 caption, p. 7
- **Type:** comparison
- **Tier:** 2, process improvement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7a,b
- **References cited for it:** [16]
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-3

### E-12
- **Text (verbatim):** "The two wafers are sandwiched together, aligned with dowel pins to within 20 µm, and placed inside a 3D-printed box (Figure 8(b))."
- **Location:** §4.3, p. 8
- **Type:** method
- **Tier:** 1, assembly tolerance
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8b
- **Supplementary material:** not needed
- **Checklist items:** P-2

### E-13
- **Text (verbatim):** "As seen in Figure 6(c), we achieved a Nb layer of > 600 nm, in excess of the required δNb (220 GHz) estimate for room temperature."
- **Location:** §4.1, p. 7; Fig. 6c
- **Type:** quantity
- **Tier:** 1, routine SEM thickness
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6c
- **Depends on:** E-05
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-10

## Reading list

[13], [9], [10], [16], [4], [6], [12]; also [15].

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "We present the design and development…" | A-04 |
| Abstract 2: "The Superconducting Waveguide…" | A-01 |
| Abstract 3: "Light is coupled in…" | B-01 |
| Abstract 4: "Each waveguide spectrometer consists…" | B-05, C-03 |
| Abstract 5: "To maximize packing density…" | B-02 |
| Abstract 6: "The output of each filter…" | B-06 |
| Abstract 7: "The spectrometer is fabricated…" | E-01 |
| Abstract 8: "In these proceedings…" | D-01, E-09, E-01 |
| §4.1 summary: "From the results shown in Figure 6…" | E-07, E-13, E-08 |
| Conclusion 1: "We presented the design of SWISS…" | A-04, B-01, B-02 |
| Conclusion 2: "We additionally presented testing results…" | D-01, D-03, E-09 |
| Conclusion 3: "A forthcoming paper…" | announcement, no claim |
| Conclusion 4–5: "Future work…", "In parallel…" | plans, no claim |
