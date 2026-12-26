# Phase 2: Claims registry

## Group A: Background and readout physics

### A-01
- **Text (verbatim):** "Flux jumps occur in the readout electronics of Transition Edge Sensor (TES) detectors coupled to Superconducting Quantum Interference Devices (SQUIDs), as a consequence of the periodic transfer function of SQUIDs"
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 1, textbook mechanism
- **Headline:** yes
- **Evidence offered in the paper:** Sec. 2.3, Fig. 1
- **References cited for it:** [27]
- **Supplementary material:** not needed

### A-02
- **Text (verbatim):** "these flux jumps manifest as discontinuities in the TOD and, if not properly corrected, propagate into the calibration and map-making pipelines"
- **Location:** Sec. 1, p3
- **Type:** interpretation
- **Tier:** 1, established systematic
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed

### A-03
- **Text (verbatim):** "Current observations constrain this parameter to r < 0.036 at 95% confidence level [4, 5]."
- **Location:** Sec. 1, p2
- **Type:** citation
- **Tier:** 1, literature value
- **Headline:** no
- **Evidence offered in the paper:** cited
- **References cited for it:** [4], [5]
- **Supplementary material:** not needed

### A-04
- **Text (verbatim):** "LiteBIRD [11], Simons Observatory [12], and CMB-S4 [13] aiming to reach sensitivities corresponding to σ (r) ∼ 10−3 or better."
- **Location:** Sec. 1, p3
- **Type:** citation
- **Tier:** 1, literature value
- **Headline:** no
- **Evidence offered in the paper:** cited
- **References cited for it:** [11], [12], [13]
- **Supplementary material:** not needed

### A-05
- **Text (verbatim):** "Stable operating points occur where dVsq /dϕtot > 0; points with negative slope are unstable"
- **Location:** Sec. 2.3, p5
- **Type:** model
- **Tier:** 1, standard feedback analysis
- **Headline:** no
- **Evidence offered in the paper:** Eq. 1, Fig. 1
- **References cited for it:** [27]
- **Supplementary material:** not needed

### A-06
- **Text (verbatim):** "the finite loop gain and the non-horizontal feedback load line can make the flux jump slightly lower than one flux quantum"
- **Location:** Sec. 2.3, p6
- **Type:** model
- **Tier:** 1, standard feedback analysis
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1
- **Supplementary material:** not needed

### A-07
- **Text (verbatim):** "yields a conversion factor of ∼ 4.36 × 105 ADU."
- **Location:** Sec. 2.3, Eq. 2, p6
- **Type:** quantity
- **Tier:** 1, arithmetic
- **Headline:** no
- **Evidence offered in the paper:** Eq. 2 and nominal values
- **Supplementary material:** not needed

### A-08
- **Text (verbatim):** "In EBEX [28], the flux jump effect was mitigated by continuously monitoring the SQUID DC output voltage and automatically adjusting the flux bias to restore the original operating point [29]."
- **Location:** Sec. 2.3, p6
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** cited
- **References cited for it:** [28], [29]
- **Supplementary material:** not needed

### A-09
- **Text (verbatim):** "their exact methods are computationally expensive, whereas their approximate implementations are not optimized for the characteristics of our data."
- **Location:** Sec. 1, p3–4
- **Type:** comparison
- **Tier:** 2, justifies the method
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **References cited for it:** [25], [26]
- **Supplementary material:** not needed

## Group B: Detector selection

### B-01
- **Text (verbatim):** "for QUBIC, this threshold is ±4, 194, 176 ADU."
- **Location:** Sec. 3.1, p7
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **Supplementary material:** not needed

### B-02
- **Text (verbatim):** "jumps occurring near the saturation limit may appear with an artificially reduced amplitude and are excluded from the analysis when the corresponding detector is flagged as saturated."
- **Location:** Sec. 3.1, p7
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed

### B-03
- **Text (verbatim):** "25 detectors are excluded from the 2025 observations"
- **Location:** Sec. 3.1, p7; Appendix A
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. A1
- **Supplementary material:** not needed

### B-04
- **Text (verbatim):** "while 43 detectors are excluded from the 2023 observations."
- **Location:** Sec. 3.1, p7
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed

## Group C: Detection and refinement

### C-01
- **Text (verbatim):** "The difference between successive median values is then calculated, producing a filter response analogous to that of a Haar filter."
- **Location:** Sec. 3.2, p8
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **Supplementary material:** not needed

### C-02
- **Text (verbatim):** "The detection algorithm is designed to identify potential flux jumps while minimizing false negatives."
- **Location:** Sec. 3.2, p8
- **Type:** method
- **Tier:** 2, performance claim
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed

### C-03
- **Text (verbatim):** "These values were determined empirically and provide good performance across a wide range of detectors."
- **Location:** Sec. 3.2, p9–10
- **Type:** method
- **Tier:** 2, performance claim
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed

### C-04
- **Text (verbatim):** "After analyzing multiple datasets, we have determined values that perform robustly across a wide range of detectors"
- **Location:** Sec. 3.3, p12; Appendix B
- **Type:** method
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Table B1 lists values; no performance measure
- **Supplementary material:** not needed

### C-05
- **Text (verbatim):** "This two-stage approach (Haar filter detection followed by decision-tree baseline modeling) allows the identification of genuine flux jumps while rejecting false positives."
- **Location:** Sec. 3.3, p13; restated in Sec. 5 ("more reliable discrimination between true flux jumps and spurious detections")
- **Type:** method
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6
- **Supplementary material:** not needed

### C-06
- **Text (verbatim):** "It also yields precise onset and termination times, which are essential for subsequent correction."
- **Location:** Sec. 3.3, p13
- **Type:** method
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Figs. 5, 6
- **Supplementary material:** not needed

### C-07
- **Text (verbatim):** "We set max depth equal to the number of candidate jumps identified by the Haar filter, with a minimum value of 3."
- **Location:** Sec. 3.3, p11–12
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6
- **Supplementary material:** not needed

## Group D: Amplitude statistics

### D-01
- **Text (verbatim):** "most events fall within the gray region spanning 3.5 × 105 to 5.5 × 105 ADUs."
- **Location:** Sec. 4.1, p13; Fig. 7
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7
- **Supplementary material:** not needed

### D-02
- **Text (verbatim):** "Two prominent clusters are visible around 4.5 × 105 ADUs and 9 × 105 ADUs"
- **Location:** Sec. 4.1, p13; Figs. 7, 8
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Figs. 7, 8
- **Supplementary material:** not needed

### D-03
- **Text (verbatim):** "The resulting flux jump amplitude distributions are consistent with the expected values derived from the SQUID and FLL configuration, with a main population centered between 4.5 × 105 and 5 × 105 ADUs."
- **Location:** Sec. 5, p21; Sec. 4.1
- **Type:** comparison
- **Tier:** 2
- **Headline:** no. The abstract says only that a comparison was made, and the offset is stated in Sec. 4.1.
- **Evidence offered in the paper:** Figs. 7, 8; Eq. 2
- **Depends on:** A-07
- **Supplementary material:** not needed

### D-04
- **Text (verbatim):** "This offset may arise from uncertainties and channel-to-channel variations in the effective readout parameters ... The finite loop gain and the non-horizontal feedback load line may also introduce a small deviation"
- **Location:** Sec. 4.1, p15
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Depends on:** A-06
- **Supplementary material:** not needed

### D-05
- **Text (verbatim):** "The amplitude distribution is remarkably similar to that observed in 2023"
- **Location:** Sec. 4.1, p14
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Figs. 7, 8
- **Supplementary material:** not needed

### D-06
- **Text (verbatim):** "A smaller, but clearly identifiable, cluster is also present near 1.4 × 106 ADUs, corresponding to approximately three times the nominal flux quantum."
- **Location:** Sec. 4.1, p14–15
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8
- **Supplementary material:** not needed

### D-07
- **Text (verbatim):** "The absence of a substantial population below the nominal single quantum peak should therefore be interpreted in light of the saturation cut."
- **Location:** Sec. 4.1, p15
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8
- **Supplementary material:** not needed

### D-08
- **Text (verbatim):** "This consistency across independent observing campaigns supports the robustness of the detection pipeline."
- **Location:** Sec. 4.1, p15
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Figs. 7, 8
- **Depends on:** D-05
- **Supplementary material:** not needed

### D-09
- **Text (verbatim):** "the amplitude is determined from the local baseline levels before and after each discontinuity, allowing the correction to account for possible event-to-event variations arising from the FLL operating point and the readout chain."
- **Location:** Sec. 4.1, p13
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed

### D-10
- **Text (verbatim):** "The vertical dashed red lines indicate the expected amplitude range around the theoretical value."
- **Location:** Fig. 12 caption, p19
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 12
- **Depends on:** A-07
- **Supplementary material:** not needed

## Group E: Correction and validation

### E-01
- **Text (verbatim):** "Our correction procedure shifts all samples following a detected flux jump by the estimated jump amplitude, thereby restoring continuity with the baseline level preceding the event."
- **Location:** Sec. 4.2, p15; Figs. 9, 10
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Figs. 9, 10
- **Supplementary material:** not needed

### E-02
- **Text (verbatim):** "This procedure avoids the introduction of artificial features in subsequent Fourier analyses, since flagged samples are excluded from the sky projection."
- **Location:** Sec. 4.2, p17
- **Type:** method
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 10
- **References cited for it:** [36]
- **Supplementary material:** not needed

### E-03
- **Text (verbatim):** "In both observing campaigns, the DT-based estimates are more strongly concentrated around the expected amplitude corresponding to a single flux quantum."
- **Location:** Sec. 4.2, p18; Fig. 12
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 12
- **Supplementary material:** not needed

### E-04
- **Text (verbatim):** "This refinement significantly improves the robustness of amplitude estimation"
- **Location:** Sec. 5, p21; Sec. 4.2
- **Type:** method
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 11, 12; Table 2
- **Depends on:** E-03, E-05
- **Supplementary material:** not needed

### E-05
- **Text (verbatim):** "In all cases, the DT-based correction reduces the z-score associated with the flux jump correction"
- **Location:** Sec. 4.2, p20; Table 2
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Table 2
- **Supplementary material:** not needed

### E-06
- **Text (verbatim):** "The similarity between σnoDT and σDT indicates that the DT stage does not artificially reduce the signal fluctuations."
- **Location:** Sec. 4.2, p20
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Table 2
- **Supplementary material:** not needed

### E-07
- **Text (verbatim):** "a window of 4000 samples provides a sufficiently broad interval to capture the local trend of the signal around the flux jumps."
- **Location:** Sec. 4.2, p20
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed

## Group F: Overall conclusions, cost and availability

### F-01
- **Text (verbatim):** "we present an automated pipeline to identify and correct flux jumps in the calibration data of the QUBIC ... instrument"
- **Location:** Abstract
- **Type:** method
- **Tier:** 1
- **Headline:** yes
- **Evidence offered in the paper:** Secs. 3, 4
- **Supplementary material:** not needed

### F-02
- **Text (verbatim):** "The proposed pipeline successfully corrects these events, allowing the recovery of affected data and enabling their use in subsequent CMB analysis."
- **Location:** Abstract
- **Type:** method
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 9–11, Table 2
- **Depends on:** E-01
- **Supplementary material:** not needed

### F-03
- **Text (verbatim):** "the method provides a robust and scalable solution for flux jump mitigation in TES-based CMB experiments, improving both the accuracy of amplitude reconstruction and the reliability of event identification."
- **Location:** Sec. 5, p21
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Secs. 4, App. C
- **Depends on:** C-05, E-04
- **Supplementary material:** not needed

### F-04
- **Text (verbatim):** "Beyond QUBIC, the pipeline is directly applicable to other experiments employing SQUID-based readout systems."
- **Location:** Sec. 5, p21
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed

### F-05
- **Text (verbatim):** "decision trees maintain a very low computational cost, even in extreme cases where up to 13 flux jumps are detected."
- **Location:** Appendix C, p23
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Table C2
- **Supplementary material:** not needed

### F-06
- **Text (verbatim):** "on average, flux jumps affect approximately 15 out of the 256 TES, with each affected detector exhibiting around 5 flux jumps."
- **Location:** Appendix C, p23
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed

### F-07
- **Text (verbatim):** "The flux jump detection and correction pipeline described in this work is implemented in Python and publicly available in the QUBIC software repository"
- **Location:** Sec. 3.2 of Declarations, p24
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** URL
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Flux jumps occur…" | A-01 |
| Abstract 2: "These events manifest…" | A-02 |
| Abstract 3: "In this work, we present…" | F-01 |
| Abstract 4: "Using data from multiple…" | D-01, D-02, D-03 |
| Abstract 5: "The proposed pipeline…" | F-02 |
| Sec. 5: "Flux jumps, originating…" | A-01, A-02 |
| Sec. 5: "First, candidate discontinuities…" | C-01, C-06 |
| Sec. 5: "To address this limitation…" | C-07 |
| Sec. 5: "This refinement significantly…" | E-04, C-05 |
| Sec. 5: "The resulting flux jump amplitude…" | D-03, D-02 |
| Sec. 5: "From a computational standpoint…" | F-05 |
| Sec. 5: "Overall, the method…" | F-03 |
| Sec. 5: "Beyond QUBIC…" | F-04 |
| Sec. 5: "As a potential extension…" | not a claim (proposal) |

## Reading list

No reference is high priority. Read in Phase 3 because a verdict turns on them: [4], [5], [12], [26], [29], and the two uncited sources (BICEP/Keck 2021; change-point review). [27] and [36] were sought.
