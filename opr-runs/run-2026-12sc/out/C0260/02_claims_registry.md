# Phase 2: Claims registry

## Group A: Design model and feasible region

### A-01
- **Text (verbatim):** "we introduced a constraint-traceable design workflow in which body radius and neck-length fraction were scanned under fixed outer-envelope volume and geometry-based mass limits."
- **Location:** Abstract; Sec. 2.2; Fig. 1b
- **Type:** method
- **Tier:** 1, a two-parameter constrained scan
- **Headline:** yes
- **Evidence offered in the paper:** Eqs. 1–11, Fig. 1b
- **Supplementary material:** not needed
- **Checklist items:** P-7

### A-02
- **Text (verbatim):** "The temperature-integrated G10 conductivity was calculated from the NIST G-10 CR warp-direction fit"
- **Location:** Sec. 2.3, Eq. 5
- **Type:** quantity
- **Tier:** 1, a tabulated material property
- **Headline:** no
- **Evidence offered in the paper:** Eq. 5 (Kint = 139.08 W/m)
- **Supplementary material:** not needed
- **Checklist items:** P-8

### A-03
- **Text (verbatim):** "The common scale factor was calibrated using only the first 40 h of the weighing record, yielding ϵside ≈ 0.008 and ϵbottom ≈ 0.021."
- **Location:** Sec. 2.3
- **Type:** quantity
- **Tier:** 1, a one-parameter fit
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12

### A-04
- **Text (verbatim):** "At that radius, the 3.85 kg mass-proxy boundary intersected at r = 0.361."
- **Location:** Sec. 3.1; Fig. 1b
- **Type:** model
- **Tier:** 1, a geometric calculation
- **Headline:** no
- **Evidence offered in the paper:** Eqs. 1–4, Fig. 1b
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-8

### A-05
- **Text (verbatim):** "The longest-duration feasible grid point lay adjacent to the 3.85 kg and 550 mm constraint intersection"
- **Location:** Abstract; Sec. 3.1
- **Type:** model
- **Tier:** 1, a constrained optimum on a grid
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1b
- **Depends on:** A-04
- **Supplementary material:** not needed
- **Checklist items:** P-12

### A-06
- **Text (verbatim):** "The two constraint limits originate from instrument-level requirements of the target compact HTS-SQUID magnetometer platform."
- **Location:** Sec. 2.2
- **Type:** method
- **Tier:** 1, a design input
- **Headline:** no
- **Evidence offered in the paper:** qualitative reasons (patient bed, one-person handling)
- **Supplementary material:** not needed
- **Checklist items:** P-7

### A-07
- **Text (verbatim):** "Both permitted length and geometry-based mass are nearly fully used, and the exact intersection contains no fabrication or assembly reserve."
- **Location:** Sec. 3.1
- **Type:** interpretation
- **Tier:** 1, follows from the definition of the point
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b
- **Depends on:** A-05
- **Supplementary material:** not needed

## Group B: Hold time and thermal validation

### B-01
- **Text (verbatim):** "A reference Dewar was experimentally monitored for 137.3 h, consuming 1.22 L liquid-nitrogen of its initial inventory."
- **Location:** Abstract; Sec. 2.4; Fig. 2a
- **Type:** observation
- **Tier:** 1, a weighing record
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2a
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-10

### B-02
- **Text (verbatim):** "A thermal model calibrated over the first 40 h reproduced the remaining 97.3 h."
- **Location:** Abstract; Sec. 3.2; Fig. 2a
- **Type:** model
- **Tier:** 2, a holdout validation
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2a, RMSE 0.014 kg
- **Depends on:** A-03, B-01
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-13

### B-03
- **Text (verbatim):** "The measured average effective heat load over the observed interval was 0.397 W, compared with 0.385 W from the model."
- **Location:** Sec. 3.2
- **Type:** quantity
- **Tier:** 1, arithmetic on the record
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-8

### B-04
- **Text (verbatim):** "predicting 224 h hold time from a body-only initial fill to a residual liquid depth of 10 mm."
- **Location:** Abstract; Secs. 3.1, 3.2; Fig. 2a
- **Type:** quantity
- **Tier:** 2, an extrapolation 63 % beyond the measured interval
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2a, Eq. 11
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-12, P-13

### B-05
- **Text (verbatim):** "The model-assigned total heat load decreased from 0.584 W initially to 0.254 W at 137 h and 0.164 W at the extrapolated endpoint (Fig. 2b)."
- **Location:** Sec. 3.2
- **Type:** model
- **Tier:** 1, model output
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b
- **Supplementary material:** not needed

### B-06
- **Text (verbatim):** "In the model, the decline follows both the increasing dry-wall conduction length and the shrinking liquid-cooled sidewall area."
- **Location:** Sec. 3.2
- **Type:** model
- **Tier:** 1, description of the equations
- **Headline:** no
- **Evidence offered in the paper:** Eqs. 6–8
- **Supplementary material:** not needed

### B-07
- **Text (verbatim):** "Its agreement with the long-duration inventory measurement shows that the overall thermal behavior can be represented with sufficient fidelity to compare candidate geometries and project the usable cryogenic duration beyond the measurement window."
- **Location:** Sec. 4
- **Type:** interpretation
- **Tier:** 2, extends one vessel to other geometries and longer times
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-10, P-12

## Group C: Josephson junction

### C-01
- **Text (verbatim):** "showed a superconducting transition and Fraunhofer-like junction response"
- **Location:** Abstract; Sec. 3.3; Fig. 3
- **Type:** observation
- **Tier:** 1, standard grain-boundary junction behaviour
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3
- **References cited for it:** [23]
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-10

### C-02
- **Text (verbatim):** "provide complementary evidence that the junction retains Josephson weak-link operation under liquid-nitrogen conditions."
- **Location:** Sec. 3.3
- **Type:** interpretation
- **Tier:** 1, expected for YBCO junctions
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-8

### C-03
- **Text (verbatim):** "The selected 81–87 K interval was described by the conditional Ambegaokar–Halperin model, yielding neff = 2.03."
- **Location:** Sec. 3.3; Fig. 3a
- **Type:** quantity
- **Tier:** 1, a model fit
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a
- **References cited for it:** [23]
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-16

### C-04
- **Text (verbatim):** "The offset-corrected differential-resistance map displayed a central maximum critical current of 222.50 µA and two resolved side lobes"
- **Location:** Sec. 3.3; Fig. 3b
- **Type:** quantity
- **Tier:** 1, a transport reading
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b
- **References cited for it:** [24], [25]
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-8

### C-05
- **Text (verbatim):** "exhibited a finite-width superconducting transition, with T10 = 85.746 K, T50 = 88.240 K, and T90 = 89.001 K"
- **Location:** Sec. 3.3; Fig. 3a
- **Type:** quantity
- **Tier:** 1, read from R(T)
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a
- **Supplementary material:** not needed
- **Checklist items:** P-6

## Group D: SQUID modulation and noise

### D-01
- **Text (verbatim):** "a maximum voltage-modulation depth of 36.2 µV"
- **Location:** Abstract; Sec. 3.4; Fig. 4a
- **Type:** quantity
- **Tier:** 1, ordinary value
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4a
- **Supplementary material:** not needed
- **Checklist items:** P-10

### D-02
- **Text (verbatim):** "Periodic voltage–flux modulation at 77 K was resolved throughout the tested bias-current range from 40 to 70 µA"
- **Location:** Sec. 3.4; Fig. 4a
- **Type:** observation
- **Tier:** 1, standard SQUID behaviour
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a
- **Supplementary material:** not needed

### D-03
- **Text (verbatim):** "a median noise level of 41.5 fT Hz−1/2 from 100 to 1000 Hz."
- **Location:** Abstract; Sec. 3.4; Fig. 4b
- **Type:** quantity
- **Tier:** 2, a device performance figure near good published values
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4b
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-6, P-9, P-14, P-15

### D-04
- **Text (verbatim):** "This performance lies within the state-of-the-art range reported for HTS SQUID magnetometers operated at liquid-nitrogen temperature [27–32]."
- **Location:** Sec. 3.4
- **Type:** comparison
- **Tier:** 1, a broad comparison
- **Headline:** no
- **Evidence offered in the paper:** citations
- **References cited for it:** [27]–[32]
- **Depends on:** D-03
- **Supplementary material:** not needed

### D-05
- **Text (verbatim):** "this low-noise behavior is retained when the SQUID is operated in the developed nonmagnetic G10 Dewar"
- **Location:** Sec. 3.4
- **Type:** comparison
- **Tier:** 2, a claim of no degradation
- **Headline:** no
- **Evidence offered in the paper:** asserted; one spectrum, no comparison
- **Depends on:** D-03
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-9

## Group E: Conclusions and significance

### E-01
- **Text (verbatim):** "These results establish a reproducible method for selecting Dewar geometry under coupled constraints"
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2, claims a method others can repeat
- **Headline:** yes
- **Evidence offered in the paper:** Secs. 2–3
- **Depends on:** A-01, A-04
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-7

### E-02
- **Text (verbatim):** "demonstrate compatibility with long-endurance and low-noise HTS-SQUID magnetometer systems."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2, a system-level claim
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2 and 4
- **Depends on:** B-01, D-03, D-05
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-7

### E-03
- **Text (verbatim):** "indicates that the lightweight nonmagnetic G10 architecture introduces no evident system-level penalty to the HTS-SQUID measurement chain."
- **Location:** Sec. 4
- **Type:** interpretation
- **Tier:** 2, a null claim needing a comparison
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b
- **Depends on:** D-05
- **Supplementary material:** not needed
- **Checklist items:** P-4

### E-04
- **Text (verbatim):** "the approach provides a transferable framework for designing cryogenic enclosures in compact HTS magnetometers"
- **Location:** Sec. 4
- **Type:** significance
- **Tier:** 2, a claim of generality
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-10

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Compact high-temperature…" (motivation) | E-02 |
| Abstract 2: "Here we introduced…" | A-01 |
| Abstract 3: "The longest-duration feasible…" | A-05, B-04 |
| Abstract 4: "A reference Dewar…" | B-01 |
| Abstract 5: "A thermal model calibrated…" | B-02 |
| Abstract 6: "Device measurements…" | C-01, C-02, D-01, D-03 |
| Abstract 7: "These results establish…" | E-01, E-02 |
| Discussion 1: constraint-based view | A-05, A-07, E-01 |
| Discussion 2: "The thermal model is useful…" | B-07 |
| Discussion 3: "A practical SQUID Dewar…" | D-05, E-03, E-04 |

## Reading list for Phase 4

References 26, 19, 23, 27–32.
