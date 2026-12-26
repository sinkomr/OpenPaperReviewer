# Claims registry

## Group A: Design, prototype and implementation

### A-01
- **Text (verbatim):** "A split-path architecture computes the two overlap states in parallel filter branches at 256 MHz and reorders them frame by frame, under three control rules; it keeps only the transform stage at 512 MHz"
- **Location:** Abstract; Sec. 4
- **Type:** method
- **Tier:** 2, new result needing careful evidence
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3-4, Sec. 4
- **Supplementary material:** not needed

### A-02
- **Text (verbatim):** "affords a prototype of 16 taps per polyphase path (65 536 coefficients) at the multiplication rate of a published 8-tap bank"
- **Location:** Abstract; Sec. 4.1; Table 3; Sec. 9
- **Type:** comparison
- **Tier:** 2, new result needing careful evidence
- **Headline:** yes
- **Evidence offered in the paper:** Arithmetic in Sec. 4.1
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-4

### A-03
- **Text (verbatim):** "Each channel is then flat to better than 0.1 dB over ±0.876 MHz, beyond the midpoint between channels"
- **Location:** Sec. 3, Fig. 1
- **Type:** model
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Figs. 1-2
- **Supplementary material:** not needed

### A-04
- **Text (verbatim):** "Doubling the depth halves the transition band: the response falls from −0.1 to −60 dB in 0.28 MHz instead of 0.56 MHz, and at 1.25 MHz from the channel centre"
- **Location:** Sec. 3, Fig. 2
- **Type:** model
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2
- **Supplementary material:** not needed

### A-05
- **Text (verbatim):** "The integer table follows the ideal 16-tap response to within 0.3 dB down to −60 dB, and its stopband, set by the 16-bit quantization of the coefficients, stays below −82 dB"
- **Location:** Sec. 3
- **Type:** model
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2
- **Supplementary material:** not needed

### A-06
- **Text (verbatim):** "a full-scale tone does not exceed about 65 500 counts, within the range |x| < 216 in which the FFT core excludes internal overflow"
- **Location:** Sec. 4.4, Eq. (3)
- **Type:** model
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Eq. (3)
- **Supplementary material:** not needed

### A-07
- **Text (verbatim):** "Two channelizers close timing in a complete readout bitstream on a first-generation RFSoC"
- **Location:** Sec. 9; Table 1
- **Type:** method
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Table 1
- **Supplementary material:** not needed

### A-08
- **Text (verbatim):** "Three control rules (joint update of the state, selective reset on stop, and alignment of a periodic pulse with the frame boundary) make the design correct and restartable"
- **Location:** Sec. 9
- **Type:** interpretation
- **Tier:** 2, new result needing careful evidence
- **Headline:** yes
- **Evidence offered in the paper:** Secs. 4.3, 6.4, 7.2
- **Supplementary material:** not needed
- **Checklist items:** P-10

## Group B: Exported series

### B-01
- **Text (verbatim):** "the period between consecutive samples of a packet is 1 µs to within 2 parts per million of the sampling clock, as designed"
- **Location:** Sec. 7.2
- **Type:** quantity
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Phase advances of channels 1193/1194
- **Supplementary material:** not needed

### B-02
- **Text (verbatim):** "with its modulation inside the flat margin of ±0.376 MHz, the occupied band is at most 0.752 MHz wide and fits in the 1 MHz interval of the exported series wherever the tone lies"
- **Location:** Sec. 4.4
- **Type:** interpretation
- **Tier:** 2, new result needing careful evidence
- **Headline:** no
- **Evidence offered in the paper:** Argument in Sec. 4.4
- **Supplementary material:** not needed
- **Checklist items:** P-9

### B-03
- **Text (verbatim):** "The rate is also that of the second-generation optical readout, which samples each channel every 1.024 µs [8]"
- **Location:** Sec. 4.4
- **Type:** citation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** [8]
- **References cited for it:** [8]
- **Supplementary material:** not needed

### B-04
- **Text (verbatim):** "within ±0.85 MHz of the centre the response varies by 0.028 dB peak to peak in channel 1193"
- **Location:** Sec. 7.3
- **Type:** quantity
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6b
- **Supplementary material:** not needed

## Group C: Measured response and restarts

### C-01
- **Text (verbatim):** "The measured channel response follows the coefficient-table model within 0.15 dB down to −28 dB"
- **Location:** Abstract; Sec. 7.3; Fig. 6
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6
- **Supplementary material:** not needed

### C-02
- **Text (verbatim):** "with both overlapping channels at full gain across their common band"
- **Location:** Abstract; Sec. 7.3; Fig. 6b
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6b
- **Supplementary material:** not needed

### C-03
- **Text (verbatim):** "Amplitude and relative phase repeat to within 0.07% and 0.016◦ over 20 restarts"
- **Location:** Sec. 9; Sec. 7.2
- **Type:** quantity
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Sec. 7.2
- **Supplementary material:** not needed

## Group D: Leakage and noise

### D-01
- **Text (verbatim):** "Leakage into every measured channel 1.875 MHz or more from the tone is −94 dBc or lower, apart from images attributed to converter interleaving"
- **Location:** Abstract; Sec. 7.4; Fig. 7; Sec. 9
- **Type:** observation
- **Tier:** 2, new result needing careful evidence
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 7
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-6

### D-02
- **Text (verbatim):** "Channel kt + 1 receives −39.2 dBc, against −39.4 dBc in the simulation and in the model"
- **Location:** Sec. 7.4; Fig. 7a
- **Type:** quantity
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7a
- **Supplementary material:** not needed

### D-03
- **Text (verbatim):** "We attribute these lines to the converter and not to the channelizer"
- **Location:** Sec. 7.4
- **Type:** interpretation
- **Tier:** 2, new result needing careful evidence
- **Headline:** no
- **Evidence offered in the paper:** Frequencies, converter differences, calibration mode
- **Supplementary material:** not needed

### D-04
- **Text (verbatim):** "The signal-to-noise ratio per sample lies within 1.7 dB of the limit set by the data-sheet noise density of the converter"
- **Location:** Abstract; Sec. 7.5; Table 2
- **Type:** quantity
- **Tier:** 2, new result needing careful evidence
- **Headline:** yes
- **Evidence offered in the paper:** Table 2
- **Supplementary material:** not needed

### D-05
- **Text (verbatim):** "In the design measured here the channelizer is no longer what limits the measurement: the lines that remain are attributed to the converter, and the SNR per sample is set by the converter noise to within 1.7 dB"
- **Location:** Sec. 8
- **Type:** interpretation
- **Tier:** 2, new result needing careful evidence
- **Headline:** no
- **Evidence offered in the paper:** Table 2, Sec. 7
- **Depends on:** D-04
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4

### D-06
- **Text (verbatim):** "with captures of about 1.6 million samples, a standard uncertainty of the leakage estimate between −119 and −126 dBc, which is what makes a leakage of −94 dBc measurable"
- **Location:** Sec. 8
- **Type:** method
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Sec. 6.3, Fig. 7
- **Supplementary material:** not needed

## Group E: Emulated pulse

### E-01
- **Text (verbatim):** "an emulated detector pulse is recovered with a decay time of 14.65 µs (standard uncertainty 0.04 µs), within 0.7% of the expected value"
- **Location:** Abstract; Sec. 7.6; Fig. 8
- **Type:** quantity
- **Tier:** 2, new result needing careful evidence
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 8
- **Supplementary material:** not needed

### E-02
- **Text (verbatim):** "Sending the same code sequence with 2 and 5 µs per code gives τ = 29.50 and 75.80 µs (standard uncertainties 0.04 and 0.06 µs), against 29.70 and 76.20 µs expected"
- **Location:** Sec. 7.6
- **Type:** comparison
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Text only
- **Supplementary material:** not needed
- **Checklist items:** P-5

### E-03
- **Text (verbatim):** "The noise of the relative phase on the baseline is 0.085◦ (1.5 mrad) per sample, close to the 0.078◦ that Eq. (7) gives"
- **Location:** Sec. 7.6
- **Type:** comparison
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Text, Table 2
- **Supplementary material:** not needed

## Group F: Prior work and novelty

### F-01
- **Text (verbatim):** "the banks that process a band of several gigahertz at once thus use 4 to 8 taps per polyphase path, 32 768 coefficients at most"
- **Location:** Sec. 2
- **Type:** citation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** [8], [12], [13], [17]
- **Supplementary material:** not needed

### F-02
- **Text (verbatim):** "That prototype, 65 536 coefficients, is to our knowledge the longest among the implemented analysis filter banks of the reviewed readouts that publish it"
- **Location:** Sec. 8
- **Type:** significance
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Sec. 2 survey
- **Supplementary material:** not needed

### F-03
- **Text (verbatim):** "the design is also the only one in which two spatial FIR branches share one FFT through frame-level reordering"
- **Location:** Sec. 8
- **Type:** significance
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Sec. 2 survey
- **Supplementary material:** not needed

### F-04
- **Text (verbatim):** "those of the sample-level bank from synthetic data fed to an isolated block [12]"
- **Location:** Sec. 8
- **Type:** citation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** [12]
- **References cited for it:** [12]
- **Supplementary material:** not needed

### F-05
- **Text (verbatim):** "phase-noise floors in loopback, from −147 dBc/Hz in the ARCONS readout [3] to about −80 dBc/Hz with 2048 tones in the third-generation readout [17]"
- **Location:** Sec. 2
- **Type:** citation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** [3], [17]
- **Supplementary material:** not needed

### F-06
- **Text (verbatim):** "The readout system, configured with a critically sampled filter bank, has been operated with an MKID array in a cryostat, where it identified the resonances of individual pixels in the dark [19, 20]"
- **Location:** Sec. 7.7
- **Type:** citation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** [19], [20]
- **References cited for it:** [19], [20]
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Frequency-multiplexed readout..." | background |
| Abstract 2: "The channelizer that separates them..." | background |
| Abstract 3: "This article presents..." | A-01, A-07 |
| Abstract 4: "A split-path architecture..." | A-01, A-02 |
| Abstract 5: "Each selected channel is exported..." | B-01, B-02 |
| Abstract 6: "The measured channel response..." | C-01, C-02 |
| Abstract 7: "Leakage into every measured channel..." | D-01 |
| Abstract 8: "The signal-to-noise ratio..." | D-04, E-01 |
| Sec. 9: "A polyphase channelizer..." to "...FFT" | A-01 |
| Sec. 9: "The number of real products..." | A-02, A-04 |
| Sec. 9: "Three control rules..." | A-08 |
| Sec. 9: "Two channelizers close timing..." | A-07, B-01 |
| Sec. 9: "Measured on the board..." | C-01, C-02 |
| Sec. 9: "The leakage is..." | D-01, D-03 |
| Sec. 9: "The SNR per output sample..." | D-04 |
| Sec. 9: "Amplitude and relative phase..." | C-03, E-01, E-03 |
| Sec. 9: "The next step is..." | plan, not a claim |
| Sec. 8: discussion statements | D-05, D-06, F-02, F-03, F-04 |

## Reading list

[12], [17], [3], [8], [13], [22], [29], [30], [37].
