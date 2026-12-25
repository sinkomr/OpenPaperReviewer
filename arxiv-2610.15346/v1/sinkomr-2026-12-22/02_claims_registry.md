# Phase 2: Claims registry

## Group A: Memristive unit and pseudospin states

### A-01
- **Text (verbatim):** "Experiments establish binary conductance states as Ising-type pseudospins"
- **Location:** Abstract; Sec. II A
- **Type:** observation
- **Tier:** 2, new use of a known kind of circuit element
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2a-c; Eq. 1; Supplementary [46]
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-9, P-13, P-19

### A-02
- **Text (verbatim):** "The resistance evolves under the applied voltage according to the threshold rule [2, 40]"
- **Location:** Sec. II A, Eq. 2
- **Type:** citation
- **Tier:** 1, a standard model
- **Headline:** no
- **Evidence offered in the paper:** Eq. 2
- **References cited for it:** [2], [40]
- **Supplementary material:** not needed
- **Checklist items:** P-20

### A-03
- **Text (verbatim):** "The measured current–voltage response shows hysteretic switching between GH and GL (Fig. 2b,c)."
- **Location:** Sec. II A
- **Type:** observation
- **Tier:** 1, routine for a threshold element
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-17

### A-04
- **Text (verbatim):** "Cycle-resolved measurements of all 36 units further demonstrate reproducible programming and readout, with consistently separated high- and low-conductance states across the array"
- **Location:** Sec. II A
- **Type:** observation
- **Tier:** 2, array-level reproducibility
- **Headline:** no
- **Evidence offered in the paper:** Supplementary [46]
- **Depends on:** A-03
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-13, P-19

### A-05
- **Text (verbatim):** "Thus, mi is an electrically programmed, voltage-history-dependent circuit variable whose evolution is controlled by threshold crossings."
- **Location:** Sec. II A
- **Type:** interpretation
- **Tier:** 1, follows from the circuit design
- **Headline:** no
- **Evidence offered in the paper:** Eq. 2; Fig. 2a-c
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-9

## Group B: Feedback-selected order and domain walls

### B-01
- **Text (verbatim):** "show that signed feedback between units selects uniform or staggered pseudospin order."
- **Location:** Abstract
- **Type:** observation
- **Tier:** 2, experimental demonstration of a designed ordering rule
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2d-g (schematics and numerics); Supplementary [46]
- **Depends on:** A-01
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-9, P-13

### B-02
- **Text (verbatim):** "Coupled-unit measurements confirm these local ordering rules: inverter-assisted feedback produces identical neighboring readout states, whereas direct feedback produces alternating low and high states."
- **Location:** Sec. II B
- **Type:** observation
- **Tier:** 2, the experimental basis of B-01
- **Headline:** no
- **Evidence offered in the paper:** Supplementary [46]
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-9

### B-03
- **Text (verbatim):** "For ξ = +1, the largest growth rate occurs at q = 0, so the feedback selects a uniform spatial mode. For ξ = −1 in a periodic chain with even N , the maximum shifts to q = π, selecting a staggered mode."
- **Location:** Sec. II B, Eqs. 3-5
- **Type:** model
- **Tier:** 1, elementary linear stability
- **Headline:** no
- **Evidence offered in the paper:** Eqs. 3-5, 21-23
- **Supplementary material:** not needed
- **Checklist items:** P-4

### B-04
- **Text (verbatim):** "Numerical integration of Eq. (3) using these circuit parameters shows that the ξ = +1 configuration amplifies the q = 0 mode and evolves towards a uniform pattern (Fig. 2e)"
- **Location:** Sec. II B
- **Type:** model
- **Tier:** 1, follows from B-03
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2e,g
- **Depends on:** B-03
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-2

### B-05
- **Text (verbatim):** "setting rpin > 1 selectively weakens the reversal-promoting feedback across the interface. The same-domain feedback then dominates, suppressing boundary-unit switching and pinning each wall"
- **Location:** Sec. II C
- **Type:** model
- **Tier:** 1, elementary balance of couplings
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2h,i,k
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-4

### B-06
- **Text (verbatim):** "Thus, increasing gU promotes depinning and annihilation, whereas increasing rpin favors pinning."
- **Location:** Sec. II C; abstract 'controllable domain-wall motion'
- **Type:** model
- **Tier:** 2, new circuit-model result
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2i-k
- **Depends on:** B-05
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-2, P-14

## Group C: 2D competition and recovery

### C-01
- **Text (verbatim):** "At small RU , the strong collective channel predominantly selects the uniform state. Increasing RU weakens this contribution, allowing the fixed negative NN feedback to select the staggered state"
- **Location:** Sec. III, Fig. 3a
- **Type:** model
- **Tier:** 1, competition of two couplings
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a,c; Eqs. 7-8
- **Supplementary material:** not needed
- **Checklist items:** P-2

### C-02
- **Text (verbatim):** "Bootstrap resampling gives a median crossover resistance of RU∗ ≃ 1365 Ω"
- **Location:** Sec. III, Fig. 3b
- **Type:** quantity
- **Tier:** 1, a simulation statistic
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-14

### C-03
- **Text (verbatim):** "Its displacement from the homogeneous linear-mode estimate, … results from the additional uniform-mode contribution of the common periodic drive."
- **Location:** Sec. III
- **Type:** interpretation
- **Tier:** 2, a causal statement about the model
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-8

### C-04
- **Text (verbatim):** "At RU = 1410 Ω, both target patterns remain reliably recoverable after eight site flips"
- **Location:** Sec. III, Fig. 3e-g
- **Type:** model
- **Tier:** 1, a simulation result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3e-g
- **Supplementary material:** not needed
- **Checklist items:** P-14

### C-05
- **Text (verbatim):** "The crossover regime also enables the same feedback setting to return to either selected collective pattern after pseudospin perturbations."
- **Location:** Sec. III; abstract 'pattern recovery'
- **Type:** interpretation
- **Tier:** 2, an associative-memory-like statement
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3d-g
- **Depends on:** C-04
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-8

### C-06
- **Text (verbatim):** "Figure 3d identifies a contiguous operating region in which this shared reliability exceeds 0.90."
- **Location:** Sec. III
- **Type:** model
- **Tier:** 1, a simulation result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3d
- **Supplementary material:** not needed
- **Checklist items:** P-15

## Group D: Symmetry encoding and theory

### D-01
- **Text (verbatim):** "The AFM rule assigns equivalent diagonal-hopping environments to the two sublattices, whereas the AM rule relates their diagonal-hopping environments by a 90◦ crystal rotation."
- **Location:** Sec. IV
- **Type:** method
- **Tier:** 1, definition of the rules
- **Headline:** no
- **Evidence offered in the paper:** Eqs. 17-19; Fig. 4e,i
- **Supplementary material:** not needed
- **Checklist items:** P-4

### D-02
- **Text (verbatim):** "which protects the exact twofold degeneracy along X–M –Y ."
- **Location:** Sec. IV A, Eqs. 14-15, 29-39
- **Type:** model
- **Tier:** 2, a symmetry derivation
- **Headline:** no
- **Evidence offered in the paper:** Eqs. 29-39
- **Supplementary material:** not needed
- **Checklist items:** P-4

### D-03
- **Text (verbatim):** "the opposite-pseudospin branches are generally split at the same generic momentum but satisfy E+ (k) = E− (C4z k)."
- **Location:** Sec. IV A, Eqs. 16, 40-45
- **Type:** model
- **Tier:** 2, a symmetry derivation
- **Headline:** no
- **Evidence offered in the paper:** Eqs. 40-45; Fig. 4j,k
- **Supplementary material:** not needed
- **Checklist items:** P-4

### D-04
- **Text (verbatim):** "The state reversal Tm changes the resulting circuit configuration, and no sublattice-exchanging spatial operation restores it, consistent with broken effective time-reversal symmetry."
- **Location:** Sec. IV B, after Eq. 20
- **Type:** model
- **Tier:** 2, the symmetry basis of the FM analog
- **Headline:** no
- **Evidence offered in the paper:** Eqs. 17, 20
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-10

### D-05
- **Text (verbatim):** "A symmetry encoder combines measured conductance patterns with sublattice labels and a selected symmetry rule to configure a fixed transport layer, implementing circuit analogs of ferromagnetic, antiferromagnetic, and altermagnetic transport symmetries."
- **Location:** Abstract
- **Type:** method
- **Tier:** 2, new circuit analog
- **Headline:** yes
- **Evidence offered in the paper:** Eqs. 17-20; Figs. 4, 5
- **Depends on:** D-01, D-04
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-10

## Group E: Transport experiments

### E-01
- **Text (verbatim):** "each programmed transport circuit realizes the corresponding low-energy two-band sector of the unified model"
- **Location:** Sec. IV B
- **Type:** method
- **Tier:** 2, links experiment to theory
- **Headline:** no
- **Evidence offered in the paper:** Sec. VII D, E; Fig. 4
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-5, P-20

### E-02
- **Text (verbatim):** "The experimentally reconstructed branches reproduce the characteristic FM-, AFM- and AM-type spectral relations along the Γ–X–M –Y –Γ path"
- **Location:** Sec. IV B; Sec. I
- **Type:** comparison
- **Tier:** 2, the experimental test of the theory
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4d,h,l
- **Depends on:** E-01
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-5, P-12, P-20

### E-03
- **Text (verbatim):** "The FM-type response is pseudospin-polarized"
- **Location:** Fig. 4 caption
- **Type:** observation
- **Tier:** 2, a spin-like property claimed from measurement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4d
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-5

### E-04
- **Text (verbatim):** "the AFM-type response exhibits twofold degeneracy along the X–M–Y boundary."
- **Location:** Fig. 4 caption
- **Type:** observation
- **Tier:** 1, expected for this lattice
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4h
- **Supplementary material:** not needed
- **Checklist items:** P-6

### E-05
- **Text (verbatim):** "The AM-type response instead shows momentum-dependent pseudospin splitting, with the two sectors related by a C4z rotation."
- **Location:** Fig. 4 caption
- **Type:** observation
- **Tier:** 2, the altermagnetic signature
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4l
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-12

### E-06
- **Text (verbatim):** "excitation at neighboring A- and B-sublattice sites produces voltage profiles with different amplitudes but the same preferred spreading direction"
- **Location:** Sec. IV C
- **Type:** observation
- **Tier:** 1, expected for this lattice
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5a
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-17

### E-07
- **Text (verbatim):** "The resulting voltage profiles exhibit preferred directions separated by approximately 90◦ (Fig. 5c)"
- **Location:** Sec. IV C
- **Type:** observation
- **Tier:** 1, expected for rotated diagonals
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5c
- **Supplementary material:** not needed
- **Checklist items:** P-6

### E-08
- **Text (verbatim):** "Although the antiferromagnetic and altermagnetic encodings share a compensated pattern, their distinct voltage spreading illustrates how programmed circuit symmetry affects transport."
- **Location:** Abstract
- **Type:** observation
- **Tier:** 2, headline measurement
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5b,c
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-9

### E-09
- **Text (verbatim):** "Reconstructed spectra and measured voltage distributions resolve the distinct signatures of these three transport analogs in momentum and real space."
- **Location:** Sec. I
- **Type:** comparison
- **Tier:** 2, headline measurement
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 4d,h,l; 5
- **Depends on:** E-02
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-10

### E-10
- **Text (verbatim):** "A cutoff-dependence analysis confirmed that the value 10−10 lies within the full-rank interval and does not discard any measured singular mode"
- **Location:** Sec. VII E
- **Type:** method
- **Tier:** 1, routine numerical check
- **Headline:** no
- **Evidence offered in the paper:** Supplementary [46]
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-12

## Group F: Reservoir computing

### F-01
- **Text (verbatim):** "Device-calibrated simulations show that memristive dynamics generates history-dependent features for reservoir computing."
- **Location:** Abstract; Sec. V
- **Type:** model
- **Tier:** 2, simulated application
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6; Sec. VII F
- **Depends on:** A-01
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-2, P-21

### F-02
- **Text (verbatim):** "The 120-unit numerical reservoir achieves a mean test accuracy of 93.11% over ten independent realizations, each evaluated on the complete 10,000-image test set"
- **Location:** Sec. V
- **Type:** quantity
- **Tier:** 1, within the range of linear readouts on this task
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6h
- **Supplementary material:** not needed
- **Checklist items:** P-14

### F-03
- **Text (verbatim):** "This reduction shows that the time-dependent conductance evolution transforms the column sequence into discriminative final-state features."
- **Location:** Sec. V
- **Type:** interpretation
- **Tier:** 2, attribution of performance to device dynamics
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6h
- **Depends on:** F-02
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-21

### F-04
- **Text (verbatim):** "The numerical reservoir therefore produces a compact 120-dimensional representation with performance comparable to that of the full pixel input."
- **Location:** Sec. V
- **Type:** comparison
- **Tier:** 1, comparison of linear readouts
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6h
- **Depends on:** F-02
- **Supplementary material:** not needed
- **Checklist items:** P-14

### F-05
- **Text (verbatim):** "The mean accuracy generally increases with the number of simulated units (Fig. 6i)"
- **Location:** Sec. V
- **Type:** model
- **Tier:** 1, expected with more features
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6i
- **Supplementary material:** not needed
- **Checklist items:** P-14

### F-06
- **Text (verbatim):** "This result identifies the relative timing between the column input and device-state evolution as a key design parameter."
- **Location:** Sec. V
- **Type:** interpretation
- **Tier:** 2, a design conclusion
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** F-01
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-15

## Group G: Framing and significance

### G-01
- **Text (verbatim):** "This difference enables altermagnets to exhibit momentum-dependent spin splitting and anisotropic transport despite their magnetic compensation [26–28]."
- **Location:** Sec. I
- **Type:** citation
- **Tier:** 1, established theory
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [26]-[28]
- **Supplementary material:** not needed
- **Checklist items:** P-9

### G-02
- **Text (verbatim):** "Its history-dependent dynamics retain information from preceding inputs and generate nonlinear features, providing the memory and nonlinearity required for physical reservoir computing [41–45]."
- **Location:** Sec. I
- **Type:** citation
- **Tier:** 1, established
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [41]-[45]
- **Supplementary material:** not needed
- **Checklist items:** P-21

### G-03
- **Text (verbatim):** "These stages establish a modular architecture that links collective pseudospin ordering to symmetry-programmable transport."
- **Location:** Sec. I
- **Type:** significance
- **Tier:** 2, a system-level claim
- **Headline:** no
- **Evidence offered in the paper:** Figs. 2, 3, 5
- **Depends on:** B-01, D-05
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-10

### G-04
- **Text (verbatim):** "this architecture provides a modular route from device dynamics to collective order, symmetry-dependent transport, and learning."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2, the paper's overall claim
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2-6
- **Depends on:** A-01, B-01, D-05, F-01
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-9, P-10

## Coverage

| Sentence | Claim ids |
|---|---|
| Abstract 1: "Programmable hardware typically…" | background framing, no result; G-04 |
| Abstract 2: "Memristive devices combine…" | G-02; G-04 |
| Abstract 3: "Here we develop modular circuits…" | G-04 |
| Abstract 4: "Experiments establish binary…" | A-01, B-01 |
| Abstract 5: "Circuit-model simulations then examine…" | B-06, C-05 |
| Abstract 6: "A symmetry encoder combines…" | D-05 |
| Abstract 7: "Although the antiferromagnetic…" | E-08 |
| Abstract 8: "Device-calibrated simulations show…" | F-01 |
| Abstract 9: "By separating local memory…" | G-04 |
| Sec. VI: "This work establishes a modular…" | G-04 |
| Sec. VI: "Experiments demonstrate electrically writable…" | A-01, B-01, D-05 |
| Sec. VI: "Circuit-model simulations examine…" | B-06, C-05, F-01 |
| Sec. VI: "A central physical consequence…" | D-05, E-08 |
| Sec. VI: "Programmable feedback controls…" | B-06, C-05, G-03 |
| Sec. VI: "In the continuous operating regime…" | F-01, F-03, F-04, F-06 |
| Sec. VI: "More broadly, enriching…" | outlook, not a result; none needed |

## Reading list

[2], [40], [18] (high); [41], [48] (medium, support G-02 and the 2D model).
