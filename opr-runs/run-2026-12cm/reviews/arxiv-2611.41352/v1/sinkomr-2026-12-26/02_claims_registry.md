# Phase 2: Claims registry

## Group A: Framework and assumptions

### A-01
- **Text (verbatim):** "Here, a Sequential Precision Quantization Reliability criterion is extended to arbitrarily partitioned, subarray-resolved topologies."
- **Location:** Abstract
- **Type:** method
- **Tier:** 2, extension of an existing framework
- **Headline:** yes
- **Evidence offered in the paper:** Sec. III, Eqs. 1-6, SM
- **References cited for it:** [13]
- **Supplementary material:** partly needed, available
- **Checklist items:** P-2

### A-02
- **Text (verbatim):** "The SPQR criterion (Φ) indicates a confidence level (percent probability) that a QHARS has not experienced quantization breakdown."
- **Location:** Sec. III, p. 4
- **Type:** interpretation
- **Tier:** 3, a statistical substitute for element testing
- **Headline:** yes
- **Evidence offered in the paper:** Eqs. 1-2
- **Depends on:** A-01
- **Supplementary material:** partly needed, available
- **Checklist items:** P-3, P-11

### A-03
- **Text (verbatim):** "By mapping resistance deviations to non-uniform observation windows, two-terminal boundary verification is enabled."
- **Location:** Abstract
- **Type:** method
- **Tier:** 3, replaces per-element verification
- **Headline:** yes
- **Evidence offered in the paper:** Secs. III, IV
- **Depends on:** A-02
- **Supplementary material:** partly needed, available
- **Checklist items:** P-3, P-9

### A-04
- **Text (verbatim):** "a Laplace distribution is assumed for the defect scalars ... a conservative upper bound for 𝑃(𝐴)."
- **Location:** Sec. III p. 5; SM p. 23
- **Type:** model
- **Tier:** 1, a modelling choice
- **Headline:** no
- **Evidence offered in the paper:** SM argument on tails
- **Supplementary material:** fully needed for the bound, available
- **Checklist items:** P-11

### A-05
- **Text (verbatim):** "a microscopic breakdown parameter ... represents the longitudinal resistivity exhibited by an element that has experienced a phase transition out of the quantum Hall effect and has been reported as about 1 Ω"
- **Location:** Sec. III, p. 5
- **Type:** citation
- **Tier:** 1, an imported value
- **Headline:** no
- **Evidence offered in the paper:** citations
- **References cited for it:** [2], [26], [27], [28]
- **Supplementary material:** not needed
- **Checklist items:** P-12

### A-06
- **Text (verbatim):** "This allows the value of 1 ohm to be a conservative representation of the loss of quantization"
- **Location:** SM p. 26
- **Type:** interpretation
- **Tier:** 2, sets every reported probability
- **Headline:** no
- **Evidence offered in the paper:** argument on abruptness of breakdown
- **Depends on:** A-05
- **Supplementary material:** fully needed, available
- **Checklist items:** P-12

### A-07
- **Text (verbatim):** "Φ ≈ 1 − (1/√det(S^T S)) ε1ε2ε3/µn^3 = 1 − (1/2) ε1ε2ε3/µn^3"
- **Location:** Eq. 3
- **Type:** model
- **Tier:** 1, geometry
- **Headline:** no
- **Evidence offered in the paper:** derivation, SM
- **Depends on:** A-01
- **Supplementary material:** partly needed, available
- **Checklist items:** P-2

### A-08
- **Text (verbatim):** "Additionally, for the convenient case where all observations windows are equal, Eq. 5 may be reduced to:"
- **Location:** Eq. 6
- **Type:** model
- **Tier:** 1, integration
- **Headline:** no
- **Evidence offered in the paper:** Eq. 5, SM S9-S10
- **Depends on:** A-01
- **Supplementary material:** partly needed, available
- **Checklist items:** P-2

### A-09
- **Text (verbatim):** "The ratio between Eq. 3 and 4 is thus hypothesized to favor Y-Δ cases by a few orders of magnitude in P(A)."
- **Location:** Sec. III.B, p. 9
- **Type:** interpretation
- **Tier:** 2, comparative performance
- **Headline:** no
- **Evidence offered in the paper:** Eqs. 3-4
- **Depends on:** A-07
- **Supplementary material:** not needed
- **Checklist items:** P-4

### A-10
- **Text (verbatim):** "the element-by-element process of verification, which involves confirming the longitudinal resistance of the element (ρxx), becomes infeasible owing to the number of electrical leads required [7]."
- **Location:** Sec. I, p. 2
- **Type:** citation
- **Tier:** 1, motivation
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [7]
- **Supplementary material:** not needed

## Group B: Devices and measurements

### B-01
- **Text (verbatim):** "two EG-based QHARS devices were fabricated and measured"
- **Location:** Sec. IV, p. 10
- **Type:** observation
- **Tier:** 1, established fabrication
- **Headline:** no
- **Evidence offered in the paper:** Figs. 2-4, Sec. II.B
- **References cited for it:** [16], [17], [20]-[22]
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-9

### B-02
- **Text (verbatim):** "a dual source bridge (DSB), or Wheatstone-style bridge, is used at and above MΩ levels, and it can achieve noise levels slightly under 100 nΩ/Ω"
- **Location:** Sec. II.B, p. 4
- **Type:** citation
- **Tier:** 2, sets the ideal-floor projections
- **Headline:** no
- **Evidence offered in the paper:** citations
- **References cited for it:** [23]-[25]
- **Supplementary material:** not needed
- **Checklist items:** P-10

### B-03
- **Text (verbatim):** "yielding a measurement standard deviation of 3564.122 μΩ/Ω ... yielding a combined measurement standard deviation of 8290.45817 μΩ/Ω"
- **Location:** Fig. 3 caption
- **Type:** quantity
- **Tier:** 1, routine SMU data
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-6, P-7

### B-04
- **Text (verbatim):** "The relative standard deviations of the time-series measurements for the 40-element, 78-element, and 79-element Y-Δ configuration are about 30.5 μΩ/Ω, 1.257 μΩ/Ω, and 10.7 μΩ/Ω, respectively"
- **Location:** Sec. IV.B, p. 13
- **Type:** quantity
- **Tier:** 1, direct statistics
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-6

### B-05
- **Text (verbatim):** "Ultimately, the SPQR criterion gives weight to the deviation of the measurements (𝜖) as opposed to offsets that may be common to all data (and thus accountable in an uncertainty budget)."
- **Location:** SM p. 26
- **Type:** method
- **Tier:** 2, decides what counts as a detected fault
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** B-04
- **Supplementary material:** fully needed, available
- **Checklist items:** P-7, P-8

## Group C: Criterion evaluated on measured data

### C-01
- **Text (verbatim):** "coarse source-measure unit characterization saturates at the uninformative limit (Φ → 0.0 %)"
- **Location:** Sec. V (also IV.A)
- **Type:** quantity
- **Tier:** 1, follows from kΩ windows
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3, Eq. 5
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-2

### C-02
- **Text (verbatim):** "the exact integration of Eq. 5 yields P(A)sub = 0.5408, (Φsub = 45.92 %)"
- **Location:** Sec. IV.B, p. 15
- **Type:** quantity
- **Tier:** 1, integration
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a-b, SM S9
- **Depends on:** B-04, A-08
- **Supplementary material:** partly needed, available
- **Checklist items:** P-2

### C-03
- **Text (verbatim):** "The exact integration is shown in the Supplemental Material and yields ΦY-Δ = 0.927."
- **Location:** Sec. IV.B, p. 15
- **Type:** quantity
- **Tier:** 2, the main experimental result
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4, SM p. 31
- **Depends on:** B-04, A-02, A-05
- **Supplementary material:** partly needed, available
- **Checklist items:** P-3, P-11, P-12

### C-04
- **Text (verbatim):** "scaling the exact integral by the determinant ratio ... suppresses 𝑃(𝐴)Y-Δ by nearly three orders of magnitude to 7.11 × 10−4 (ΦY-Δ = 99.929 %)"
- **Location:** SM p. 31
- **Type:** model
- **Tier:** 2, a large claimed gain
- **Headline:** no
- **Evidence offered in the paper:** determinant ratio
- **Depends on:** C-02
- **Supplementary material:** fully needed, available
- **Checklist items:** P-2

### C-05
- **Text (verbatim):** "at ideal bridge noise floors ... Eq. 4 predicts P(A)Y-Δ = 7.05 × 10−8 (ΦY-Δ = 0.99999993, surpassing the proposed metrological 5σ threshold)."
- **Location:** Sec. IV.B, p. 15
- **Type:** model
- **Tier:** 2, projection
- **Headline:** no
- **Evidence offered in the paper:** Eq. 4
- **Depends on:** A-07, A-05, B-02
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-12

### C-06
- **Text (verbatim):** "precision dual source bridge measurements incorporating Y-Δ (star-mesh) configurations amplify internal shunt defect sensitivities"
- **Location:** Sec. V
- **Type:** model
- **Tier:** 1, circuit analysis
- **Headline:** no
- **Evidence offered in the paper:** SM p. 30 derivatives
- **Supplementary material:** partly needed, available
- **Checklist items:** P-2

## Group D: Proposed designs

### D-01
- **Text (verbatim):** "The designs were modeled in LTspice to verify the expected quantized resistances"
- **Location:** Sec. II.A, p. 3
- **Type:** method
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **References cited for it:** [18], [19]
- **Supplementary material:** not needed

### D-02
- **Text (verbatim):** "𝑃(𝐴)sub,4 = ... ≈ 7.6765 × 10−11 ."
- **Location:** SM p. 33 (with the other in-text P(A) values, pp. 33-38)
- **Type:** quantity
- **Tier:** 1, arithmetic
- **Headline:** no
- **Evidence offered in the paper:** SM formulas
- **Depends on:** A-07
- **Supplementary material:** fully needed, available
- **Checklist items:** P-2

### D-03
- **Text (verbatim):** "In the first five-partition architecture (Fig. 1 (c)), even though a 2.85× improvement is predicted for star-mesh over subarray-only measurements, all SPQR criteria are predicted to exceed the 5σ proposed confidence level"
- **Location:** Sec. IV.C, p. 16
- **Type:** model
- **Tier:** 2, projection
- **Headline:** no
- **Evidence offered in the paper:** SM pp. 35-37, Table S1
- **Depends on:** A-05, B-02
- **Supplementary material:** fully needed, available
- **Checklist items:** P-2, P-10

### D-04
- **Text (verbatim):** "In the second five-partition topology (Fig. 1 (d)), similar heightened levels of SPQR criterion are attainable merely by measuring a high number of partitions."
- **Location:** Sec. IV.C, p. 16
- **Type:** model
- **Tier:** 2, projection
- **Headline:** no
- **Evidence offered in the paper:** SM pp. 37-39, Table S1
- **Depends on:** A-05
- **Supplementary material:** fully needed, available
- **Checklist items:** P-2

### D-05
- **Text (verbatim):** "single-chip devices can simultaneously deliver decadic resistance outputs spanning up to six orders of magnitude while exceeding the proposed 5σ metrological reliability threshold."
- **Location:** Sec. V
- **Type:** model
- **Tier:** 2, design projection
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1b-d, SM pp. 32-39
- **Depends on:** A-06, B-02, D-03
- **Supplementary material:** fully needed, available
- **Checklist items:** P-2, P-4, P-10

## Group E: Comparative and significance claims

### E-01
- **Text (verbatim):** "star-mesh configurations suppress the probability of undetected breakdown"
- **Location:** Abstract
- **Type:** comparison
- **Tier:** 2, comparative performance
- **Headline:** yes
- **Evidence offered in the paper:** Sec. IV, SM, Table S1
- **Depends on:** C-03, A-02
- **Supplementary material:** partly needed, available
- **Checklist items:** P-4, P-11

### E-02
- **Text (verbatim):** "suppressed by several orders of magnitude compared to series subarray measurements alone."
- **Location:** Sec. V; abstract "by several orders of magnitude"
- **Type:** comparison
- **Tier:** 3, a very large gain
- **Headline:** yes
- **Evidence offered in the paper:** Sec. IV.B
- **Depends on:** C-02, C-03
- **Supplementary material:** partly needed, available
- **Checklist items:** P-2, P-4

### E-03
- **Text (verbatim):** "comfortably approaching or surpassing a proposed 5σ metrological threshold."
- **Location:** Abstract
- **Type:** comparison
- **Tier:** 3, metrological acceptance level
- **Headline:** yes
- **Evidence offered in the paper:** Sec. IV.B-C, Table S1
- **References cited for it:** [30]
- **Depends on:** C-03, C-05
- **Supplementary material:** partly needed, available
- **Checklist items:** P-4, P-10, P-12

### E-04
- **Text (verbatim):** "These efforts may also have their topological fault-amplification principles adapted to low-pin-count diagnostic verification in emerging quantum information and nanoelectronic circuits."
- **Location:** Sec. V (also Sec. I)
- **Type:** significance
- **Tier:** 2, outlook
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "The use of quantized Hall array…" | A-10 (motivation) |
| Abstract 2: "Here, a Sequential Precision…" | A-01 |
| Abstract 3: "By mapping resistance deviations…" | A-03 |
| Abstract 4: "Epitaxial graphene devices are measured…" | B-01, B-03, B-04 |
| Abstract 5: "Furthermore, these analyses demonstrate…" | E-01, E-02, E-03 |
| Conclusions 1: "In summary, the … framework has been generalized…" | A-01, A-08 |
| Conclusions 2: "Experimental comparisons on nanofabricated…" | C-01, C-06, E-02 |
| Conclusions 3: "Theoretical evaluations of four- and five-partition…" | D-05 |
| Conclusions 4: "These efforts may also have…" | E-04 |

## Reading list for Phase 4

[13], [2], [26], [27], [28], [23], [24], [25], [7].
