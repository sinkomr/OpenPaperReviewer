# Phase 2: Claims registry

## Group A: Motivation and context

### A-01
- **Text (verbatim):** "Maps from the BICEP collaboration have reached a sensitivity at which readout-induced systematics are beginning to rise above the noise floor, including crosstalk artifacts and bandwidth limitations."
- **Location:** Sec. 1, p. 2; Abstract
- **Type:** observation
- **Tier:** 2, a statement about maps not shown here
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-5

### A-02
- **Text (verbatim):** "These systematics are successfully addressed at the data analysis stage"
- **Location:** Sec. 1, p. 2
- **Type:** method
- **Tier:** 2, a claim about an analysis not shown
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-5

### A-03
- **Text (verbatim):** "the most recent joint analysis yields r0.05 < 0.036 at 95% confidence with σ(r) = 0.009"
- **Location:** Sec. 1, p. 2
- **Type:** citation
- **Tier:** 1, a published value
- **Headline:** no
- **Evidence offered in the paper:** citation [3]
- **References cited for it:** [3]
- **Supplementary material:** not needed

### A-04
- **Text (verbatim):** "the BICEP collaboration has set the current world-leading constraint on the tensor-to-scalar ratio r"
- **Location:** Sec. 1, p. 2
- **Type:** comparison
- **Tier:** 2, a priority statement
- **Headline:** no
- **Evidence offered in the paper:** citation [3]
- **References cited for it:** [3]
- **Depends on:** A-03
- **Supplementary material:** not needed

### A-05
- **Text (verbatim):** "has produced the deepest polarization measurements of the CMB at 95 GHz"
- **Location:** Sec. 1, p. 2
- **Type:** comparison
- **Tier:** 2, a priority statement
- **Headline:** no
- **Evidence offered in the paper:** citation [4]
- **References cited for it:** [4]
- **Supplementary material:** not needed

### A-06
- **Text (verbatim):** "Both the detector and readout technology have been successfully proven by multiple CMB experiments over the past decade."
- **Location:** Sec. 1, p. 2
- **Type:** citation
- **Tier:** 1, established practice
- **Headline:** no
- **Evidence offered in the paper:** citations [6-8]
- **References cited for it:** [6], [7], [8]
- **Supplementary material:** not needed

## Group B: Architecture and circuit

### B-01
- **Text (verbatim):** "Improvements include faster, fully differential SQUID designs"
- **Location:** Abstract
- **Type:** method
- **Tier:** 1, a design description
- **Headline:** no
- **Evidence offered in the paper:** Sec. 2, citations [9, 10]
- **References cited for it:** [9], [10]
- **Supplementary material:** not needed

### B-02
- **Text (verbatim):** "improved RF rejection through the implementation of fully differential signal paths"
- **Location:** Sec. 2, p. 3
- **Type:** citation
- **Tier:** 1, a property shown elsewhere
- **Headline:** no
- **Evidence offered in the paper:** citation [10]; Sec. 2.3 says it is not yet demonstrated here
- **References cited for it:** [10]
- **Supplementary material:** not needed

### B-03
- **Text (verbatim):** "for 50 rows with a row select subgroup of 10, the required number of wire pairs with mux21 is 15 as opposed to 50 in traditional TDM systems"
- **Location:** Sec. 2, p. 3
- **Type:** quantity
- **Tier:** 1, counting
- **Headline:** yes
- **Evidence offered in the paper:** arithmetic; citation [11]
- **References cited for it:** [11]
- **Supplementary material:** not needed

### B-04
- **Text (verbatim):** "This reduces the heat load on the lowest temperature stages of the cryogenic system, as well as the integration cost and complexity of these TDM chips."
- **Location:** Sec. 2, p. 3
- **Type:** interpretation
- **Tier:** 2, a system consequence
- **Headline:** no
- **Evidence offered in the paper:** follows from B-03; not quantified
- **Depends on:** B-03
- **Supplementary material:** not needed

### B-05
- **Text (verbatim):** "higher TES signal amplification"
- **Location:** Abstract
- **Type:** comparison
- **Tier:** 2, a performance gain over the fielded system
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5 (SSA modulation depth); SQ1 gain not measured
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-6

### B-06
- **Text (verbatim):** "The row dwelling time is set primarily by the cryogenic SQUID components"
- **Location:** Sec. 2.1, p. 3
- **Type:** interpretation
- **Tier:** 2, an attribution of the limit
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1 transient; asserted
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-11

### B-07
- **Text (verbatim):** "a significant aliased noise penalty, which scales with the square root of the multiplexing factor"
- **Location:** Sec. 2.1, p. 4
- **Type:** model
- **Tier:** 1, textbook result
- **Headline:** no
- **Evidence offered in the paper:** asserted as known
- **Supplementary material:** not needed

### B-08
- **Text (verbatim):** "a transient current is present in the readout column from the previous row that persists with a time constant set by the self-inductance of the SQ1 input coil and readout circuit resistance"
- **Location:** Sec. 2.2, p. 4
- **Type:** model
- **Tier:** 1, standard TDM circuit physics
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-6

## Group C: Settling time

### C-01
- **Text (verbatim):** "Raw traces of a representative channel of mux21 readout sampled at 50 MHz (gray) and the median across all traces (red)."
- **Location:** Fig. 1, p. 3
- **Type:** observation
- **Tier:** 1, an example trace
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-8

### C-02
- **Text (verbatim):** "We find a 10% reduction in median settling times for mux21 cryogenic chips compared to current systems."
- **Location:** Sec. 2.1, p. 4; Sec. 3
- **Type:** quantity
- **Tier:** 2, a measured improvement
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-3, P-7, P-8

### C-03
- **Text (verbatim):** "demonstrating the increase in bandwidth through faster SQUID designs"
- **Location:** Sec. 3, p. 6
- **Type:** interpretation
- **Tier:** 2, attributes a cause
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-8, P-11

### C-04
- **Text (verbatim):** "This is expected to improve when implementing the upgraded warm TDM electronics and faster, fully differential SSAs."
- **Location:** Sec. 2.1, p. 4
- **Type:** model
- **Tier:** 2, a forecast
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Depends on:** B-06
- **Supplementary material:** not needed

## Group D: Crosstalk

### D-01
- **Text (verbatim):** "We measure time-forward crosstalk in the mux21 readout module by shorting the TES input coil of one row in a given chip."
- **Location:** Sec. 2.2, p. 4
- **Type:** method
- **Tier:** 1, standard injection test
- **Headline:** no
- **Evidence offered in the paper:** Sec. 2.2, Fig. 3
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-10

### D-02
- **Text (verbatim):** "For trow > 2 µs, we measure a mean crosstalk amplitude of ∼0.02%."
- **Location:** Sec. 2.2, p. 5
- **Type:** quantity
- **Tier:** 1, a direct reading
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **Supplementary material:** not needed

### D-03
- **Text (verbatim):** "We interpolate the crosstalk percent amplitude at the minimal trow of 1.24 µs"
- **Location:** Sec. 2.2, p. 5 (value 0.14 %)
- **Type:** quantity
- **Tier:** 2, an interpolated value
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-4

### D-04
- **Text (verbatim):** "The minimal trow shown by the vertical black dashed line is determined by the median settling time from Fig. 2, with 0.2 µs added"
- **Location:** Fig. 4 caption, p. 5
- **Type:** method
- **Tier:** 2, defines an operating point
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2
- **Depends on:** C-02
- **Supplementary material:** not needed

### D-05
- **Text (verbatim):** "We measure an order of magnitude reduction in the percent amplitude crosstalk for equivalent BICEP3 trow."
- **Location:** Sec. 2.2, p. 5; Sec. 3
- **Type:** comparison
- **Tier:** 2, a large improvement over a benchmark
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4 and citation [4]
- **References cited for it:** [4]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-9, P-10

## Group E: Differential SSAs

### E-01
- **Text (verbatim):** "the 3x2 has the greatest modulation depth of 9.9 mV"
- **Location:** Sec. 2.3, p. 6
- **Type:** observation
- **Tier:** 1, direct reading
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **Supplementary material:** not needed

### E-02
- **Text (verbatim):** "The 3x2 SSAs (purple) showcase increased gain at the cost of a reduction in bandwidth, while the 2x3 SSAs (red) have increased bandwidth with reduced gain."
- **Location:** Fig. 5 caption, p. 5
- **Type:** observation
- **Tier:** 2, a measured-performance statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5 shows gain only
- **Supplementary material:** not needed
- **Checklist items:** P-11

### E-03
- **Text (verbatim):** "This increase in SSA gain reduces the readout noise contribution referred to the TES input."
- **Location:** Sec. 2.3, p. 6
- **Type:** model
- **Tier:** 2, a performance consequence
- **Headline:** no
- **Evidence offered in the paper:** no noise data
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-11

### E-04
- **Text (verbatim):** "Finally, we demonstrate the first operation of fully differential SSAs that will enable improvements in the RF rejection of the readout chain."
- **Location:** Sec. 3, p. 6
- **Type:** significance
- **Tier:** 2, a priority claim
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5
- **References cited for it:** [10]
- **Supplementary material:** not needed
- **Checklist items:** P-5

## Group F: Overall performance and outlook

### F-01
- **Text (verbatim):** "Measurements made through legacy single-ended warm readout electronics show the upgraded cryogenic readout chain performs as well as or better than the TDM system currently fielded"
- **Location:** Abstract
- **Type:** comparison
- **Tier:** 2, overall performance claim
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2, 4, 5
- **Depends on:** C-02, D-05
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-5, P-11

### F-02
- **Text (verbatim):** "This new TDM system mitigates readout-induced systematics that are beginning to emerge above the noise floor"
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2, the main motivation presented as result
- **Headline:** yes
- **Evidence offered in the paper:** bench measurements only
- **Depends on:** A-01, C-02, D-05
- **Supplementary material:** not needed
- **Checklist items:** P-5

### F-03
- **Text (verbatim):** "New warm electronics currently in development at SLAC National Accelerator Laboratory will provide matched fully differential circuits and higher bandwidth, reducing RF susceptibility and aliased noise contributions."
- **Location:** Abstract
- **Type:** model
- **Tier:** 2, a plan and forecast
- **Headline:** no
- **Evidence offered in the paper:** none
- **Supplementary material:** not needed
- **Checklist items:** P-5

### F-04
- **Text (verbatim):** "On-sky demonstration of this technology will establish a new low-noise, high-bandwidth TDM architecture for future CMB observatories."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2, an outlook
- **Headline:** no
- **Evidence offered in the paper:** none
- **Supplementary material:** not needed
- **Checklist items:** P-11

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "This work presents the current performance…" | F-01 |
| Abstract 2: "BA4-90/150, scheduled for deployment…" | A-06 (technology); deployment plan and detector design are statements of plan, not claims of this work |
| Abstract 3: "This new TDM system mitigates…" | F-02, A-01 |
| Abstract 4: "Improvements include…" | B-01, B-05, B-03, C-03, D-05 |
| Abstract 5: "Measurements made through legacy…" | F-01 |
| Abstract 6: "New warm electronics…" | F-03 |
| Abstract 7: "On-sky demonstration…" | F-04 |
| Sec. 3, 1: "This work presents the current performance…" | F-01 |
| Sec. 3, 2: "This system implements architectural changes…" | F-02 |
| Sec. 3, 3: "We measure a 10% reduction…" | C-02, C-03, C-04 |
| Sec. 3, 4: "We find a crosstalk percent amplitude…" | D-05 |
| Sec. 3, 5: "Finally, we demonstrate the first operation…" | E-04 |
| Sec. 3, 6: "The upgraded warm electronics are planned…" | F-03 |
| Sec. 3, 7: "Demonstration of this system…" | F-04 |

## Reading list for Phase 4

References 4 (sole crosstalk benchmark), 10 (bears on E-04), 3, 9, 11 and 5; references 6–8 for A-06.
