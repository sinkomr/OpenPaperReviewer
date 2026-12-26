# Phase 2: Claims registry

## Group A: Architecture and transmitter

### A-01
- **Text (verbatim):** "This two-octave architecture reads out four independent RF networks, each with 1.024 GHz instantaneous bandwidth"
- **Location:** Abstract, p.1; Sec. 6
- **Type:** method
- **Tier:** 2, new capability on known hardware
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1, Fig. 7
- **Supplementary material:** not needed
- **Checklist items:** P-6

### A-02
- **Text (verbatim):** "each with 1.024 GHz instantaneous bandwidth and up to 2048 detectors"
- **Location:** Abstract, p.1; Table 1; Sec. 6
- **Type:** method
- **Tier:** 2, capacity figure that needs demonstration
- **Headline:** yes
- **Evidence offered in the paper:** Sec. 3.1, 3.2, Table 1, Table 4
- **References cited for it:** [4], [5]
- **Supplementary material:** not needed
- **Checklist items:** P-13

### A-03
- **Text (verbatim):** "enables on-the-fly control of individual tone frequency, amplitude and phase"
- **Location:** Abstract, p.1; Sec. 6
- **Type:** method
- **Tier:** 2, runtime capability
- **Headline:** yes
- **Evidence offered in the paper:** Sec. 3.1, Fig. 1
- **References cited for it:** [4], [5]
- **Supplementary material:** not needed
- **Checklist items:** P-6

### A-04
- **Text (verbatim):** "The effective tone placement resolution is about 15 Hz, which is the synthesizer’s native placement resolution"
- **Location:** Sec. 3.1, p.4
- **Type:** quantity
- **Tier:** 1, fixed-point design property
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed

### A-05
- **Text (verbatim):** "The 50 % overlap between adjacent synthesis channels is the key property that eliminates inter-channel amplitude roll-off, allowing tones to be placed anywhere in the band with uniform response."
- **Location:** Sec. 3.1, p.4
- **Type:** model
- **Tier:** 1, established filter-bank design
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [4], [5]
- **Supplementary material:** not needed
- **Checklist items:** P-6

### A-06
- **Text (verbatim):** "SNR, 1 MHz offset (measured) ... ≥ 83.39 dB"
- **Location:** Table 2, p.5
- **Type:** quantity
- **Tier:** 2, measured performance
- **Headline:** no
- **Evidence offered in the paper:** Table 2 and caption; no spectrum
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-5

### A-07
- **Text (verbatim):** "the 1086 vacant channels substantially outnumber the 98 doubly occupied channels, leaving sufficient spare tone slots for all required reallocations"
- **Location:** Sec. 3.2, p.5
- **Type:** quantity
- **Tier:** 1, counting
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2
- **Supplementary material:** not needed
- **Checklist items:** P-7

### A-08
- **Text (verbatim):** "Channels containing three or more resonators are treated as collisions, where resonator responses overlap in frequency space."
- **Location:** Sec. 3.2, p.5
- **Type:** interpretation
- **Tier:** 1, design rule
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed

## Group B: Receive channelizer

### B-01
- **Text (verbatim):** "By snapping every probe tone, in software, to the nearest multiple of ∆fnull before synthesis, we ensure that the aliases from spectral folding lands on a boxcar null where it is rejected."
- **Location:** Sec. 3.3, p.6; Sec. 6
- **Type:** model
- **Tier:** 2, replaces a PFB
- **Headline:** yes
- **Evidence offered in the paper:** Eqs. 1-2, Figs. 3, 5
- **Supplementary material:** not needed
- **Checklist items:** P-10

### B-02
- **Text (verbatim):** "DSP simulation confirms that this effectively suppresses inter-bin aliases."
- **Location:** Sec. 3.3, p.6; Fig. 3
- **Type:** model
- **Tier:** 2, simulation check
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-10

### B-03
- **Text (verbatim):** "Because the ∆fnull grid does not align with FFT bin centers, probe tones experience up to about 4 dB of interchannel variations in attenuation"
- **Location:** Sec. 3.3, p.8
- **Type:** interpretation
- **Tier:** 1, textbook scalloping
- **Headline:** no
- **Evidence offered in the paper:** Eq. 3, Fig. 4
- **Supplementary material:** not needed
- **Checklist items:** P-7

### B-04
- **Text (verbatim):** "applying the same scalar to signal and noise leaves the per-channel SNR unchanged"
- **Location:** Sec. 3.3, p.8
- **Type:** model
- **Tier:** 1, arithmetic
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **Supplementary material:** not needed

### B-05
- **Text (verbatim):** "We argue that, under appropriate constraints, both functions can be achieved without a PFB."
- **Location:** Sec. 3.3, p.6
- **Type:** model
- **Tier:** 2, design argument against common practice
- **Headline:** no
- **Evidence offered in the paper:** Sec. 3.3, Figs. 3-6
- **References cited for it:** [3]
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-10

### B-06
- **Text (verbatim):** "clock jitter, finite frequency resolution, and imperfect operating conditions can push an alias slightly off its null ... the residual is visible in the crosstalk measurement of Sec. 5.3"
- **Location:** Sec. 3.3, p.8
- **Type:** interpretation
- **Tier:** 2, cause assigned to a measured residual
- **Headline:** no
- **Evidence offered in the paper:** Sec. 5.3, Fig. 9
- **Depends on:** F-01
- **Supplementary material:** not needed
- **Checklist items:** P-4

## Group C: Implementation

### C-01
- **Text (verbatim):** "BRAM is the binding resource at 93.3 % utilization."
- **Location:** Sec. 4, p.9; Table 3
- **Type:** observation
- **Tier:** 1, tool report
- **Headline:** no
- **Evidence offered in the paper:** Table 3
- **Supplementary material:** not needed
- **Checklist items:** P-7

### C-02
- **Text (verbatim):** "At this full load the 82 W is spread across 4096 active tones: about 20 mW per KID"
- **Location:** Sec. 4, p.9; Table 4
- **Type:** quantity
- **Tier:** 1, wall-power measurement
- **Headline:** no
- **Evidence offered in the paper:** Table 4
- **Supplementary material:** not needed
- **Checklist items:** P-2

### C-03
- **Text (verbatim):** "Gen2’s roughly two-fold increase in power is consistent with expectation: relative to Gen1, it doubles the instantaneous bandwidth and datapath width"
- **Location:** Sec. 4, p.9
- **Type:** comparison
- **Tier:** 1, comparison with prior figure
- **Headline:** no
- **Evidence offered in the paper:** Table 4
- **References cited for it:** [17]
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-7

### C-04
- **Text (verbatim):** "At the maximum load (4 × 1024 tones), we have observed intermittent power-related fault events"
- **Location:** Sec. 4, p.10
- **Type:** observation
- **Tier:** 1, reported fault
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed

### C-05
- **Text (verbatim):** "giving ≈16 MB/s of detector payload per board across four chains"
- **Location:** Sec. 2, p.4
- **Type:** quantity
- **Tier:** 1, arithmetic
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-7

## Group D: RF loopback

### D-01
- **Text (verbatim):** "Both Gen1 and Gen2 exhibit a single carrier peak at 0 Hz with a flat noise floor at −92 dBc across the full ±244.140625 Hz output band without visible spurious peaks."
- **Location:** Sec. 5.1, p.10; Fig. 5
- **Type:** observation
- **Tier:** 1, loopback spectrum
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **Supplementary material:** not needed
- **Checklist items:** P-2

### D-02
- **Text (verbatim):** "The absence of aliases confirms that pertone 488.28125 Hz grid alignment places all inter-bin aliases in the averaging nulls."
- **Location:** Fig. 5 caption, p.10
- **Type:** interpretation
- **Tier:** 2, test of the alias scheme
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-12

### D-03
- **Text (verbatim):** "The Gen1 and Gen2 traces overlap and are essentially indistinguishable across the full 0.1–244 Hz range in both the unfiltered and filtered cases."
- **Location:** Sec. 5.1, p.10; Fig. 6
- **Type:** comparison
- **Tier:** 2, basis for no cost of dropping the PFB
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-7

### D-04
- **Text (verbatim):** "Loopback measurements demonstrate comparable noise performance between the first-generation (Gen1) baseline and Gen2"
- **Location:** Abstract, p.1; Sec. 6
- **Type:** comparison
- **Tier:** 2, headline comparison
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 5, 6
- **References cited for it:** [3]
- **Supplementary material:** not needed
- **Checklist items:** P-6

## Group E: Test-chip measurements

### E-01
- **Text (verbatim):** "has been tested on two test chips, one of which spans two octaves of bandwidth, enabling a full-band sweep that Gen1 cannot perform"
- **Location:** Sec. 1, p.3; Abstract
- **Type:** observation
- **Tier:** 1, sweep range
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7
- **Supplementary material:** not needed
- **Checklist items:** P-7

### E-02
- **Text (verbatim):** "the resonator-finding software identifies 272 dips on ch3 and 22 on ch4"
- **Location:** Sec. 5.2, p.12
- **Type:** observation
- **Tier:** 1, counts
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7
- **Supplementary material:** not needed
- **Checklist items:** P-8

### E-03
- **Text (verbatim):** "For both test chips, the large majority of channels show on-resonance noise power above the off-resonance noise power with the ratio above 3 dB"
- **Location:** Sec. 5.2, p.12
- **Type:** observation
- **Tier:** 1, histogram counts
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8
- **Supplementary material:** not needed
- **Checklist items:** P-8

### E-04
- **Text (verbatim):** "preliminary on/off-resonance measurements indicate detector-noise-limited operation for the majority of channels"
- **Location:** Abstract, p.1; Sec. 5.2; Sec. 6
- **Type:** interpretation
- **Tier:** 2, key performance statement
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 7, 8
- **References cited for it:** [18]
- **Depends on:** E-03
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-9

### E-05
- **Text (verbatim):** "the on/off ratios suggest detector-noise-limited performance for a large fraction of channels, matching the Gen1 findings of Sinclair et al."
- **Location:** Sec. 5.2, p.12
- **Type:** comparison
- **Tier:** 2, agreement claim
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8
- **References cited for it:** [18]
- **Depends on:** E-04
- **Supplementary material:** not needed
- **Checklist items:** P-9

### E-06
- **Text (verbatim):** "with the tones moved 1 MHz away (many linewidths, which are of order 10 kHz for FYST-class arrays2, 18 ), the detector contribution is negligible"
- **Location:** Sec. 5.2, p.11
- **Type:** citation
- **Tier:** 1, standard off-resonance condition
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [2], [18]
- **Supplementary material:** not needed

## Group F: Digital crosstalk

### F-01
- **Text (verbatim):** "The largest increase occurs in the two nearest channels ... The increase tapers with distance."
- **Location:** Sec. 5.3, p.12; Fig. 9
- **Type:** observation
- **Tier:** 2, measured crosstalk
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-11

### F-02
- **Text (verbatim):** "a single grid step separation in bin-center frequency offsets between tones captures the available crosstalk reduction"
- **Location:** Sec. 5.3, p.12
- **Type:** interpretation
- **Tier:** 2, mitigation basis
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9c; other separations not shown
- **Depends on:** F-01
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-11

### F-03
- **Text (verbatim):** "We expect the probability of detector resonances having identical bin-center offsets to be low but nonnegligible."
- **Location:** Sec. 5.3, p.12
- **Type:** model
- **Tier:** 2, sets whether crosstalk matters
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-11

### F-04
- **Text (verbatim):** "a low-cost, software-only mitigation is to enforce a minimum separation of one frequency grid step (488.28 Hz) between the tones’ frequency offsets"
- **Location:** Sec. 5.3, p.12
- **Type:** method
- **Tier:** 2, proposed fix
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Depends on:** F-02
- **Supplementary material:** not needed
- **Checklist items:** P-11

### F-05
- **Text (verbatim):** "the power reaches −74.2 dBc, 13.3 dB above the zero power reference"
- **Location:** Sec. 5.3, p.12; Fig. 9
- **Type:** quantity
- **Tier:** 2, measured performance figure
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 9b
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-11

## Group G: Outlook

### G-01
- **Text (verbatim):** "facilitating optimized KID biasing and providing a gateway to tone tracking"
- **Location:** Abstract, p.1
- **Type:** significance
- **Tier:** 1, stated as enablement
- **Headline:** no
- **Evidence offered in the paper:** Sec. 3.1
- **Depends on:** A-03
- **Supplementary material:** not needed

## Coverage

| Sentence | Claim ids |
|---|---|
| Abstract 1: "Next-generation submillimeter…" | background; A-01 |
| Abstract 2: "Designed to meet…" | A-01, A-02 |
| Abstract 3: "This two-octave architecture…" | A-01, A-02 |
| Abstract 4: "The polyphase synthesis doubles…" | A-01, A-02, A-03, G-01 |
| Abstract 5: "These capabilities may also be useful…" | G-01 (hedged) |
| Abstract 6: "We present the design…" | B-02, E-01 |
| Abstract 7: "Loopback measurements demonstrate…" | D-04, E-04, F-01, F-05 |
| Abstract 8: "We report FPGA resource…" | C-01, C-02 |
| Sec. 6, 1: "We have presented…" | A-01 |
| Sec. 6, 2: "Designed to meet…" | A-01, A-02, G-01 |
| Sec. 6, 3: "Gen2 comprises…" | A-01, A-02 |
| Sec. 6, 4: "Relative to Gen1…" | A-01, A-02, A-03 |
| Sec. 6, 5: "The receiver uses…" | B-01, B-05 |
| Sec. 6, 6: "RF loopback measurements show…" | D-04, E-04 |
| Sec. 6, 7: "The current implementation is limited…" | C-01, C-04 |
| Sec. 6, 8: "Ongoing work addresses…" | plan, no claim |

## Reading list for Phase 4
[18], [4], [3], [17] (with [19] for the identifier); [2] attempted.
