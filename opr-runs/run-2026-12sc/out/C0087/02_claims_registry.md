# Phase 2: Claims registry

## Group A: Setup, calibration and power accounting

### A-01
- **Text (verbatim):** "a FLIR T560 infrared camera, featuring a detector array of 640 × 480 pixel and equipped with a lens of 10 cm focal length."
- **Location:** Experimental Setup, p. 2
- **Type:** method
- **Tier:** 1, instrument specification
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-11

### A-02
- **Text (verbatim):** "This results in a projected measurement area of approximately (1.8 × 1.8 mm2 ) per pixel"
- **Location:** Experimental Setup, p. 3
- **Type:** method
- **Tier:** 1, simple geometry
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2
- **Supplementary material:** not needed
- **Checklist items:** P-11

### A-03
- **Text (verbatim):** "This gave visual access to more than 50% of the outer cavity surface by executing a forth-pause-back rotation"
- **Location:** Introduction, p. 2
- **Type:** method
- **Tier:** 1, setup statement
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3, 9
- **Supplementary material:** not needed
- **Checklist items:** P-4

### A-04
- **Text (verbatim):** "A manual rotation of the cavity during the measurement between both end positions took approximately 5 s, which is a short span compared to the characteristic time scale of surface temperature changes"
- **Location:** Calibration, p. 3
- **Type:** method
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 10
- **Supplementary material:** not needed
- **Checklist items:** P-5

### A-05
- **Text (verbatim):** "This enhances the radiative loss by a factor > 3, which reduces the absolute temperature level increase after stabilization for a fixed power deposition (i.e. level and field pattern) also by such a significant factor."
- **Location:** Introduction, p. 2
- **Type:** interpretation
- **Tier:** 2, quantitative heat-balance statement
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-15

### A-06
- **Text (verbatim):** "The data scatter around zero without an apparent systematic offset and are best consistent with an emissivity of ε = 0.95 within the measurement uncertainties."
- **Location:** Calibration, p. 3
- **Type:** method
- **Tier:** 1, routine calibration
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-10

### A-07
- **Text (verbatim):** "even deviations in the assumed surface emissivity of ±0.03 around ε = 0.95 have only a minor influence on the determined temperature differences."
- **Location:** Calibration, p. 4
- **Type:** method
- **Tier:** 1, routine sensitivity
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **Depends on:** A-06
- **Supplementary material:** not needed
- **Checklist items:** P-2

### A-08
- **Text (verbatim):** "This supports the suitability of the fourth-order polynomial for the interpolation."
- **Location:** Calibration, p. 4
- **Type:** method
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **Supplementary material:** not needed
- **Checklist items:** P-5

### A-09
- **Text (verbatim):** "An uncertainty of ±7.5 W was assigned to the derived power values."
- **Location:** Azimuthal Equator Analysis, pp. 6–7
- **Type:** quantity
- **Tier:** 1, uncertainty estimate
- **Headline:** no
- **Evidence offered in the paper:** asserted, components listed
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-12

## Group B: RF coupling and power handling

### B-01
- **Text (verbatim):** "These modes, located in the frequency range of approximately 1.6–1.8 GHz, offer much more favorable coupling conditions, partially close to matching, when using the HOM couplers."
- **Location:** Introduction, p. 2; Fig. 6
- **Type:** observation
- **Tier:** 1, standard S-parameters
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6
- **References cited for it:** [10]
- **Supplementary material:** not needed
- **Checklist items:** P-14

### B-02
- **Text (verbatim):** "the investigated frequency range lies well below the first beam-pipe cutoff frequency (2.25 GHz for the TE11 mode) [10], which (almost fully) prevents the propagation of rf power through the beam pipes."
- **Location:** Introduction, p. 2
- **Type:** model
- **Tier:** 1, textbook waveguide cutoff
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [10]
- **Supplementary material:** not needed
- **Checklist items:** P-8

### B-03
- **Text (verbatim):** "the π, 8π/9, 7π/9 and 6π/9 modes in the first dipole band are the most suitable ones due to their highest coupling."
- **Location:** p. 4, Fig. 6
- **Type:** observation
- **Tier:** 1, standard S-parameters
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6
- **Supplementary material:** not needed
- **Checklist items:** P-14

### B-04
- **Text (verbatim):** "the right HOM (R) coupler exhibits significantly stronger coupling in the first dipole passband than the left HOM (L) coupler, in contrast to the second dipole passband."
- **Location:** p. 4, Fig. 6
- **Type:** observation
- **Tier:** 1, standard S-parameters
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6b, 6c
- **Supplementary material:** not needed
- **Checklist items:** P-14

### B-05
- **Text (verbatim):** "In the study we found both an almost ideal rf coupling"
- **Location:** Abstract
- **Type:** observation
- **Tier:** 1, standard measurement
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6, Fig. 8
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-12

### B-06
- **Text (verbatim):** "a power handling of a standard HOM coupler above 200 W cw"
- **Location:** Abstract
- **Type:** quantity
- **Tier:** 2, new power-handling figure for a component
- **Headline:** yes
- **Evidence offered in the paper:** pp. 6–9 powers
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-2

### B-07
- **Text (verbatim):** "The HOM coupler (R) was subjected to average rf powers of 190, 201.5, and 193 W ±5 W, respectively, for 20 min without any noticeable abnormalities during operation or subsequent visual inspection."
- **Location:** Summary, p. 11
- **Type:** observation
- **Tier:** 1, visual observation
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-9

### B-08
- **Text (verbatim):** "The maxima at the iris and equator are shifted azimuthally by 90◦ relative to each other for each mode."
- **Location:** p. 5, Fig. 7
- **Type:** model
- **Tier:** 1, standard dipole-mode simulation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7
- **References cited for it:** [11]
- **Supplementary material:** not needed

## Group C: Equator temperatures

### C-01
- **Text (verbatim):** "the positions of the hot spots were observed to move with the cavity while remaining approximately within the same azimuthal plane."
- **Location:** p. 6, Fig. 9
- **Type:** observation
- **Tier:** 1, expected for a dipole mode
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9
- **Depends on:** B-08
- **Supplementary material:** not needed
- **Checklist items:** P-4

### C-02
- **Text (verbatim):** "Among these, Li9 exhibits both the highest absolute temperature of 42.5◦ C and the largest azimuthal temperature difference along the cell equator, reaching ∆T = 4 K."
- **Location:** p. 7, Fig. 10, Table I
- **Type:** quantity
- **Tier:** 1, thermometry
- **Headline:** no
- **Evidence offered in the paper:** Fig. 10, Table I
- **Depends on:** A-06
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-9

### C-03
- **Text (verbatim):** "The temperature spread initially increases rapidly and reaches an approximately steady value after 15 min."
- **Location:** p. 7, Table I
- **Type:** observation
- **Tier:** 1, thermometry
- **Headline:** no
- **Evidence offered in the paper:** Table I, Fig. 10
- **Supplementary material:** not needed
- **Checklist items:** P-7

### C-04
- **Text (verbatim):** "cells with lower absolute temperature increases exhibit smaller temperature spreads."
- **Location:** p. 7
- **Type:** observation
- **Tier:** 1, thermometry
- **Headline:** no
- **Evidence offered in the paper:** Table I
- **Supplementary material:** not needed
- **Checklist items:** P-7

### C-05
- **Text (verbatim):** "The temperature color scale reveals significantly stronger heating of the end cells compared to the inner cells. This agrees well with the simulated surface magnetic energy density distribution"
- **Location:** p. 7, Figs. 11, 7
- **Type:** comparison
- **Tier:** 1, agreement with simulation
- **Headline:** no
- **Evidence offered in the paper:** Figs. 11, 12
- **Supplementary material:** not needed
- **Checklist items:** P-4

### C-06
- **Text (verbatim):** "The pronounced differences in surface magnetic energy density between the cells are clearly reflected in the varying maximum equator temperatures, as well as in larger azimuthal temperature differences ∆T along the cell equators."
- **Location:** p. 7
- **Type:** interpretation
- **Tier:** 2, links field to ΔT
- **Headline:** no
- **Evidence offered in the paper:** Tables I, II
- **Depends on:** C-05
- **Supplementary material:** not needed
- **Checklist items:** P-7

### C-07
- **Text (verbatim):** "The dipole characteristics of this passband resulted in maximum azimuthal temperature differences along the equator of 4 K for the π mode and 4.5 K for the 8π/9 mode at the applied rf power levels."
- **Location:** Summary, p. 11
- **Type:** quantity
- **Tier:** 1, thermometry
- **Headline:** yes
- **Evidence offered in the paper:** Tables I, II
- **Depends on:** A-06
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-6

## Group D: Contour, iris and overall temperature spread

### D-01
- **Text (verbatim):** "Pronounced temperature maxima at the iris positions are already visible after 5 min (black)"
- **Location:** p. 8–9, Fig. 15
- **Type:** observation
- **Tier:** 1, thermometry
- **Headline:** no
- **Evidence offered in the paper:** Figs. 14, 15
- **Supplementary material:** not needed
- **Checklist items:** P-5

### D-02
- **Text (verbatim):** "After 20 min, the temperature spread along the entire cavity contour is determined from the marked extrema, with a maximum of 47.5 ◦ C and a minimum of 36.9 ◦ C, corresponding to ∆T = 10.6 K."
- **Location:** p. 9, Fig. 15
- **Type:** quantity
- **Tier:** 1, thermometry
- **Headline:** no
- **Evidence offered in the paper:** Fig. 15
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-8

### D-03
- **Text (verbatim):** "the overall temperature spread across the entire cavity surface was conservatively estimated to be ∆T = 13.6 K."
- **Location:** Summary, p. 11; p. 10
- **Type:** quantity
- **Tier:** 2, the main homogeneity figure
- **Headline:** yes
- **Evidence offered in the paper:** sum of 10.6, 2 and 1 K
- **Depends on:** D-02, D-08, D-10
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-6, P-8

### D-04
- **Text (verbatim):** "temperature spans on the cavity surface not exceeding 14 K."
- **Location:** Abstract
- **Type:** quantity
- **Tier:** 2, the main homogeneity figure
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 15–17
- **Depends on:** D-03
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7

### D-05
- **Text (verbatim):** "the middle cells exhibit lower temperatures than the outer cells, and this effect is even more pronounced in the 8π/9 mode."
- **Location:** p. 9
- **Type:** observation
- **Tier:** 1, thermometry
- **Headline:** no
- **Evidence offered in the paper:** Figs. 12, 15
- **Supplementary material:** not needed
- **Checklist items:** P-7

### D-06
- **Text (verbatim):** "the results for the 7π/9 and 6π/9 modes are presented in the following, as these modes appear promising for selectively heating the middle cells while also exhibiting sufficient coupling."
- **Location:** p. 9
- **Type:** interpretation
- **Tier:** 2, proposed heating scheme
- **Headline:** no
- **Evidence offered in the paper:** Figs. 16, 17
- **References cited for it:** [8]
- **Depends on:** D-05
- **Supplementary material:** not needed
- **Checklist items:** P-6

### D-07
- **Text (verbatim):** "The temperature differences relative to the corresponding equator temperatures of the same cells are significantly larger than those observed for the π mode."
- **Location:** p. 9
- **Type:** observation
- **Tier:** 1, thermometry
- **Headline:** no
- **Evidence offered in the paper:** Figs. 16, 17
- **Supplementary material:** not needed
- **Checklist items:** P-7

### D-08
- **Text (verbatim):** "The maximum temperature difference among these positions was 2.9 K, with the lowest temperature measured at El3 and the highest at El1, located approximately 90◦ azimuthally from each other."
- **Location:** p. 10, Table III
- **Type:** observation
- **Tier:** 1, thermometry
- **Headline:** no
- **Evidence offered in the paper:** Fig. 18, Table III
- **Depends on:** B-08
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-2

### D-09
- **Text (verbatim):** "The tape was calibrated in situ during the π-mode measurement (see Fig. 9), yielding an emissivity of ε = 0.97."
- **Location:** p. 10
- **Type:** method
- **Tier:** 1, routine calibration
- **Headline:** no
- **Evidence offered in the paper:** asserted, no data
- **Supplementary material:** not needed
- **Checklist items:** P-10

### D-10
- **Text (verbatim):** "The observed temperature differences can therefore serve as a conservative reference for assessing the azimuthal temperature inhomogeneity of other modes within the same dipole passband."
- **Location:** p. 10
- **Type:** interpretation
- **Tier:** 2, extrapolation to other modes
- **Headline:** no
- **Evidence offered in the paper:** Table III
- **Depends on:** D-08
- **Supplementary material:** not needed
- **Checklist items:** P-6

## Group E: Interpretation and significance

### E-01
- **Text (verbatim):** "Those gradients are mainly defined by the thermal conductivity and the distribution of the rf power deposition, thus (in a first-order consideration of temperature-independent thermal and electric conductivity) being only weakly dependent on absolute temperature levels"
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 2, transfer from air to vacuum
- **Headline:** yes
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-15

### E-02
- **Text (verbatim):** "Preliminary analytical investigations suggest that no major changes in the temperature distribution are expected under these modified boundary conditions."
- **Location:** Summary, p. 11
- **Type:** interpretation
- **Tier:** 2, transfer from air to vacuum
- **Headline:** no
- **Evidence offered in the paper:** not shown
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-15

### E-03
- **Text (verbatim):** "the four highest-frequency modes of the first TE-like dipole passband were analysed, with the π mode emerging as the most promising due to its spatial power distribution."
- **Location:** Summary, p. 10
- **Type:** interpretation
- **Tier:** 2, ranking of modes
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 7, 15–17
- **Depends on:** D-03
- **Supplementary material:** not needed
- **Checklist items:** P-6

### E-04
- **Text (verbatim):** "Due to their inhomogeneous power distribution among the cells, these modes are unsuitable for single-mode heating."
- **Location:** Summary, p. 11
- **Type:** interpretation
- **Tier:** 2, design inference
- **Headline:** no
- **Evidence offered in the paper:** Figs. 12, 16, 17
- **References cited for it:** [8]
- **Depends on:** C-05, D-07
- **Supplementary material:** not needed
- **Checklist items:** P-6

### E-05
- **Text (verbatim):** "This could explain the observed asymmetric heating of the cavity towards the TTF / HOM (R) coupler side."
- **Location:** Summary, p. 11
- **Type:** interpretation
- **Tier:** 2, causal explanation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 15; not measured
- **References cited for it:** [8]
- **Supplementary material:** not needed
- **Checklist items:** P-4

### E-06
- **Text (verbatim):** "A higher rf power deposition in the end cells may therefore help compensate for these additional heat losses and contribute to a more uniform temperature distribution."
- **Location:** Summary, p. 11
- **Type:** interpretation
- **Tier:** 2, untested design argument
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Depends on:** D-05
- **Supplementary material:** not needed
- **Checklist items:** P-6

### E-07
- **Text (verbatim):** "allowed for a much more detailed analysis of temperature gradients as compared to the use of a few discrete temperature sensors."
- **Location:** Abstract
- **Type:** comparison
- **Tier:** 1, evident method advantage
- **Headline:** no
- **Evidence offered in the paper:** Figs. 9–17
- **Supplementary material:** not needed

### E-08
- **Text (verbatim):** "the strong coupling of the higher-order-mode (HOM) antennas to modes above the fundamental passband is studied and presented as a way to maximize power transfer into the cavity"
- **Location:** Abstract
- **Type:** significance
- **Tier:** 1, restates the approach
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-6

### E-09
- **Text (verbatim):** "this approach is limited by the coupling strength observed at room temperature, as the available adjustment range of the coupler does not necessarily provide sufficiently strong coupling"
- **Location:** Introduction, p. 1; Abstract
- **Type:** citation
- **Tier:** 1, established
- **Headline:** no
- **Evidence offered in the paper:** citations
- **References cited for it:** [8], [9]
- **Supplementary material:** not needed

### E-10
- **Text (verbatim):** "Thermal treatments of superconducting radio-frequency (SRF) cavities are established methods for improving their intrinsic quality factor Q0 [1–3]."
- **Location:** Introduction, p. 1
- **Type:** citation
- **Tier:** 1, established
- **Headline:** no
- **Evidence offered in the paper:** citations
- **References cited for it:** [1], [2], [3], [4], [5]
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Recent studies have demonstrated…" | E-10 |
| Abstract 2: "Alternatively, the authors…" | E-09 |
| Abstract 3: "In this work, the strong coupling…" | E-08, B-01 |
| Abstract 4: "The first dipole passband…" | B-01, E-08 |
| Abstract 5: "The band choice…" | B-02 |
| Abstract 6: "The present study shows…" | E-08 (statement of scope) |
| Abstract 7: "The presence of conductive…" | E-07 |
| Abstract 8: "Those gradients are mainly…" | E-01 |
| Abstract 9: "In the study we found…" | B-05, B-06, D-04 |
| Summary 1–2: "In exploring the possibilities…" | E-03, B-03 |
| Summary 3–4: "To obtain a more complete picture…" | A-06 (scope statement) |
| Summary 5: "With an rf power of…" | D-03 |
| Summary 6–10: "It should be noted that the cavity…" | E-05 |
| Summary 11–13: "Although initially counterintuitive…" | E-06, D-05 |
| Summary 14: "The 8π/9, 7π/9, and 6π/9 modes also…" | B-03 |
| Summary 15–16: "The HOM coupler (R) was subjected…" | B-07 |
| Summary 17–18: "Due to their inhomogeneous…" | E-04, D-06 |
| Summary 19: "The dipole characteristics…" | C-07 |
| Summary 20–23: "The transferability…" | E-02 |
| Summary 24–25: "Furthermore, additional experiments…" | B-06 (stated limitation) |

## Reading list

[8] Schöder et al. (PRAB 2026); [6] Glock et al.; Berrutti et al. (uncited, coupling benchmark); [11] Aune et al. (wall thickness, HOM coupler design).
