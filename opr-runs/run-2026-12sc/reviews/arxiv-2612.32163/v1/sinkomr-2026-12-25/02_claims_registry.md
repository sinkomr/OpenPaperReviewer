# Phase 2: Claims registry

## Group A: Framing and design principle

### A-01
- **Text (verbatim):** "Conventional computers dissipate the energy supplied for logic operations due to the nonadiabatic switching of transistors."
- **Location:** Abstract, p. 1
- **Type:** citation
- **Tier:** 1, textbook background
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed

### A-02
- **Text (verbatim):** "conventional reversible circuit design incurs substantial spatiotemporal overhead associated with preserving and restoring garbage data"
- **Location:** Abstract; p. 2
- **Type:** interpretation
- **Tier:** 1, follows from the construction of the schemes named
- **Headline:** no
- **Evidence offered in the paper:** description of Bennett clocking and garbage-less conservative logic (p. 2)
- **References cited for it:** [5], [8], [9]
- **Supplementary material:** not needed
- **Checklist items:** P-6

### A-03
- **Text (verbatim):** "the energy dissipation is only ~8 × 10−23 J for a typical parameter set21 of Ic = 50 μA, τ ~ 0.2 ps, and fop = 1 GHz"
- **Location:** Introduction, p. 1
- **Type:** quantity
- **Tier:** 1, order-of-magnitude estimate
- **Headline:** no
- **Evidence offered in the paper:** formula 2 Ebit x 2 tau x fop
- **References cited for it:** [19], [20], [21]
- **Supplementary material:** not needed
- **Checklist items:** P-8

### A-04
- **Text (verbatim):** "the energy dissipation for data erasure (= kBTln2) is much lower than that for nonadiabatic switching (≫ kBT)"
- **Location:** p. 2
- **Type:** model
- **Tier:** 1, established thermodynamics plus published simulations
- **Headline:** no
- **Evidence offered in the paper:** Landauer bound; refs on AQFP simulations
- **References cited for it:** [27], [28]
- **Supplementary material:** not needed
- **Checklist items:** P-8

### A-05
- **Text (verbatim):** "it is beneficial to (i) avoid nonadiabatic switching using reversible logic gates and (ii) erase garbage data immediately, rather than restoring them with additional processing"
- **Location:** p. 3
- **Type:** interpretation
- **Tier:** 2, design principle within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** argument from per-AQFP dissipation at finite frequency; Fig. 3b
- **References cited for it:** [34]
- **Depends on:** A-04
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-6

### A-06
- **Text (verbatim):** "Here we report quasi-reversible circuit design as a practical approach to balancing energy efficiency and hardware complexity."
- **Location:** Abstract; p. 3
- **Type:** significance
- **Tier:** 2, design-method claim within established reversible computing
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1, 3; argument that restoring garbage costs hardware
- **References cited for it:** [29], [30], [31]
- **Depends on:** A-05
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-6, P-11

## Group B: Quasi-reversible logic gates

### B-01
- **Text (verbatim):** "the RQFP gate is logically reversible. ... the RQFP gate can operate in a timereversible manner and is thus physically reversible."
- **Location:** pp. 3-4, Fig. 2a
- **Type:** model
- **Tier:** 2, established in earlier work by the group
- **Headline:** no
- **Evidence offered in the paper:** logic functions; circuit symmetry; refs
- **References cited for it:** [26], [27]
- **Supplementary material:** not needed
- **Checklist items:** P-8

### B-02
- **Text (verbatim):** "the energy dissipation was estimated to be 1.93 × 10−21 J ≈ 33kBT at 1 GHz by numerical simulations"
- **Location:** p. 4
- **Type:** model
- **Tier:** 2, simulated value
- **Headline:** no
- **Evidence offered in the paper:** value stated; no figure, conditions or method for this gate
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-8

### B-03
- **Text (verbatim):** "various parameters, such as LIc products and input signal amplitudes, affect the energy dissipation of AQFPs37, which caused the discrepancy between the analytical estimation and simulation results"
- **Location:** p. 4
- **Type:** interpretation
- **Tier:** 1, explanation of a factor of three
- **Headline:** no
- **Evidence offered in the paper:** asserted; ref 37
- **References cited for it:** [37]
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-8

### B-04
- **Text (verbatim):** "the minimum energy dissipation is given by the energy costs for erasing x and z (= 2kBTln2)"
- **Location:** p. 5
- **Type:** model
- **Tier:** 2, thermodynamic floor of a specific circuit
- **Headline:** no
- **Evidence offered in the paper:** argument; caveat on weak coupling
- **References cited for it:** [28]
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12

### B-05
- **Text (verbatim):** "the energy dissipation is much less than that of irreversible logic gates (typically, > 100kBT)23,33, and no additional hardware or clocking schemes, such as Bennett clocking and conservative logic, are required"
- **Location:** p. 5
- **Type:** comparison
- **Tier:** 2, comparison with published values
- **Headline:** no
- **Evidence offered in the paper:** B-02 for RQFP energy; refs 23, 33
- **References cited for it:** [23], [33]
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-3

### B-06
- **Text (verbatim):** "demonstrating the correct logic operations of all circuits"
- **Location:** p. 5, Fig. 2h
- **Type:** observation
- **Tier:** 2, first-hand measurement of a new circuit variant
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2h
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-9

### B-07
- **Text (verbatim):** "The measured operating margins of Ix1 and Ix2 were 4.4 dB and 4.6 dB, respectively, for the RQFP gate; 4.9 dB and 4.7 dB, respectively, for the qr-MAJ gate"
- **Location:** p. 5
- **Type:** quantity
- **Tier:** 1, routine circuit metric
- **Headline:** no
- **Evidence offered in the paper:** values stated; no margin data
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-5, P-10

### B-08
- **Text (verbatim):** "RQFPbased logic gates operate with reasonably wide operating margins and can thus be used as building blocks for designing quasi-reversible circuits"
- **Location:** p. 5
- **Type:** interpretation
- **Tier:** 1, follows from circuits built
- **Headline:** no
- **Evidence offered in the paper:** Figs. 2-4
- **Depends on:** B-06, B-07
- **Supplementary material:** not needed
- **Checklist items:** P-6

## Group C: 8-bit adder: measurement and simulated energy

### C-01
- **Text (verbatim):** "The quasi-reversible RCA chip operated correctly for the ten input vectors40 with sufficiently wide operating margins of 5.8 dB and 4.9 dB for Ix1 and Ix2"
- **Location:** pp. 6-7, Fig. 3d; Abstract
- **Type:** observation
- **Tier:** 2, measurement of a new circuit of moderate size
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3d
- **References cited for it:** [40]
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-5, P-9, P-10

### C-02
- **Text (verbatim):** "the ideal minimum energy dissipation of the 8-bit quasi-reversible RCA is given by 16kBTln2"
- **Location:** p. 5
- **Type:** model
- **Tier:** 1, count of erased bits times kBT ln2
- **Headline:** no
- **Evidence offered in the paper:** two erased outputs per qr-FA, Fig. 3a
- **References cited for it:** [28]
- **Depends on:** A-04
- **Supplementary material:** not needed
- **Checklist items:** P-8

### C-03
- **Text (verbatim):** "The energy dissipation of the quasi-reversible design decreases almost linearly with decreasing frequency, whereas that of the irreversible design saturates at ~2 × 10−19 J due to nonadiabatic switching."
- **Location:** p. 5, Fig. 3b
- **Type:** model
- **Tier:** 2, simulation result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b
- **Supplementary material:** not needed
- **Checklist items:** P-8

### C-04
- **Text (verbatim):** "all AQFPs, except for data erasing ones, in the quasi-reversible design operate adiabatically"
- **Location:** p. 5
- **Type:** interpretation
- **Tier:** 2, mechanistic reading of a simulation
- **Headline:** no
- **Evidence offered in the paper:** near-linear frequency dependence in Fig. 3b
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-8

### C-05
- **Text (verbatim):** "The energy dissipation of the quasireversible design is 9.21 × 10−20 J per cycle at 1 GHz, which is 26% of that of the irreversible design."
- **Location:** p. 5, Fig. 3b
- **Type:** quantity
- **Tier:** 2, simulated comparison against the authors' own baseline
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b; simulation description
- **References cited for it:** [33], [40]
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-3, P-11

### C-06
- **Text (verbatim):** "Numerical simulations indicate that the energy dissipation of the quasi-reversible adder can be reduced to 12% of that of a conventional adder at 1 GHz by adopting high-quality Josephson junctions."
- **Location:** Abstract; p. 6; Conclusions
- **Type:** comparison
- **Tier:** 2, simulated, hypothetical process
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3b; p. 6; Methods
- **References cited for it:** [43]
- **Depends on:** C-05, C-10
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-11, P-12

### C-07
- **Text (verbatim):** "the energy dissipation of the quasi-reversible design decreases significantly with increasing βc value from ~190 to ~890"
- **Location:** p. 6, Fig. 3b
- **Type:** model
- **Tier:** 2, simulation result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b
- **Supplementary material:** not needed
- **Checklist items:** P-8

### C-08
- **Text (verbatim):** "the energy dissipation per junction at 1 GHz is 1.03 × 10−22 J (≈ 1.8kBT) and 4.92 × 10−23 J (≈ 0.85kBT) for βc of ~190 and ~890"
- **Location:** p. 6
- **Type:** quantity
- **Tier:** 1, arithmetic on simulated totals
- **Headline:** no
- **Evidence offered in the paper:** totals and 896 junctions
- **Depends on:** C-05
- **Supplementary material:** not needed
- **Checklist items:** P-8

### C-09
- **Text (verbatim):** "Noguchi et al. have reported43 15 kA/cm2 Nb junctions with a quality factor of Rsg/Rn > 15"
- **Location:** p. 5
- **Type:** citation
- **Tier:** 2, sole basis of the beta_c ~890 case
- **Headline:** no
- **Evidence offered in the paper:** citation only
- **References cited for it:** [43]
- **Supplementary material:** not needed
- **Checklist items:** P-8

### C-10
- **Text (verbatim):** "These parameter sets result in βc ≈ 194, τ ≈ 0.21 ps, and fmax ≈ 12 GHz for the HSTP; βc ≈ 889, τ ≈ 0.081 ps, and fmax ≈ 6.9 GHz for the 15-kA/cm2 process."
- **Location:** Methods, p. 8
- **Type:** quantity
- **Tier:** 1, formula evaluation
- **Headline:** no
- **Evidence offered in the paper:** formulas and inputs given
- **References cited for it:** [20], [37], [49]
- **Supplementary material:** not needed
- **Checklist items:** P-8

### C-11
- **Text (verbatim):** "the mean energy dissipation for adiabatic and nonadiabatic switching does not change with thermal noise"
- **Location:** p. 5
- **Type:** citation
- **Tier:** 2, justifies simulating at 0 K
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [21]
- **Supplementary material:** not needed
- **Checklist items:** P-12

### C-12
- **Text (verbatim):** "most of the work performed by power supplies on the quasi-reversible RCA is returned to the power supplies, whereas all work performed by power supplies is dissipated in conventional single-flux-quantum logic families"
- **Location:** pp. 6-7
- **Type:** interpretation
- **Tier:** 1, textbook property of adiabatic versus DC-biased pulse logic
- **Headline:** no
- **Evidence offered in the paper:** energy per junction well below IcPhi0
- **References cited for it:** [44], [45]
- **Depends on:** C-08
- **Supplementary material:** not needed
- **Checklist items:** P-6

### C-13
- **Text (verbatim):** "The energy benefits of quasi-reversible design increase with lowering operating frequency because the energy costs for nonadiabatic switching are dominant at low frequencies in irreversible circuits."
- **Location:** p. 6, Fig. 3b
- **Type:** interpretation
- **Tier:** 1, read directly from the plot
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-8

## Group D: Microprocessor

### D-01
- **Text (verbatim):** "We demonstrate ... a 1-bit quasi-reversible microprocessor using the adiabatic quantum-flux-parametron"
- **Location:** Abstract; pp. 7-8; Conclusions
- **Type:** observation
- **Tier:** 2, first demonstration of this design style in a processor
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4; Extended Data Tables 1, 2
- **References cited for it:** [46], [47]
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-13, P-15

### D-02
- **Text (verbatim):** "The microprocessor correctly executed the supplied instruction sequence with reasonably wide operating margins of 6.9 dB and 6.4 dB for Ix1 and Ix2"
- **Location:** p. 8, Fig. 4c; Extended Data Table 1
- **Type:** observation
- **Tier:** 2, measurement on a 1722-junction circuit
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c against Extended Data Table 1
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-9, P-10

### D-03
- **Text (verbatim):** "Registers r5 through r7 are initially set to 001 at stage I and are sorted in the following stages, finally being set to 100."
- **Location:** Fig. 4 caption; p. 8
- **Type:** observation
- **Tier:** 1, readout of the same run
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c stages I and X
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-4

### D-04
- **Text (verbatim):** "The microprocessor erases 90 bits of garbage data per excitation cycle, resulting in the ideal minimum energy dissipation of 90kBTln2 ≈ 3.6 × 10−21 J per cycle at 4.2 K in the quasi-static limit."
- **Location:** p. 8
- **Type:** quantity
- **Tier:** 2, derived from a design not fully listed
- **Headline:** no
- **Evidence offered in the paper:** count stated; product recomputes
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12

### D-05
- **Text (verbatim):** "we adopted a one-instruction-set Turing-complete architecture based on the “subtract and branch if negative” (SUBNEG) instruction"
- **Location:** p. 7
- **Type:** method
- **Tier:** 1, standard architecture choice
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a; Extended Data Tables
- **References cited for it:** [46], [47]
- **Supplementary material:** not needed
- **Checklist items:** P-15

## Group E: Conclusions and implications

### E-01
- **Text (verbatim):** "In this design, reversible logic gates are used as building blocks to avoid large energy dissipation due to nonadiabatic switching, whereas garbage data are deliberately erased to reduce hardware complexity."
- **Location:** Abstract
- **Type:** method
- **Tier:** 2, design statement backed by simulation
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3b
- **References cited for it:** [27]
- **Depends on:** B-01, C-03
- **Supplementary material:** not needed
- **Checklist items:** P-6

### E-02
- **Text (verbatim):** "We reported quasi-reversible circuit design as a scalable approach towards large-scale AQFP-based reversible computing."
- **Location:** Conclusions, p. 8
- **Type:** significance
- **Tier:** 2, extrapolation from two small circuits
- **Headline:** yes
- **Evidence offered in the paper:** 8-bit adder, 1-bit processor
- **Depends on:** C-01, D-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-10, P-12, P-13

### E-03
- **Text (verbatim):** "These results indicate the feasibility of ultralow-power quasi-reversible computing systems."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2, system-level implication
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2-4
- **Depends on:** C-06, D-01
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-14

### E-04
- **Text (verbatim):** "deliberately allowing information erasure, rather than pursuing complete reversibility, can be an effective strategy for realizing energyefficient computing systems at finite operating frequencies"
- **Location:** Conclusions, p. 8
- **Type:** interpretation
- **Tier:** 2, hedged general conclusion
- **Headline:** no
- **Evidence offered in the paper:** A-05, C-05
- **References cited for it:** [34]
- **Depends on:** A-05
- **Supplementary material:** not needed
- **Checklist items:** P-6

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Conventional computers dissipate…" | A-01 |
| Abstract 2: "Reversible computing offers…" | A-02 (definition; no separate assertion) |
| Abstract 3: "However, conventional reversible…" | A-02 |
| Abstract 4: "Here we report…" | A-06 |
| Abstract 5: "In this design…" | E-01 |
| Abstract 6: "We demonstrate…" | C-01, D-01 |
| Abstract 7: "Numerical simulations indicate…" | C-06 |
| Abstract 8: "These results indicate…" | E-03 |
| Conclusions 1: "We reported quasi-reversible…" | E-02 |
| Conclusions 2: "Unlike conventional…" | E-01 |
| Conclusions 3: "We developed quasi-reversible logic gates…" | B-06, C-01 |
| Conclusions 4: "Numerical simulations indicate…" | C-06, C-08 |
| Conclusions 5: "Furthermore, we experimentally verified…" | D-01, D-02 |
| Conclusions 6: "These results suggest…" | E-04 |

## Reading list

Refs 21, 27, 28, 40, 43 (high priority); also 23, 32, 33, 34 where claims rest on them, and the uncited MANA paper.

