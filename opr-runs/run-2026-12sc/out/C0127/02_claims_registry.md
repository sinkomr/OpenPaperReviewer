# Phase 2: Claims registry

## Group A: Device and design

### A-01
- **Text (verbatim):** "This work proposes a compact on-chip dissipator consisting of two transmon dissipation modes and a thin-film resistor, and experimentally demonstrates an unconditional reset protocol."
- **Location:** Abstract; Figs. 1–3
- **Type:** method
- **Tier:** 2, a new device demonstration
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1–4
- **Supplementary material:** partly needed, available
- **Checklist items:** P-4, P-7

### A-02
- **Text (verbatim):** "With no additional control lines"
- **Location:** Abstract; p.1
- **Type:** method
- **Tier:** 1, a design fact
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1, Fig. 3(a)
- **Supplementary material:** not needed

### A-03
- **Text (verbatim):** "The coupling strengths extracted from the damped iSWAP oscillations are summarized in Fig. 2(f), which is consistent with the splitting in the inset of Fig. 2(a). The Rabi frequency of the |2g⟩ ↔ |1e⟩ iSWAP is approximately √2 times that of |1g⟩ ↔ |0e⟩"
- **Location:** p.3, Fig. 2
- **Type:** observation
- **Tier:** 1, textbook transmon behaviour
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(a)–(f)
- **Supplementary material:** not needed
- **Checklist items:** P-10

### A-04
- **Text (verbatim):** "The decay rates extracted from the two damped oscillations are comparable and both lower than the static dissipation rate measured in Fig. 2(g). This suggests that using passive decay of mode 2 during an idle interval, rather than the continuous iSWAP, enables a faster reset process."
- **Location:** p.3
- **Type:** interpretation
- **Tier:** 1, expected from hybridization
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(c), (e), (g)
- **Supplementary material:** not needed

### A-05
- **Text (verbatim):** "Good agreement is found between the designed and measured parameters."
- **Location:** SM p.10, Table S2
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Table S2
- **Supplementary material:** fully needed, available

### A-06
- **Text (verbatim):** "Table S1 lists the design parameters of the device."
- **Location:** SM p.10, Tables S1–S2, Eq. (S3)
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Tables S1, S2, Eqs. S1–S16
- **Supplementary material:** fully needed, available
- **Checklist items:** P-10

## Group B: Qubit coherence

### B-01
- **Text (verbatim):** "negligible impact on the qubit T1"
- **Location:** Abstract; p.1, p.3
- **Type:** observation
- **Tier:** 2, a design claim needing a controlled comparison
- **Headline:** yes
- **Evidence offered in the paper:** Table S3, Figs. S1–S3
- **Supplementary material:** fully needed, available
- **Checklist items:** P-11, P-16

### B-02
- **Text (verbatim):** "No statistically significant difference is observed between the two groups."
- **Location:** SM p.11, Table S3
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Table S3, Fig. S2
- **Supplementary material:** fully needed, available
- **Checklist items:** P-11

### B-03
- **Text (verbatim):** "At the designed qubit frequency of 4.25 GHz, the Purcell-limited T1 exceeds 300 µs."
- **Location:** SM p.10, Fig. S1
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. S1, Eq. (S17)
- **References cited for it:** [17]
- **Supplementary material:** fully needed, available

## Group C: Reset performance

### C-01
- **Text (verbatim):** "the effective temperature of the transmon qubit is reduced from 49 mK to 35 mK"
- **Location:** Abstract; p.4; p.5; Fig. 3(d)
- **Type:** quantity
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3(c), (d), Eq. (3)
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-3, P-9, P-10, P-12

### C-02
- **Text (verbatim):** "The readout histograms of |0⟩ in Fig. 3(c) display a clear reduction in P (1|0) from 1.60% without the reset to 0.66% with the reset"
- **Location:** p.4, Fig. 3(c)
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(c)
- **Supplementary material:** not needed
- **Checklist items:** P-4

### C-03
- **Text (verbatim):** "The blue curve shows the single-shot result with the RC applied over 1024 shots per point"
- **Location:** Fig. 3(d) caption, p.4
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(d)
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-12

### C-04
- **Text (verbatim):** "Due to flux pulse distortion, the experimentally selected duration is slightly longer than the value predicted from the Rabi frequency shown in Fig. 2(f)."
- **Location:** p.3–4, Fig. 3(b)
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(b), Fig. 2
- **Supplementary material:** not needed
- **Checklist items:** P-10

### C-05
- **Text (verbatim):** "Quantum process tomography is employed to benchmark the reset process, achieving a process error of 0.0028."
- **Location:** Abstract; p.4; Fig. 4(a)
- **Type:** quantity
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4(a), Eq. (4), SM III
- **Supplementary material:** partly needed, available
- **Checklist items:** P-2, P-3, P-13, P-15

### C-06
- **Text (verbatim):** "Under these conditions, both sources of error are small, and the readout correction does not introduce a systematic bias into the reconstructed Pauli expectation values."
- **Location:** SM p.13
- **Type:** method
- **Tier:** 2, carries C-05
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** fully needed, available
- **Checklist items:** P-13

### C-07
- **Text (verbatim):** "provided that the ideal process matrix χ possesses at least one zero eigenvalue. This condition is satisfied by any process that maps the qubit Hilbert space to a lower-dimensional subspace"
- **Location:** SM p.13, Eqs. (S33)–(S34)
- **Type:** model
- **Tier:** 1, a mathematical statement
- **Headline:** no
- **Evidence offered in the paper:** Eqs. S20–S34
- **Supplementary material:** fully needed, available

### C-08
- **Text (verbatim):** "As n increases, the excitation is progressively dissipated and the reset error stabilizes to a low value. A shorter T leads to larger residual excitation and stronger oscillations."
- **Location:** p.4, Fig. 4(b)
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(b)
- **Supplementary material:** not needed

### C-09
- **Text (verbatim):** "an excessively long T exacerbates the cumulative thermal excitation over the entire RC, potentially degrading the reset performance."
- **Location:** p.4–5, Fig. 4(b) inset
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(b) inset
- **Supplementary material:** not needed

### C-10
- **Text (verbatim):** "This reset protocol is robust to pulse parameter deviations, thereby relaxing calibration requirements."
- **Location:** Abstract; p.5; Fig. 4(c)
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4(b), (c)
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-8

### C-11
- **Text (verbatim):** "A total of no more than 2 µs reset process reduces the effective temperature of the transmon qubit from 49 mK to 35 mK."
- **Location:** p.5, Summary
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(d)
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-9

## Group D: Interpretation and significance

### D-01
- **Text (verbatim):** "This indicates that the effective temperature of the dissipator without any control line is significantly lower than that of the qubit."
- **Location:** p.4; title
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3(c), (d)
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-5

### D-02
- **Text (verbatim):** "the dissipator temperature Td can be estimated at approximately 30 mK (Td /Tq = ω2 /ωq )."
- **Location:** p.4
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Tq from Fig. 3(d)
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-3

### D-03
- **Text (verbatim):** "In large-scale superconducting quantum processors, thermal excitation introduced by control lines deserves particular attention."
- **Location:** p.4 and p.1 introduction
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** the dissipator has no control line
- **References cited for it:** [29], [30]
- **Supplementary material:** not needed
- **Checklist items:** P-5

### D-04
- **Text (verbatim):** "the higher-frequency readout resonator tends to serve as the cold dissipator [20, 21, 23, 24, 26–28]"
- **Location:** p.1
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted by citation
- **References cited for it:** [20], [21], [23], [24], [26], [27], [28]
- **Supplementary material:** not needed

### D-05
- **Text (verbatim):** "The dissipator architecture provides a practical, calibration-friendly reset solution for large-scale superconducting quantum processors."
- **Location:** Abstract; p.5
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** single-qubit data
- **Depends on:** B-01, C-05, C-10
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-14, P-15

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Efficient qubit reset has become…" | motivation, no claim |
| Abstract 2: "This work proposes…" | A-01 |
| Abstract 3: "With no additional control lines…" | A-02, B-01, C-01 |
| Abstract 4: "Quantum process tomography…" | C-05 |
| Abstract 5: "This reset protocol is robust…" | C-10 |
| Abstract 6: "The dissipator architecture…" | D-05 |
| Summary: "The dissipator design is systematically characterized…" | A-03, A-05 |
| Summary: "A total of no more than 2 µs…" | C-11 |
| Summary: "Quantum process tomography of a 10-RC…" | C-05 |
| Summary: "Systematic benchmarking further…" | C-10 |
| Summary: "First, it underscores…" | D-03 |
| Summary: "Second, this scheme also confirms…" | D-01 |
| Summary: "This design is extensible…" | D-05 (outlook) |

## Reading list
[9], [17], [28], [29], [30], [33], [35]; uncited comparisons arXiv:2305.16710 and arXiv:2407.21332; reset benchmarks arXiv:1801.07689, 2103.11315, 2411.02950.
