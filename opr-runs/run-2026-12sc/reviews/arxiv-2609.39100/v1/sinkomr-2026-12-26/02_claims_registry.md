# Phase 2: Claims registry

## Group A: System design and architecture

### A-01
- **Text (verbatim):** "The readout systems for these telescopes use microwave frequency multiplexing to simultaneously read out 860 optically-coupled bolometers per transmission line."
- **Location:** Abstract; §3
- **Type:** method
- **Tier:** 2, design capability stated in the abstract as context; no result or conclusion of this paper rests on it
- **Headline:** no
- **Evidence offered in the paper:** §3 channel counts (1,720 optical channels on two lines); Fig. 9
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-8

### A-02
- **Text (verbatim):** "A single URH carries signals for up to 24 individual RF and DC chains, so four URHs are used to read out the 13 OTs discussed in this work."
- **Location:** §3
- **Type:** method
- **Tier:** 1, hardware description
- **Headline:** no
- **Evidence offered in the paper:** Moore et al. 2022
- **References cited for it:** Moore et al. 2022
- **Supplementary material:** not needed

### A-03
- **Text (verbatim):** "one fully-loaded seven-slot ATCA crate can therefore read out six such UFMs, or two OTs."
- **Location:** §3
- **Type:** method
- **Tier:** 1, hardware arithmetic
- **Headline:** no
- **Evidence offered in the paper:** text
- **Supplementary material:** not needed

### A-04
- **Text (verbatim):** "4 x ATCA crates"
- **Location:** Fig. 2, label
- **Type:** method
- **Tier:** 1, system block diagram of the deployed receiver
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-9

## Group B: Installation and readout operations

### B-01
- **Text (verbatim):** "While we have been able to mitigate temperature-related failures of some of these components by procuring “industrial” versions, which are rated to significantly lower temperatures, we have had to actively monitor for failures of other components and replace as necessary"
- **Location:** §4
- **Type:** observation
- **Tier:** 1, field experience report
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed

### B-02
- **Text (verbatim):** "previous work has established that these diurnal temperature changes do not introduce a systematic signal contamination via changes to the physical lengths and dielectric permittivities of the SMuRF systems’ warm coaxial cables"
- **Location:** §4
- **Type:** citation
- **Tier:** 2, rules out a known systematic
- **Headline:** no
- **Evidence offered in the paper:** Silva-Feaver et al. 2022; Satterthwaite et al. 2026
- **References cited for it:** Silva-Feaver et al. 2022; Satterthwaite et al. 2026
- **Supplementary material:** not needed

### B-03
- **Text (verbatim):** "Solving these engagement issues and sourcing components which are robust to the ambient environment are key factors which have enabled us to sustain operation of the readout system with minimal physical intervention."
- **Location:** §4
- **Type:** interpretation
- **Tier:** 2, reliability claim
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-7

### B-04
- **Text (verbatim):** "As resonator locations, in the absence of a flux ramp or incident TES signal, do not appreciably shift during operation, we run this tuning step once per cool-down of the LATR."
- **Location:** §5.1
- **Type:** method
- **Tier:** 1, operating procedure
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed

### B-05
- **Text (verbatim):** "We target a flux ramp amplitude equivalent to five flux quanta in the SQUIDs as a flux ramp modulation frequency of 20 kHz has been shown empirically to minimize RF phase noise (M. Silva-Feaver 2023)."
- **Location:** §5.2
- **Type:** citation
- **Tier:** 1, operating choice taken from a thesis
- **Headline:** no
- **Evidence offered in the paper:** thesis
- **References cited for it:** Silva-Feaver 2023
- **Supplementary material:** not needed

### B-06
- **Text (verbatim):** "This tracking initialization process typically takes about 5 minutes and it is run after every tune of the system"
- **Location:** §5.2
- **Type:** method
- **Tier:** 1, procedure timing
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed

### B-07
- **Text (verbatim):** "Note that we observe instability in the UHF detectors around low bias points due to their fast time constants. However, this does not appreciably affect our measurement of the transition"
- **Location:** §5.3
- **Type:** interpretation
- **Tier:** 2, bears on UHF yield and bias choice
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8b
- **References cited for it:** Dutcher et al. 2026
- **Supplementary material:** not needed
- **Checklist items:** P-5

### B-08
- **Text (verbatim):** "We find this to be an effective balance between maintaining optimal detector bias points and observing efficiency."
- **Location:** §5.3
- **Type:** interpretation
- **Tier:** 2, operating-cadence choice
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed

## Group C: Channel yield

### C-01
- **Text (verbatim):** "We find that 93.1% of microwave resonators and 86.3% of SQUIDs are identified, with strong consistency across passbands."
- **Location:** §6.1; Fig. 9
- **Type:** quantity
- **Tier:** 2, measured yield on a large array
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-11

### C-02
- **Text (verbatim):** "successful readout of 81.4% of its optically-coupled bolometers"
- **Location:** Abstract; §6.1; §7
- **Type:** quantity
- **Tier:** 2, headline yield
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 9; §6.1
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-8, P-10, P-11

### C-03
- **Text (verbatim):** "which is in excess of the 70% and 80% criteria used for the baseline and goal projections, respectively, presented in Simons Observatory Collaboration (2019)."
- **Location:** §6.1; Abstract ("exceeds projections")
- **Type:** comparison
- **Tier:** 2, headline comparison with design targets
- **Headline:** yes
- **Evidence offered in the paper:** 81.4% against 70% and 80%
- **References cited for it:** Simons Observatory Collaboration 2019
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-12

### C-04
- **Text (verbatim):** "The relatively lower fraction of LF TES detectors which exhibit a measured transition may be improved as we continue to optimize their parameters for I−V curve acquisition"
- **Location:** §6.1
- **Type:** interpretation
- **Tier:** 2, explanation of the low LF yield
- **Headline:** no
- **Evidence offered in the paper:** asserted mechanism (heating)
- **Supplementary material:** not needed

## Group D: TES bias-line noise

### D-01
- **Text (verbatim):** "Despite the five-fold increase in bias line voltage between the two measurements, we observe a 2.5x increase in the low-frequency noise at 0.01 Hz for 90 GHz detectors, and 3.8x for 150 GHz detectors."
- **Location:** §6.2; Fig. 10
- **Type:** observation
- **Tier:** 2, scaling of a noise source
- **Headline:** no
- **Evidence offered in the paper:** Fig. 10 fits
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-14

### D-02
- **Text (verbatim):** "Assuming a two-fold increase in low-frequency bias line noise from doubling the bias line voltage from 0.5V0.5Rfrac —which would be an over-estimate given this measurement—this would predict a five-fold overall decrease"
- **Location:** §6.2
- **Type:** model
- **Tier:** 2, extrapolation that carries the bias-noise conclusion
- **Headline:** no
- **Evidence offered in the paper:** current divider; Fig. 10
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-5

### D-03
- **Text (verbatim):** "this reduced low-frequency bias line noise would predict a knee frequency of O (100 µHz) at 90 GHz and O (1 mHz) at 150 GHz"
- **Location:** §6.2
- **Type:** model
- **Tier:** 2, quantitative result of the bias-noise study
- **Headline:** no
- **Evidence offered in the paper:** Fig. 10 fits and on-sky white levels
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-8

### D-04
- **Text (verbatim):** "which is several orders of magnitude below the knee frequency needed to enable the LAT’s multipole coverage"
- **Location:** §6.2
- **Type:** comparison
- **Tier:** 2, the margin claimed
- **Headline:** no
- **Evidence offered in the paper:** Simons Observatory Collaboration 2019
- **References cited for it:** Simons Observatory Collaboration 2019
- **Depends on:** D-03
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-13

### D-05
- **Text (verbatim):** "This therefore shows strong performance of the DC signals output by the SMuRF systems’ RTMs, whose stability is not significantly contributing to low-frequency noise."
- **Location:** §6.2; §7
- **Type:** interpretation
- **Tier:** 2, headline: bias lines do not limit low-frequency noise
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 10
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-15

## Group E: Readout white noise

### E-01
- **Text (verbatim):** "We observe white noise performance of roughly 34 pA Hz−1/2 for the dark stare scan, and roughly 35 pA Hz−1/2 for the on-sky CMB scan."
- **Location:** §6.3.1; Fig. 11
- **Type:** quantity
- **Tier:** 2, direct readout-noise measurement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 11
- **Supplementary material:** not needed
- **Checklist items:** P-9

### E-02
- **Text (verbatim):** "these changes do not appreciably impact the computed knee frequency."
- **Location:** §6.3.1
- **Type:** observation
- **Tier:** 2, stability of low-frequency noise under scanning
- **Headline:** no
- **Evidence offered in the paper:** Fig. 11
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-13

### E-03
- **Text (verbatim):** "While we observe a large number of spikes, we find that they are narrow in frequency space and therefore make a small contribution to the signal’s variance."
- **Location:** Fig. 11 caption
- **Type:** quantity
- **Tier:** 2, dismisses a visible artefact
- **Headline:** no
- **Evidence offered in the paper:** Fig. 11
- **Supplementary material:** not needed
- **Checklist items:** P-6

### E-04
- **Text (verbatim):** "We measure a median readout white noise of 68.1 pA Hz−1/2 ."
- **Location:** §6.3.2; Fig. 13
- **Type:** quantity
- **Tier:** 2, headline noise number
- **Headline:** no
- **Evidence offered in the paper:** Fig. 13
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-3, P-10

### E-05
- **Text (verbatim):** "readout noise-equivalent current consistent with pre-deployment specifications."
- **Location:** Abstract; §6.3.2 ("performing as expected")
- **Type:** comparison
- **Tier:** 2, headline: specification met
- **Headline:** yes
- **Evidence offered in the paper:** 68.1 against 65 pA/√Hz
- **References cited for it:** McCarrick et al. 2021
- **Depends on:** E-04
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-13

### E-06
- **Text (verbatim):** "this may be due in part to the fact that resonator quality factor has been shown to decrease upon coupling to detectors (D. Dutcher et al. 2026)."
- **Location:** §6.3.2
- **Type:** interpretation
- **Tier:** 2, explains the factor of two over open SQUIDs
- **Headline:** no
- **Evidence offered in the paper:** Dutcher et al. 2026
- **References cited for it:** Dutcher et al. 2026
- **Depends on:** E-04
- **Supplementary material:** not needed
- **Checklist items:** P-5

### E-07
- **Text (verbatim):** "We performed this optimization once following the installation of the detector modules and readout system to the LATR, and we use the attenuations which produce the minimum measured white noise for all subsequent data acquisition."
- **Location:** §6.3.2; Fig. 12
- **Type:** method
- **Tier:** 1, tuning procedure
- **Headline:** no
- **Evidence offered in the paper:** Fig. 12
- **Supplementary material:** not needed
- **Checklist items:** P-6

### E-08
- **Text (verbatim):** "Figure 13 shows that that readout is on the order of a percent-level contribution to overall on-sky in-transition noise."
- **Location:** §6.3.2; §7
- **Type:** comparison
- **Tier:** 2, headline: readout is subdominant
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 13
- **Depends on:** E-04
- **Supplementary material:** not needed
- **Checklist items:** P-8

## Group F: Significance and conclusions

### F-01
- **Text (verbatim):** "Nearly 100,000 optically-coupled transition-edge sensor bolometers have been deployed across the observatory’s four telescopes"
- **Location:** Abstract; §1
- **Type:** quantity
- **Tier:** 2, scale of deployment
- **Headline:** no
- **Evidence offered in the paper:** §1 counts
- **References cited for it:** Galitzki et al. 2024; Harrington et al. 2026; Bhandarkar et al. 2025
- **Supplementary material:** not needed

### F-02
- **Text (verbatim):** "This has enabled the largest deployment of superconducting sensors for astronomical observations to date."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2, priority claim
- **Headline:** yes
- **Evidence offered in the paper:** asserted; counts in §1
- **Supplementary material:** not needed

### F-03
- **Text (verbatim):** "This system achieves a multiplexing factor of 860 for optically-coupled detectors, which is more than 12x that of telescopes which use other paradigms such as time-division or frequency-division multiplexing"
- **Location:** §1
- **Type:** comparison
- **Tier:** 2, comparison with other readout methods
- **Headline:** no
- **Evidence offered in the paper:** Dober et al. 2021
- **References cited for it:** Dober et al. 2021
- **Supplementary material:** not needed

### F-04
- **Text (verbatim):** "We show that the readout system’s performance enables the instrument to meet key benchmarks"
- **Location:** Abstract; §7
- **Type:** significance
- **Tier:** 2, headline summary
- **Headline:** yes
- **Evidence offered in the paper:** §6
- **Depends on:** C-02, C-03, E-05
- **Supplementary material:** not needed
- **Checklist items:** P-7

### F-05
- **Text (verbatim):** "We have presented the successful deployment and commissioning of the detector readout system for the Simons Observatory LAT’s 63,000 detectors."
- **Location:** §7
- **Type:** observation
- **Tier:** 1, deployment statement
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 5–13
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "We present the design, implementation, and initial performance…" | F-05 |
| Abstract 2: "The Simons Observatory is a cosmic microwave background experiment…" | none: site description |
| Abstract 3: "In addition to its 6 m LAT…" | none: observatory description |
| Abstract 4: "Nearly 100,000 optically-coupled…" | F-01 |
| Abstract 5: "The readout systems for these telescopes…" | A-01 |
| Abstract 6: "This is enabled by the large-scale fabrication…" | none: background on enabling hardware |
| Abstract 7: "This has enabled the largest deployment…" | F-02 |
| Abstract 8: "This paper focuses on the design…" | none: scope |
| Abstract 9: "We present performance results…" | none: scope |
| Abstract 10: "We show that the readout system’s performance…" | F-04, C-02, C-03, E-05 |
| Conclusion 1: "We have presented the successful deployment…" | F-05 |
| Conclusion 2: "We described the installation…" | A-04, B-01, B-03 |
| Conclusion 3: "Characterization measurements presented in Section 6…" | F-04, C-02, D-05, E-08 |
| Conclusion 4: "This represents a key milestone…" | none: outlook |
| Conclusion 5: "We look forward to presenting…" | none: future work |

## Reading list

Simons Observatory Collaboration 2019; McCarrick et al. 2021; Dutcher et al. 2026; Satterthwaite et al. 2024; Harrington et al. 2026; Satterthwaite et al. 2026; Dober et al. 2021; Yu et al. 2023; Moore et al. 2022.
