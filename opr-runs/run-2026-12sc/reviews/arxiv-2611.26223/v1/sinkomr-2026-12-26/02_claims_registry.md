# Phase 2: Claims registry

## Group A: Cavity model, motivation and prior work

### A-01
- **Text (verbatim):** "For EuXFEL type TESLA cavities, 𝑘 varies between −1.2 and −0.7 Hz/MV2 ."
- **Location:** SRF cavity model, p.1
- **Type:** quantity
- **Tier:** 1, established device parameter
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed

### A-02
- **Text (verbatim):** "Given an unenergized cavity with half bandwidth 𝑓1/2 , the trajectory of 𝑉acc is given by … when exciting on resonance with the incident amplitude 𝑎𝜎(𝑡)"
- **Location:** SRF cavity model, Eq. (2), p.1
- **Type:** model
- **Tier:** 1, textbook first-order response
- **Headline:** no
- **Evidence offered in the paper:** Eq. (2)
- **Supplementary material:** not needed

### A-03
- **Text (verbatim):** "Assuming the detuning Δ 𝑓 is the sum of an initial detuning Δ 𝑓0 and Δ 𝑓LFD from (1), (3) becomes"
- **Location:** Eqs. (3)-(4), p.1
- **Type:** model
- **Tier:** 1, elementary integration
- **Headline:** no
- **Evidence offered in the paper:** Eqs. (3), (4)
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-6

### A-04
- **Text (verbatim):** "the corresponding Lorentz force detuning Δ 𝑓 with 𝑘 = −0.8 Hz/MV2 , and the resulting phase trajectory Φref ."
- **Location:** Fig. 1 caption, p.2
- **Type:** model
- **Tier:** 1, numerical illustration of Eq. (4)
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-6

### A-05
- **Text (verbatim):** "modal transients excited during filling persist into the flattop, which indicates the need for a more advanced feed forward approach than [1] and implementation of active resonance control [2]."
- **Location:** Introduction, p.1
- **Type:** citation
- **Tier:** 1, established in long-pulse operation
- **Headline:** no
- **Evidence offered in the paper:** [2]
- **References cited for it:** [1], [2]
- **Supplementary material:** not needed

### A-06
- **Text (verbatim):** "A simplistic realization of this approach is shown in [1], where the drive phase is a manually tuned exponential."
- **Location:** Phase ILC, p.2
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** [1]
- **References cited for it:** [1]
- **Supplementary material:** not needed

### A-07
- **Text (verbatim):** "An iterative learning control (ILC) [3] based approach for piezo feed forward optimization in the context of the EuXFEL high duty cycle upgrade is introduced and simulated in [4]."
- **Location:** Introduction, p.1
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** [4]
- **References cited for it:** [3], [4]
- **Supplementary material:** not needed

### A-08
- **Text (verbatim):** "To improve energy efficiency of LP operation, cavities are operated at bandwidths in the range of tens of Hertz, a factor of 10 narrower than in SP."
- **Location:** Abstract
- **Type:** quantity
- **Tier:** 1, design parameter
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed

### A-09
- **Text (verbatim):** "Due to peak power limitation of the proposed high power amplifiers, even the fill time surpasses mechanical mode periods."
- **Location:** Abstract
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted; Figs. 2-3 fill times
- **Supplementary material:** not needed

## Group B: Methods

### B-01
- **Text (verbatim):** "In MCAV, mean or median of 𝑘 and 𝜔1/2 of all cavities can be used to generate an RF drive phase with Eq. (4). Then, the desired detuning trajectory is given by the time derivative of this drive phase trajectory."
- **Location:** Detuning ILC, p.2
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Eqs. (3), (4)
- **Depends on:** A-03
- **Supplementary material:** not needed

### B-02
- **Text (verbatim):** "The delay of the piezo-detuning transfer function is accounted for by setting 𝑛 in Eq. (5) accordingly, [4]. The remaining mechanical dynamics are addressed by iterative adaptation."
- **Location:** Detuning ILC, p.2
- **Type:** method
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Eq. (5), Fig. 4
- **References cited for it:** [4]
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-8

## Group C: Phase ILC

### C-01
- **Text (verbatim):** "In single-cavity operation, phase ILC overcame the ponderomotive drop"
- **Location:** Conclusion; Fig. 2
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-8

### C-02
- **Text (verbatim):** "but convergence was slow"
- **Location:** Conclusion
- **Type:** observation
- **Tier:** 1
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2 (100-1000 pulses at 1 Hz)
- **Depends on:** C-01
- **Supplementary material:** not needed

### C-03
- **Text (verbatim):** "with substantial residual phase errors."
- **Location:** Conclusion
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2
- **Depends on:** C-01
- **Supplementary material:** not needed

### C-04
- **Text (verbatim):** "substantial phase tracking errors of more than 20° remain even after 1000 trials."
- **Location:** Phase ILC results, p.3
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2
- **Supplementary material:** not needed
- **Checklist items:** P-6

### C-05
- **Text (verbatim):** "Additionally, notable discontinuities appear in the drive phase."
- **Location:** Phase ILC results, p.3
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted; drive phase not plotted
- **Supplementary material:** not needed

### C-06
- **Text (verbatim):** "overcoming the ponderomotive drop is possible by adequate initialization of the drive phase through Eq. (4). Then, convergence is faster"
- **Location:** Phase ILC results, p.3
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** A-03
- **Supplementary material:** not needed

### C-07
- **Text (verbatim):** "SEL remains preferable for on-resonance filling."
- **Location:** Conclusion
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** slow convergence in Fig. 2
- **Depends on:** C-02
- **Supplementary material:** not needed

## Group D: Detuning ILC

### D-01
- **Text (verbatim):** "Figure 3 shows how the spread in 𝑓1/2 and waveguide power distribution fractions lead to different absolute voltages and relative fill levels per cavity during filling and flattop."
- **Location:** Detuning ILC results, Fig. 3
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **Supplementary material:** not needed

### D-02
- **Text (verbatim):** "Nevertheless, the vector sum is flat as desired."
- **Location:** Detuning ILC results, Fig. 3
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-9

### D-03
- **Text (verbatim):** "the detuning RMSE shows a decay in all cavities below 10 Hz after 30 pulses."
- **Location:** Detuning ILC results, Fig. 4
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-4

### D-04
- **Text (verbatim):** "After enabling vector-sum RF feedback at pulse 53, RMSEs level out between 3 and 6 Hz."
- **Location:** Detuning ILC results, Fig. 4
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **Supplementary material:** not needed
- **Checklist items:** P-9

### D-05
- **Text (verbatim):** "In multi-cavity operation, detuning ILC reduced the tracking RMSE below 10 Hz for all seven cavities"
- **Location:** Conclusion
- **Type:** quantity
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4
- **Depends on:** D-03
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-10

### D-06
- **Text (verbatim):** "demonstrating its feasibility for vector-sum RF regulation."
- **Location:** Conclusion
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3, 4
- **Depends on:** D-05
- **Supplementary material:** not needed

## Group E: Overall claims

### E-01
- **Text (verbatim):** "This paper presents experimental evaluation of two feed forward adaptation approaches to facilitate resonant-filling despite mechanical mode transients"
- **Location:** Abstract
- **Type:** method
- **Tier:** 1
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2-4
- **Supplementary material:** not needed

### E-02
- **Text (verbatim):** "Both phase and detuning ILC were demonstrated experimentally."
- **Location:** Conclusion
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2-4
- **Depends on:** C-01, D-05
- **Supplementary material:** not needed

### E-03
- **Text (verbatim):** "This work presents experimental results of the proposed approach and extends the concept to RF phase adaptation in single-cavity operation."
- **Location:** Introduction, p.1
- **Type:** significance
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Figs. 2-4
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "A future operation scenario…" | A-08 (scenario statement; not separately testable) |
| Abstract 2: "Compared to the current…" | A-05 |
| Abstract 3: "To improve energy efficiency…" | A-08 |
| Abstract 4: "Due to peak power limitation…" | A-09 |
| Abstract 5: "This paper presents experimental…" | E-01 |
| Abstract 5b: "In a single-cavity regulation setup…" | C-01, E-01 |
| Abstract 6: "In vector-sum RF regulation systems…" | B-01, B-02, D-05 |
| Conclusion 1: "Both phase and detuning ILC…" | E-02 |
| Conclusion 2: "In single-cavity operation…" | C-01, C-02, C-03 |
| Conclusion 3: "Further evaluation with…" | C-06, C-07 |
| Conclusion 4: "In multi-cavity operation…" | D-05, D-06 |
| Conclusion 5-6: "Future investigations…" | plans, no claim |

## Reading list

[4] (high), [5] (high), [1] and [2] (A-05, A-06).
