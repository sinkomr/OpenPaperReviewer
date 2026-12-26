# Claims registry

## Group A: mechanism and design

### A-01
- **Text (verbatim):** "When an intrawell transition becomes resonant with a lossy readout mode, excitations are transferred out of the qubit and dissipated, as established by spectroscopy and relaxation measurements."
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 2, new use of a known exchange interaction
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2a, 2d; Fig. S12, S14
- **References cited for it:** [16]
- **Supplementary material:** partly needed, available
- **Checklist items:** P-7, P-11

### A-02
- **Text (verbatim):** "coupling the intra-well excitations to the readout resonator while acting as the identity on the logical qubit."
- **Location:** p.3, Eq. (1)
- **Type:** model
- **Tier:** 1, shifted-Fock-basis algebra
- **Headline:** no
- **Evidence offered in the paper:** Eq. (4), S8, S10
- **References cited for it:** [24], [29]
- **Supplementary material:** partly needed, available
- **Checklist items:** P-15

### A-03
- **Text (verbatim):** "Importantly, this interaction cools the excited states while leaving the computational manifold essentially unaffected."
- **Location:** p.1
- **Type:** interpretation
- **Tier:** 2, needed for the noise-bias argument
- **Headline:** no
- **Evidence offered in the paper:** S10; Fig. 4b; Fig. 5b
- **Depends on:** A-02
- **Supplementary material:** partly needed, available
- **Checklist items:** P-12

### A-04
- **Text (verbatim):** "without additional cooling drives or circuit elements."
- **Location:** Abstract, last sentence
- **Type:** method
- **Tier:** 1, a statement about the circuit
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1c, S1
- **Supplementary material:** partly needed, available
- **Checklist items:** P-2

## Group B: spectroscopy and excited-state relaxation

### B-01
- **Text (verbatim):** "Increasing the squeezing amplitude shifts intra-well transition frequencies through the readout resonance, producing avoided crossings at ω01 = δb and near ω02 = 2δb"
- **Location:** Fig. 2a caption
- **Type:** observation
- **Tier:** 1, expected hybridisation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a, S12
- **Supplementary material:** partly needed, available
- **Checklist items:** P-9

### B-02
- **Text (verbatim):** "Both the resonance markers and photon-number contours are determined independently from spectroscopy"
- **Location:** Fig. 3a caption
- **Type:** method
- **Tier:** 2, every n̄ axis rests on it
- **Headline:** no
- **Evidence offered in the paper:** S3, Fig. S4, Fig. S10
- **Supplementary material:** fully needed, available
- **Checklist items:** P-4, P-5, P-14

### B-03
- **Text (verbatim):** "On resonance, the relaxation time drops to (κb /2)−1 , the strong-coupling limit set by the readout linewidth"
- **Location:** p.4
- **Type:** quantity
- **Tier:** 2, the main relaxation evidence
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2d, S8B
- **References cited for it:** [9]
- **Depends on:** A-01
- **Supplementary material:** partly needed, available
- **Checklist items:** P-3

### B-04
- **Text (verbatim):** "This directly demonstrates that the readout resonator cools the first excited manifold."
- **Location:** p.4
- **Type:** interpretation
- **Tier:** 2, links relaxation to cooling
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2d
- **Depends on:** B-03
- **Supplementary material:** partly needed, available
- **Checklist items:** P-11

### B-05
- **Text (verbatim):** "Cooling is not limited to the first excited manifold."
- **Location:** p.4
- **Type:** interpretation
- **Tier:** 2, needed for suppression of switching
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a, S8 simulations
- **Depends on:** B-04
- **Supplementary material:** partly needed, available
- **Checklist items:** P-11

### B-06
- **Text (verbatim):** "Spectroscopy reveals avoided crossings between intra-well excitations and the filter mode (Supplementary Information Sec. S9), supporting the same cooling mechanism as for the readout resonator."
- **Location:** p.5
- **Type:** observation
- **Tier:** 2, second cooling channel
- **Headline:** no
- **Evidence offered in the paper:** Fig. S14
- **Supplementary material:** fully needed, available
- **Checklist items:** P-11

## Group C: bit-flip times and scaling

### C-01
- **Text (verbatim):** "Autonomous cooling thus brings minutes-long bitflip protection to Kerr-cat qubits"
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 3, attributes a record lifetime to a mechanism
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2d, 3a, 4a, 5d
- **Depends on:** A-01, C-03
- **Supplementary material:** partly needed, available
- **Checklist items:** P-6, P-7, P-10

### C-02
- **Text (verbatim):** "The bit-flip time is strongly enhanced along the cooling resonances"
- **Location:** p.1–2
- **Type:** observation
- **Tier:** 2, ties lifetime to resonance
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a
- **Supplementary material:** not needed
- **Checklist items:** P-6

### C-03
- **Text (verbatim):** "we infer an idle bit-flip time of TX = 448 ± 57 s"
- **Location:** p.5; abstract ("reaching 450 s")
- **Type:** quantity
- **Tier:** 3, far beyond previous Kerr-cat values
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5d, S5
- **References cited for it:** [17]
- **Supplementary material:** partly needed, available
- **Checklist items:** P-8, P-18, P-21

### C-04
- **Text (verbatim):** "more than five orders of magnitude beyond previous Kerr-cat bit-flip times"
- **Location:** p.5; abstract
- **Type:** comparison
- **Tier:** 3, record comparison
- **Headline:** yes
- **Evidence offered in the paper:** C-03 and [9]
- **References cited for it:** [9]
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-10

### C-05
- **Text (verbatim):** "We observe the predicted exponential scaling of Kerr-cat bit-flip times with photon number"
- **Location:** Abstract; Fig. 4a
- **Type:** observation
- **Tier:** 3, claimed first observation
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4a, Methods
- **Supplementary material:** partly needed, available
- **Checklist items:** P-17, P-18, P-19

### C-06
- **Text (verbatim):** "by a factor of 1.82 ± 0.06 per additional photon across the readout and Purcell-filter resonances"
- **Location:** p.5
- **Type:** quantity
- **Tier:** 2, fit result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a, Methods
- **Depends on:** C-05
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-15

### C-07
- **Text (verbatim):** "TX rises from 52 ± 3 µs at n̄ = 7.4 to 448 ± 57 s at n̄ = 33.8, an increase of approximately seven orders of magnitude, with no observed saturation."
- **Location:** p.5
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-15

### C-08
- **Text (verbatim):** "exponential suppression of bit flips with photon number is a defining prediction for Kerr-cat qubits, it has not previously been observed experimentally."
- **Location:** p.5
- **Type:** significance
- **Tier:** 2, novelty
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-12

### C-09
- **Text (verbatim):** "we measure bit-flip times of TX = 519 ± 38 ms on the readout resonance (n̄ = 22.4), and TX = 15.4 ± 1.9 s between the two resonances (n̄ = 27.3)."
- **Location:** p.5, Fig. 3b
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-16

### C-10
- **Text (verbatim):** "Near zero detuning, in the conventional Kerr-cat regime (Fig. 3a, inset), bit-flip times remain at the millisecond scale, as in previous experiments"
- **Location:** p.5
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a inset
- **References cited for it:** [8], [9]
- **Supplementary material:** not needed
- **Checklist items:** P-6

### C-11
- **Text (verbatim):** "at strong driving this improvement is typically interrupted by multiphoton resonances with the readout resonator, which sharply degrade the bit-flip protection"
- **Location:** p.1
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **References cited for it:** [34]
- **Supplementary material:** not needed
- **Checklist items:** P-12

## Group D: phase flips, control and readout

### D-01
- **Text (verbatim):** "Phase-flip rates remain consistent with intrinsic photon loss at operating points with seconds-long bit-flip times."
- **Location:** Abstract
- **Type:** comparison
- **Tier:** 2, needed for noise bias
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4b
- **Supplementary material:** partly needed, available
- **Checklist items:** P-3, P-20

### D-02
- **Text (verbatim):** "At the same time, the phase-flip rate retains its expected linear dependence on photon number."
- **Location:** p.2
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-19

### D-03
- **Text (verbatim):** "the phase-flip time decreases with photon number, remaining consistent with the single-photon-loss limit [5, 36] TZ ≈ T1 /(2n̄), with T1 ≈ 8 µs"
- **Location:** p.5
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b, Eq. (5)
- **References cited for it:** [5], [36]
- **Supplementary material:** partly needed, available
- **Checklist items:** P-13, P-20

### D-04
- **Text (verbatim):** "TX = 3.55 ± 0.23 s and TZ = 113 ± 24 ns, yielding a noise bias of TX /TZ ≈ 3 × 107 ."
- **Location:** p.5
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **Supplementary material:** not needed
- **Checklist items:** P-15

### D-05
- **Text (verbatim):** "A Z(π) rotation takes only 8 ns, 26 times shorter than TZ ."
- **Location:** p.5
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5a
- **Supplementary material:** partly needed, available
- **Checklist items:** P-15

### D-06
- **Text (verbatim):** "We further demonstrate fast Z gates without measurable degradation of bit-flip protection"
- **Location:** Abstract; Fig. 5b
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5a, 5b
- **Supplementary material:** partly needed, available
- **Checklist items:** P-6, P-12

### D-07
- **Text (verbatim):** "single-shot readout with a bit-flip probability below 10−6 per measurement."
- **Location:** Abstract; Fig. 5d
- **Type:** quantity
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5d, Methods, S4
- **References cited for it:** [38]
- **Supplementary material:** partly needed, available
- **Checklist items:** P-8, P-21

### D-08
- **Text (verbatim):** "With a 4 µs pulse, we achieve an assignment infidelity of (5.1 ± 0.5) × 10−7"
- **Location:** p.5–6
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5c, Methods
- **References cited for it:** [37]
- **Supplementary material:** partly needed, available
- **Checklist items:** P-8

## Group E: conditions and outlook

### E-01
- **Text (verbatim):** "when the readout modes are sufficiently cold and their frequencies lie below that of the squeezing drive, these resonances can instead provide autonomous cooling."
- **Location:** p.6
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** S7A, S8C
- **Supplementary material:** fully needed, available
- **Checklist items:** P-12

### E-02
- **Text (verbatim):** "bringing Kerr-cat protection into the regime previously achieved only through dissipative stabilisation."
- **Location:** p.6
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** C-03
- **References cited for it:** [17]
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-12

### E-03
- **Text (verbatim):** "These results make Kerr-cat qubits a promising platform for quantum error correction that exploits their strongly biased noise."
- **Location:** p.6, last sentence
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-12

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1–3: background on bias and Kerr cats | background; C-10, C-11 |
| Abstract 4: "Here we show that the nonlinear…" | A-01 |
| Abstract 5: "When an intrawell…" | A-01, B-01, B-03 |
| Abstract 6: "We observe the predicted…" | C-03, C-04, C-05 |
| Abstract 7: "Phase-flip rates remain…" | D-01 |
| Abstract 8: "We further demonstrate…" | D-06, D-07 |
| Abstract 9: "Autonomous cooling thus…" | C-01, A-04 |
| Conclusion: "Here we have shown…" | E-01 |
| Conclusion: "The bit-flip time increases…" | C-05, C-03, E-02 |
| Conclusion: "At operating points…" | D-01, D-04 |
| Conclusion: "We also demonstrate…" | D-06 |
| Conclusion: "Repeated readout…" | D-07 |
| Conclusion: phase-flip and outlook paragraph | D-03, E-03 |
| Conclusion: "By overcoming…" | C-01, A-04, E-03 |

## Reading list for Phase 4

[9], [34], [7], [33], [17].
