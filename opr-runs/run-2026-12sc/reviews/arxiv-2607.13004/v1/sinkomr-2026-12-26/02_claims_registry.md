# Claims registry

## Group A: Motivation and timing requirements

### A-01
- **Text (verbatim):** "Existing TDM warm readout systems tackle the timing complexity by using field-programmable gate arrays (FPGAs)."
- **Location:** Sec. 1, p. 1
- **Type:** citation
- **Tier:** 1, a routine or background statement
- **Headline:** no
- **Evidence offered in the paper:** cited
- **References cited for it:** [5]
- **Supplementary material:** not needed
- **Checklist items:** P-5

### A-02
- **Text (verbatim):** "Typical bolometric applications require the revisit rate to be ≈10 kHz to avoid aliasing detector noise. Combined with the desired multiplexing factors of ≈80, the required row visit time is around 1 µs."
- **Location:** Sec. 2, p. 2
- **Type:** citation
- **Tier:** 1, a routine or background statement
- **Headline:** no
- **Evidence offered in the paper:** cited
- **References cited for it:** [6]
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-9

### A-03
- **Text (verbatim):** "Even at switching frequencies above 1 MHz, the corresponding arithmetic throughput is well within the capability of modern embedded processors."
- **Location:** Sec. 2, pp. 2-3
- **Type:** model
- **Tier:** 1, a routine or background statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3 timings
- **Supplementary material:** not needed
- **Checklist items:** P-12

### A-04
- **Text (verbatim):** "there are few viable low-power TDM systems available for stratospheric ballooning."
- **Location:** Sec. 5, p. 8
- **Type:** interpretation
- **Tier:** 1, a routine or background statement
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-5

## Group B: Architecture

### B-01
- **Text (verbatim):** "We present picoMUX, a new TDM readout electronics architecture that replaces the FPGA typically used in such systems with a complement of modern microcontrollers."
- **Location:** Abstract
- **Type:** method
- **Tier:** 2, a new engineering result within established TDM practice
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2, 3; Sec. 3
- **Supplementary material:** not needed
- **Checklist items:** P-5

### B-02
- **Text (verbatim):** "These 1-16 multiplexers can be used to either drive a modern two level-switching readout with one bank acting as row-select and the other as chip-select, or they can be used independently to drive a 32 row single-level system."
- **Location:** Sec. 3.2, p. 5
- **Type:** method
- **Tier:** 1, a routine or background statement
- **Headline:** no
- **Evidence offered in the paper:** described
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-9

### B-03
- **Text (verbatim):** "Designed around the current generation NIST multiplexer, it fully exploits its differential nature and two-level switching."
- **Location:** Abstract
- **Type:** method
- **Tier:** 2, a new engineering result within established TDM practice
- **Headline:** no
- **Evidence offered in the paper:** asserted for the differential part
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-5

### B-04
- **Text (verbatim):** "In fact, all timing critical tasks are performed using PIO and DMA to guarantee that the strict timing requirements outlined in section 2 are adhered to."
- **Location:** Sec. 3.1, p. 4
- **Type:** method
- **Tier:** 1, a routine or background statement
- **Headline:** no
- **Evidence offered in the paper:** Figs. 2, 3
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-12

### B-05
- **Text (verbatim):** "To support this mode, picoMUX uses an additional PIO block to emulate a parallel digital camera style interface capable of sustaining the increased data rate."
- **Location:** Sec. 3.1, p. 4
- **Type:** method
- **Tier:** 1, a routine or background statement
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-2

### B-06
- **Text (verbatim):** "A row-select multiplexer, while not used by the MCEs, has been demonstrated in other TDM readout systems."
- **Location:** Sec. 4, p. 5
- **Type:** citation
- **Tier:** 1, a routine or background statement
- **Headline:** no
- **Evidence offered in the paper:** cited
- **References cited for it:** [7]
- **Supplementary material:** not needed
- **Checklist items:** P-5

## Group C: Timing and power

### C-01
- **Text (verbatim):** "The system achieves the desired timing metrics (sub µs row dwell time) while reducing cost, complexity, and power consumption over a comparable FPGA solution."
- **Location:** Abstract
- **Type:** quantity
- **Tier:** 2, a new engineering result within established TDM practice
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-12

### C-02
- **Text (verbatim):** "The feedback computation run on the processor core is the limiting factor for row dwell, setting a bound of around 600 ns."
- **Location:** Sec. 4.1, p. 6
- **Type:** quantity
- **Tier:** 2, a new engineering result within established TDM practice
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-12

### C-03
- **Text (verbatim):** "since the obtained switching time is well within the bounds of typical applications set by the analog bandwidth of the SQUID amplifier chain, such optimizations were not pursued."
- **Location:** Sec. 4.1, p. 6
- **Type:** comparison
- **Tier:** 1, a routine or background statement
- **Headline:** no
- **Evidence offered in the paper:** asserted; literature
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-9

### C-04
- **Text (verbatim):** "The main processor of the column module, the RP2350, consumes 50 mW to drive the FLLs for a single TDM column."
- **Location:** Sec. 4.1, p. 6
- **Type:** quantity
- **Tier:** 2, a new engineering result within established TDM practice
- **Headline:** no
- **Evidence offered in the paper:** reported value
- **Supplementary material:** not needed
- **Checklist items:** P-2

### C-05
- **Text (verbatim):** "the digital section of the MCE system requires roughly ≈500 mW per column for the FPGA to achieve the same goals."
- **Location:** Sec. 4.1, p. 6
- **Type:** citation
- **Tier:** 2, a new engineering result within established TDM practice
- **Headline:** no
- **Evidence offered in the paper:** cited
- **References cited for it:** [8]
- **Supplementary material:** not needed
- **Checklist items:** P-11

### C-06
- **Text (verbatim):** "While keeping all analog components identical, switching from the traditional FPGA based digital architecture system to the architecture proposed by picoMUX can save full-scale deployments hundreds of watts."
- **Location:** Sec. 4.1, p. 6
- **Type:** quantity
- **Tier:** 2, a new engineering result within established TDM practice
- **Headline:** no
- **Evidence offered in the paper:** arithmetic from C-04, C-05
- **References cited for it:** [8]
- **Depends on:** C-04, C-05
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-11

### C-07
- **Text (verbatim):** "The picoMUX system consumes roughly 1 W per readout column, saving around a factor of 2 over the MCE"
- **Location:** Sec. 4.1, p. 6
- **Type:** comparison
- **Tier:** 2, a new engineering result within established TDM practice
- **Headline:** yes
- **Evidence offered in the paper:** reported value; C-001
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-11

### C-08
- **Text (verbatim):** "A full scale deployment such as Taurus, composed of 192 columns, will consume under 200 W as compared to the ≈500 W required by the MCE"
- **Location:** Sec. 4.1, p. 6
- **Type:** model
- **Tier:** 2, a new engineering result within established TDM practice
- **Headline:** no
- **Evidence offered in the paper:** 192 x about 1 W
- **References cited for it:** [1]
- **Depends on:** C-07
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-6

## Group D: Tuning and noise

### D-01
- **Text (verbatim):** "A set of automated scripts has been developed for picoMUX to tune a full array in under a minute."
- **Location:** Sec. 4.2, p. 6
- **Type:** method
- **Tier:** 2, a new engineering result within established TDM practice
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-8

### D-02
- **Text (verbatim):** "The presented SQ1 tuning plot therefore not only demonstrates that picoMUX can tune a TDM array of SQUIDs, but also the ability to multiplex and run the required concurrent FLLs."
- **Location:** Sec. 4.2, p. 7
- **Type:** interpretation
- **Tier:** 2, a new engineering result within established TDM practice
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4 left
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-9

### D-03
- **Text (verbatim):** "The baseline SSA power spectrum shows performance roughly in line with the expectation for this device."
- **Location:** Sec. 4.2, p. 7
- **Type:** comparison
- **Tier:** 2, a new engineering result within established TDM practice
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4 right
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-10

### D-04
- **Text (verbatim):** "The 1/f knee at around 10 Hz is in line with the expectations for the amplifiers used in the frontend."
- **Location:** Sec. 4.2, p. 7
- **Type:** quantity
- **Tier:** 2, a new engineering result within established TDM practice
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4 right
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7

### D-05
- **Text (verbatim):** "The clean SSA-biased power spectrum suggests that the additional RF sensitivity observed when the SQ1 is biased is specific to the test cryostat and lab environment rather than intrinsic to the picoMUX system."
- **Location:** Sec. 4.2, p. 7
- **Type:** interpretation
- **Tier:** 2, a new engineering result within established TDM practice
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4 right
- **Supplementary material:** not needed
- **Checklist items:** P-3

### D-06
- **Text (verbatim):** "similar tests at elevated temperature performed at NIST show that the measured performance is not inconsistent with expectations."
- **Location:** Sec. 4.2, p. 7
- **Type:** comparison
- **Tier:** 2, a new engineering result within established TDM practice
- **Headline:** no
- **Evidence offered in the paper:** uncited
- **Supplementary material:** not needed
- **Checklist items:** P-5

### D-07
- **Text (verbatim):** "the noise measurements show that the √Nrow noise penalty would still allow for multiplexing tens of rows before the aliased SQUID noise exceeded the intrinsic TES noise."
- **Location:** Sec. 4.2, p. 7
- **Type:** model
- **Tier:** 2, a new engineering result within established TDM practice
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4 right; 50 nV estimate
- **Depends on:** D-09
- **Supplementary material:** not needed
- **Checklist items:** P-10

### D-08
- **Text (verbatim):** "Preliminary noise measurements are consistent with expectations"
- **Location:** Abstract
- **Type:** comparison
- **Tier:** 2, a new engineering result within established TDM practice
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4 right
- **Depends on:** D-03, D-04
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-4, P-10

### D-09
- **Text (verbatim):** "show no evidence that the novel architecture introduces excess noise."
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 2, a new engineering result within established TDM practice
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4 right
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-9, P-10

### D-10
- **Text (verbatim):** "since multiplexing increases the noise floor by aliasing, the 1/f character of the noise will remain the same while the white noise level increases, resulting in an apparent reduction of the 1/f knee."
- **Location:** Sec. 4.2, p. 7
- **Type:** model
- **Tier:** 1, a routine or background statement
- **Headline:** no
- **Evidence offered in the paper:** argument
- **Supplementary material:** not needed
- **Checklist items:** P-10

### D-11
- **Text (verbatim):** "picoMUX’s architecture is uniquely well suited to attempt new feedback schemes, as the servo loop is written in pure C and can be recompiled and flashed in a few seconds."
- **Location:** Sec. 4.2, pp. 7-8
- **Type:** significance
- **Tier:** 2, a new engineering result within established TDM practice
- **Headline:** no
- **Evidence offered in the paper:** argument
- **References cited for it:** [11]
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-5

## Group E: Overall conclusions

### E-01
- **Text (verbatim):** "For TDM, switching to an FPGA-free architecture results in cost and power savings"
- **Location:** Sec. 5, p. 8
- **Type:** comparison
- **Tier:** 2, a new engineering result within established TDM practice
- **Headline:** yes
- **Evidence offered in the paper:** asserted for cost
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-11

### E-02
- **Text (verbatim):** "as well as a significant reduction in complexity."
- **Location:** Sec. 5, p. 8
- **Type:** significance
- **Tier:** 2, a new engineering result within established TDM practice
- **Headline:** yes
- **Evidence offered in the paper:** design description
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-5

### E-03
- **Text (verbatim):** "picoMUX demonstrates how recent advances in microcontrollers enable simpler, low-power, low-cost TDM readouts for kilopixel TES arrays."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2, a new engineering result within established TDM practice
- **Headline:** yes
- **Evidence offered in the paper:** Secs. 3-4
- **Depends on:** C-01, E-01, E-02, D-09
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-8

### E-04
- **Text (verbatim):** "The heart of the picoMUX system, the column module and frontend, have been validated in the 4 K test cryostat at Princeton."
- **Location:** Sec. 5, p. 8
- **Type:** observation
- **Tier:** 2, a new engineering result within established TDM practice
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-8

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: Advances in cryogenic SQUID-based... | A-04 (motivation) |
| Abstract 2: Next generation CMB telescopes... | A-04 |
| Abstract 3: We present picoMUX... | B-01 |
| Abstract 4: Designed around the current generation... | B-03, B-02 |
| Abstract 5: The system achieves... | C-01, E-01, E-02, C-07 |
| Abstract 6: Preliminary noise measurements... | D-08, D-09 |
| Abstract 7: picoMUX demonstrates... | E-03 |
| Conclusion: We present the architecture... | B-01 |
| Conclusion: picoMUX demonstrates that advances... | B-01, A-03 |
| Conclusion: For TDM, switching... | E-01, E-02 |
| Conclusion: The heart of the picoMUX system... | E-04 |
| Conclusion: Further development / low-noise testing is planned | plans, not claims |
| Conclusion: The picoMUX system's development is closely tied... | A-04 |
| Conclusion: The combination of low digital power... | E-03, D-11, C-04 |

## Reading list

[6], [8] (high); [1], [2], [3], [5], [7], [9], [11] (medium).
