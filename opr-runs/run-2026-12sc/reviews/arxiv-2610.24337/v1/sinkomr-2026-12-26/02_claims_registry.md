# Claims registry

## Group A: Mission context and prototype design

### A-01
- **Text (verbatim):** "PRIMA is a NASA Probe-class astrophysics mission concept with two science instruments, FIRESS and PRIMAger, which provide spectroscopic and polarimetric imaging from 24 to 261 um."
- **Location:** Abstract
- **Type:** citation
- **Tier:** 1, mission description
- **Headline:** no
- **Evidence offered in the paper:** asserted; cited in Sec. 1
- **References cited for it:** [1], [2], [3]
- **Supplementary material:** not needed

### A-02
- **Text (verbatim):** "Together these instruments will explore the far-infrared sky with spatial-spectral mapping speeds that exceed previous studies by orders of magnitude"
- **Location:** Abstract
- **Type:** citation
- **Tier:** 2, large forecast gain
- **Headline:** no
- **Evidence offered in the paper:** asserted; cites [2], [3]
- **References cited for it:** [2], [3]
- **Supplementary material:** not needed

### A-03
- **Text (verbatim):** "The PRIMA flight readout electronics will use the build-to-print SpaceCube Mini v3.0 which houses a radiation-tolerant Kintex KU060 field programmable gate array (FPGA)."
- **Location:** Abstract
- **Type:** method
- **Tier:** 1, design statement
- **Headline:** no
- **Evidence offered in the paper:** design statement; [12]
- **References cited for it:** [12]
- **Supplementary material:** not needed

### A-04
- **Text (verbatim):** "The prototype readout electronics, including the RFE, use functionally equivalent parts to the flight parts."
- **Location:** Abstract
- **Type:** method
- **Tier:** 1, design statement
- **Headline:** yes
- **Evidence offered in the paper:** asserted
- **References cited for it:** [12]
- **Supplementary material:** not needed

### A-05
- **Text (verbatim):** "the leading far-Infrared detector technology that can be formed into large arrays and easily multiplexed"
- **Location:** Sec. 1
- **Type:** significance
- **Tier:** 1, field-level opinion
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed

### A-06
- **Text (verbatim):** "Another example is a detector calibration process which requires performing frequency sweeps across the band (see figure 3). This process involves a C program working in concert with the real-time signal processing."
- **Location:** Sec. 2.1
- **Type:** method
- **Tier:** 1, software description
- **Headline:** no
- **Evidence offered in the paper:** description; Fig. 3
- **Supplementary material:** not needed

### A-07
- **Text (verbatim):** "We have presented aspects of the architecture and measurements of the phase A detector readout electronics prototype not covered previously."
- **Location:** Sec. 4
- **Type:** significance
- **Tier:** 1, novelty relative to own earlier paper
- **Headline:** no
- **Evidence offered in the paper:** cites [12]
- **References cited for it:** [12]
- **Supplementary material:** not needed

## Group B: Nyquist zones and loopback noise

### B-01
- **Text (verbatim):** "This RF D/A mode puts most of the power in the 2nd Nyquist zone as opposed to the NRZ mode which contains an unacceptably steep roll-off near 5 GHz."
- **Location:** Sec. 2.2
- **Type:** model
- **Tier:** 1, textbook DAC response
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1 left
- **Supplementary material:** not needed
- **Checklist items:** P-6

### B-02
- **Text (verbatim):** "When properly configured the D/A however is not the limiter in signal to noise for the readout system and is instead the A/D."
- **Location:** Sec. 2.2
- **Type:** interpretation
- **Tier:** 2, noise-budget attribution
- **Headline:** no
- **Evidence offered in the paper:** asserted; loopback offered as confirmation
- **Supplementary material:** not needed
- **Checklist items:** P-6

### B-03
- **Text (verbatim):** "the RF D/A sampling mode reduces the output power per tone by approximately 3 dB but also provides a substantially flatter response across the band of ∼1 dB when compared to the NRZ sampling mode slope of ∼3.9 dB"
- **Location:** Sec. 2.2
- **Type:** quantity
- **Tier:** 1, textbook DAC response
- **Headline:** no
- **Evidence offered in the paper:** asserted; partly visible in Fig. 1 left
- **Supplementary material:** not needed
- **Checklist items:** P-10

### B-04
- **Text (verbatim):** "The median phase noise performance in white noise and 1/f knees are within 1 dB"
- **Location:** Sec. 2.2
- **Type:** comparison
- **Tier:** 2, measured comparison
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1 right
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-11

### B-05
- **Text (verbatim):** "ensures the readout electronics will provide comparable performance for both instruments"
- **Location:** Sec. 2.2
- **Type:** interpretation
- **Tier:** 2, extrapolation to flight
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1 right
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-13

### B-06
- **Text (verbatim):** "When removing the top three common modes from a principle component analysis the 1/f knee pushes below 0.1 Hz"
- **Location:** Fig. 1 caption
- **Type:** quantity
- **Tier:** 2, low-frequency stability figure
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1 right
- **Supplementary material:** not needed
- **Checklist items:** P-14

### B-07
- **Text (verbatim):** "with a white noise level below -98 dBc/Hz"
- **Location:** Fig. 1 caption
- **Type:** quantity
- **Tier:** 2, measured noise level
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1 right
- **Supplementary material:** not needed
- **Checklist items:** P-3

### B-08
- **Text (verbatim):** "We performed loopback noise measurements in both instrument modes showing that both have a similar noise level"
- **Location:** Sec. 4
- **Type:** observation
- **Tier:** 2, measured comparison
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1 right
- **Supplementary material:** not needed
- **Checklist items:** P-9

### B-09
- **Text (verbatim):** "that meets the median noise requirements"
- **Location:** Sec. 4
- **Type:** comparison
- **Tier:** 2, compliance statement
- **Headline:** yes
- **Evidence offered in the paper:** asserted; no requirement value in the paper
- **References cited for it:** [12]
- **Depends on:** B-08
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-9

### B-10
- **Text (verbatim):** "and 1/f"
- **Location:** Sec. 4
- **Type:** comparison
- **Tier:** 2, compliance statement
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1 right
- **References cited for it:** [12]
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Group C: Readout cross-talk

### C-01
- **Text (verbatim):** "The readout electronics ideally would have a readout channel cross-talk below this intrinsic detector level which from Bisigello13 we can conservatively place at -40 dB."
- **Location:** Sec. 2.3
- **Type:** citation
- **Tier:** 1, choice of target
- **Headline:** no
- **Evidence offered in the paper:** cites [13]
- **References cited for it:** [13]
- **Supplementary material:** not needed
- **Checklist items:** P-9

### C-02
- **Text (verbatim):** "We limit tone frequencies within the comb to multiples of the accumulated output data rate. This ensures that each tone is considered orthogonal to each other tone such that each channels frequency response contains null points at every other frequency."
- **Location:** Sec. 2.3
- **Type:** method
- **Tier:** 1, standard OFDM
- **Headline:** no
- **Evidence offered in the paper:** textbook; Fig. 2
- **Supplementary material:** not needed

### C-03
- **Text (verbatim):** "The electronics cross-talk between separate detector channels was measured to have at least 60 dB of isolation."
- **Location:** Sec. 4 (also Sec. 2.3, Fig. 2)
- **Type:** quantity
- **Tier:** 2, measured isolation
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-15

## Group D: Prototype FIRESS array tests

### D-01
- **Text (verbatim):** "The detector package was installed within a BlueFors dilution refrigerator and read out with two different cryogenic RF chains."
- **Location:** Sec. 3
- **Type:** method
- **Tier:** 1, set-up description
- **Headline:** no
- **Evidence offered in the paper:** description
- **Supplementary material:** not needed

### D-02
- **Text (verbatim):** "We present preliminary sweeps with the prototype readout coupled to prototype FIRESS detectors."
- **Location:** Abstract
- **Type:** observation
- **Tier:** 1, routine sweep
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-12

### D-03
- **Text (verbatim):** "The sweep was entirely performed by a C application on the MicroBlaze as intended in the flight configuration."
- **Location:** Sec. 4
- **Type:** method
- **Tier:** 1, software description
- **Headline:** no
- **Evidence offered in the paper:** asserted; Sec. 3
- **Supplementary material:** not needed

## Group E: Cosmic-ray glitches

### E-01
- **Text (verbatim):** "The energy spectrum of particles is well known from previous telescopes at L214, 15"
- **Location:** Sec. 3.1
- **Type:** citation
- **Tier:** 1, established environment
- **Headline:** no
- **Evidence offered in the paper:** cites [14], [15]
- **References cited for it:** [14], [15]
- **Supplementary material:** not needed

### E-02
- **Text (verbatim):** "have incorporated those principles into the design of both FIRESS and PRIMAger arrays.16, 17"
- **Location:** Sec. 3.1
- **Type:** citation
- **Tier:** 1, design statement
- **Headline:** no
- **Evidence offered in the paper:** cites [16], [17]
- **References cited for it:** [16], [17]
- **Supplementary material:** not needed

### E-03
- **Text (verbatim):** "Subsequent pair recombination and phonon dissipation lead to an exponentially decaying tail with characteristic times of less than 1 ms."
- **Location:** Sec. 3.1
- **Type:** citation
- **Tier:** 1, known detector physics
- **Headline:** no
- **Evidence offered in the paper:** asserted; Fig. 4 pulses last about 0.5 ms
- **Supplementary material:** not needed

### E-04
- **Text (verbatim):** "The desired science data rate is in the range of 100-400 Hz which implies that multiple cosmic rays will hit the detectors over one science sampling period."
- **Location:** Sec. 3.1
- **Type:** model
- **Tier:** 2, rate estimate
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [17]
- **Supplementary material:** not needed

### E-05
- **Text (verbatim):** "The module was implemented in prototype gateware and tested with the FIRESS prototype array to detect the ambient cosmic ray background within the lab at GSFC."
- **Location:** Sec. 3.1
- **Type:** method
- **Tier:** 2, on-board processing
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-7

### E-06
- **Text (verbatim):** "This method is low on resource utilization"
- **Location:** Sec. 3.1
- **Type:** method
- **Tier:** 1, engineering statement
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed

### E-07
- **Text (verbatim):** "performs well for the expected count rates"
- **Location:** Sec. 3.1
- **Type:** method
- **Tier:** 2, performance statement
- **Headline:** no
- **Evidence offered in the paper:** asserted; two events in Fig. 4
- **Supplementary material:** not needed
- **Checklist items:** P-16

### E-08
- **Text (verbatim):** "During the 4 second timestream two cosmic ray hits were observed"
- **Location:** Sec. 3.1
- **Type:** interpretation
- **Tier:** 1, routine identification
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **Supplementary material:** not needed
- **Checklist items:** P-17

### E-09
- **Text (verbatim):** "and successfully removed by the module."
- **Location:** Sec. 3.1
- **Type:** observation
- **Tier:** 1, direct plot
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **Supplementary material:** not needed
- **Checklist items:** P-8

### E-10
- **Text (verbatim):** "For this test the de-trigger low threshold was set above 5-sigma of the noise level which causes the second pulse of figure 4 to contain one point on the falling edge of the pulse."
- **Location:** Sec. 3.1
- **Type:** interpretation
- **Tier:** 1, reading of own settings
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **Supplementary material:** not needed
- **Checklist items:** P-8

### E-11
- **Text (verbatim):** "The programmable de-trigger threshold can be set much lower in future measurements."
- **Location:** Sec. 3.1
- **Type:** method
- **Tier:** 1, register setting
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-8

### E-12
- **Text (verbatim):** "Lastly, we demonstrate a cosmic ray pulse detection and real-time removal with an algorithm implemented in firmware."
- **Location:** Abstract
- **Type:** method
- **Tier:** 2, first on-board demonstration
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4
- **Supplementary material:** not needed
- **Checklist items:** P-9

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "We present further development…" | A-07, D-02, E-12 |
| Abstract 2: "PRIMA is a NASA…" | A-01 |
| Abstract 3: "Together these instruments…" | A-02 |
| Abstract 4: "This increase in mapping…" | A-02 |
| Abstract 5: "The PRIMA flight readout…" | A-03 |
| Abstract 6–7: "A custom high-speed…", "The RFE was…" | A-03 (design intentions, not separately testable) |
| Abstract 8: "The prototype readout…" | A-04 |
| Abstract 9: "In this proceeding we measure…" | B-08, C-03 |
| Abstract 10: "We present preliminary sweeps…" | D-02 |
| Abstract 11: "Lastly, we demonstrate…" | E-12 |
| Conclusion 1: "We have presented aspects…" | A-07 |
| Conclusion 2: "We performed loopback noise…" | B-08, B-09, B-10 |
| Conclusion 3: "The electronics cross-talk…" | C-03 |
| Conclusion 4: "The prototype hardware…" | D-02 |
| Conclusion 5: "The sweep was entirely…" | D-03 |
| Conclusion 6: "Finally we implemented…" | E-05, E-12 |
| Conclusion 7: "We intend to continue…" | none (plan, not a claim) |

## Reading list for Phase 4

[12], [13], [17] (high priority) and [16].
