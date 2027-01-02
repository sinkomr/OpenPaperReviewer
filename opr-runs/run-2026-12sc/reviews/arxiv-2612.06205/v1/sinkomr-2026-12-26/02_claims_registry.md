# Phase 2: Claims registry

## Group A: thermal environment and calibration

### A-01
- **Text (verbatim):** "Because the injected noise bandwidth is much larger than the linewidth of the oscillator, the system experiences an effectively Markovian thermal reservoir."
- **Location:** Sec. II, p. 3
- **Type:** method
- **Tier:** 1, standard technique
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1c, Fig. 7b, Eq. (1)
- **References cited for it:** [34]
- **Supplementary material:** not needed
- **Checklist items:** P-5

### A-02
- **Text (verbatim):** "The agreement between these independent methods establishes a consistent calibration between the injected noise power and the equilibrium thermal occupation of the bosonic mode."
- **Location:** Sec. II, p. 4; App. C
- **Type:** method
- **Tier:** 2, every baseline depends on it
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7
- **References cited for it:** [23], [37]
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-24

### A-03
- **Text (verbatim):** "We demonstrate the robustness of our protocol by tuning up to nth = 1400 ± 100, corresponding to a noise temperature exceeding 300 K at the resonance frequency of the cavity of approximately 6 GHz."
- **Location:** Sec. I, p. 2; title; abstract
- **Type:** quantity
- **Tier:** 2, new range within established technique
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 7d, Fig. 11b
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-24

### A-04
- **Text (verbatim):** "This enables the transmon to remain a coherent ancilla while interacting with a thermal bosonic mode for nth > 103 ."
- **Location:** Sec. II, p. 4
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 11b
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-27

### A-05
- **Text (verbatim):** "Under ideal conditions of no decoherence during the sensing protocol, the measurement outcome retains sensitivity for arbitrarily large nth ."
- **Location:** Sec. I, p. 2; App. G1
- **Type:** model
- **Tier:** 1, analytic
- **Headline:** no
- **Evidence offered in the paper:** Eqs. (G1)–(G22)
- **Supplementary material:** not needed
- **Checklist items:** P-17

## Group B: single-quadrature estimation

### B-01
- **Text (verbatim):** "it can be shown that for this cat state sensing protocol using an ideal conditional displacement gate, the accrued phase during the protocol is entirely independent of the initial state of the cavity"
- **Location:** Sec. III, p. 4; App. G2a
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Eqs. (G20)–(G22)
- **Supplementary material:** not needed
- **Checklist items:** P-17

### B-02
- **Text (verbatim):** "In contrast, the smallest cat state investigated retains significant sensitivity up to thermal occupations of nth ≈ 1400."
- **Location:** Sec. III, p. 6
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Figs. 2d, 11b
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-23

### B-03
- **Text (verbatim):** "Our experiment achieves a larger sensitivity than that achievable with an idealized homodyne detection protocol with access to 130× more sensing rounds at nth ≈ 300, and 10× more sensing rounds at nth ≈ 1000."
- **Location:** Sec. I, p. 3; abstract; Sec. VI
- **Type:** comparison
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2d, 11c, Eq. (D5)
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-15

### B-04
- **Text (verbatim):** "Equivalently, a single-mode squeezed state protocol would need to squeeze the initial state by more than 20 dB to achieve the same Fisher information"
- **Location:** Sec. III, p. 6
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Eq. (D11)
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-17

### B-05
- **Text (verbatim):** "Our cat-qubit protocol is more efficient, obtaining a Fisher information which scales as F = 4β 2 = 16n (since n = (β/2)2 )."
- **Location:** Sec. III, p. 6
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** App. F1, H1
- **Supplementary material:** not needed
- **Checklist items:** P-17

### B-06
- **Text (verbatim):** "we show how Gaussian protocols that squeeze the initial state of the bosonic mode have a sensitivity that at best scales as 1/nth , independent of the measurement implemented."
- **Location:** Sec. I, p. 3; App. E
- **Type:** model
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Theorems 1 and 2
- **References cited for it:** [75]
- **Supplementary material:** not needed
- **Checklist items:** P-26

## Group C: intensity estimation

### C-01
- **Text (verbatim):** "Despite this, the interferometric structure of the protocol renders the dark-count probability robust to thermal noise up to nth ≈ 10, beyond which it increases more noticeably."
- **Location:** Sec. IV, p. 8
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c
- **Supplementary material:** not needed
- **Checklist items:** P-18

### C-02
- **Text (verbatim):** "Over the full range of thermal occupations considered, the sensitivity reduces with nth , but still remains greater than 0"
- **Location:** Sec. IV, p. 8
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3c, 13a
- **Supplementary material:** not needed
- **Checklist items:** P-3

### C-03
- **Text (verbatim):** "At nth ≈ 70, the PNR protocol requires a factor of 200 more samples to match the experiment’s sensitivity."
- **Location:** Sec. IV, p. 8; abstract (as heterodyne); Sec. VI
- **Type:** comparison
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3d, 13b, Eq. (D39)
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-7, P-26

### C-04
- **Text (verbatim):** "The sample advantage tends to increase with ncutoff , exceeding 500 at ncutoff = 1."
- **Location:** Sec. IV, p. 8
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 13b
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-7

### C-05
- **Text (verbatim):** "our variational protocol achieves a sensitivity which increases with N , converging to the theoretical upper bound of η = 2ncutoff + 1"
- **Location:** Sec. IV, p. 8
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c dashed line, Fig. 12
- **References cited for it:** [49], [50]
- **Supplementary material:** not needed
- **Checklist items:** P-28

### C-06
- **Text (verbatim):** "Thus, even for an ideal detector, thermal occupation both produces a background click probability and reduces the sensitivity to a weak displacement."
- **Location:** App. D4, p. 25
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Eqs. (D32)–(D39)
- **Supplementary material:** not needed
- **Checklist items:** P-26

## Group D: single-shot classification

### D-01
- **Text (verbatim):** "As nth increases, however, deeper circuits become more sensitive to thermal fluctuations and consequently shallower circuits achieve the highest classification accuracy."
- **Location:** Sec. V, p. 9
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c
- **Supplementary material:** not needed
- **Checklist items:** P-23

### D-02
- **Text (verbatim):** "We train the protocol for circuit depths up to N = 5, beyond which no further improvement in experimental performance is observed."
- **Location:** Sec. V, p. 8
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-22

### D-03
- **Text (verbatim):** "For sufficiently large nth , the heterodyne performance rapidly degrades to random guessing"
- **Location:** Sec. V, p. 9; Fig. 4c
- **Type:** model
- **Tier:** 2, baseline for a headline claim
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c, App. D1, F3
- **Supplementary material:** not needed
- **Checklist items:** P-25

### D-04
- **Text (verbatim):** "our protocol provides an advantage of 20 percentage points for nth ≈ 10."
- **Location:** Sec. V, p. 9
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c
- **Depends on:** D-03
- **Supplementary material:** not needed
- **Checklist items:** P-25

### D-05
- **Text (verbatim):** "For nth up to 1000 a smaller improvement that is still statistically above random guessing is observed."
- **Location:** Sec. V, p. 9
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c
- **Supplementary material:** not needed
- **Checklist items:** P-21, P-23

### D-06
- **Text (verbatim):** "At nth ≈ 70, our N = 3 protocol achieves the same classification accuracy as ideal heterodyne measurement would for s = 5; in other words, our protocol is able to classify a signal 5× weaker with the same accuracy."
- **Location:** Sec. V, p. 9; abstract; Sec. VI
- **Type:** comparison
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4c
- **Depends on:** D-03, A-02
- **Supplementary material:** not needed
- **Checklist items:** P-25

### D-07
- **Text (verbatim):** "At nth ≈ 300, our protocol achieves the same accuracy at a signal strength 8× weaker."
- **Location:** Sec. V, p. 9
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c
- **Depends on:** D-03
- **Supplementary material:** not needed
- **Checklist items:** P-25

## Group E: scope and significance

### E-01
- **Text (verbatim):** "Our protocols are robust to the initial thermal state of the bosonic sensing mode and remained effective in experiment for nth up to approximately 1400"
- **Location:** abstract
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2d, 3, 4
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-14

### E-02
- **Text (verbatim):** "We demonstrated three distinct displacement-sensing tasks; for each, our protocol achieves a substantial advantage over a conventional baseline protocol."
- **Location:** abstract
- **Type:** comparison
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2–4
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12

### E-03
- **Text (verbatim):** "For all the tasks considered, our protocol achieves a higher sensitivity than SU(1,1) interferometry at the same n."
- **Location:** Sec. I, p. 3
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Figs. 2d, 3, 4c, App. F
- **References cited for it:** [30]
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-26

### E-04
- **Text (verbatim):** "Our work provides a path for quantum displacement sensing to be performed in settings where isolating the sensor from thermal baths is impractical or even infeasible."
- **Location:** abstract
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Secs. III–VI
- **Supplementary material:** not needed
- **Checklist items:** P-14

### E-05
- **Text (verbatim):** "Our protocols can enhance sensitivity at low frequencies, which would substantially increase the scan rate."
- **Location:** Sec. VI, p. 10
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **References cited for it:** [66], [67], [68]
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1–2: "At thermal equilibrium…", "Even at cryogenic…" | background, no claim of this paper |
| Abstract 3–4: "In this work, we consider…", "We report…" | A-01, E-01 |
| Abstract 5: "Our protocols are robust…" | A-03, A-05, E-01 |
| Abstract 6: "We demonstrated three…" | E-02 |
| Abstract 7: "First, for single-quadrature…" | B-03 |
| Abstract 8: "Second, for intensity…" | C-03 |
| Abstract 9: "Finally, for single-shot…" | D-06 |
| Abstract 10: "Our work provides a path…" | E-04 |
| Sec. VI: protocols effective to 1400 ± 100 | A-03, E-01 |
| Sec. VI: 130×, 200×, 5× | B-03, C-03, D-06 |
| Sec. VI: dark matter | E-05 |
| Sec. VI: hot-gate extension ("could be extended") | prospective, not a claim of a result |

## Reading list

[23], [50] (high); [43], [33], [38], [49] (medium). [25] added because E-04 and A-01 rest on noise injection.
