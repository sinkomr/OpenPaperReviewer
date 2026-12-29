# Claims registry

## Group A: Concept and selection rules

### A-01
- **Text (verbatim):** "while no two-terminal element couples flux to charge directly."
- **Location:** Abstract, p. 1
- **Type:** model
- **Tier:** 1, standard physics or routine statement
- **Headline:** no
- **Evidence offered in the paper:** asserted; textbook circuit theory
- **References cited for it:** [15]
- **Supplementary material:** not needed

### A-02
- **Text (verbatim):** "The second term reveals the flux-charge interaction, as shown in Ref. [24]"
- **Location:** Introduction, Eq. (1), p. 1
- **Type:** model
- **Tier:** 1, standard physics or routine statement
- **Headline:** no
- **Evidence offered in the paper:** Eq. (1); Eqs. (3), (11)
- **References cited for it:** [24]
- **Supplementary material:** not needed
- **Checklist items:** P-7

### A-03
- **Text (verbatim):** "the coupling constant that scales with the sensitivity of the junction energy to the gate voltage"
- **Location:** p. 2, below Eq. (1)
- **Type:** model
- **Tier:** 1, standard physics or routine statement
- **Headline:** no
- **Evidence offered in the paper:** Eq. (1) expansion
- **References cited for it:** [24]
- **Depends on:** A-02
- **Supplementary material:** not needed

### A-04
- **Text (verbatim):** "Such interaction in conventional superconducting quantum circuits is natively unavailable because capacitive or inductive couplings can separately connect either voltage or current oscillations but not their combination."
- **Location:** p. 2
- **Type:** model
- **Tier:** 1, standard physics or routine statement
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [15]
- **Supplementary material:** not needed

### A-05
- **Text (verbatim):** "the charge operator n̂ has odd parity. Consequently, capacitive driving cannot induce transitions between these states."
- **Location:** p. 3; Fig. 1e-g
- **Type:** model
- **Tier:** 1, standard physics or routine statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1d-g simulations; symmetry argument in Methods 2
- **Supplementary material:** not needed
- **Checklist items:** P-6

### A-06
- **Text (verbatim):** "we demonstrate a flux-charge coupling by harnessing a voltage-tunable Josephson junction with parametrically modulated critical current"
- **Location:** Abstract, p. 1
- **Type:** interpretation
- **Tier:** 2, new result within established circuit QED
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2, 3, 4
- **References cited for it:** [24]
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7

## Group B: Isolating the coupling in spectroscopy

### B-01
- **Text (verbatim):** "we observe that the |0⟩ → |2⟩ transition sharply disappears at frustration"
- **Location:** p. 4; Fig. 2b,e
- **Type:** observation
- **Tier:** 1, standard physics or routine statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b,e
- **Depends on:** A-05
- **Supplementary material:** not needed
- **Checklist items:** P-6

### B-02
- **Text (verbatim):** "we can detect a signal even at exactly half a flux quantum (red circle in Fig. 2c)."
- **Location:** p. 4; Fig. 2c
- **Type:** observation
- **Tier:** 2, new result within established circuit QED
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2c,d
- **Supplementary material:** not needed
- **Checklist items:** P-6

### B-03
- **Text (verbatim):** "This is the signature of transition between states of the same parity through solely flux-charge coupling."
- **Location:** p. 4
- **Type:** interpretation
- **Tier:** 2, new result within established circuit QED
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2b-f; drive-line control
- **Depends on:** B-01, B-02, A-05
- **Supplementary material:** not needed
- **Checklist items:** P-6

### B-04
- **Text (verbatim):** "we isolate the flux-charge coupling from other parasitic capacitive contributions"
- **Location:** Abstract, p. 1
- **Type:** method
- **Tier:** 2, new result within established circuit QED
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2, 3c,f, 4a,b
- **Depends on:** A-05, B-01, B-02
- **Supplementary material:** not needed
- **Checklist items:** P-6

### B-05
- **Text (verbatim):** "where the junction energy depends less on the gate voltage (∂EJ /∂VG ≈ 0), the spectroscopy signal at frustration fades out because the flux-charge interaction is suppressed"
- **Location:** p. 4; Fig. 2f
- **Type:** interpretation
- **Tier:** 1, standard physics or routine statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a,f
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-3

### B-06
- **Text (verbatim):** "at frustration, the signal increases rapidly only for the gate-line excitation due to flux-charge coupling."
- **Location:** p. 4; Fig. 2d
- **Type:** observation
- **Tier:** 1, standard physics or routine statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2d
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-6

## Group C: Charge-insensitive working point and model

### C-01
- **Text (verbatim):** "emergence of a local minimum at a value labeled EJ∗ , where ∂f02 /∂EJ = 0."
- **Location:** p. 5; Fig. 3a
- **Type:** model
- **Tier:** 2, new result within established circuit QED
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a
- **Supplementary material:** not needed
- **Checklist items:** P-8

### C-02
- **Text (verbatim):** "protection against charge-noise dephasing, even when the junction has strong voltage sensitivity."
- **Location:** p. 5; Eq. (4)
- **Type:** model
- **Tier:** 1, standard physics or routine statement
- **Headline:** no
- **Evidence offered in the paper:** Eq. (4)
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-5

### C-03
- **Text (verbatim):** "While it is not possible to have a working point where ∂fq /∂EJ = 0 in a gatemon, this requirement can be fulfilled in a gate-tunable fluxonium."
- **Location:** p. 5
- **Type:** comparison
- **Tier:** 1, standard physics or routine statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a; f01 of a gatemon rises monotonically with EJ
- **Depends on:** C-01
- **Supplementary material:** not needed

### C-04
- **Text (verbatim):** "around the red dashed line, where ∂EJ /∂VG ≈ 76 GHz/V"
- **Location:** p. 5; Fig. 3b
- **Type:** quantity
- **Tier:** 1, standard physics or routine statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-4

### C-05
- **Text (verbatim):** "we observe a local minimum in f02 (Φext = Φ0 /2) at a voltage bias VG∗"
- **Location:** p. 5; Fig. 3b,e
- **Type:** observation
- **Tier:** 2, new result within established circuit QED
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3b,e
- **Supplementary material:** not needed
- **Checklist items:** P-9

### C-06
- **Text (verbatim):** "the local minimum arises not because the junction energy is insensitive to the gate voltage (∂EJ /∂VG ̸= 0), but because the transition is insensitive to the junction energy"
- **Location:** p. 5
- **Type:** interpretation
- **Tier:** 2, new result within established circuit QED
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3a,b,e
- **Depends on:** C-01, C-05
- **Supplementary material:** not needed
- **Checklist items:** P-8

### C-07
- **Text (verbatim):** "there is also a charge-insensitive maximum in the f02 (Φext = Φ0 /2) spectrum at a gate voltage corresponding to a maximum in the f01 (Φext = 0) transition"
- **Location:** p. 5; Fig. 3e
- **Type:** observation
- **Tier:** 1, standard physics or routine statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3e
- **Depends on:** C-05
- **Supplementary material:** not needed
- **Checklist items:** P-9

### C-08
- **Text (verbatim):** "the flux-charge signal appears exactly at half flux quantum only when the circuit is driven through the gate line (red circle in Fig. 3c)."
- **Location:** p. 5; Fig. 3c,f
- **Type:** observation
- **Tier:** 2, new result within established circuit QED
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c,f
- **Depends on:** C-05
- **Supplementary material:** not needed
- **Checklist items:** P-6

### C-09
- **Text (verbatim):** "The slight deviation between theory and experiment may arise from higher harmonic contributions of the nanowires, nonlinearities in the Josephson junction array, or small gate voltage drifts."
- **Location:** Fig. 6 caption, p. 10
- **Type:** comparison
- **Tier:** 1, standard physics or routine statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6 right
- **Supplementary material:** fully needed, available in the PDF
- **Checklist items:** P-8

### C-10
- **Text (verbatim):** "βR = 0.096, in agreement with the finite-element models."
- **Location:** Supplementary, p. 11
- **Type:** comparison
- **Tier:** 1, standard physics or routine statement
- **Headline:** no
- **Evidence offered in the paper:** Eq. (12) values; Fig. 6
- **Supplementary material:** fully needed, available in the PDF
- **Checklist items:** P-10

## Group D: Coherent control

### D-01
- **Text (verbatim):** "we now demonstrate that the flux-charge interaction can be used to control a transition coherently."
- **Location:** p. 5; Fig. 4
- **Type:** observation
- **Tier:** 2, new result within established circuit QED
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4a,b
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-6

### D-02
- **Text (verbatim):** "coherent Rabi oscillations appear through flux-charge coupling but disappear when purely capacitive coupling is used"
- **Location:** Fig. 4 caption, p. 5
- **Type:** observation
- **Tier:** 2, new result within established circuit QED
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a,b
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-6

### D-03
- **Text (verbatim):** "which reveals a matching pattern to the measurements"
- **Location:** p. 6; Fig. 4c,d
- **Type:** comparison
- **Tier:** 1, standard physics or routine statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c,d; Methods 2
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-10

### D-04
- **Text (verbatim):** "we realize a flux-charge coupling that scales linearly with driving amplitude"
- **Location:** Abstract, p. 1
- **Type:** interpretation
- **Tier:** 2, new result within established circuit QED
- **Headline:** yes
- **Evidence offered in the paper:** Eq. (1); Fig. 4b,d
- **Depends on:** A-02, D-01
- **Supplementary material:** not needed
- **Checklist items:** P-4

### D-05
- **Text (verbatim):** "while keeping the transition energy first-order-insensitive to gate voltage."
- **Location:** Abstract, p. 1
- **Type:** observation
- **Tier:** 2, new result within established circuit QED
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3e
- **Depends on:** C-05
- **Supplementary material:** not needed
- **Checklist items:** P-9

### D-06
- **Text (verbatim):** "the coherence time of the transition is long compared with the pulse duration used in the experiment."
- **Location:** Methods 2, p. 8
- **Type:** method
- **Tier:** 1, standard physics or routine statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7
- **Supplementary material:** not needed
- **Checklist items:** P-5

### D-07
- **Text (verbatim):** "the relaxation and coherence times are comparable to the standard values in the field."
- **Location:** Supplementary, p. 11; Fig. 7
- **Type:** comparison
- **Tier:** 1, standard physics or routine statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7
- **Supplementary material:** fully needed, available in the PDF
- **Checklist items:** P-5

## Group E: Significance and outlook

### E-01
- **Text (verbatim):** "allowing us to reduce the strong critical current noise susceptibility of superconductor-semiconductor hybrid devices."
- **Location:** Conclusions, p. 6
- **Type:** interpretation
- **Tier:** 2, new result within established circuit QED
- **Headline:** yes
- **Evidence offered in the paper:** no coherence comparison; T2R at one point only (Fig. 7)
- **Depends on:** C-02, D-05
- **Supplementary material:** not needed
- **Checklist items:** P-5

### E-02
- **Text (verbatim):** "broadens the toolbox of superconducting circuits with a critical missing component that enables the coherent coupling of conjugate variables."
- **Location:** Abstract, p. 1
- **Type:** significance
- **Tier:** 2, new result within established circuit QED
- **Headline:** no (framing sentence; the title and the results claims do not depend on it)
- **Evidence offered in the paper:** Figs. 2-4
- **Depends on:** A-06
- **Supplementary material:** not needed

### E-03
- **Text (verbatim):** "it can facilitate interactions between fixed-frequency modes, grant symmetry-selective control of otherwise dark transitions, and govern the switching between transverse and longitudinal readout methods."
- **Location:** Conclusions, p. 6
- **Type:** significance
- **Tier:** 2, new result within established circuit QED
- **Headline:** no
- **Evidence offered in the paper:** only the second is exercised (Figs. 2-4)
- **Supplementary material:** not needed

### E-04
- **Text (verbatim):** "with an estimated rate of 100 kHz to 1 MHz for typical device parameters [24]."
- **Location:** Conclusions, p. 6
- **Type:** citation
- **Tier:** 1, standard physics or routine statement
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [24]
- **Supplementary material:** not needed

### E-05
- **Text (verbatim):** "A native flux-charge coupling would thus serve as a circuit primitive in its own right, opening direct routes to non-reciprocity, protected modes, and unconventional readout."
- **Location:** Abstract, p. 1
- **Type:** significance
- **Tier:** 1, standard physics or routine statement
- **Headline:** no
- **Evidence offered in the paper:** prospective; theory in [24]
- **References cited for it:** [24]
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Interactions that mix conjugate variables…" | A-04 |
| Abstract 2: "Capacitors connect charge to charge…" | A-01 |
| Abstract 3: "A native flux-charge coupling would thus…" | E-05 |
| Abstract 4: "In this work, we demonstrate…" | A-06, A-02 |
| Abstract 5: "Relying on parity-selection rules…" | B-04, D-01 |
| Abstract 6: "Critically, we realize…" | D-04, D-05 |
| Abstract 7: "Such unconventional interaction broadens…" | E-02 |
| Conclusions: "we demonstrated the coherent interaction…" | A-06, D-01 |
| Conclusions: "This implementation expands the toolbox…" | E-02 |
| Conclusions: "An essential component…" | D-05, E-01 |
| Conclusions: "Already in this classical-drive regime…" | E-03 |
| Conclusions: "When the charge oscillation is instead…" | E-04 |
| Conclusions: "Realizing the interaction… / Such a primitive could…" | E-02, E-05 |

## Reading list

[24] (C-001), [15] (C-002), [30] (C-003), [29] (C-004).
