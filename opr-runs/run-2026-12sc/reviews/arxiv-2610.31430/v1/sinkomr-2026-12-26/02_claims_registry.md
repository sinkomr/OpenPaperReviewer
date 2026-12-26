# Phase 2: Claims registry

## Group A: Detection principle and coupling

### A-01
- **Text (verbatim):** "In the long-wavelength limit, a gravitational wave in a static magnetic field induces an oscillating magnetic-field perturbation proportional to the static magnetic field applied to the resonator and to the gravitational-wave strain."
- **Location:** Abstract
- **Type:** model
- **Tier:** 2, established framework, coefficient matters
- **Headline:** yes
- **Evidence offered in the paper:** Sec. II, Eqs. (10), (15)
- **References cited for it:** [22]-[24]
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-19

### A-02
- **Text (verbatim):** "The gravitational-wave-induced flux at the first order in h+,× can therefore be written directly in terms of the scalar detector response"
- **Location:** Sec. II, Eqs. (10), (15)
- **Type:** model
- **Tier:** 3, sets the whole sensitivity
- **Headline:** yes
- **Evidence offered in the paper:** Eqs. (10)-(15); gauge argument
- **References cited for it:** [31]-[34]
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-19, P-10

### A-03
- **Text (verbatim):** "We show that a superconducting pickup circuit can convert this perturbation into a flux signal read out by a superconducting quantum interference device (SQUID)-based or quantum-limited amplifier chain."
- **Location:** Abstract
- **Type:** method
- **Tier:** 2, new application of known circuits
- **Headline:** yes
- **Evidence offered in the paper:** Secs. II, III
- **References cited for it:** [25]-[29]
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-11

### A-04
- **Text (verbatim):** "the magnet and pickup loop are assumed to be mechanically distinct bodies, with their relevant mechanical resonances lying outside the detection bandwidth."
- **Location:** Sec. II, p. 3
- **Type:** model
- **Tier:** 2, premise of the response
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-7

### A-05
- **Text (verbatim):** "The high quality factor of the pickup circuit enhances the response to the oscillating magnetic field, making it the dominant contribution to the detector response to a gravitational wave [23, 36]."
- **Location:** Sec. II, p. 3
- **Type:** citation
- **Tier:** 3, asserts which physics dominates
- **Headline:** no
- **Evidence offered in the paper:** citations only
- **References cited for it:** [23], [36]
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-19

### A-06
- **Text (verbatim):** "In the present high-field pickup configuration, however, the leading signal channel is the external flux through the detector coil."
- **Location:** Sec. III, p. 4
- **Type:** interpretation
- **Tier:** 2, ranks signal channels
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **References cited for it:** [22], [42]
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-7

### A-07
- **Text (verbatim):** "the detector is blind to waves propagating along the solenoid axis and has maximum response for waves incident perpendicular to the static magnetic field."
- **Location:** Sec. II, p. 3
- **Type:** model
- **Tier:** 1, follows from symmetry
- **Headline:** no
- **Evidence offered in the paper:** Eqs. (11)-(14), Fig. 1
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-15

## Group B: Circuit and noise model

### B-01
- **Text (verbatim):** "we develop a three-loop coupled-circuit model and derive the equivalent strain-noise spectrum, including thermal noise, SQUID backaction, and measurement imprecision."
- **Location:** Abstract
- **Type:** method
- **Tier:** 1, standard circuit analysis
- **Headline:** yes
- **Evidence offered in the paper:** Eqs. (26)-(44)
- **References cited for it:** [19], [25], [38]
- **Supplementary material:** not needed
- **Checklist items:** P-15

### B-02
- **Text (verbatim):** "In the ideal lumped-solenoid approximation, the strain-referred detector thermal floor is independent of turn number and is controlled instead by the magnetic field, quality factor, temperature, frequency, antenna projection, and effective solenoid volume."
- **Location:** Sec. III, pp. 6-7
- **Type:** model
- **Tier:** 1, short derivation
- **Headline:** no
- **Evidence offered in the paper:** Eqs. (53)-(56)
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-15

### B-03
- **Text (verbatim):** "At the target frequency, the value that balances the backaction and additive-noise contributions is"
- **Location:** Sec. III, Eq. (49)
- **Type:** method
- **Tier:** 1, textbook matching
- **Headline:** no
- **Evidence offered in the paper:** Eqs. (48)-(50)
- **References cited for it:** [25]
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-15

### B-04
- **Text (verbatim):** "This configuration widened the useful detection bandwidth and achieved a one-sided strain noise below 10−20 Hz−1/2 over approximately 110 Hz around the bar resonance [19]."
- **Location:** Introduction, p. 2
- **Type:** citation
- **Tier:** 1, published benchmark
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [19]
- **Supplementary material:** not needed

## Group C: Prototype resonator measurements

### C-01
- **Text (verbatim):** "the inductance of the coil can be estimated as L ≈ 18 mH."
- **Location:** Sec. IV, p. 7
- **Type:** quantity
- **Tier:** 1, elementary
- **Headline:** no
- **Evidence offered in the paper:** f0 = 1534 Hz and C = 592 nF
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-15

### C-02
- **Text (verbatim):** "Prototype measurements demonstrate a quality factor of Q ≃ 5 × 105"
- **Location:** Abstract
- **Type:** quantity
- **Tier:** 1, routine ring-down
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3(d), (e)
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-8, P-9, P-17

### C-03
- **Text (verbatim):** "when the amplifier remained continuously connected to the resonator during a decay, the measured quality factor dropped to Qm ≈ 2.5×105 . This result is in good agreement with theoretical expectations."
- **Location:** Sec. IV, pp. 8-9
- **Type:** comparison
- **Tier:** 1, consistency check
- **Headline:** no
- **Evidence offered in the paper:** Eqs. (57)-(59)
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-15

### C-04
- **Text (verbatim):** "eddy current losses induced in the metallic walls of the liquid helium dewar added to the intrinsic losses, reducing the overall quality factor to approximately 1.0 × 105"
- **Location:** Sec. IV, p. 9
- **Type:** interpretation
- **Tier:** 1, ordinary loss mechanism
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(f)
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7

### C-05
- **Text (verbatim):** "To provide an experimental benchmark for the proposed detector concept, a low-loss LC resonator was built"
- **Location:** Sec. IV, p. 7
- **Type:** method
- **Tier:** 2, transfer to detector conditions
- **Headline:** no
- **Evidence offered in the paper:** Sec. IV, Fig. 3
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-21

## Group D: Path to the target quality factor and temperature

### D-01
- **Text (verbatim):** "intrinsic quality factors on the order of 106 can be achieved for a resonator operating at approximately 1 kHz."
- **Location:** Sec. IV, p. 7
- **Type:** citation
- **Tier:** 1, published before
- **Headline:** no
- **Evidence offered in the paper:** later citation of [43], [44]
- **References cited for it:** [43], [44]
- **Supplementary material:** not needed
- **Checklist items:** P-21

### D-02
- **Text (verbatim):** "The resonator quality factor could potentially be improved to Q ∼ 107 ."
- **Location:** Sec. IV, p. 9
- **Type:** interpretation
- **Tier:** 2, beyond demonstrated values
- **Headline:** no
- **Evidence offered in the paper:** citations [26], [43], [44]
- **References cited for it:** [26], [43], [44]
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-21, P-13

### D-03
- **Text (verbatim):** "substantial intrinsic degradation of the NbTi resonator performance at 2 T is not necessarily expected in the kHz regime."
- **Location:** Sec. IV, p. 9
- **Type:** interpretation
- **Tier:** 2, extrapolation across regimes
- **Headline:** no
- **Evidence offered in the paper:** citation [45] and vortex argument
- **References cited for it:** [45]
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-21

### D-04
- **Text (verbatim):** "high-temperature superconducting (HTS) wires may enable Q ∼ 107 operation at 14 T [46], although this remains to be experimentally demonstrated."
- **Location:** Sec. IV, p. 9
- **Type:** citation
- **Tier:** 3, far beyond demonstrations
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [46]
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-21

### D-05
- **Text (verbatim):** "Higher-Q superconducting or high-temperature-superconducting implementations, optimized coupling, and feedback-assisted mode cooling then provide possible routes toward a narrow-band, tunable, tabletop detector targeting 10−21 Hz−1/2 strain sensitivity in the kHz band."
- **Location:** Introduction, p. 2
- **Type:** interpretation
- **Tier:** 2, route to the target
- **Headline:** no
- **Evidence offered in the paper:** none
- **References cited for it:** [20]
- **Supplementary material:** not needed
- **Checklist items:** P-20

### D-06
- **Text (verbatim):** "it is far below a conventional dilution-refrigerator mixing-chamber benchmark and should be interpreted as an effective temperature of the relevant circuit modes"
- **Location:** Sec. V.B, p. 12
- **Type:** interpretation
- **Tier:** 2, input to the cold projections
- **Headline:** no
- **Evidence offered in the paper:** Eq. (76); [20]
- **References cited for it:** [20]
- **Supplementary material:** not needed
- **Checklist items:** P-20

## Group E: Projected sensitivity

### E-01
- **Text (verbatim):** "All 39 numerically verified reference solutions for Q = 107 satisfy the optimization bounds, the 3 dB added-noise flatness condition, the equal-minima tolerance"
- **Location:** Sec. V.A, p. 10
- **Type:** method
- **Tier:** 1, numerical optimization
- **Headline:** no
- **Evidence offered in the paper:** text; Fig. 4
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-2

### E-02
- **Text (verbatim):** "The two added-noise minima occur at ω − ω0 = −2π × 33.30, +2π × 34.15 rad s−1"
- **Location:** Sec. V.A, Eqs. (72)-(73)
- **Type:** model
- **Tier:** 1, numerical result
- **Headline:** no
- **Evidence offered in the paper:** Eqs. (72)-(73)
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-15

### E-03
- **Text (verbatim):** "The total center ASD therefore decreases only from 4.36×10−21 Hz−1/2 at 10 mK to 3.45×10−21 Hz−1/2 at 100 µK, a factor of approximately 1.26."
- **Location:** Sec. V.B, p. 11
- **Type:** quantity
- **Tier:** 2, model output
- **Headline:** yes
- **Evidence offered in the paper:** Table III
- **Depends on:** E-02
- **Supplementary material:** not needed
- **Checklist items:** P-15

### E-04
- **Text (verbatim):** "Under the assumed flux coupling and an idealized quantum-limited SQUID noise model, optimized circuits yield projected strain sensitivities of order 10−21 Hz−1/2 over 100 Hz bands in the 1–20 kHz range."
- **Location:** Abstract
- **Type:** quantity
- **Tier:** 3, far beyond existing kHz resonant detectors
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 4, 5; Table III
- **Depends on:** A-02, D-02
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-10, P-13, P-18, P-22

### E-05
- **Text (verbatim):** "The same optimized circuit settings are then copied without further adjustment to the 1, 0.1, and 0.01 mK evaluations."
- **Location:** Sec. V.A, p. 9
- **Type:** method
- **Tier:** 1, bookkeeping
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Group F: Magnet backgrounds and significance

### F-01
- **Text (verbatim):** "requires approximately S 1/2 δB/B ≲ 10−23 Hz−1/2 in the analysis band."
- **Location:** Sec. VI, pp. 12-13
- **Type:** model
- **Tier:** 1, follows from the assumed coupling
- **Headline:** no
- **Evidence offered in the paper:** Eq. (79)
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-14

### F-02
- **Text (verbatim):** "gives SδB/B ≃ 10−25 / Hz, below a representative optimal-orientation strain-noise target of 10−23 / Hz."
- **Location:** Sec. VI.A, p. 13
- **Type:** quantity
- **Tier:** 2, background estimate
- **Headline:** no
- **Evidence offered in the paper:** assumed values
- **References cited for it:** [53]
- **Supplementary material:** not needed
- **Checklist items:** P-4

### F-03
- **Text (verbatim):** "replacing a 14 T superconducting magnet by a 1.5 T permanent magnet reduces the signal coefficient by approximately a factor of nine."
- **Location:** Sec. VI.C, p. 14
- **Type:** quantity
- **Tier:** 1, ratio
- **Headline:** no
- **Evidence offered in the paper:** ratio of fields
- **References cited for it:** [61]
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-15

### F-04
- **Text (verbatim):** "Increasing the active high-field volume and improving quantum-limited readout could enable further sensitivity gains."
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 1, scaling argument
- **Headline:** no
- **Evidence offered in the paper:** Eq. (56), Sec. V
- **References cited for it:** [52]
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-12

### F-05
- **Text (verbatim):** "This compact, tunable detector concept could complement interferometric gravitational-wave searches and motivate investigations of high-frequency astrophysical sources."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2, depends on reaching useful strain
- **Headline:** no
- **Evidence offered in the paper:** projections
- **Depends on:** E-04
- **Supplementary material:** not needed
- **Checklist items:** P-12

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "We present a concept…" | A-03 |
| Abstract 2: "In the long-wavelength limit…" | A-01 |
| Abstract 3: "We show that a superconducting pickup…" | A-03 |
| Abstract 4: "Inspired by resonant-mass detectors…" | B-01 |
| Abstract 5: "Prototype measurements demonstrate…" | C-02, D-02 |
| Abstract 6: "Under the assumed flux coupling…" | E-04 |
| Abstract 7: "Increasing the active high-field volume…" | F-04 |
| Abstract 8: "This compact, tunable detector…" | F-05 |
| Conclusions 1–2: concept; three-loop model | A-03, B-01 |
| Conclusions 3: prototype Q ≃ 5e5; 1e7 future | C-02, D-02 |
| Conclusions 4: projected 1e-21 | E-04 |
| Conclusions 5: further cooling modest | E-03 |
| Conclusions 6–9: magnet, mechanics, field stability | F-01, F-02 |
| Conclusions 10–12: future gains; complement interferometers | F-04, F-05 |

## Reading list

[36], [23], [20], [45], [46], [43], [44], [26], [19], [29], [38].
