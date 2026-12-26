# Phase 2: Claims registry

## Group A: Framework and autonomy

### A-01
- **Text (verbatim):** "we alleviate this bottleneck by introducing a fully autonomous tuning pipeline for existing crossbar chips designed to benchmark semiconductor spin qubits"
- **Location:** Abstract, p. 1
- **Type:** method
- **Tier:** 2, new result in an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1-4, Tables S1-S3
- **Supplementary material:** partly needed, available
- **Checklist items:** P-8, P-10

### A-02
- **Text (verbatim):** "ANITA models each QARPET tile, schematised in Fig. 1a, as an extended finite-state machine (EFSM); the outcome of various tuning tasks induces state transitions, upon which new tasks are scheduled and tuning resumes with dynamically updated parameters."
- **Location:** Introduction, p. 2
- **Type:** method
- **Tier:** 1, standard method or value
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1c, Table S3
- **Supplementary material:** partly needed, available

### A-03
- **Text (verbatim):** "a stage failure automatically triggers a fallback to an earlier stage, which needn’t be the immediately preceding one"
- **Location:** Introduction, p. 2; Fig. 1c
- **Type:** method
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Table S3; the paper says the paths were not invoked
- **Supplementary material:** partly needed: code, not available
- **Checklist items:** P-1, P-8

### A-04
- **Text (verbatim):** "From a ‘cold start’, supplying only generic parameters and search bounds informed by similar devices (Table S1)"
- **Location:** Introduction, p. 3
- **Type:** method
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Table S1
- **Supplementary material:** partly needed, available
- **Checklist items:** P-6, P-10

## Group B: Sensor and double-dot tuning

### B-01
- **Text (verbatim):** "ANITA employs Bayesian optimisation with a single score function across the sensor’s full parameter space."
- **Location:** Charge sensor tuning, p. 4
- **Type:** method
- **Tier:** 1, standard method or value
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a-c, S4
- **Supplementary material:** partly needed, available

### B-02
- **Text (verbatim):** "The score correctly penalises spurious peak features, as seen in the top two panels."
- **Location:** Fig. 2b caption, p. 5
- **Type:** observation
- **Tier:** 1, standard method or value
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a, 2b, S8
- **Supplementary material:** partly needed, available

### B-03
- **Text (verbatim):** "ANITA uses a neural network to extract multiple relevant CSD features, which collectively quantify proximity to the target voltage configuration."
- **Location:** Double quantum dot tuning, p. 6
- **Type:** method
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2d, 2e, S5, S14
- **Supplementary material:** partly needed, available

### B-04
- **Text (verbatim):** "as charge is depleted on the remaining dot, it rises smoothly to at most 0.15 + 0.20 + 0.20 = 0.55."
- **Location:** Double quantum dot tuning, p. 6
- **Type:** quantity
- **Tier:** 1, standard method or value
- **Headline:** no
- **Evidence offered in the paper:** Eq. 2-3, S2-S3, Fig. 2d
- **Supplementary material:** partly needed, available
- **Checklist items:** P-6

### B-05
- **Text (verbatim):** "the same distance terms raise the score towards 0.45 + 0.20 + 0.20 = 0.85, at which point single-hole occupancy is near-guaranteed."
- **Location:** Double quantum dot tuning, p. 6
- **Type:** interpretation
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12

### B-06
- **Text (verbatim):** "ANITA bypasses these charge-counting subroutines [29, 30, 60], while concurrently optimising barrier gate voltages to achieve an adequate tunnel-coupling"
- **Location:** Double quantum dot tuning, p. 6
- **Type:** method
- **Tier:** 1, standard method or value
- **Headline:** no
- **Evidence offered in the paper:** Eq. 2, Fig. 2d, S5
- **Supplementary material:** partly needed, available

### B-07
- **Text (verbatim):** "the absence of large jumps over the objective landscape also relieves the need for non-stationary Gaussian process kernels"
- **Location:** Double quantum dot tuning, p. 6-8
- **Type:** interpretation
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-5

## Group C: Charge state, blockade and singlet-triplet qubit

### C-01
- **Text (verbatim):** "Upon reaching the last-hole regime, ANITA identifies the (1,1)–(0,2) interdot charge transition for qubit operation."
- **Location:** p. 8; Fig. 3a
- **Type:** observation
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a, 3b
- **Supplementary material:** not needed

### C-02
- **Text (verbatim):** "Bimodality in the distribution for one of the two pulsing directions (orange) is caused by a spin-triplet state inhibiting charge tunnelling between operating and readout voltage points."
- **Location:** Fig. 3c caption, p. 7
- **Type:** interpretation
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c, 3e, 3f
- **Supplementary material:** not needed
- **Checklist items:** P-3

### C-03
- **Text (verbatim):** "These oscillations are predominantly driven by g-factor differences between the two quantum dots [67]."
- **Location:** Qubit tuning, p. 8
- **Type:** interpretation
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** citation [67]
- **References cited for it:** [67]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-6

### C-04
- **Text (verbatim):** "ANITA fine-tunes B1 and B2 using a Nelder-Mead optimiser to enhance oscillation visibility, leading to the oscillations shown in Fig. 3f."
- **Location:** Qubit tuning, p. 8
- **Type:** observation
- **Tier:** 1, standard method or value
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3d-f
- **Supplementary material:** not needed

### C-05
- **Text (verbatim):** "our pipeline autonomously tunes up a singlet-triplet qubit"
- **Location:** Abstract, p. 1
- **Type:** observation
- **Tier:** 2, new result in an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1d, 3
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-9

## Group D: Loss-DiVincenzo qubits

### D-01
- **Text (verbatim):** "Initialisation (tramp in) and readout (tramp out) ramp times are automatically calibrated to achieve diabatic passage through the ST− anticrossing, and adiabatic passage through the ST0 anticrossing (white star). This results in |↑↓⟩ preparation and a predominantly unblocked readout signal"
- **Location:** Fig. 4a caption, p. 9
- **Type:** interpretation
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a, 4b, S17
- **Supplementary material:** partly needed, available
- **Checklist items:** P-4

### D-02
- **Text (verbatim):** "A statistical test against the off-resonant background produces large z-scores for detecting these frequencies (turquoise and magenta)."
- **Location:** Fig. 4b caption, p. 9
- **Type:** observation
- **Tier:** 1, standard method or value
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b
- **Supplementary material:** not needed

### D-03
- **Text (verbatim):** "ANITA detects this change using a statistical test, which is more robust to non-stationary noise and baseline drift than conventional thresholding and peak detection"
- **Location:** p. 9
- **Type:** comparison
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. S10
- **Supplementary material:** partly needed, available
- **Checklist items:** P-5

### D-04
- **Text (verbatim):** "our pipeline autonomously tunes up a singlet-triplet qubit and a pair of Loss-DiVincenzo qubits."
- **Location:** Abstract, p. 1
- **Type:** observation
- **Tier:** 2, new result in an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4a, 4b, 4d left
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-8, P-9

## Group E: X-gate optimisation

### E-01
- **Text (verbatim):** "the best-scoring particle improved by ≈ 43% between iterations 0 and 10, with the median score across particles improving by nearly 500%."
- **Location:** p. 10
- **Type:** quantity
- **Tier:** 1, standard method or value
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c, S6
- **Supplementary material:** partly needed, available
- **Checklist items:** P-6

### E-02
- **Text (verbatim):** "Using the PSO module of ANITA, it is possible to achieve a marked improvement in the visibility and coherence of Rabi oscillations on a time scale of ∼20 minutes, leading to the oscillations shown in Fig. 4d (right)."
- **Location:** p. 10
- **Type:** comparison
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c, 4d, S6, S7
- **Depends on:** E-01
- **Supplementary material:** partly needed, available
- **Checklist items:** P-6, P-7, P-11

### E-03
- **Text (verbatim):** "Rabi oscillations measured for two Loss–DiVincenzo qubits directly after identifying Larmor resonances (left) and following optimisation (right). Marker colours correspond to lower and upper driving frequencies, as in (b)."
- **Location:** Fig. 4d caption, p. 9
- **Type:** observation
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b, 4d, S6, S7
- **Supplementary material:** partly needed, available
- **Checklist items:** P-6, P-7

### E-04
- **Text (verbatim):** "For X gate calibration, ANITA offers a lightweight alternative to the CMA-ES algorithm used in Ref. [37]"
- **Location:** p. 9
- **Type:** comparison
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-5

### E-05
- **Text (verbatim):** "Because t is recomputed at every evaluation, the score is also invariant to offset and gain changes in the sensor signal"
- **Location:** Methods, p. 15
- **Type:** method
- **Tier:** 1, standard method or value
- **Headline:** no
- **Evidence offered in the paper:** Eq. 7-10
- **Supplementary material:** not needed

## Group F: Neural networks and generality

### F-01
- **Text (verbatim):** "All models are trained using exclusively simulated data, generated using QArray [57, 58]."
- **Location:** Methods, p. 12
- **Type:** method
- **Tier:** 1, standard method or value
- **Headline:** no
- **Evidence offered in the paper:** S5, Table S4
- **Supplementary material:** partly needed, available

### F-02
- **Text (verbatim):** "184 of the 200 images (92%) are assigned the correct regime among ‘Left Dot’, ‘Right Dot’ and ‘Both Dots’."
- **Location:** S6, S-32
- **Type:** quantity
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. S14
- **Supplementary material:** partly needed, available
- **Checklist items:** P-12

### F-03
- **Text (verbatim):** "In all 40 cases where a transition line family is absent, the model correctly predicts a single dot regime and di ≈ 1."
- **Location:** S6, S-32
- **Type:** quantity
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. S14
- **Supplementary material:** partly needed, available
- **Checklist items:** P-6

### F-04
- **Text (verbatim):** "Precision and recall at a detection threshold of 0.540 are 0.980 and 0.964, respectively."
- **Location:** S6, S-32
- **Type:** quantity
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. S15
- **Supplementary material:** partly needed, available
- **Checklist items:** P-12

### F-05
- **Text (verbatim):** "our methods are immediately extensible, provided the measurements supplied for scoring retain the same dimensionality."
- **Location:** Discussion, p. 11
- **Type:** significance
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-8

### F-06
- **Text (verbatim):** "the use of computationally efficient models means that ANITA could be readily implemented on field-programmable gate arrays, enabling low-latency control in the future."
- **Location:** Discussion, p. 11
- **Type:** significance
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** parameter counts only (Table S5)
- **Supplementary material:** partly needed, available
- **Checklist items:** P-5

## Group G: Runtime, significance and citations

### G-01
- **Text (verbatim):** "we demonstrate the autonomous tune-up of both singlet–triplet and Loss–DiVincenzo spin qubits in one tile of QARPET within 1 hour."
- **Location:** Introduction, p. 3; Discussion, p. 10
- **Type:** quantity
- **Tier:** 2, new result in an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1d
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-10

### G-02
- **Text (verbatim):** "In demonstrating this, we establish the machine learning tools toward high-throughput spin qubit characterisation, providing a route to the accelerated development of quantum computing platforms."
- **Location:** Abstract, p. 1
- **Type:** significance
- **Tier:** 2, new result in an established framework
- **Headline:** yes
- **Evidence offered in the paper:** whole paper
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-9

### G-03
- **Text (verbatim):** "it eliminates the need for human supervision, allowing tune-ups to be executed back-to-back and around the clock, facilitating faster characterisation."
- **Location:** Discussion, p. 10
- **Type:** significance
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** one run
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-9, P-10

### G-04
- **Text (verbatim):** "ANITA integrates multiple tuning stages within a single closed-loop pipeline, offloading coordination that a patchwork of prior tuning methods [18, 26, 34, 35, 40, 59] would otherwise require a human operator to perform."
- **Location:** Discussion, p. 10
- **Type:** comparison
- **Tier:** 1, standard method or value
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1
- **Supplementary material:** not needed

### G-05
- **Text (verbatim):** "QARPET grants statistical access to qubit properties at relevant length-scales, though it does not inherently alleviate the time cost of spin-qubit tuning."
- **Location:** Introduction, p. 2
- **Type:** citation
- **Tier:** 1, standard method or value
- **Headline:** no
- **Evidence offered in the paper:** citation [49]
- **References cited for it:** [49]
- **Supplementary material:** not needed

### G-06
- **Text (verbatim):** "Recently, a search over Latin hypercube sampled barrier voltage configurations was shown to be sufficient for finding Pauli spin-blockade [40], and we employ this method here."
- **Location:** Qubit tuning, p. 8
- **Type:** citation
- **Tier:** 1, standard method or value
- **Headline:** no
- **Evidence offered in the paper:** citation [40]
- **References cited for it:** [40]
- **Supplementary material:** not needed

### G-07
- **Text (verbatim):** "The use of this module has been central in systematically studying decoherence sweet spots as a function of magnetic field orientation [69]."
- **Location:** p. 10
- **Type:** citation
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** citation [69]
- **References cited for it:** [69]
- **Supplementary material:** not needed
- **Checklist items:** P-5

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Scaling spin-based quantum processors…" | G-05 (motivation) |
| Abstract 2: "Quantifying this performance…" | G-05 (motivation) |
| Abstract 3: "Repeated manual measurements…" | G-05 (motivation) |
| Abstract 4: "Here, we alleviate this bottleneck…" | A-01 |
| Abstract 5: "Using classical computer vision methods…" | B-01, B-03, C-05, D-04 |
| Abstract 6: "In demonstrating this…" | G-02 |
| Discussion p. 10: "In this work, we presented…" | A-01, G-01 |
| Discussion p. 10: "The key advantage…" | G-03 |
| Discussion p. 10: "ANITA integrates multiple…" | G-04, A-02 |
| Discussion p. 10-11: "All machine learning models…" | F-01 |
| Discussion p. 11: "In devices with gate counts…" | F-05 |
| Discussion p. 11: "Furthermore, the use of computationally…" | F-06 |
| Discussion p. 11: "An important next step…", "Fallback paths…" | A-03, G-02 |
| Discussion p. 11: "Data accumulated…", "We envisage…", "Ultimately…" | outlook, no testable claim |

## Reading list

[41], [40], [49], [69] (high); [68], [67] (claims D-01, C-03).
