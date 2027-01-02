# Claims registry

## Group A: Detector read-out and calibration

### A-01
- **Text (verbatim):** "The step profile in these plots denote the PNR capability of the SNSPD."
- **Location:** §2, p. 3, Fig. 1b,c
- **Type:** observation
- **Tier:** 1, established behaviour of pixelated SNSPDs
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b,c
- **Supplementary material:** not needed
- **Checklist items:** P-16

### A-02
- **Text (verbatim):** "Strong positive correlation is observed between the detected photon number and the corresponding operational outcomes"
- **Location:** §2, p. 3, Fig. 1d,e
- **Type:** observation
- **Tier:** 1, routine detector characterization
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1d,e
- **References cited for it:** [29]
- **Depends on:** A-01
- **Supplementary material:** partly needed, S1 not supplied
- **Checklist items:** P-16

### A-03
- **Text (verbatim):** "In the numerical reconstruction, photon numbers 𝑘 ≥ 3 are grouped into a single multi-photon detection class."
- **Location:** §2, p. 3; matrix values in Fig. 1d,e
- **Type:** method
- **Tier:** 2, the matrix values feed the detector model
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1d,e; S1
- **References cited for it:** [29]
- **Depends on:** A-02
- **Supplementary material:** fully needed for the values, not supplied
- **Checklist items:** P-2, P-16

## Group B: Sources and intensities

### B-01
- **Text (verbatim):** "For the HOM interference measurements, two independent WCP sources, denoted as WCP A and B, are generated using the laser source, intensity modulator, and variable optical attenuator"
- **Location:** §3, p. 3; title
- **Type:** method
- **Tier:** 2, independence defines the experiment and the MDI-QKD relevance
- **Headline:** yes
- **Evidence offered in the paper:** set-up text, Fig. 2a
- **Supplementary material:** not needed
- **Checklist items:** P-18

### B-02
- **Text (verbatim):** "These mean photon numbers are set at the input to each 50 km fiber, before transmission."
- **Location:** §3, p. 5
- **Type:** method
- **Tier:** 2, fixes the scale of every μ quoted
- **Headline:** no
- **Evidence offered in the paper:** stated; no calibration shown
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-16, P-18

## Group C: Measured HOM and HIGH-response data

### C-01
- **Text (verbatim):** "The measured HOM interference dip shows a clear increase in temporal width and visibility for the case of PNR-selected single-photon coincidence detection"
- **Location:** Abstract, p. 1; Fig. 2b,c — visibility and width of the normalized curves
- **Type:** observation
- **Tier:** 2, central measured comparison
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2b,c, Fig. 3a,b
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-11, P-12, P-13

### C-02
- **Text (verbatim):** "Across the three acquisition runs, the mean ± standard deviation of the temporal widths are: (357.6 ± 2.8) ps for simple threshold detection and (460.8 ± 19.8) ps for PNR-selected coincidence detection."
- **Location:** §3, p. 5, Fig. 2c
- **Type:** quantity
- **Tier:** 1, summary of three runs
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-13, P-14, P-15

### C-03
- **Text (verbatim):** "Visibility values slightly above 50% has been reported previously obtained in previous reports of WCP-based HOM interference experiments"
- **Location:** §3, p. 5
- **Type:** citation
- **Tier:** 2, used to justify a value beyond the coherent-state limit
- **Headline:** no
- **Evidence offered in the paper:** refs 30, 31
- **References cited for it:** [30], [31]
- **Supplementary material:** not needed
- **Checklist items:** P-9

### C-04
- **Text (verbatim):** "The maximum value of 𝑓HIGH (Δ𝜏) is obtained at zero time delay, which gradually decreases along the shoulders of the HOM interference plot, reaching a minimum value for far time delay values."
- **Location:** §3, p. 5, Fig. 2d
- **Type:** observation
- **Tier:** 1, direct ratio of measured counts
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2d
- **Supplementary material:** not needed
- **Checklist items:** P-5

### C-05
- **Text (verbatim):** "A clear increase in the fraction of HIGH response events observed with increasing mean photon number, with a larger value at zero time delay when compared to far time delay."
- **Location:** §3, p. 7, Fig. 3c
- **Type:** observation
- **Tier:** 1, expected from Poisson statistics
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c
- **Supplementary material:** not needed
- **Checklist items:** P-5

### C-06
- **Text (verbatim):** "For the simple threshold detection scheme, minimal variation to the temporal width and visibility are observed for the range of mean photon numbers considered."
- **Location:** §3, p. 7, Fig. 3a,b
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a,b
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-14

### C-07
- **Text (verbatim):** "Both temporal width and visibility are found to increase with the WCP mean photon number."
- **Location:** Abstract, p. 1; Fig. 3a,b (PNR-selected)
- **Type:** observation
- **Tier:** 2, headline trend
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3a,b
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-15

### C-08
- **Text (verbatim):** "The percentage increase in temporal width and visibility are calculated as 3.9% and 2.5%, respectively for the lowest mean photon number setting (𝜇 = 0.110), which increases significantly to 32% and 16.5%"
- **Location:** §3, p. 7, Fig. 3a,b
- **Type:** quantity
- **Tier:** 1, ratios of plotted values
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a,b
- **Depends on:** C-07
- **Supplementary material:** not needed
- **Checklist items:** P-4

### C-09
- **Text (verbatim):** "This leads to an increase in HIGH response events, which get effectively rejected when performing single-photon PNR selection. This results in an increase in temporal width and HOM visibility as a function of mean photon number."
- **Location:** §3, p. 7
- **Type:** interpretation
- **Tier:** 2, mechanism of the trend
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c
- **Depends on:** C-05, C-07
- **Supplementary material:** not needed
- **Checklist items:** P-4

## Group D: What PNR selection does to the interference

### D-01
- **Text (verbatim):** "These observations are attributed to the improved capability to resolve single-photon coincidence events at the expense of multi-photon ones, especially for small time delays between the input WCPs."
- **Location:** Abstract, p. 1
- **Type:** interpretation
- **Tier:** 2, explains the headline observations
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2d, Fig. 3c, model
- **Depends on:** C-01, C-04
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-8, P-17, P-19

### D-02
- **Text (verbatim):** "These observations reveal the benefits of rejecting multi-photon coincidence events in improving the HOM interference profile."
- **Location:** Conclusion, p. 13
- **Type:** significance
- **Tier:** 3, implies visibility beyond the coherent-state limit
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2–4
- **Depends on:** C-01, D-01
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-9, P-10, P-17

### D-03
- **Text (verbatim):** "The temporal broadening of the HOM dip can be seen as an apparent increase in the coherence of the WCP inputs by selecting single-photon coincidence events without changing the spectral linewidth"
- **Location:** Conclusion, p. 13
- **Type:** interpretation
- **Tier:** 3, post-selection extending coherence would be unusual
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b,c
- **Depends on:** C-01, D-02
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-17

### D-04
- **Text (verbatim):** "The increase in temporal width of the HOM interference plot points to an apparent increase in coherence without changing the laser source and an increased tolerance to temporal mismatch between the input WCPs."
- **Location:** §3, p. 5
- **Type:** interpretation
- **Tier:** 2, practical meaning for QKD
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b,c
- **Depends on:** C-01, D-02
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-17

## Group E: Decoy-state bounds and models

### E-01
- **Text (verbatim):** "The upper-bound on the single-photon coincidence yields at zero time delay and the lower-bound on the single-photon coincidence yield for far time delay give a conservative lower-bound on the single-photon pair interference visibility"
- **Location:** §3, p. 8, Eqs. 4, 5
- **Type:** method
- **Tier:** 1, standard decoy-state bounding
- **Headline:** no
- **Evidence offered in the paper:** Eqs. 4, 5
- **References cited for it:** [17], [34]
- **Supplementary material:** not needed
- **Checklist items:** P-20

### E-02
- **Text (verbatim):** "also shows a significant improvement in the estimated visibility from 77.7% for simple threshold to 90.9% for PNR selected detections."
- **Location:** Abstract, p. 1; Fig. 4b
- **Type:** quantity
- **Tier:** 2, headline number
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4a,b; S3
- **References cited for it:** [17]
- **Depends on:** E-01, B-02
- **Supplementary material:** fully needed for inputs, S3 not supplied
- **Checklist items:** P-4, P-15, P-20

### E-03
- **Text (verbatim):** "The solid curves in Figure 4(a) represent the results of the theoretical model showing good agreement with the experimentally extracted data."
- **Location:** §3, p. 8, Fig. 4
- **Type:** comparison
- **Tier:** 1, visual comparison
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a,b
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-5

### E-04
- **Text (verbatim):** "These results clearly point to PNR selection providing a tighter lower bound on the single-photon coincidence yield and hence on the visibility metric when combined with decoy-state transmission."
- **Location:** §3, p. 9
- **Type:** interpretation
- **Tier:** 2, reading of the decoy result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b
- **Depends on:** E-02
- **Supplementary material:** not needed
- **Checklist items:** P-10

### E-05
- **Text (verbatim):** "The experimental findings are validated using detailed theoretical models."
- **Location:** Abstract, p. 1
- **Type:** model
- **Tier:** 2, headline support for the findings
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2d, Fig. 4; S4
- **Supplementary material:** fully needed for the model, S4 not supplied
- **Checklist items:** P-2, P-11, P-19

## Group F: MDI-QKD modelling

### F-01
- **Text (verbatim):** "An overall increase in secret key rate and transmission distance are observed along with an improved tolerance to timing misalignment between incoming WCPs are observed using a three-decoy state MDI-QKD model."
- **Location:** Abstract, p. 1; Fig. 5
- **Type:** model
- **Tier:** 2, application claim
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5; S5
- **References cited for it:** [11], [12]
- **Supplementary material:** fully needed for the model, S5 not supplied
- **Checklist items:** P-2, P-21

### F-02
- **Text (verbatim):** "For zero optical time delay, the estimated secret key rate increases by 10.81% (from 3.14 × 10−5 bpp for simple threshold detection to 3.48 × 10−5 bpp for PNR-selected detection)."
- **Location:** §4, p. 11, Fig. 5a
- **Type:** model
- **Tier:** 1, model output
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5a
- **Depends on:** F-01
- **Supplementary material:** partly needed
- **Checklist items:** P-3, P-4

### F-03
- **Text (verbatim):** "achieves positive secret key rate across a wider range of optical time delays (approximately 216.2 𝑝𝑠 for simple threshold and 232.5 𝑝𝑠 for PNR selection)."
- **Location:** §4, p. 11, Fig. 5a
- **Type:** model
- **Tier:** 1, model output
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5a
- **Depends on:** F-01
- **Supplementary material:** partly needed
- **Checklist items:** P-3

### F-04
- **Text (verbatim):** "an optical time delay of 120 ps between the input WCPs results in approximately 29.7% increase in total (Alice-to-Bob)transmission length from 35.69 to 46.31 km."
- **Location:** §4, p. 11, Fig. 5
- **Type:** model
- **Tier:** 1, model output
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5 distance panel
- **Depends on:** F-01
- **Supplementary material:** partly needed
- **Checklist items:** P-4

### F-05
- **Text (verbatim):** "The total length of useful secret key increases from 17.53 Mbits for simple threshold detection to 23 Mbits with PNR-selection, representing a 31.2% increase"
- **Location:** §4, p. 11; key-length panel of Fig. 5
- **Type:** model
- **Tier:** 2, accumulated-key gain under drift
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5 key-length panel
- **Depends on:** F-01
- **Supplementary material:** partly needed
- **Checklist items:** P-3, P-4, P-5

### F-06
- **Text (verbatim):** "results in increased tolerance to timing mismatch during the course of the MDI-QKD run without the need for elaborate timing synchronization between QKD runs."
- **Location:** §4, p. 11
- **Type:** interpretation
- **Tier:** 2, practical implication
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5a,b
- **Depends on:** F-01, F-03
- **Supplementary material:** partly needed
- **Checklist items:** P-10

## Group G: Background and novelty

### G-01
- **Text (verbatim):** "The use of nearly indistinguishable weak coherent states is known to limit the visibility of the HOM interference dip to a maximum of 50%"
- **Location:** §1, p. 1–2
- **Type:** citation
- **Tier:** 1, textbook limit
- **Headline:** no
- **Evidence offered in the paper:** refs 14, 15
- **References cited for it:** [14], [15]
- **Supplementary material:** not needed
- **Checklist items:** P-9

### G-02
- **Text (verbatim):** "Superconducting nanowire single-photon detectors (SNSPDs) have the ability to resolve photon number through their pixelated architecture generating electrical pulses of varying amplitude levels"
- **Location:** §1, p. 2
- **Type:** citation
- **Tier:** 1, background
- **Headline:** no
- **Evidence offered in the paper:** ref 16
- **References cited for it:** [16]
- **Supplementary material:** not needed

### G-03
- **Text (verbatim):** "HOM interference using weak coherent states combined with PNR detection capability has been proposed as a scheme to bound the photon coincidence probability"
- **Location:** §1, p. 2
- **Type:** citation
- **Tier:** 1, prior work
- **Headline:** no
- **Evidence offered in the paper:** ref 28
- **References cited for it:** [28]
- **Supplementary material:** not needed

### G-04
- **Text (verbatim):** "To the best of our knowledge, there are no experimental studies on PNR detection applied to HOM interferometry by leveraging the recent advances in pixelated SNSPDs"
- **Location:** §1, p. 2
- **Type:** significance
- **Tier:** 2, novelty
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [18], [19]
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "We experimentally investigate…" | B-01, C-01 |
| Abstract 2: "The detection events…" | A-01, A-02 |
| Abstract 3: "The measured HOM interference dip…" | C-01 |
| Abstract 4: "Both temporal width and visibility…" | C-07 |
| Abstract 5: "The estimated upper-bound…" | E-02, E-04 |
| Abstract 6: "These observations are attributed…" | D-01 |
| Abstract 7: "The experimental findings are validated…" | E-05 |
| Abstract 8: "The impact of the improvement…" | F-01, D-02 |
| Abstract 9: "An overall increase…" | F-01 |
| Conclusion: "In this work we have demonstrated…" | D-02, F-01 |
| Conclusion: "Separating the electrical read-out…" | A-01 |
| Conclusion: "We first characterize…" | A-01, A-02 |
| Conclusion: "We subsequently perform…" | C-01, C-02 |
| Conclusion: "Progressive improvement…" | C-07 |
| Conclusion: "By transmitting decoy-states…" | E-02 |
| Conclusion: "These observations reveal…" | D-02 |
| Conclusion: "The temporal broadening…" | D-03 |
| Conclusion: "The above findings are particularly relevant…" | F-01 |
| Conclusion: "The theoretical model for MDI-QKD…" | F-01, F-03 |
| Conclusion: "This results in an overall increase…" | F-01, F-04 |
| Conclusion: "In the presence of random time delay…" | F-01, F-05 |
| Conclusion: "The MDI-QKD analysis suggests…" | F-06 |
| Conclusion: "The findings from this work…" | D-02, F-01 |

## Reading list

References 11, 12, 17, 28, 30, 31, 34 (high priority), and 13, 14, 15, 16 (claims or the argument of D-01 and G-01 rest on them).
