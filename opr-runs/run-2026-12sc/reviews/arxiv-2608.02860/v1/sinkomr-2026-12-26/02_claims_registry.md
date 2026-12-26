# Phase 2: Claims registry

## Group A: Requirements

### A-01
- **Text (verbatim):** "we thus require a per-tone noise level of ≲ −100 dBc Hz−1 when operating with 1000 tones."
- **Location:** §2, p. 2–3
- **Type:** model
- **Tier:** 1, a link-budget estimate
- **Headline:** no
- **Evidence offered in the paper:** LNA temperature, readout power and resonance depth
- **References cited for it:** Sayers et al. 2025
- **Supplementary material:** not needed
- **Checklist items:** P-10

### A-02
- **Text (verbatim):** "the desired signal band extends to approximately 20 Hz. Nyquist sampling therefore requires a readout rate of ≳ 40 samples s−1."
- **Location:** §2, p. 2
- **Type:** model
- **Tier:** 1, standard estimate
- **Headline:** no
- **Evidence offered in the paper:** scan speed and beam width
- **Supplementary material:** not needed
- **Checklist items:** P-10

## Group B: Architecture, firmware and IF

### B-01
- **Text (verbatim):** "Each channel in the readout system is designed for frequency division multiplexing of up to 1024 high quality factor resonances … within a 512 MHz bandwidth."
- **Location:** Abstract
- **Type:** method
- **Tier:** 1, established channelizer design
- **Headline:** yes
- **Evidence offered in the paper:** §3, Fig. 1
- **Supplementary material:** not needed
- **Checklist items:** P-8

### B-02
- **Text (verbatim):** "we have demonstrated a readout system capable of probing up to 2048 resonances per board."
- **Location:** §5, p. 13; the Abstract states the same system as a design
- **Type:** method
- **Tier:** 2, a performance demonstration
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1; no two-channel measurement
- **Supplementary material:** not needed
- **Checklist items:** P-8

### B-03
- **Text (verbatim):** "The current readout adopts this architecture, significantly alleviating BRAM resource constraints and enabling the simultaneous readout of two detector tiles per RFSoC."
- **Location:** §3.1, p. 4
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** Sinclair et al. 2022
- **Supplementary material:** not needed

### B-04
- **Text (verbatim):** "Following the approach demonstrated in (Sinclair et al., 2022) for the current dual-channel firmware, the BRAM-based LUT was replaced by two AMD CORDIC IP blocks to perform the down-conversion."
- **Location:** §3.2, p. 5
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** Sinclair et al. 2022
- **Supplementary material:** not needed

### B-05
- **Text (verbatim):** "Input data streams are initially routed into a 1024-point (210), four-tap Polyphase Filter Bank (PFB) employing a Finite Impulse Response (FIR) structure with a Blackman-Harris windowing function."
- **Location:** §3.2, p. 5
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1
- **Supplementary material:** not needed

### B-06
- **Text (verbatim):** "a custom intermediate frequency (IF) system to convert the RFSoC band to higher frequencies up to 4 GHz."
- **Location:** Abstract; §3.4; §5
- **Type:** method
- **Tier:** 2, a performance range
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3; loopback at LO = 400 MHz only
- **Supplementary material:** not needed
- **Checklist items:** P-8

### B-07
- **Text (verbatim):** "By utilizing a homodyne mixing technique, phase noise in the LO is largely canceled, significantly improving the end-to-end performance of the readout system"
- **Location:** §3.4, p. 5
- **Type:** interpretation
- **Tier:** 1, known property of homodyne readout
- **Headline:** no
- **Evidence offered in the paper:** points to §4.3
- **Supplementary material:** not needed
- **Checklist items:** P-3

### B-08
- **Text (verbatim):** "In practice, approximately 1 in 104 packets fail to reach the host computer."
- **Location:** §3.5.3, p. 9
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed

### B-09
- **Text (verbatim):** "The offset is not constant and is typically on the order of 10 samples, or approximately 20 ms."
- **Location:** §3.5.3, p. 9
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted (rapid dithers past a source)
- **Supplementary material:** not needed

## Group C: Software

### C-01
- **Text (verbatim):** "We developed rfsocinterface, a Python software library, to handle the collection and processing of data from the RFSoC readout."
- **Location:** §3.5, p. 5
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Figs. 4, 5
- **Supplementary material:** not needed

### C-02
- **Text (verbatim):** "All of these routines are designed to be applied in any order and readily rearranged in the GUI, providing flexibility in how data is processed."
- **Location:** §3.5.3, p. 8
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed; code not provided
- **Checklist items:** P-1

## Group D: Converter and loopback noise

### D-01
- **Text (verbatim):** "the digitized SNR was measured at 56.2 dB … the spur-free dynamic range was found to be 75.7 dB."
- **Location:** §4.1, p. 10, Fig. 6 left
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-9

### D-02
- **Text (verbatim):** "Given the sample rate, this corresponds to a digitization noise of −149.2 dBm Hz−1."
- **Location:** §4.1, p. 10
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** SNR and sample rate
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-10

### D-03
- **Text (verbatim):** "All of these values are in good agreement with the published specifications from Xilinx, and suggest the ADCs are performing as expected."
- **Location:** §4.1, p. 10; repeated in §5
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-2

### D-04
- **Text (verbatim):** "this suggests that noise levels as low as −124 dBc Hz−1 are possible, and are well below the requirement of ≲ −100 dBc Hz−1."
- **Location:** §4.1, p. 10
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** arithmetic from D-02
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-10

### D-05
- **Text (verbatim):** "single-tone noise performance near −108 dBc Hz−1 is thus possible from the combination of the DACs when outputting 1000 total tones"
- **Location:** §4.1, p. 10, Fig. 6 right
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6 right
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-10

### D-06
- **Text (verbatim):** "this low-frequency noise is highly correlated between tones, and it can thus be readily subtracted. … The resulting noise PSD is approximately flat over the full bandwidth."
- **Location:** §4.2, p. 11, Fig. 7
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-6, P-7

### D-07
- **Text (verbatim):** "These data closely match expectations, with a decrease of approximately 10 dBc Hz−1 for each factor of 10 reduction in tone count."
- **Location:** §4.2, p. 11, Fig. 8
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8 left
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-10

### D-08
- **Text (verbatim):** "we thus expect a noise level of −103 dBc Hz−1, consistent with our average measured value of −102.7 dBc Hz−1."
- **Location:** §4.2, p. 11
- **Type:** comparison
- **Tier:** 2, validates the noise budget
- **Headline:** no
- **Evidence offered in the paper:** sum of the ADC and DAC noise
- **Depends on:** D-02, D-05
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-14

### D-09
- **Text (verbatim):** "The amplitude of this spectrum is −100.6 dBc Hz−1, indicating that the IF system adds approximately 2 dB of noise relative to the digital system."
- **Location:** §4.3, p. 11–12
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Figs. 7, 8
- **Supplementary material:** not needed
- **Checklist items:** P-7

### D-10
- **Text (verbatim):** "This suggests that the IF system introduces a noise floor near −110 dBc Hz−1."
- **Location:** §4.3, p. 12
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8 right
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-16

### D-11
- **Text (verbatim):** "We attribute this noise floor to imperfect cancellation of LO phase noise in the homodyne mixing setup of the IF system … suggesting that the homodyne mixing reduces this noise by approximately 25 dB."
- **Location:** §4.3, p. 12
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** LO phase noise of −85 dBc/Hz
- **Depends on:** D-10
- **Supplementary material:** not needed
- **Checklist items:** P-4

### D-12
- **Text (verbatim):** "When operated with the maximum number of readout tones, the achieved noise spectrum of the full system is flat down to at least 100 mHz with an amplitude relative to the carrier tone of −100 dBc Hz−1."
- **Location:** Abstract
- **Type:** quantity
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 7, 8 (IF loopback, cleaned)
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7, P-8, P-14

### D-13
- **Text (verbatim):** "With a smaller number of readout tones, noise amplitudes as low as −110 dBc Hz−1 are possible."
- **Location:** Abstract
- **Type:** quantity
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 8 right
- **Supplementary material:** not needed
- **Checklist items:** P-7

## Group E: KID and on-sky measurements

### E-01
- **Text (verbatim):** "we conclude that the measured performance of the cryogenic testbed is more likely limited by the LNA rather than the room-temperature readout system."
- **Location:** §4.4, p. 12
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9 left; LNA estimate
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-10

### E-02
- **Text (verbatim):** "The noise associated with the dissipation response is nearly identical to the value measured off-resonance, indicating that it is limited by the cryogenic LNA."
- **Location:** §4.4, p. 12–13
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9 left
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-4

### E-03
- **Text (verbatim):** "In contrast, the frequency response, which is far more sensitive to the desired astronomical signals, has noise performance limited by the detector."
- **Location:** §4.4, p. 13; also Fig. 9 caption
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9 left
- **Supplementary material:** not needed
- **Checklist items:** P-15

### E-04
- **Text (verbatim):** "If we instead used 1000 readout tones, the room-temperature readout would have a flat-spectrum noise amplitude approximately 1–2 dB higher than the detector noise for the KID frequency response."
- **Location:** §4.4, p. 13
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Figs. 8, 9
- **Depends on:** E-03
- **Supplementary material:** not needed
- **Checklist items:** P-10

### E-05
- **Text (verbatim):** "the expected KID noise on-sky due to the random arrival of photons is calculated to be approximately 10 dB higher than in the dark lab-based setup … Therefore, the readout system's performance is sufficient for large arrays of such detectors"
- **Location:** §4.4, p. 13
- **Type:** citation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** cited work
- **References cited for it:** Hempel-Costello et al. 2025
- **Supplementary material:** not needed

### E-06
- **Text (verbatim):** "the expected off-resonance noise is approximately −97 dBc Hz−1, consistent within 1–2 dB of the measured noise value."
- **Location:** §4.4, p. 13
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9 right
- **Supplementary material:** not needed
- **Checklist items:** P-10

### E-07
- **Text (verbatim):** "When the tones are centered on the KID resonators, the flat-spectrum noise amplitude increases to approximately −87 dBc Hz−1 … suggesting that the overall performance is detector-noise limited."
- **Location:** §4.4, p. 13
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 9 right
- **References cited for it:** Sayers et al. 2025
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-15

## Group F: Overall claims

### F-01
- **Text (verbatim):** "we find that the performance of the readout system is sufficient for detector-noise-limited operation while also being scalable to the large detector counts in existing and planned imagers."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** §4.4
- **Depends on:** E-03, E-07, B-02
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-15

### F-02
- **Text (verbatim):** "the full-system noise performance is sufficiently low to have a negligible impact on typical KID-based imagers operating in the millimeter-wavelength regime."
- **Location:** §5, p. 13–14
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** §4.4
- **Depends on:** E-07
- **Supplementary material:** not needed
- **Checklist items:** P-8

### F-03
- **Text (verbatim):** "An Open Source RFSoC-based Readout Electronics System"
- **Location:** Title; §1
- **Type:** method
- **Tier:** 1, checkable by a link
- **Headline:** yes
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-1

### F-04
- **Text (verbatim):** "We present a novel readout electronics system for large arrays of superconducting electromagnetic resonators"
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** §1
- **Supplementary material:** not needed

### F-05
- **Text (verbatim):** "It is also applicable to a wide range of other applications involving high-quality-factor resonators."
- **Location:** §5, p. 14
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "We present a novel…" | F-04 |
| Abstract 2: "Each channel…" | B-01 |
| Abstract 3: "We describe the design…" | B-02, B-06 |
| Abstract 4: "We also detail…" | C-01 |
| Abstract 5: "We additionally provide…" | D-01, D-05, D-06, E-07 |
| Abstract 6: "Utilizing millimeter-wave KIDs…" | F-01 |
| Abstract 7: "When operated with the maximum…" | D-12 |
| Abstract 8: "With a smaller number…" | D-13 |
| Summary 1–2: "Based on the Xilinx ZCU111…" | B-02, B-01 |
| Summary 3: "We combine this…" | B-06 |
| Summary 4: "To facilitate interaction…" | C-01 |
| Summary 5: "The measured noise performance…" | D-03, F-02 |
| Summary 6: "In sum, this package…" | F-01, B-02 |
| Summary 7: "It is also applicable…" | F-05 |

## Reading list

Sayers et al. 2025, Sinclair et al. 2022, Hempel-Costello et al. 2025, Sinclair et al. 2024, Smith et al. 2024.
