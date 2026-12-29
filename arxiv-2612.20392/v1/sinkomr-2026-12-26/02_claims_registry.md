# Claims registry

## Group A: Array, resonators and background

### A-01
- **Text (verbatim):** "fabricated in aluminum with resonance frequencies spanning a 200 MHz band centered near 5.1 GHz"
- **Location:** Abstract; Sec. I; Fig. 3
- **Type:** quantity
- **Tier:** 1, routine device description
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b,c
- **Supplementary material:** not needed
- **Checklist items:** P-7

### A-02
- **Text (verbatim):** "quality factors of order 105"
- **Location:** Abstract (10^5); Sec. II; Sec. III-B (linewidth estimate)
- **Type:** quantity
- **Tier:** 1, typical for MKIDs
- **Headline:** no
- **Evidence offered in the paper:** Asserted; Figs. 6 and 7 allow a check
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-13

### A-03
- **Text (verbatim):** "Fifteen out of sixteen resonances are clearly resolved within a 200 MHz band centered near 5.1 GHz"
- **Location:** Fig. 3 caption
- **Type:** observation
- **Tier:** 1, direct VNA spectrum
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a,b
- **Supplementary material:** not needed
- **Checklist items:** P-7

### A-04
- **Text (verbatim):** "The sixteenth resonator is absent, attributed to a fabrication defect."
- **Location:** Fig. 3 caption
- **Type:** interpretation
- **Tier:** 1, routine attribution
- **Headline:** no
- **Evidence offered in the paper:** Asserted
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-4

### A-05
- **Text (verbatim):** "after installing the cryogenic optical fiber, the additional heat load shifted the resonance frequencies by about 14 MHz toward lower values"
- **Location:** Sec. IV-B
- **Type:** interpretation
- **Tier:** 2, a causal statement about the operating state
- **Headline:** no
- **Evidence offered in the paper:** Frequencies quoted before and after; no thermometry
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-4

### A-06
- **Text (verbatim):** "typically custom-designed RF hardware [9], [11], [12] or high-end digitizers, represent a significant fraction of the total system cost"
- **Location:** Sec. I
- **Type:** citation
- **Tier:** 1, background
- **Headline:** no
- **Evidence offered in the paper:** Citations
- **References cited for it:** [9], [11], [12]
- **Supplementary material:** not needed
- **Checklist items:** P-6

### A-07
- **Text (verbatim):** "exceeds the pair-breaking threshold 2∆ of the superconductor"
- **Location:** Sec. III
- **Type:** model
- **Tier:** 1, textbook
- **Headline:** no
- **Evidence offered in the paper:** hν ≈ 0.8 eV
- **Supplementary material:** not needed
- **Checklist items:** P-8

## Group B: Readout electronics and signal processing

### B-01
- **Text (verbatim):** "The system generates a multi-tone frequency comb at intermediate frequency using direct digital synthesis (DDS) and upconverts it to the microwave regime via I/Q modulation"
- **Location:** Abstract; Sec. III-B, III-C
- **Type:** method
- **Tier:** 1, standard architecture
- **Headline:** no
- **Evidence offered in the paper:** Eqs. 1-4, Figs. 4, 5
- **Supplementary material:** not needed
- **Checklist items:** P-8

### B-02
- **Text (verbatim):** "The programmable logic implements 16 parallel DDS-based demodulation channels with a boxcar integrator"
- **Location:** Abstract; Sec. III
- **Type:** method
- **Tier:** 1, standard FPGA design
- **Headline:** yes
- **Evidence offered in the paper:** Sec. III, Fig. 5
- **Supplementary material:** not needed
- **Checklist items:** P-14

### B-03
- **Text (verbatim):** "producing one complex sample per tone every 10 µs"
- **Location:** Abstract; Sec. III-D; Sec. V
- **Type:** quantity
- **Tier:** 1, arithmetic
- **Headline:** yes
- **Evidence offered in the paper:** M = 1250, f_clk = 125 MHz
- **Supplementary material:** not needed
- **Checklist items:** P-8

### B-04
- **Text (verbatim):** "the frequency resolution is ∆f = fclk /232 ≈ 29 mHz"
- **Location:** Sec. III-B; Sec. V
- **Type:** quantity
- **Tier:** 1, arithmetic
- **Headline:** no
- **Evidence offered in the paper:** Eq. 1
- **Supplementary material:** not needed
- **Checklist items:** P-8

### B-05
- **Text (verbatim):** "a residual image sideband, which is suppressed by about 20 dB in our setup"
- **Location:** Sec. III-C
- **Type:** quantity
- **Tier:** 1, routine performance figure
- **Headline:** no
- **Evidence offered in the paper:** Asserted
- **Supplementary material:** not needed
- **Checklist items:** P-11

### B-06
- **Text (verbatim):** "each channel selectively extracts the amplitude and phase of its assigned tone while rejecting all others"
- **Location:** Sec. III-D
- **Type:** method
- **Tier:** 2, isolation is a performance property
- **Headline:** no
- **Evidence offered in the paper:** Lock-in argument; boxcar nulls
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-12

### B-07
- **Text (verbatim):** "well below the quasiparticle recovery time of the MKIDs, ensuring that no detector event is missed"
- **Location:** Sec. III-D
- **Type:** method
- **Tier:** 2, performance guarantee
- **Headline:** no
- **Evidence offered in the paper:** Asserted
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-10

### B-08
- **Text (verbatim):** "operating in scatter-gather mode, enabling continuous, gap-free acquisition"
- **Location:** Sec. III-D
- **Type:** method
- **Tier:** 1, design property
- **Headline:** no
- **Evidence offered in the paper:** Architecture only
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-9

### B-09
- **Text (verbatim):** "occupying 64 of the 80 DSP slices available on the Zynq-7010"
- **Location:** Sec. III-D
- **Type:** quantity
- **Tier:** 1, resource count
- **Headline:** no
- **Evidence offered in the paper:** 16 channels x 4 products
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-8

## Group C: Red Pitaya measurements of the array and VNA comparison

### C-01
- **Text (verbatim):** "The readout is validated against a vector network analyzer (VNA)"
- **Location:** Abstract; Sec. IV-A; Sec. V
- **Type:** comparison
- **Tier:** 2, validation of a new chain
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6
- **Depends on:** C-04
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-14

### C-02
- **Text (verbatim):** "The Red Pitaya resolves all 15 resonances observed with the VNA"
- **Location:** Sec. IV-A
- **Type:** observation
- **Tier:** 2, demonstration on the full array
- **Headline:** no
- **Evidence offered in the paper:** Asserted; "see Fig. 3", which is VNA data
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-14

### C-03
- **Text (verbatim):** "We demonstrate the readout of a 15-pixel MKID array"
- **Location:** Abstract; Sec. I; Sec. V
- **Type:** significance
- **Tier:** 2, main claim of an instrument paper
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 6-8 and the statement of Sec. IV-A
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-14

### C-04
- **Text (verbatim):** "for a single resonator, both instruments recover the same resonance line shape"
- **Location:** Sec. IV-A; Fig. 6
- **Type:** comparison
- **Tier:** 1, routine cross-check
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6
- **Supplementary material:** not needed
- **Checklist items:** P-8

## Group D: Optical illumination and multiplexing

### D-01
- **Text (verbatim):** "Upon irradiation, the resonance shifts to lower frequency and broadens"
- **Location:** Sec. IV-B; Fig. 7b; Sec. V
- **Type:** observation
- **Tier:** 1, expected MKID response
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-7

### D-02
- **Text (verbatim):** "both signatures of the increased kinetic inductance and enhanced quasiparticle density induced by photon absorption"
- **Location:** Sec. IV-B
- **Type:** interpretation
- **Tier:** 1, standard MKID physics
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7, Fig. 8
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-4

### D-03
- **Text (verbatim):** "causing the transmitted amplitude to increase by approximately 3 dB and the phase to shift by approximately 6 degrees"
- **Location:** Sec. IV-C; Fig. 8a
- **Type:** quantity
- **Tier:** 1, direct reading of a time stream
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8a
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-5

### D-04
- **Text (verbatim):** "The three pixels respond to every light pulse with phase steps of 5 to 7 degrees, clearly above the noise level of about 2 degrees"
- **Location:** Sec. IV-C; Sec. V
- **Type:** quantity
- **Tier:** 1, direct reading
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8b
- **Supplementary material:** not needed
- **Checklist items:** P-7

### D-05
- **Text (verbatim):** "demonstrating real-time detection of the resonator response and simultaneous multiplexed readout of three pixels"
- **Location:** Abstract; Sec. IV-C
- **Type:** observation
- **Tier:** 2, central demonstration
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 8
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-5

### D-06
- **Text (verbatim):** "with phase steps of 5 to 7 degrees consistent with the single-pixel measurements, confirming that multiplexing does not degrade the per-pixel response"
- **Location:** Sec. V (also Sec. IV-C)
- **Type:** comparison
- **Tier:** 2, the key property of a multiplexed readout
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 8a against Fig. 8b
- **Depends on:** D-03, D-04
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-12

## Group E: Significance

### E-01
- **Text (verbatim):** "These results establish the Red Pitaya as a viable low-cost platform for multiplexed MKID readout"
- **Location:** Sec. V
- **Type:** significance
- **Tier:** 2, practical conclusion
- **Headline:** yes
- **Evidence offered in the paper:** Secs. III, IV
- **Depends on:** C-01, C-03, D-05, D-06
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-10, P-13

### E-02
- **Text (verbatim):** "opening a path toward larger arrays and more demanding applications in astrophysics and particle physics"
- **Location:** Sec. V
- **Type:** significance
- **Tier:** 2, forward-looking conclusion
- **Headline:** no
- **Evidence offered in the paper:** None
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "We present a frequency-division..." | B-01, C-03, E-01 |
| Abstract 2: "The system generates a multi-tone..." | B-01 |
| Abstract 3: "We demonstrate the readout..." | C-03, A-01, A-02 |
| Abstract 4: "The programmable logic implements..." | B-02, B-03 |
| Abstract 5: "The readout is validated..." | C-01, D-05 |
| Conclusion 1: "We have demonstrated a complete FDM..." | C-03 |
| Conclusion 2: "The programmable logic implements tone..." | B-01, B-04, B-03 |
| Conclusion 3: "The readout was validated..." | C-01, C-04 |
| Conclusion 4: "Under continuous 1550 nm..." | D-01, D-02 |
| Conclusion 5: "In pulsed mode..." | D-05, D-04, D-06 |
| Conclusion 6: "These results establish..." | E-01, E-02 |

## Reading list

No headline claim rests mainly on a reference. Read: [9], [11], [12] (A-06) and [15] (platform).
