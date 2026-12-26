# Phase 2: Claims registry

## Group A: Design and resilience of the circuit

### A-01
- **Text (verbatim):** "In this work, we engineer a transmonresonator system free of any detrimental unwanted transitions."
- **Location:** Abstract
- **Type:** observation
- **Tier:** 2: a broad statement about measured behaviour
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3, 4, 19; App. G
- **Supplementary material:** partly needed (App. G), available
- **Checklist items:** P-8, P-12, P-14, P-30

### A-02
- **Text (verbatim):** "Those infamous multiexcitation resonances are scarce in the computed spectrum, and the remaining ones are either canceled by the coupling symmetry, or heavily suppressed in our parameter regime"
- **Location:** Implementation, p. 3
- **Type:** model
- **Tier:** 2: computed property the experiment relies on
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b; App. C 4
- **References cited for it:** [28]
- **Supplementary material:** partly needed, available
- **Checklist items:** P-31

### A-03
- **Text (verbatim):** "Populating n photons in the resonator effectively flux-drives the transmon with θac = pφzpf"
- **Location:** Implementation, p. 3
- **Type:** quantity
- **Tier:** 2: sets the drive scale
- **Headline:** no
- **Evidence offered in the paper:** Stated values pI, pL, φzpf; App. C 3, Table II
- **Supplementary material:** partly needed, available
- **Checklist items:** P-18, P-27

### A-04
- **Text (verbatim):** "it translates into a non-perturbative cross-Kerr interaction with amplitude χz /2π = −122 kHz in the small n limit."
- **Location:** Implementation, p. 3; Table I
- **Type:** quantity
- **Tier:** 2: a measured parameter that fixes the photon scale
- **Headline:** no
- **Evidence offered in the paper:** Table I; no measurement shown
- **Supplementary material:** partly needed, available
- **Checklist items:** P-3, P-4, P-26

### A-05
- **Text (verbatim):** "Around 12.3 × 103 photons, a unique feature appears."
- **Location:** Implementation, p. 3
- **Type:** model
- **Tier:** 1: computed Floquet spectrum
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-31

## Group B: Averaged-potential model

### B-01
- **Text (verbatim):** "a high-frequency flux drive can lower the height of the average Josephson potential, until it collapses, and revives in an inverted fashion."
- **Location:** Concept, p. 2
- **Type:** model
- **Tier:** 1: standard averaging
- **Headline:** no
- **Evidence offered in the paper:** Eq. 1; App. B
- **References cited for it:** [34]
- **Supplementary material:** partly needed, available
- **Checklist items:** P-31

### B-02
- **Text (verbatim):** "Remarkably, this spectrum is almost entirely captured by the averaged model, if not for small deviations around the collapse point arising from a higher-order cos 2φ̂ correction"
- **Location:** Implementation, p. 3
- **Type:** model
- **Tier:** 2: validates the fit model
- **Headline:** no
- **Evidence offered in the paper:** Fig. 13; App. C 4
- **Depends on:** B-01
- **Supplementary material:** fully needed, available
- **Checklist items:** P-31

### B-03
- **Text (verbatim):** "In our system, we estimate at the collapse EJ2 /h = 17 MHz which is much less than the charging energy"
- **Location:** App. C 4, Eq. C12
- **Type:** quantity
- **Tier:** 1: derived number with a plain check
- **Headline:** no
- **Evidence offered in the paper:** Eq. C12
- **Supplementary material:** fully needed, available
- **Checklist items:** P-18

### B-04
- **Text (verbatim):** "the collapse and inversion of the Josephson potential is a far more general feature of Josephson circuits under strong drives"
- **Location:** Implementation, p. 3
- **Type:** model
- **Tier:** 2: claim of generality from derivation
- **Headline:** no
- **Evidence offered in the paper:** App. B
- **Depends on:** B-01
- **Supplementary material:** fully needed, available
- **Checklist items:** P-13

### B-05
- **Text (verbatim):** "This needs to be distinguished from the Stephenson-Kapitza regime"
- **Location:** Concept, p. 2
- **Type:** interpretation
- **Tier:** 1: standard distinction
- **Headline:** no
- **Evidence offered in the paper:** Text; Eq. C12
- **References cited for it:** [35], [36], [44]
- **Depends on:** B-01
- **Supplementary material:** partly needed, available
- **Checklist items:** P-31

## Group C: Spectroscopy

### C-01
- **Text (verbatim):** "First, the frequency decreases with increasing power, while simultaneously its linewidth broadens. Next, around 12.3×103 photons, the signal vanishes completely. Finally, we observe its revival"
- **Location:** Results, p. 4; Fig. 3
- **Type:** observation
- **Tier:** 2: main measured behaviour
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-22, P-25

### C-02
- **Text (verbatim):** "The fit excellently captures the evolution of the qubit frequency"
- **Location:** Results, p. 4
- **Type:** comparison
- **Tier:** 2: agreement of model and data
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-20, P-25

### C-03
- **Text (verbatim):** "The model contains a single fit parameter used for converting the resonator input power to photon number."
- **Location:** Results, p. 4
- **Type:** method
- **Tier:** 2: determines the weight of the agreement
- **Headline:** no
- **Evidence offered in the paper:** App. E 2
- **Supplementary material:** fully needed, available
- **Checklist items:** P-9, P-22

### C-04
- **Text (verbatim):** "The resonator occupation is calibrated from the fit."
- **Location:** Fig. 3 caption
- **Type:** method
- **Tier:** 2: sets the photon axis
- **Headline:** no
- **Evidence offered in the paper:** App. E 2; Fig. 17
- **Depends on:** C-03
- **Supplementary material:** fully needed, available
- **Checklist items:** P-5, P-26

### C-05
- **Text (verbatim):** "Coinciding with the separation of the fitted lines, we attribute it to a reduction of the system coherence as charge sensitivity is restored."
- **Location:** Results, p. 4
- **Type:** interpretation
- **Tier:** 2: explanation of a signal loss
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-8

### C-06
- **Text (verbatim):** "allowing us to interpret the three regimes in power as the flattening, collapse and inversion of the Josephson potential."
- **Location:** Results, p. 4
- **Type:** interpretation
- **Tier:** 3: the central interpretation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3 and fit
- **Depends on:** C-01, C-02
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-13

### C-07
- **Text (verbatim):** "While in the inverted regime we measure α/2π ≈ −EC /h, near the collapse |α| goes down, as expected when going from the transmon to the Cooper-pair box limit"
- **Location:** Results, p. 4; App. F
- **Type:** quantity
- **Tier:** 1: secondary quantity
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3 faint line; Fig. 18
- **Depends on:** C-01
- **Supplementary material:** fully needed, available
- **Checklist items:** P-3, P-24

### C-08
- **Text (verbatim):** "the ability to resolve the transition over such a wide range of powers demonstrates the robustness of our circuit to multiexcitation resonances."
- **Location:** Results, p. 4
- **Type:** interpretation
- **Tier:** 2: inference about resonances
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-30

### C-09
- **Text (verbatim):** "Through spectroscopy and readout experiments, we confirm that the driven potential goes to zero and inverts as the power increases."
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 3: the paper's central result
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3 and 4
- **Depends on:** C-06, D-04
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-13, P-14

### C-10
- **Text (verbatim):** "spectroscopy experiment, which shows the qubit frequency going down to zero and recovering for increasing drive power."
- **Location:** Introduction, p. 1
- **Type:** observation
- **Tier:** 2: statement of what was observed
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-19

## Group D: Readout

### D-01
- **Text (verbatim):** "around 12.3 × 103 photons, the readout signal for all observed states suddenly crosses zero and subsequently recovers with opposite sign."
- **Location:** Results, p. 5; Fig. 4b
- **Type:** observation
- **Tier:** 2: main measured behaviour
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b; Fig. 14
- **Supplementary material:** partly needed, available
- **Checklist items:** P-10, P-28

### D-02
- **Text (verbatim):** "there is a clear agreement between simulation and data."
- **Location:** Results, p. 5
- **Type:** comparison
- **Tier:** 2: agreement with one free scale
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b,c; App. D
- **Depends on:** D-01
- **Supplementary material:** fully needed, available
- **Checklist items:** P-11, P-28

### D-03
- **Text (verbatim):** "integration is only performed at the end to ensure probing the dressed states with the resonator in steady state."
- **Location:** Results, p. 5
- **Type:** method
- **Tier:** 1: routine timing choice
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a; Fig. 15
- **Supplementary material:** partly needed, available
- **Checklist items:** P-9

### D-04
- **Text (verbatim):** "The complete inversion of the readout signal, proportional to cos φ̂ according to Eq. (2), is a key signature of the localization of the transmon in the π-phase state, providing unequivocal evidence of the dynamical stabilization of the circuit in the inverted pendulum position."
- **Location:** Results, p. 5
- **Type:** interpretation
- **Tier:** 3: decisive claim for inversion
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4
- **Depends on:** D-01, D-02
- **Supplementary material:** partly needed, available
- **Checklist items:** P-8, P-12, P-28, P-29

### D-05
- **Text (verbatim):** "The inversion corresponds to the stabilization of the transmon at its unstable equilibrium point, directly analogous to an inverted pendulum."
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 3: physical meaning of the headline result
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4; Fig. 1
- **Depends on:** D-04
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-14

### D-06
- **Text (verbatim):** "population is transferred to other states, as a consequence of drive-induced transitions involving spurious extrinsic degrees of freedom"
- **Location:** Results, p. 5
- **Type:** interpretation
- **Tier:** 2: origin of observed transfers
- **Headline:** no
- **Evidence offered in the paper:** App. G
- **References cited for it:** [16]
- **Supplementary material:** fully needed, available
- **Checklist items:** P-30

### D-07
- **Text (verbatim):** "we observe an increase in the population of higher excited states, which can be well understood through the dynamical collapse of the potential"
- **Location:** Results, p. 5
- **Type:** interpretation
- **Tier:** 2: origin of observed populations
- **Headline:** no
- **Evidence offered in the paper:** App. D 3
- **Depends on:** D-01
- **Supplementary material:** fully needed, available
- **Checklist items:** P-29

## Group E: Appendix results: readout performance, pulses, transitions

### E-01
- **Text (verbatim):** "We find an optimal fidelity of 98.9% for a pulse duration of 332 ns."
- **Location:** App. E 1; Fig. 16
- **Type:** quantity
- **Tier:** 1: measured figure of merit
- **Headline:** no
- **Evidence offered in the paper:** Fig. 16
- **Supplementary material:** fully needed, available
- **Checklist items:** P-3, P-15

### E-02
- **Text (verbatim):** "This points towards a significant measurement-induced relaxation"
- **Location:** App. E 1
- **Type:** interpretation
- **Tier:** 2: cause of an error term
- **Headline:** no
- **Evidence offered in the paper:** Error budget with an assumed driven T1
- **References cited for it:** [68-70]
- **Depends on:** E-01
- **Supplementary material:** fully needed, available
- **Checklist items:** P-8

### E-03
- **Text (verbatim):** "to minimize leakage to non-computational states by diabatically traversing activated multi-excitation resonances"
- **Location:** App. E 1
- **Type:** method
- **Tier:** 2: claimed effect of a pulse shape
- **Headline:** no
- **Evidence offered in the paper:** Fig. 12
- **Depends on:** E-07
- **Supplementary material:** fully needed, available
- **Checklist items:** P-6, P-30

### E-04
- **Text (verbatim):** "does not impact the analysis, since the distributions for |0⟩ and |1⟩ are affected in the same way."
- **Location:** App. D 1
- **Type:** method
- **Tier:** 1: processing choice
- **Headline:** no
- **Evidence offered in the paper:** Fig. 14
- **Supplementary material:** fully needed, available
- **Checklist items:** P-11

### E-05
- **Text (verbatim):** "the majority of the drive-induced state transitions observed in our system are of extrinsic origin."
- **Location:** App. G
- **Type:** interpretation
- **Tier:** 2: classification of transitions
- **Headline:** no
- **Evidence offered in the paper:** Fig. 19
- **References cited for it:** [16]
- **Supplementary material:** fully needed, available
- **Checklist items:** P-30

### E-06
- **Text (verbatim):** "Indeed, in ref. [32] they show theoretically that the parity lifetime can become on the order of 100 ns after crossing the collapse point in a flux-driven transmon."
- **Location:** App. G
- **Type:** citation
- **Tier:** 1: imported result
- **Headline:** no
- **Evidence offered in the paper:** Citation
- **References cited for it:** [32]
- **Supplementary material:** fully needed, available
- **Checklist items:** P-8

### E-07
- **Text (verbatim):** "gaps smaller than 1 MHz are traversed diabatically."
- **Location:** Fig. 12 caption
- **Type:** model
- **Tier:** 1: Landau-Zener estimate
- **Headline:** no
- **Evidence offered in the paper:** Fig. 12
- **References cited for it:** [45]
- **Supplementary material:** fully needed, available
- **Checklist items:** P-31

## Group F: Significance and outlook

### F-01
- **Text (verbatim):** "This result reveals a new limitation of strongly driven superconducting circuits beyond drive-induced transitions."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2: novelty statement in the abstract
- **Headline:** yes
- **Evidence offered in the paper:** Conclusion
- **Depends on:** C-09
- **Supplementary material:** not needed
- **Checklist items:** P-14

### F-02
- **Text (verbatim):** "we present an experiment which, to the best of our knowledge, gives the first evidence of this phenomenon."
- **Location:** Concept, p. 2
- **Type:** significance
- **Tier:** 2: priority statement
- **Headline:** yes
- **Evidence offered in the paper:** Asserted
- **Depends on:** C-09
- **Supplementary material:** not needed
- **Checklist items:** P-14

### F-03
- **Text (verbatim):** "opens up novel avenues for the control of superconducting circuits, and the autonomous stabilization of noise-resilient quantum states."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2: outlook
- **Headline:** no
- **Evidence offered in the paper:** Conclusion and outlook
- **References cited for it:** [30-32]
- **Depends on:** C-09
- **Supplementary material:** not needed
- **Checklist items:** P-14

### F-04
- **Text (verbatim):** "our circuit uniquely produces an effective cos 2φ̂ contribution at higher order of the potential averaging"
- **Location:** Conclusion and outlook
- **Type:** significance
- **Tier:** 2: comparative claim
- **Headline:** no
- **Evidence offered in the paper:** App. C 4
- **References cited for it:** [30-32]
- **Depends on:** B-03
- **Supplementary material:** partly needed, available
- **Checklist items:** P-14

### F-05
- **Text (verbatim):** "Fortunately, standard control techniques can alleviate these limitations."
- **Location:** Conclusion and outlook
- **Type:** significance
- **Tier:** 2: forward-looking claim
- **Headline:** no
- **Evidence offered in the paper:** Asserted
- **References cited for it:** [13]
- **Depends on:** F-01
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Superconducting circuits embedding..." | background, no claim |
| Abstract 2: "Although increasing the drive power..." | background, no claim |
| Abstract 3: "While careful choice of circuit..." | background, no claim |
| Abstract 4: "In this work, we engineer..." | A-01, A-02 |
| Abstract 5: "This resilience enables us..." | A-01, C-06, C-09 |
| Abstract 6: "Through spectroscopy and readout..." | C-09, C-01, D-01 |
| Abstract 7: "The inversion corresponds to..." | D-05, D-04 |
| Abstract 8: "This result reveals a new limitation..." | F-01 |
| Abstract 9: "In addition, the dynamical renormalization..." | F-03 |
| Concept: "In the following, we present an experiment..." | F-02 |
| Conclusion: "In summary, we have implemented..." | A-01, A-02 |
| Conclusion: "Its exceptional resilience has allowed us..." | C-09 |
| Conclusion: "Through spectroscopy, we measure..." | C-01, C-02 |
| Conclusion: "A readout experiment reveals..." | D-01, D-04 |
| Conclusion: "Contrary to tuning the static flux..." | D-05, B-05 |
| Outlook: "The collapse and inversion... sets a new limitation..." | F-01 |
| Outlook: implications (charge sensitivity, Landau-Zener, dephasing) | C-05, E-07, F-01 |
| Outlook: "Fortunately, standard control techniques..." | F-05 |
| Outlook: "The robustness of our circuit..." | F-04 |
| Outlook: "This paves the way..." | F-04, F-03 |

## Reading list for Phase 4

Refs 32, 29, 16, 28 (high priority), ref 30 (theoretical basis of the cos 2φ route), and the uncited work of Wilson et al. 2007, on which claim F-02 turns.
