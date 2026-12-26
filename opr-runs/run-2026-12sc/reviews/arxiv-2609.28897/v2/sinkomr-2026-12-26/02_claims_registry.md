# 02 Claims registry

## Group A: Device response and jitter

### A-01
- **Text (verbatim):** "demonstrating saturated internal detection efficiency (IDE) at wavelengths up to 1550 nm, evidenced by the distinct plateau in the photon count rate."
- **Location:** p. 3, Fig. 1a; abstract
- **Type:** observation
- **Tier:** 1, standard PCR plateau
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1a
- **Supplementary material:** not needed
- **Checklist items:** P-5

### A-02
- **Text (verbatim):** "In this saturated regime, every photon absorbed by the superconducting strip triggers a detection pulse."
- **Location:** p. 3
- **Type:** interpretation
- **Tier:** 2, absolute statement about IDE
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1a plateau
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-5

### A-03
- **Text (verbatim):** "slew-rate-corrected timing jitter of 13.2 ps at 532 nm and 20.4 ps at 1550 nm"
- **Location:** abstract; p. 4; Fig. 1b
- **Type:** quantity
- **Tier:** 2, new value on a known platform
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1b histograms and EMG fits
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-4, P-8, P-9

### A-04
- **Text (verbatim):** "Despite its increased width and use of only room-temperature amplifiers, the slew-rate-corrected jitter remains sub-30 ps, rivaling the performance of much narrower devices."
- **Location:** Fig. 1b caption
- **Type:** comparison
- **Tier:** 2, benchmark comparison
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b; no comparison values
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-5

### A-05
- **Text (verbatim):** "the inherently large hundreds of microamp operational bias currents yield a high signal-to-noise ratio (SNR), and simplify the required readout architecture."
- **Location:** p. 4
- **Type:** interpretation
- **Tier:** 1, standard electrical argument
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a pulses; Methods
- **Supplementary material:** not needed

## Group B: Position-dependent slew rate and jitter

### B-01
- **Text (verbatim):** "The peaks centered at approximately −10 µm and 10 µm correspond to relatively faster slew rates, indicating edge detection events, whereas the center detections (0 µm) exhibit noticeably slower slew rates."
- **Location:** p. 4, Fig. 1c,d
- **Type:** observation
- **Tier:** 2, new observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1c,d
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-9, P-10

### B-02
- **Text (verbatim):** "we demonstrated that the transverse coordinate of photon incidence dictates the slew rate of the output pulse."
- **Location:** p. 12, Conclusion; p. 3
- **Type:** interpretation
- **Tier:** 2, new mapping within known framework
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1c,d, 2
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-10

### B-03
- **Text (verbatim):** "shifting the threshold further from the signal onset alters the jitter distribution from a nearly Gaussian to a bimodal shape."
- **Location:** p. 4, Fig. 2b
- **Type:** observation
- **Tier:** 2, threshold dependence
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b
- **Supplementary material:** not needed
- **Checklist items:** P-9

### B-04
- **Text (verbatim):** "The two peaks in this bimodal structure correspond to the edge (faster slew) and the center (slower slew) of the device."
- **Location:** p. 4
- **Type:** interpretation
- **Tier:** 2, assignment from correlated data
- **Headline:** no
- **Evidence offered in the paper:** Figs. 2c, 2d
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-10

### B-05
- **Text (verbatim):** "translating the illumination spot toward the strip edge causes proportional growth in the counts associated with the earlier edge peak."
- **Location:** p. 4, Fig. 2c
- **Type:** observation
- **Tier:** 1, trend
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c
- **Supplementary material:** not needed
- **Checklist items:** P-10

### B-06
- **Text (verbatim):** "we reveal that detector timing jitter is strongly influenced by a spatially dependent slew rate between edge and center absorption events."
- **Location:** abstract
- **Type:** interpretation
- **Tier:** 2, main result
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1–3
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-3

### B-07
- **Text (verbatim):** "if the readout electronics can threshold close to the signal onset, the transverse jitter effects arising from slew rate dependence can be mitigated."
- **Location:** p. 5
- **Type:** method
- **Tier:** 1, time-walk reasoning
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b
- **Supplementary material:** not needed

### B-08
- **Text (verbatim):** "this transverse coordinate effect introduces a distinct, additional spatial contribution"
- **Location:** pp. 6–7
- **Type:** interpretation
- **Tier:** 2, separates it from longitudinal jitter
- **Headline:** no
- **Evidence offered in the paper:** Figs. 1–2
- **References cited for it:** [31]
- **Depends on:** B-04
- **Supplementary material:** not needed

### B-09
- **Text (verbatim):** "a spatially dependent single-photon slew rate originating at the strip edge could easily mimic or mask multi-photon signatures."
- **Location:** p. 7
- **Type:** interpretation
- **Tier:** 2, implication without multiphoton data
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2d single-photon slew spread
- **References cited for it:** [33], [34]
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-5

### B-10
- **Text (verbatim):** "This spatial discrepancy is the primary mechanism driving the emergence of macroscopic bimodal jitter in micrometer-scale geometries."
- **Location:** p. 12, Conclusion
- **Type:** interpretation
- **Tier:** 2, generalizes from one device
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1–3
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-7

## Group C: Rail tuning

### C-01
- **Text (verbatim):** "the bimodal edge and center peak structure is suppressed, leaving a primarily Gaussian distribution with a reduced full-width at half-maximum (FWHM)"
- **Location:** p. 7, Fig. 3b
- **Type:** observation
- **Tier:** 2, new measurement
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3a,b
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-9, P-11

### C-02
- **Text (verbatim):** "This in-situ tuning minimizes the latency mismatch"
- **Location:** abstract; p. 8 "converges", Fig. 3d
- **Type:** interpretation
- **Tier:** 2, mechanism of the improvement
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3c,d
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-6, P-11

### C-03
- **Text (verbatim):** "leading to a reduction in the FWHM going from 48.8 ps to 28.4 ps."
- **Location:** Fig. 3b caption
- **Type:** quantity
- **Tier:** 2, numerical result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a,b
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-9

### C-04
- **Text (verbatim):** "the rail can be utilized to actively tune the timing dynamics of the SSPD, effectively counteracting the location-dependent slew rate"
- **Location:** p. 7
- **Type:** interpretation
- **Tier:** 2, stated mechanism
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c,d
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-6

### C-05
- **Text (verbatim):** "This shift correlates with a reduction in the local bias current at the edges, a direct consequence of the field induced by the rail."
- **Location:** p. 8
- **Type:** interpretation
- **Tier:** 2, mechanism
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3d
- **References cited for it:** [8], [36]
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-13

### C-06
- **Text (verbatim):** "when current is supplied to the rail in the opposite direction, the location-dependent slew rate amplifies, and we observe an increased temporal separation in the edge jitter."
- **Location:** pp. 8–9
- **Type:** observation
- **Tier:** 2, control with no data shown
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-3

### C-07
- **Text (verbatim):** "Beyond improving the switching current, we demonstrate that the rail can be utilized to actively tune the timing dynamics of the SSPD"
- **Location:** p. 7
- **Type:** significance
- **Tier:** 2, priority-type statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **References cited for it:** [14], [24]
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-11

### C-08
- **Text (verbatim):** "The rail reduces the self-field density at the edges of the SSPD, pushing the bias current inward and away from edge defects that typically cause premature switching."
- **Location:** p. 7
- **Type:** citation
- **Tier:** 1, established magnetostatics
- **Headline:** no
- **Evidence offered in the paper:** cited
- **References cited for it:** [14], [24]
- **Supplementary material:** not needed

## Group D: Higher-temperature operation

### D-01
- **Text (verbatim):** "the device exhibits a distinct plateau in the 1064 nm subtracted photon count rate, with intrinsic dark counts remaining negligible until the bias current closely approaches the critical switching current"
- **Location:** p. 11, Fig. 5a
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5a
- **Supplementary material:** not needed
- **Checklist items:** P-4

### D-02
- **Text (verbatim):** "when the temperature is elevated to 1.625 K (∼ 0.5Tc )(Fig. 5b) with no active current redistribution, the intrinsic dark count rate (DCR) increases sharply at lower bias currents."
- **Location:** p. 11, Fig. 5b
- **Type:** observation
- **Tier:** 1, expected thermal behaviour
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5b
- **Supplementary material:** not needed
- **Checklist items:** P-2

### D-03
- **Text (verbatim):** "By applying an active rail current, we mitigate localized current crowding at the edges where these premature vortices preferentially enter, systematically shifting the onset of the DCR to higher bias currents and restoring a viable detection plateau at 1.625 K."
- **Location:** p. 11, Fig. 5b
- **Type:** observation
- **Tier:** 2, new measurement on a known mechanism
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5b
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-12

### D-04
- **Text (verbatim):** "mitigates thermally activated intrinsic dark counts, extending the device's ability to operate at higher temperatures."
- **Location:** abstract
- **Type:** interpretation
- **Tier:** 2, headline application
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5
- **Depends on:** D-03
- **Supplementary material:** not needed
- **Checklist items:** P-7

### D-05
- **Text (verbatim):** "The localized heating introduced by the active rail remains well within the thermal budget of the cryogenic stage"
- **Location:** p. 11
- **Type:** method
- **Tier:** 2, unmeasured quantity
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-12

### D-06
- **Text (verbatim):** "also establishes a clear pathway for operating higher-Tc materials, such as NbTiN, at elevated temperatures accessible by compact 4 K cryocoolers."
- **Location:** p. 3; repeated p. 12
- **Type:** significance
- **Tier:** 2, extrapolation to another material
- **Headline:** no
- **Evidence offered in the paper:** WSi data only
- **Depends on:** D-03
- **Supplementary material:** not needed
- **Checklist items:** P-5

### D-07
- **Text (verbatim):** "without sacrificing the spatiotemporal tuning enabled by the rail."
- **Location:** p. 11
- **Type:** interpretation
- **Tier:** 2, no timing data at 1.625 K
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-3

## Group E: TDGL model

### E-01
- **Text (verbatim):** "The detection event near the edge of the wire features both a shorter latency between absorption and the onset of the voltage transient and a faster initial increase in voltage compared to detection events in the center"
- **Location:** p. 9, Fig. 4d
- **Type:** model
- **Tier:** 2, simulation result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4d
- **Supplementary material:** not needed
- **Checklist items:** P-13

### E-02
- **Text (verbatim):** "For detection events that begin near the edge of the wire, this expansion takes place over more of the wire's width as the vortex front traverses the wire, leading to the formation of a wider normal domain and a more rapid increase in electric potential"
- **Location:** p. 9, Fig. 4a–c
- **Type:** model
- **Tier:** 2, interpretation of simulation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a–c
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-13

### E-03
- **Text (verbatim):** "comparing these dynamics with time-dependent Ginzburg-Landau (TDGL) modeling elucidates the physical origins of the position-dependent photoresponse"
- **Location:** abstract
- **Type:** interpretation
- **Tier:** 2, links model to data
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4
- **References cited for it:** [13], [32], [38]
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-13

### E-04
- **Text (verbatim):** "the normal domain formation and current redistribution are anticipated to exhibit the same qualitative behavior."
- **Location:** p. 10
- **Type:** model
- **Tier:** 2, extrapolation in width
- **Headline:** no
- **Evidence offered in the paper:** argument only
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-13

### E-05
- **Text (verbatim):** "The model also helps explain how the application of superconducting rail current reduces the timing jitter of these devices."
- **Location:** p. 10
- **Type:** interpretation
- **Tier:** 2, no rail simulation
- **Headline:** no
- **Evidence offered in the paper:** argument only; no rail simulation
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-13

## Group F: Context, citations and outlook

### F-01
- **Text (verbatim):** "the fundamental detection physics governing these micro-scale geometries remains largely unexplored."
- **Location:** abstract
- **Type:** significance
- **Tier:** 1, framing
- **Headline:** no
- **Evidence offered in the paper:** introduction
- **Supplementary material:** not needed

### F-02
- **Text (verbatim):** "This combination of geometry- and Meissner-induced current crowding restricts the operational switching current and lowers the energy barrier for vortex entry at the edges"
- **Location:** p. 2
- **Type:** citation
- **Tier:** 1, established background
- **Headline:** no
- **Evidence offered in the paper:** cited
- **References cited for it:** [14], [24]
- **Supplementary material:** not needed

### F-03
- **Text (verbatim):** "as the active width scales, the bias supercurrent distribution across the strip becomes non-uniform [22]."
- **Location:** p. 2
- **Type:** citation
- **Tier:** 1, background
- **Headline:** no
- **Evidence offered in the paper:** cited
- **References cited for it:** [22]
- **Supplementary material:** not needed

### F-04
- **Text (verbatim):** "This spatial discrepancy generates a latency mismatch between edge and center absorption events, broadening the timing jitter of wide SSPDs [26]."
- **Location:** pp. 2–3
- **Type:** citation
- **Tier:** 2, prior-work statement
- **Headline:** no
- **Evidence offered in the paper:** cited
- **References cited for it:** [26]
- **Supplementary material:** not needed

### F-05
- **Text (verbatim):** "it enables the potential for single-strip 2D spatial mapping when combined with established longitudinal time-of-flight techniques [27]."
- **Location:** p. 3
- **Type:** significance
- **Tier:** 2, proposed application
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1d
- **References cited for it:** [27]
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-10

### F-06
- **Text (verbatim):** "By setting voltage thresholds near the pulse onset or using a two-threshold system to simultaneously extract the slew rate, researchers can minimize the influence of transverse spatial delays."
- **Location:** p. 12
- **Type:** method
- **Tier:** 2, recommendation
- **Headline:** no
- **Evidence offered in the paper:** Figs. 1b, 2b
- **Depends on:** B-07
- **Supplementary material:** not needed
- **Checklist items:** P-4

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Superconducting strip single-photon detectors…" | F-01 (framing) |
| Abstract 2: "Despite practical advantages…" | F-01, A-05 |
| Abstract 3: "Here, we investigate…" | A-01, A-03 |
| Abstract 4: "Using focused free-space optical scanning…" | B-06, B-01 |
| Abstract 5: "To mitigate this impact…" | C-01, C-08 |
| Abstract 6: "This in-situ tuning minimizes…" | C-02, D-04 |
| Abstract 7: "Finally, comparing these dynamics…" | E-03, C-01, B-07 |
| Conclusion: temporal resolution strongly influenced | B-06 |
| Conclusion: coordinate dictates slew rate | B-02 |
| Conclusion: primary mechanism of bimodal jitter | B-10 |
| Conclusion: TDGL qualitative framework | E-03, E-02 |
| Conclusion: rail mitigates transverse effects | C-01, C-02 |
| Conclusion: thresholds near onset or two thresholds | F-06 |
| Conclusion: large areas, fill factor, polarization insensitivity, TCI multiplexing | not registered: forward-looking statements with no result of this paper behind them |
| Conclusion: spatial-to-temporal mapping blueprint; NbTiN pathway | F-05, D-06 |

## Reading list

Refs. 14, 24, 26, 8, 36, 22 (and 37 for the model claims).
