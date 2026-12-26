# Phase 2: Claims registry

## Group A: Protocol and measurement speed

### A-01
- **Text (verbatim):** "enables measurement of frequency- and time-resolved relaxations with sub-second temporal resolution in flux-tunable superconducting qubits"
- **Location:** Abstract
- **Type:** method
- **Tier:** 2, new capability within a known framework
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2(a), 3; p. 3
- **Supplementary material:** not needed
- **Checklist items:** P-12

### A-02
- **Text (verbatim):** "Here we use the protocol of Ref. [27] to estimate Γ1 more than 100× faster than conventional decay measurements"
- **Location:** Sec. II, p. 2
- **Type:** comparison
- **Tier:** 2, speed benchmark
- **Headline:** no
- **Evidence offered in the paper:** asserted, citing Ref. [27]
- **References cited for it:** [27]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-16

### A-03
- **Text (verbatim):** "Each Γ1 estimate requires only about 1.5 ms of laboratory time."
- **Location:** Sec. III.A, p. 3
- **Type:** quantity
- **Tier:** 1, timing figure
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(a): 0.78 s per 500 points
- **Supplementary material:** not needed
- **Checklist items:** P-13

## Group B: Telegraphic switching

### B-01
- **Text (verbatim):** "Their anticorrelation suggests that a single resonant TLS switches between two discrete transition frequencies through interactions with another TLS"
- **Location:** Sec. III.A, pp. 3–4
- **Type:** interpretation
- **Tier:** 2, standard interacting-defect picture
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(a), Figs. S2, S3
- **References cited for it:** [28]
- **Supplementary material:** partly needed, available
- **Checklist items:** P-7

### B-02
- **Text (verbatim):** "Our sub-second adaptive spectroscopy reveals telegraphic switching of TLSs with a characteristic timescale of a few seconds"
- **Location:** Abstract
- **Type:** observation
- **Tier:** 2, new result in an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2(a); Figs. S2–S7
- **Depends on:** A-01
- **Supplementary material:** partly needed, available
- **Checklist items:** P-4, P-9

### B-03
- **Text (verbatim):** "we obtain the characteristic switching correlation time τsw = 2.20"
- **Location:** Sec. III.A, p. 4; Eq. (S.14)
- **Type:** quantity
- **Tier:** 2, extracted rate
- **Headline:** no
- **Evidence offered in the paper:** HMM, Eqs. S.7–S.14
- **Depends on:** B-02
- **Supplementary material:** fully needed, available
- **Checklist items:** P-4, P-8, P-9, P-17

### B-04
- **Text (verbatim):** "Counting transitions directly on this decoded trajectory gives 106 switches, state populations (0.52, 0.48)"
- **Location:** SM Sec. II.A
- **Type:** quantity
- **Tier:** 1, descriptive value
- **Headline:** no
- **Evidence offered in the paper:** Fig. S2 decoding
- **Supplementary material:** fully needed, available
- **Checklist items:** P-9, P-13, P-17

### B-05
- **Text (verbatim):** "indicating a single few-second timescale rather than a distribution of rates or a 1/f background"
- **Location:** SM Sec. II.C
- **Type:** interpretation
- **Tier:** 2, statement about the noise process
- **Headline:** no
- **Evidence offered in the paper:** Fig. S7
- **Depends on:** B-03
- **Supplementary material:** fully needed, available
- **Checklist items:** P-7

### B-06
- **Text (verbatim):** "confirming the hidden-Markov estimate τsw = 2.20 s"
- **Location:** SM Sec. II.C
- **Type:** comparison
- **Tier:** 2, cross-check of a rate
- **Headline:** no
- **Evidence offered in the paper:** Fig. S7
- **Depends on:** B-03
- **Supplementary material:** fully needed, available
- **Checklist items:** P-4

## Group C: Spectral diffusion and comparison with earlier work

### C-01
- **Text (verbatim):** "the highlighted TLS feature undergoes a diffusive process"
- **Location:** Sec. III.A, p. 4; Abstract ("spectral diffusion")
- **Type:** interpretation
- **Tier:** 2, choice between two known regimes
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2(b), Fig. S8
- **References cited for it:** [28]
- **Depends on:** A-01
- **Supplementary material:** partly needed, available
- **Checklist items:** P-7, P-18

### C-02
- **Text (verbatim):** "spectral diffusion with diffusivity D ≈ 0.9 MHz2 s−1"
- **Location:** Abstract; p. 4; Eq. (S.23)
- **Type:** quantity
- **Tier:** 2, extracted value
- **Headline:** yes
- **Evidence offered in the paper:** Fig. S8(c)
- **Depends on:** C-01
- **Supplementary material:** fully needed, available
- **Checklist items:** P-4, P-8, P-9, P-18

### C-03
- **Text (verbatim):** "the conclusion that this feature is a rapidly diffusing TLS is insensitive to reasonable analysis choices"
- **Location:** SM Sec. III
- **Type:** method
- **Tier:** 1, robustness statement
- **Headline:** no
- **Evidence offered in the paper:** 3×3×3 grid, Eq. (S.24)
- **Depends on:** C-02
- **Supplementary material:** fully needed, available
- **Checklist items:** P-4, P-9

### C-04
- **Text (verbatim):** "These timescales are about 3 × 102 times faster than what is observed in conventional nonadaptive spectroscopy"
- **Location:** Abstract; pp. 4, 5
- **Type:** comparison
- **Tier:** 3, exceeds published values by orders of magnitude
- **Headline:** yes
- **Evidence offered in the paper:** ratio to Refs. [17, 28]
- **References cited for it:** [17], [28]
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-13, P-19

### C-05
- **Text (verbatim):** "previous transmon TLS and coherence-tracking experiments [9, 28, 30] typically used sampling intervals of tens of minutes, approximately two orders of magnitude longer than ours"
- **Location:** Sec. III.A, p. 4
- **Type:** citation
- **Tier:** 1, statement about prior work
- **Headline:** no
- **Evidence offered in the paper:** citations
- **References cited for it:** [9], [28], [30]
- **Supplementary material:** not needed
- **Checklist items:** P-13

### C-06
- **Text (verbatim):** "conventional nonadaptive spectroscopy, which typically requires hours of measurement time"
- **Location:** Abstract
- **Type:** citation
- **Tier:** 1, statement about prior practice
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [17], [28]
- **Supplementary material:** not needed
- **Checklist items:** P-10

## Group D: Other qubits and devices

### D-01
- **Text (verbatim):** "We observe similar defect dynamics across multiple qubits in independently fabricated devices measured in different laboratories."
- **Location:** Abstract
- **Type:** observation
- **Tier:** 2, replication across devices
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2, 3(a), S10
- **Depends on:** A-01
- **Supplementary material:** partly needed, available
- **Checklist items:** P-14

### D-02
- **Text (verbatim):** "Panel (c) illustrates a mixed regime, where slow, approximately diffusive drift is superimposed on fast telegraphic switching."
- **Location:** Sec. III.A, p. 4
- **Type:** observation
- **Tier:** 1, descriptive
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(c)
- **Supplementary material:** not needed
- **Checklist items:** P-7

### D-03
- **Text (verbatim):** "a telegraphic TLS with (three) stable frequency configurations superimposed on a slow diffusion"
- **Location:** Sec. III.A, p. 4
- **Type:** observation
- **Tier:** 1, descriptive
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(a)
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Group E: Gate-error correlation

### E-01
- **Text (verbatim):** "The RB infidelity follows the relaxation-limited estimate at the level of slow temporal trends"
- **Location:** Sec. III.B, p. 5
- **Type:** observation
- **Tier:** 2, interleaved measurement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(b)
- **References cited for it:** [49]
- **Supplementary material:** not needed
- **Checklist items:** P-20

### E-02
- **Text (verbatim):** "the on-TLS dataset has a zero-lag correlation of ρ0 = 0.618 with p = 5.0 × 10−4"
- **Location:** SM Sec. IV; p. 5
- **Type:** quantity
- **Tier:** 2, statistical result
- **Headline:** no
- **Evidence offered in the paper:** Fig. S9, Eqs. S.28–S.29
- **Depends on:** E-01
- **Supplementary material:** fully needed, available
- **Checklist items:** P-6, P-13

### E-03
- **Text (verbatim):** "We correlate TLS-induced fluctuations with gate-level errors using randomized benchmarking."
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 2, known mechanism shown on a new timescale
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3(b), Fig. S9
- **Depends on:** E-01, E-02
- **Supplementary material:** partly needed, available
- **Checklist items:** P-6, P-14

### E-04
- **Text (verbatim):** "Comparison of randomized-benchmarking infidelity on and off the TLS feature"
- **Location:** SM Fig. S9 (panel label ρ0 = 0.118)
- **Type:** quantity
- **Tier:** 1, figure annotation
- **Headline:** no
- **Evidence offered in the paper:** Fig. S9 panel labels
- **Supplementary material:** fully needed, available
- **Checklist items:** P-12

## Group F: Significance and outlook

### F-01
- **Text (verbatim):** "Our results reveal a previously inaccessible regime of frequency-resolved TLS dynamics and redefine the timescales relevant to TLS-aware characterization and calibration"
- **Location:** Abstract
- **Type:** significance
- **Tier:** 3, novelty claim
- **Headline:** yes
- **Evidence offered in the paper:** whole paper
- **References cited for it:** [9], [27]
- **Depends on:** B-02, C-04
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-11

### F-02
- **Text (verbatim):** "our protocol could be integrated into adaptive control loops with low-latency for error mitigation"
- **Location:** Sec. IV, p. 5
- **Type:** significance
- **Tier:** 1, conditional outlook
- **Headline:** no
- **Evidence offered in the paper:** runtime argument, p. 5
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-11

### F-03
- **Text (verbatim):** "As the size of quantum processing units (QPUs) increases, the probability that at least one qubit is limited by a TLS grows exponentially."
- **Location:** Sec. I, p. 1
- **Type:** model
- **Tier:** 1, background statement
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-13

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Parasitic two-level-system…" | background, no separate claim |
| Abstract 2: "Our sub-second adaptive…" | B-02, C-01, C-02, A-01 |
| Abstract 3: "These timescales are about…" | C-04, C-06 |
| Abstract 4: "We resolve such fast…" | A-01 |
| Abstract 5: "We observe similar defect…" | D-01 |
| Abstract 6: "We correlate TLS-induced…" | E-03 |
| Abstract 7: "Our results reveal…" | F-01 |
| IV: "The main result of this work…" | C-01, C-02 |
| IV: "For the telegraphic feature…" | B-03 |
| IV: "Our findings are enabled…" | A-01 |
| IV: "Interleaved randomized benchmarking…" | E-03 |
| IV: "Because the Γ1 enhancement…" | F-02 |
| IV: "our results motivate a shift…" | F-01 |

Reading list for Phase 4: [9], [17], [27], [28], [30], [49].
