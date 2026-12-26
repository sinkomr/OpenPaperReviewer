# Phase 2: Claims registry

## Group A: Module design

### A-01
- **Text (verbatim):** "The design and physical properties of these tiles indicate they should maintain adequate absorption properties for the 350 GHz band"
- **Location:** Sec. 2.1, p. 4
- **Type:** model
- **Tier:** 2, extrapolation of an absorber beyond its measured band
- **Headline:** no
- **Evidence offered in the paper:** cited work
- **References cited for it:** [14]
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-12

### A-02
- **Text (verbatim):** "The input chains also feature 10 dB attenuators mounted at 4 K, 6 dB attenuators at 1 K, and 6 dB attenuators at 100 mK."
- **Location:** Sec. 2.2, p. 5
- **Type:** method
- **Tier:** 1, routine hardware description
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-5

### A-03
- **Text (verbatim):** "Each array contains 3448 detectors made of 30 nm thick aluminum fabricated on a hexagonal 550 µm-thick, 15 cm diameter silicon-on-insulator (SOI) wafer."
- **Location:** Sec. 2.4, p. 5
- **Type:** method
- **Tier:** 1, standard fabrication description
- **Headline:** no
- **Evidence offered in the paper:** stated; Fig. 4; Table 2
- **Supplementary material:** not needed
- **Checklist items:** P-14

### A-04
- **Text (verbatim):** "a broadband camera that will field more than 10,000 microwave kinetic inductance detectors (KIDs) across three detector arrays"
- **Location:** Abstract; Sec. 1
- **Type:** quantity
- **Tier:** 1, design count
- **Headline:** no
- **Evidence offered in the paper:** Table 2
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4

## Group B: Forecasts and science context

### B-01
- **Text (verbatim):** "Forecasts show this module will be capable of making the most sensitive to-date measurements of polarized dust emission over a large fraction of the sky at this frequency"
- **Location:** Abstract
- **Type:** citation
- **Tier:** 2, forecast taken from a published study
- **Headline:** yes
- **Evidence offered in the paper:** cited forecast
- **References cited for it:** [1]
- **Supplementary material:** not needed
- **Checklist items:** P-12

### B-02
- **Text (verbatim):** "the 350 GHz module discussed here is forecasted to improve on the signal-to-noise ratio of current state-of-the-art Planck 353 GHz polarized dust foreground measurements by a factor of > 2"
- **Location:** Sec. 1, p. 2
- **Type:** citation
- **Tier:** 2, forecast taken from a published study
- **Headline:** no
- **Evidence offered in the paper:** cited forecast
- **References cited for it:** [1]
- **Supplementary material:** not needed
- **Checklist items:** P-12

### B-03
- **Text (verbatim):** "may enable experiments such as Simons Observatory (SO) to detect r as low as 0.002"
- **Location:** Sec. 1, p. 2
- **Type:** citation
- **Tier:** 2, a detection threshold for primordial B modes
- **Headline:** no
- **Evidence offered in the paper:** cited forecast
- **References cited for it:** [1]
- **Supplementary material:** not needed
- **Checklist items:** P-3

## Group C: Detector arrays, noise and trimming

### C-01
- **Text (verbatim):** "the noise measured on a witness chip fabricated alongside the array shows no significant 1/f noise down to 0.1 Hz even under dark conditions"
- **Location:** Sec. 2.4, p. 7; Fig. 5
- **Type:** observation
- **Tier:** 2, noise performance result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-18

### C-02
- **Text (verbatim):** "increasing the capacitor geometries appears to have reduced the 1/f noise"
- **Location:** Sec. 2.4, p. 7
- **Type:** interpretation
- **Tier:** 2, attributes an improvement to a design change
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5 against a value from [18]
- **References cited for it:** [18]
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-8, P-15

### C-03
- **Text (verbatim):** "up to 40% of KIDs in an array can end up within several linewidths of each other at typical multiplexing numbers"
- **Location:** Sec. 2.4, p. 7
- **Type:** quantity
- **Tier:** 1, known feature of large KID arrays
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7
- **Supplementary material:** not needed
- **Checklist items:** P-4

### C-04
- **Text (verbatim):** "Large radial deviation likely results from inductor linewidth variation across each wafer."
- **Location:** Fig. 6 caption, p. 7
- **Type:** interpretation
- **Tier:** 2, assigns a fabrication cause
- **Headline:** no
- **Evidence offered in the paper:** radial pattern in Fig. 6
- **Supplementary material:** not needed
- **Checklist items:** P-8

### C-05
- **Text (verbatim):** "The right shows that the frequency targeting is greatly increased by this secondary editing"
- **Location:** Fig. 6 caption, p. 7
- **Type:** observation
- **Tier:** 2, performance of the editing step
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6
- **Supplementary material:** not needed
- **Checklist items:** P-5

### C-06
- **Text (verbatim):** "with less than a 1 percent deviation from the newly designed values"
- **Location:** Fig. 6 caption, p. 7
- **Type:** quantity
- **Tier:** 2, a precision figure for the editing
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6 right panel
- **Depends on:** C-05
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-18

### C-07
- **Text (verbatim):** "the collided fraction is reduced from 39% to 15% for a 5 linewidth separation and from 23% to 8% for a 2.5 linewidth separation"
- **Location:** Fig. 7 caption, p. 8
- **Type:** model
- **Tier:** 2, projection from measured frequencies to expected loading
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7
- **Depends on:** C-05
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-9

### C-08
- **Text (verbatim):** "a substantial increase in the number of usable low cross talk detectors that is comparable to the gain that would be obtained by adding a fourth array"
- **Location:** Sec. 2.4, p. 7
- **Type:** comparison
- **Tier:** 2, quantitative benefit claim
- **Headline:** no
- **Evidence offered in the paper:** Figs. 6, 7
- **Depends on:** C-07
- **Supplementary material:** not needed
- **Checklist items:** P-4

### C-09
- **Text (verbatim):** "All three 350 GHz arrays were successfully edited without issues with only a handful of resonators lost in the process"
- **Location:** Sec. 2.4, p. 7
- **Type:** observation
- **Tier:** 1, direct count
- **Headline:** no
- **Evidence offered in the paper:** Table 2
- **Supplementary material:** not needed
- **Checklist items:** P-4

### C-10
- **Text (verbatim):** "This result supports that resonator frequency editing is a robust process that can scale to large focal planes of KIDs."
- **Location:** Sec. 2.4, p. 7
- **Type:** interpretation
- **Tier:** 2, generalisation from three wafers
- **Headline:** no
- **Evidence offered in the paper:** Table 2
- **Depends on:** C-09
- **Supplementary material:** not needed
- **Checklist items:** P-13

## Group D: NIST FTS characterisation of Array 1

### D-01
- **Text (verbatim):** "Results demonstrate a low edge 3 dB point of approximately 326 GHz for this array"
- **Location:** Sec. 2.4, pp. 7-8; Fig. 8
- **Type:** quantity
- **Tier:** 1, direct FTS measurement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8
- **Supplementary material:** not needed
- **Checklist items:** P-18

### D-02
- **Text (verbatim):** "which confirms direct room-temperature measurements of the feedhorn waveguide cutoff taken with a millimeter-wave vector network analyzer"
- **Location:** Sec. 2.4, p. 8
- **Type:** comparison
- **Tier:** 1, agreement of two methods
- **Headline:** no
- **Evidence offered in the paper:** cited work
- **References cited for it:** [24]
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-20

### D-03
- **Text (verbatim):** "Subsequent arrays had feedhorns receive an additional round of gold plating in order to reduce the diameter of the waveguide aperture"
- **Location:** Sec. 2.4, p. 8
- **Type:** method
- **Tier:** 1, hardware history
- **Headline:** no
- **Evidence offered in the paper:** stated
- **Supplementary material:** not needed
- **Checklist items:** P-3

## Group E: Cryogenic validation

### E-01
- **Text (verbatim):** "took approximately 3.5 days after turning on the Mod-Cam pulse tubes to cool to 4 K base temperatures"
- **Location:** Sec. 3.1, p. 9
- **Type:** observation
- **Tier:** 1, routine cooldown record
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9 top
- **Supplementary material:** not needed
- **Checklist items:** P-5

### E-02
- **Text (verbatim):** "The time required to cool the 350 GHz module in Mod-Cam is consistent with prior published results for the 280 GHz module"
- **Location:** Sec. 3.1, p. 10
- **Type:** comparison
- **Tier:** 1, routine comparison
- **Headline:** no
- **Evidence offered in the paper:** cited work
- **References cited for it:** [11]
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-4

### E-03
- **Text (verbatim):** "the module achieved stable 80 mK focal plane base temperatures in Mod-Cam with only moderate levels of DR still power optimization"
- **Location:** Sec. 3.1, p. 10
- **Type:** observation
- **Tier:** 1, base temperature of a dilution-cooled stage
- **Headline:** no
- **Evidence offered in the paper:** none for 80 mK; Fig. 9 top
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-18

### E-04
- **Text (verbatim):** "achieving stable cryogenic performance with a 100 mK focal plane"
- **Location:** Abstract; Sec. 4
- **Type:** observation
- **Tier:** 1, expected performance of a dilution-cooled module
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 9
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-13

### E-05
- **Text (verbatim):** "The 350 GHz module demonstrated stable cryogenic temperatures during testing for timescales >1 week"
- **Location:** Sec. 3.1, p. 10
- **Type:** observation
- **Tier:** 1, operational statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9 (parts of the period)
- **Supplementary material:** not needed
- **Checklist items:** P-10

### E-06
- **Text (verbatim):** "We then calculate the root mean square focal plane temperature variation, ∆TRM S , finding ∆TRM S = 3.9×10−5 K."
- **Location:** Sec. 3.1, p. 10
- **Type:** quantity
- **Tier:** 1, direct statistic of a time series
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9 bottom
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-18

### E-07
- **Text (verbatim):** "This result is within 20% of the variations seen in the 280 GHz module focal plane over similar timescales"
- **Location:** Sec. 3.1, p. 10
- **Type:** comparison
- **Tier:** 1, comparison of two statistics
- **Headline:** no
- **Evidence offered in the paper:** cited work
- **References cited for it:** [11]
- **Depends on:** E-06
- **Supplementary material:** not needed
- **Checklist items:** P-4

### E-08
- **Text (verbatim):** "focal plane temperature variations are expected to generate only trivial fractional frequency shifts in our detectors compared to shifts induced by on-sky loading"
- **Location:** Sec. 3.1, p. 10
- **Type:** model
- **Tier:** 1, order-of-magnitude expectation
- **Headline:** no
- **Evidence offered in the paper:** cited work
- **References cited for it:** [11]
- **Depends on:** E-06
- **Supplementary material:** not needed
- **Checklist items:** P-22

### E-09
- **Text (verbatim):** "additional cooling power in Prime-Cam has been shown sufficient to fully cool these stages to their expected base temperatures"
- **Location:** Sec. 3.1, p. 9
- **Type:** citation
- **Tier:** 1, receiver cooling statement
- **Headline:** no
- **Evidence offered in the paper:** cited manuscript in preparation
- **References cited for it:** [25]
- **Supplementary material:** not needed
- **Checklist items:** P-1

## Group F: Test scope, yield and mapping

### F-01
- **Text (verbatim):** "Across the 11 networks we successfully found >82% of designed resonators with the default parameter settings assigned to our peakfinding algorithm, yielding a total of more than 5200 found resonators."
- **Location:** Sec. 3.1.1, p. 10
- **Type:** quantity
- **Tier:** 2, yield of a new module
- **Headline:** no
- **Evidence offered in the paper:** Fig. 10
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-10, P-11

### F-02
- **Text (verbatim):** "This yield estimate is roughly consistent with the percentage of resonators separated by >5 linewidths after trimming under expected on-sky loading conditions"
- **Location:** Sec. 3.1.1, p. 10
- **Type:** comparison
- **Tier:** 2, compares a measured with a projected yield
- **Headline:** no
- **Evidence offered in the paper:** Figs. 7 (cited as 8), 10
- **Depends on:** F-01, C-07
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-8

### F-03
- **Text (verbatim):** "We then report on the results of in-lab testing of the fully-integrated module"
- **Location:** Abstract
- **Type:** method
- **Tier:** 1, scope of the test
- **Headline:** yes
- **Evidence offered in the paper:** Secs. 3.1.1-3.1.3
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-13

### F-04
- **Text (verbatim):** "The module demonstrates stable cryogenic operation over long timescales with high yield in the detector arrays under realistic loading conditions."
- **Location:** Sec. 4, p. 14; Abstract
- **Type:** interpretation
- **Tier:** 2, detector performance under representative loading
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 9, 10
- **Depends on:** F-01, F-03
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-13, P-18

### F-05
- **Text (verbatim):** "We have also shown the ability to physically locate detectors using a translating source"
- **Location:** Sec. 4, p. 14
- **Type:** interpretation
- **Tier:** 2, new mapping capability for this module
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 11
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-9, P-16, P-21

## Group G: Module passband

### G-01
- **Text (verbatim):** "Both arrays demonstrate a band center of approximately 350 GHz as expected"
- **Location:** Sec. 3.1.3, p. 13
- **Type:** quantity
- **Tier:** 1, direct reading of the measured band
- **Headline:** no
- **Evidence offered in the paper:** Fig. 12
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-19

### G-02
- **Text (verbatim):** "for Array 1 the low cutoff 3 dB point occurs at 327 GHz while for Array 2 the low cutoff 3 dB point occurs at 330 GHz"
- **Location:** Sec. 3.1.3, p. 13
- **Type:** quantity
- **Tier:** 2, sets overlap with a water line
- **Headline:** no
- **Evidence offered in the paper:** Fig. 12
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-18, P-19

### G-03
- **Text (verbatim):** "For both arrays, the high edge of the band, defined by the shared 100 mK lowpass edge filter, has a 3 dB point of 375 GHz."
- **Location:** Sec. 3.1.3, p. 13
- **Type:** quantity
- **Tier:** 2, sets overlap with atmospheric lines
- **Headline:** no
- **Evidence offered in the paper:** Fig. 12
- **Supplementary material:** not needed
- **Checklist items:** P-18

### G-04
- **Text (verbatim):** "a passband comparable to designed specifications"
- **Location:** Abstract
- **Type:** comparison
- **Tier:** 1, measured band against design
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 12
- **References cited for it:** [24]
- **Depends on:** G-02, G-03
- **Supplementary material:** not needed
- **Checklist items:** P-20

### G-05
- **Text (verbatim):** "The full module passband measurements have confirmed that re-plating the feedhorns with additional gold is a viable option for increasing the waveguide cutoff"
- **Location:** Sec. 4, p. 14
- **Type:** interpretation
- **Tier:** 2, causal claim about a fabrication fix
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 12; [24]
- **References cited for it:** [24]
- **Depends on:** G-02, D-03
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-18, P-20

### G-06
- **Text (verbatim):** "The difference between the low-edge cutoff for Array 1 and the corresponding cutoff measured at NIST and shown in Fig. 8 is also within the expected uncertainty for our FTS."
- **Location:** Sec. 3.1.3, p. 13
- **Type:** comparison
- **Tier:** 1, consistency of two FTS runs
- **Headline:** no
- **Evidence offered in the paper:** none for the uncertainty
- **Depends on:** D-01, G-02
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-19

### G-07
- **Text (verbatim):** "we find the cutoff at 375 GHz extends in to the water line where little atmospheric transmission occurs"
- **Location:** Sec. 4, p. 14
- **Type:** interpretation
- **Tier:** 1, reading of band against atmosphere
- **Headline:** no
- **Evidence offered in the paper:** Fig. 12
- **Depends on:** G-03
- **Supplementary material:** not needed
- **Checklist items:** P-5

### G-08
- **Text (verbatim):** "This allowed us to iterate on and fine tune the FTS positioning until good alignment was demonstrated."
- **Location:** Sec. 3.1.3, p. 13
- **Type:** method
- **Tier:** 1, alignment procedure
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-19

## Group H: Novelty

### H-01
- **Text (verbatim):** "this is the first work to report on the status of the 350 GHz module and detector arrays"
- **Location:** Sec. 1, p. 2
- **Type:** significance
- **Tier:** 1, priority statement
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-12

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "The CCAT Collaboration's Prime-Cam instrument will soon…" | background plan; B-01 |
| Abstract 2: "Featuring prominently in Prime-Cam's calibration…" | A-04 |
| Abstract 3: "Forecasts show this module…" | B-01 |
| Abstract 4: "In this work we discuss the design…" | A-01, A-02, A-03 |
| Abstract 5: "We then report on the results…" | F-03, E-04, F-04, G-04 |
| Abstract 6: "Upon completion of these tests…" | F-03 (logistics not separately testable) |
| Conclusion 1: "The 350 GHz broadband instrument module has been successfully tested…" | F-03 |
| Conclusion 2: "The module demonstrates stable cryogenic operation…" | E-04, F-04 |
| Conclusion 3: "We have also shown the ability…" | F-05 |
| Conclusion 4: "The full module passband measurements have confirmed…" | G-05 |
| Conclusion 5: "On the high edge of the measured passband…" | G-03, G-07 |
| Conclusion 6: "Efforts are currently underway to fabricate…" | plan; G-07 |

## Phase 4 reading list

[1], [24], [11] (high); [14], [18], [10] (needed by B-03, A-01, C-02, F-05).
