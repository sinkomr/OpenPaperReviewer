# Phase 2: Claims registry

## Group A: Setup and processing

### A-01
- **Text (verbatim):** "Pixel 36 was aligned with the optical fiber and was the intended illumination target."
- **Location:** §2.1.1, p. 3
- **Type:** method
- **Tier:** 1, routine alignment statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2; alignment procedure text
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-11, P-17

### A-02
- **Text (verbatim):** "This duration range is considerably shorter than the characteristic TES response time, so the optical excitation can be regarded as effectively instantaneous with respect to the TES response."
- **Location:** §2.1.2, p. 5
- **Type:** method
- **Tier:** 1, standard condition
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **Supplementary material:** not needed

### A-03
- **Text (verbatim):** "The resulting peak positions, energy calibration, and energy-resolution values were consistent with those obtained using the common template within the corresponding statistical uncertainties."
- **Location:** §2.2, p. 6
- **Type:** method
- **Tier:** 1, robustness check
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-8

### A-04
- **Text (verbatim):** "Externally triggered pulses were processed with an optimal-filter pipeline, including baseline subtraction, drift correction, and multi-Gaussian reconstruction of the pulse-height spectrum."
- **Location:** Abstract, p. 1; §2.2
- **Type:** method
- **Tier:** 1, standard processing
- **Headline:** no
- **Evidence offered in the paper:** Eq. (1), Fig. 4, §2.2
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-7

## Group B: Photon-number spectra

### B-01
- **Text (verbatim):** "The reconstructed spectra show a clear comb-like structure, with adjacent peaks separated by the energy of a single 405 nm photon."
- **Location:** §3, p. 6; Fig. 5
- **Type:** observation
- **Tier:** 1, known technique
- **Headline:** no
- **Evidence offered in the paper:** Figs. 5, 7
- **References cited for it:** [15], [16]

### B-02
- **Text (verbatim):** "In all cases, the extracted photon-number probabilities follow the expected Poissonian statistics of an attenuated coherent optical source, with residuals from the Poisson fit remaining < 0.002 in absolute probability over the full range"
- **Location:** §3, p. 8; Fig. 5
- **Type:** quantity
- **Tier:** 1, expected statistics
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5 right panels
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-14

### B-03
- **Text (verbatim):** "The reconstructed spectra show resolved photon-number peaks consistent with the Poissonian statistics expected from an attenuated coherent source, reaching equivalent energies above 400 eV with a mean photon number exceeding 100 per pulse."
- **Location:** Abstract, p. 1
- **Type:** observation
- **Tier:** 2, new result in an established technique
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 5, 7
- **Depends on:** B-01
- **Supplementary material:** not needed

### B-04
- **Text (verbatim):** "This upper bound reflects a practical limitation of the current optical setup, rather than a fundamental limit of the detector itself."
- **Location:** §3, p. 8
- **Type:** interpretation
- **Tier:** 1, detector designed for keV photons
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **References cited for it:** none
- **Supplementary material:** not needed

### B-05
- **Text (verbatim):** "Both cross-talk between channels and background events would appear as excess counts or off-spacing peaks inconsistent with Poisson statistics, neither of which is observed."
- **Location:** §3, p. 8
- **Type:** interpretation
- **Tier:** 2, exclusion of artefacts
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **Checklist items:** P-6, P-17

### B-06
- **Text (verbatim):** "prior measurements on arrays from the same fabrication process, which showed a first-neighbour thermal crosstalk below 10−4 for a 6 keV pulse [20,21]"
- **Location:** §3, p. 8
- **Type:** citation
- **Tier:** 1, imported value
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [20], [21]
- **Checklist items:** P-17

### B-07
- **Text (verbatim):** "scaling the rate measured on an array with smaller absorbers [22] to our absorber area gives an upper limit of ≲5 ×10−7 counts s−1 over 0–400 eV"
- **Location:** §3, p. 8
- **Type:** quantity
- **Tier:** 1, scaling estimate
- **Headline:** no
- **Evidence offered in the paper:** citation and scaling
- **References cited for it:** [22]
- **Checklist items:** P-12

## Group C: Energy resolution

### C-01
- **Text (verbatim):** "with a fitted energy resolution of approximately 2.1 to 2.5 eV FWHM for the datasets in Figure 5"
- **Location:** §3, p. 8
- **Type:** quantity
- **Tier:** 2, performance figure
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5 panel labels
- **Checklist items:** P-11

### C-02
- **Text (verbatim):** "χ2ν ranges from 0.74 to 1.69, confirming that the common-width, equally-spaced multi-Gaussian description accurately reproduces the data within the adopted Poisson counting uncertainties."
- **Location:** §3, p. 8
- **Type:** model
- **Tier:** 1, goodness of fit
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **Checklist items:** P-14

### C-03
- **Text (verbatim):** "The degradation in energy resolution at higher photon numbers is visible from the ΔEFWHM values reported in the panel labels"
- **Location:** §3, p. 8
- **Type:** observation
- **Tier:** 1, known effect
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **Checklist items:** P-11

### C-04
- **Text (verbatim):** "possibly caused by extra noise from laser light incident on parts of the chip near the aligned pixel."
- **Location:** §3, p. 8
- **Type:** interpretation
- **Tier:** 1, hedged suggestion
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **References cited for it:** [15], [23]
- **Depends on:** C-03

### C-05
- **Text (verbatim):** "which is in line with the expected energy resolution of the TES array."
- **Location:** §3, p. 8
- **Type:** comparison
- **Tier:** 1, comparison with design
- **Headline:** no
- **Evidence offered in the paper:** p. 3, "1.6 to 2.1 eV at 6 keV"
- **Depends on:** C-01

## Group D: Linearity

### D-01
- **Text (verbatim):** "The detector response was further tested for linearity by comparing the measured photon-number distributions against those predicted from the independently calibrated number of photons sent … and a single, globally estimated detection efficiency, confirming Poissonian, linear behaviour across nearly two orders of magnitude in photon number."
- **Location:** Abstract, p. 1; §3, pp. 8-9; §4
- **Type:** interpretation
- **Tier:** 2, new characterization result
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6a-c
- **References cited for it:** [24]
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-9, P-10, P-16

### D-02
- **Text (verbatim):** "using the mean number of photons independently sent to the detector for each acquisition, μsent. This quantity was obtained from power-meter measurements of the laser output, taken at pulse widths and diode currents matching each acquisition"
- **Location:** §3, p. 8
- **Type:** method
- **Tier:** 2, the reference for the linearity test
- **Headline:** no
- **Evidence offered in the paper:** text; Fig. 3
- **Checklist items:** P-3, P-4, P-13

### D-03
- **Text (verbatim):** "The low value of ˆη mainly reflects the intentional splice losses inside the cryostat"
- **Location:** §3, p. 9
- **Type:** interpretation
- **Tier:** 1, loss budget
- **Headline:** no
- **Evidence offered in the paper:** fiber core sizes
- **Checklist items:** P-4

### D-04
- **Text (verbatim):** "The measured centroids follow the theoretical photon-energy scale with excellent linearity over the full investigated range (Etheory = 1.0025 Emeas − 0.0439, R2 = 0.99999, RMSE = 0.322 eV)."
- **Location:** §3, p. 10; Fig. 6d
- **Type:** quantity
- **Tier:** 2, linearity result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6d
- **Checklist items:** P-8, P-10, P-15

### D-05
- **Text (verbatim):** "with the fitted peak spacing matching the 405 nm photon energy throughout"
- **Location:** §4, p. 12
- **Type:** observation
- **Tier:** 2, offered as evidence of linearity
- **Headline:** no
- **Evidence offered in the paper:** Figs. 5, 6d
- **Checklist items:** P-9, P-15

## Group E: Multiplexed pixels

### E-01
- **Text (verbatim):** "all three exhibit resolved photon-number peaks and photon-number distributions described by Poisson fits, despite receiving different mean photon numbers, with no localized excess or second comb"
- **Location:** p. 10; Fig. 8a
- **Type:** observation
- **Tier:** 1, same technique on more pixels
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8a

### E-02
- **Text (verbatim):** "The resulting resolution, ΔEFWHM = (2.61 ± 0.27)eV, matches that of the individual datasets (Figure 5)"
- **Location:** pp. 10-11; Fig. 8b
- **Type:** comparison
- **Tier:** 1, comparison
- **Headline:** no
- **Evidence offered in the paper:** Figs. 5, 8b

### E-03
- **Text (verbatim):** "any relative miscalibration or template bias between pixels would have broadened the combined peaks well beyond this level, yet the comb remains fully resolved after summing."
- **Location:** p. 11
- **Type:** interpretation
- **Tier:** 2, sensitivity of the cross-pixel test
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8b
- **Depends on:** E-02
- **Checklist items:** P-12

### E-04
- **Text (verbatim):** "This confirms that the method extends to simultaneous, multiplexed readout of several pixels without measurable cross-pixel calibration bias."
- **Location:** p. 11; §4, p. 12
- **Type:** interpretation
- **Tier:** 2, new demonstration
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 8
- **Depends on:** E-01, E-03
- **Checklist items:** P-6, P-10

### E-05
- **Text (verbatim):** "The reported ΔEFWHM values include the corresponding propagated 1σ uncertainties."
- **Location:** Fig. 8 caption, p. 11
- **Type:** method
- **Tier:** 1, caption statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8a
- **Checklist items:** P-11

## Group F: Context and significance

### F-01
- **Text (verbatim):** "Conventional fluorescent X-ray calibration lines below 1 keV can be broader than the intrinsic detector resolution [10,11]."
- **Location:** §1, p. 2; Abstract sentence 1
- **Type:** citation
- **Tier:** 1, established
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [10], [11]

### F-02
- **Text (verbatim):** "a technique recently used to cross-validate TES energy calibration against an independent X-ray source on a single detector [16,17]."
- **Location:** §1, p. 2
- **Type:** citation
- **Tier:** 1, prior work
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [16], [17]

### F-03
- **Text (verbatim):** "Their larger heat capacity, compared with the smaller-absorber devices used in previous optical-photon demonstrations [15–17], reduces the pulse height per photon"
- **Location:** §1, p. 2
- **Type:** comparison
- **Tier:** 1, device comparison
- **Headline:** no
- **Evidence offered in the paper:** asserted with citation
- **References cited for it:** [15], [16], [17]

### F-04
- **Text (verbatim):** "These results demonstrate that fiber-delivered optical photons can probe the few-eV to sub-keV response of Athena-like TES microcalorimeters, offering a practical and extensible framework for future low-energy calibration studies."
- **Location:** Abstract, p. 1; §4
- **Type:** significance
- **Tier:** 2, demonstration on a new device class
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 5-8
- **Depends on:** B-03
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Transition-edge sensor (TES) microcalorimeters for future…" | F-01 |
| Abstract 2: "In this work, we investigate…" | F-04 |
| Abstract 3: "Optical pulses at 405 nm were…" | A-01, A-02 |
| Abstract 4: "Externally triggered pulses were processed…" | A-04 |
| Abstract 5: "The reconstructed spectra show…" | B-03 |
| Abstract 6: "The detector response was further tested…" | D-01, D-02 |
| Abstract 7: "These results demonstrate…" | F-04 |
| §4 1: "This work demonstrated fiber-delivered 405 nm…" | F-04 |
| §4 2: "Externally triggered pulses were processed…" | A-04 |
| §4 3: "Across the optical pulse datasets…" | D-01, B-02 |
| §4 4: "This confirms that the detector response…" | D-01, D-05, C-01 |
| §4 5: "These results establish fiber-coupled…" | F-04 |
| §4 6: "The observation and quantitative characterization of three…" | E-04 |
| §4 7: "Future work will focus…" | not a claim (plan) |

## Phase 4 reading list

[15], [16], [17], [21], [22].
