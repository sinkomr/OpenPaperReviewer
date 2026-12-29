# Phase 2: Claims registry

## Group A: Method

### A-01
- **Text (verbatim):** "Each rests on approximations; some force laws evade reconstruction altogether13,14, and the formulas disagree near contact and wherever the force changes abruptly8."
- **Location:** p. 1
- **Type:** citation
- **Tier:** 1, established background
- **Headline:** no
- **Evidence offered in the paper:** references
- **References cited for it:** [8], [13], [14]
- **Supplementary material:** not needed

### A-02
- **Text (verbatim):** "Its fixed point F* satisfies G(F*) = Δft whatever ℳ is; ℳ only sets the speed"
- **Location:** p. 2
- **Type:** model
- **Tier:** 2, mathematical property within a known framework
- **Headline:** no
- **Evidence offered in the paper:** SI Note 4
- **Supplementary material:** partly needed, available
- **Checklist items:** P-9

### A-03
- **Text (verbatim):** "on noise-free data the loop needs four oscillator runs, whereas a Gauss-Newton fit that learns the response of Δf to every force value needs 133 runs before its first step"
- **Location:** p. 6; SI Note 7
- **Type:** comparison
- **Tier:** 1, computational cost
- **Headline:** no
- **Evidence offered in the paper:** SI Fig. 15
- **Supplementary material:** partly needed, available

### A-04
- **Text (verbatim):** "ℳ is discretized by product integration, without which SJ stalls"
- **Location:** p. 2; SI Note 6
- **Type:** method
- **Tier:** 1, numerical detail
- **Headline:** no
- **Evidence offered in the paper:** SI Fig. 14
- **Supplementary material:** fully needed, available
- **Checklist items:** P-16

### A-05
- **Text (verbatim):** "Applied to d instead of d(z), the same correction stalls at 309 Hz."
- **Location:** p. 6
- **Type:** model
- **Tier:** 1, simulation result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b; SI Fig. 6c
- **Supplementary material:** not needed

## Group B: Synthetic tests and limits

### B-01
- **Text (verbatim):** "After 15 iterations, the closure residual equals the noise (0.63 Hz for the noise level estimated from the data, σ = 0.60 Hz), and the force error has dropped from 161 to 0.39 pN r.m.s. (Fig. 2c)."
- **Location:** pp. 5-6
- **Type:** model
- **Tier:** 2, new numerical result
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2a-c; SI Table 5
- **Supplementary material:** partly needed, available
- **Checklist items:** P-26

### B-02
- **Text (verbatim):** "after iteration, all three techniques agree with the step to 7.9 pN r.m.s. outside ±20 pm of its edges"
- **Location:** p. 6
- **Type:** model
- **Tier:** 1, simulation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2d; SI Table 5
- **Supplementary material:** partly needed, available

### B-03
- **Text (verbatim):** "SJ errs by 149 pN r.m.s. with a 0.75 nN bump near a0 − 2A, where a0 is the contact distance, and the iteration recovers the force to 0.9 pN r.m.s. (Fig. 2e)."
- **Location:** pp. 6-7
- **Type:** model
- **Tier:** 1, simulation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2e; SI Table 5
- **Supplementary material:** partly needed, available

### B-04
- **Text (verbatim):** "In every test case, including a V-shaped kink, the iteration brings the three techniques to the same accuracy (Fig. 2f)."
- **Location:** p. 7
- **Type:** model
- **Tier:** 2, general statement over tests
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2f; SI Table 5
- **Supplementary material:** partly needed, available

### B-05
- **Text (verbatim):** "Where the force changes abruptly, the approximations behind the formulas fail, so the iteration is a necessity rather than a refinement."
- **Location:** p. 7
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2d-f; SI Table 5
- **Depends on:** B-04
- **Supplementary material:** partly needed, available
- **Checklist items:** P-27

### B-06
- **Text (verbatim):** "In practice, ill-posedness therefore no longer limits the reconstruction of such forces."
- **Location:** p. 7; SI Note 16
- **Type:** interpretation
- **Tier:** 3, would set aside a published limitation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2d,e; SI Fig. 29, Table 8; SI Note 5.6
- **References cited for it:** [13], [14]
- **Supplementary material:** fully needed, available
- **Checklist items:** P-13, P-25, P-26

### B-07
- **Text (verbatim):** "The iteration removes inversion and discretization errors and inconsistencies with the forward model; it cannot add information that the data do not contain."
- **Location:** p. 7
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** SI Note 5.6
- **Supplementary material:** partly needed, available

### B-08
- **Text (verbatim):** "an amplitude error changes the force, yet the loop still reproduces the data and the three techniques still agree, so neither check can reveal it"
- **Location:** p. 7; SI Note 15
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** SI Note 15, Figs. 27-28
- **Supplementary material:** fully needed, available
- **Checklist items:** P-22

### B-09
- **Text (verbatim):** "Close to the stability limit of constant-amplitude FM-AFM, kA = |Fmin|, where Fmin is the force minimum, the loop may not converge (at kA = 2|Fmin| for a soft cantilever)."
- **Location:** p. 7
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** SI Note 5.4
- **Supplementary material:** partly needed, available

## Group C: Literature benchmark

### C-01
- **Text (verbatim):** "We collected 131 curves from the published literature and added 14 raw curves recorded in our laboratory on Au(111)"
- **Location:** p. 3
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** SI Note 5.1; repository document R3
- **Supplementary material:** fully needed, available
- **Checklist items:** P-8, P-19

### C-02
- **Text (verbatim):** "when fed into the virtual FM-AFM, the direct forces miss the curves they were computed from by a median of 3.64, 3.64 and 1.15 times the noise level"
- **Location:** p. 4
- **Type:** quantity
- **Tier:** 1
- **Headline:** yes
- **Evidence offered in the paper:** SI Fig. 8; repository R3
- **Supplementary material:** partly needed, available
- **Checklist items:** P-4

### C-03
- **Text (verbatim):** "After iteration, the three techniques agree to 0.38 pN and reproduce the data to within the noise (0.84, 0.84 and 0.77 times the noise level; Fig. 1a and Supplementary Fig. 8b,c), in every class of interaction"
- **Location:** p. 4
- **Type:** quantity
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1; SI Fig. 8, Table 3; repository R3
- **Supplementary material:** partly needed, available
- **Checklist items:** P-4, P-12

### C-04
- **Text (verbatim):** "This removes the formula dependence that impedes the repeatability and reproducibility of quantitative materials characterization by force measurements, so forces measured by different groups, with different sensors and amplitudes, can be compared within their calibration and tested against theory."
- **Location:** p. 4
- **Type:** significance
- **Tier:** 3, claims cross-laboratory comparability
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1d,e
- **Depends on:** C-03
- **Supplementary material:** partly needed, available
- **Checklist items:** P-10, P-11, P-22

### C-05
- **Text (verbatim):** "The correction is therefore systematic, not a fit to noise: it is 20.5 times larger than the remaining disagreement between the iterated techniques"
- **Location:** SI Note 5.2, p. S30
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** SI Fig. 8
- **Depends on:** C-03
- **Supplementary material:** fully needed, available
- **Checklist items:** P-9

### C-06
- **Text (verbatim):** "We show that the iterated force misses force values reported in the literature by up to 7% (repository document; Supplementary Note 5.7)."
- **Location:** p. 4
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** repository document; SI Note 5.7
- **Supplementary material:** fully needed, available
- **Checklist items:** P-12

### C-07
- **Text (verbatim):** "at the published sensor parameters, SJ would deepen the −363 pN chemisorption minimum of a CO tip over an Fe adatom by an estimated 21.8 pN at 50 pm"
- **Location:** p. 4
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** repository Figs. R225-R228
- **References cited for it:** [21]
- **Supplementary material:** fully needed, available
- **Checklist items:** P-27

### C-08
- **Text (verbatim):** "the median SJ error of the emulated force minima falls from 13.0 to 0.025 pN"
- **Location:** p. 4
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** SI Note 5.3
- **Supplementary material:** fully needed, available

### C-09
- **Text (verbatim):** "Where the true force is known, a correction of this size is a removed error. For 136 results from the published literature, emulated with an exact-orbit simulator"
- **Location:** p. 4; SI Note 5.3
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** SI Figs. 9, 11
- **Supplementary material:** fully needed, available
- **Checklist items:** P-26

### C-10
- **Text (verbatim):** "for magnetic exchange, the iteration changes the force minimum by only 0.27 pN, a twentieth of the 5.4 pN contrast between opposite spins on NiO(001)23, and the direct force already reproduces the data"
- **Location:** p. 4
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** SI Table 3
- **References cited for it:** [23]
- **Supplementary material:** partly needed, available

### C-11
- **Text (verbatim):** "In liquid, where hydration layers produce force oscillations of about 100 pN22"
- **Location:** p. 4
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** reference
- **References cited for it:** [22]
- **Supplementary material:** not needed

### C-12
- **Text (verbatim):** "The frequency shifts were computed with an exact-orbit simulator of an ideal constant-amplitude FM-AFM loop that is independent of our software"
- **Location:** Methods, p. 9
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed

## Group D: Laboratory measurements

### D-01
- **Text (verbatim):** "the direct SJ and hybrid forces miss the measured Δf by up to 11σ, whereas the iterated forces of all three techniques, like the direct matrix force, reproduce it to the noise level."
- **Location:** p. 5
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** SI Fig. 22
- **Supplementary material:** fully needed, available

### D-02
- **Text (verbatim):** "The bias is therefore systematic: repeating the measurement does not reveal it, yet the choice of formula changes the force by several times the measurement scatter"
- **Location:** p. 5
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** SI Fig. 22d,f
- **Depends on:** D-01
- **Supplementary material:** fully needed, available
- **Checklist items:** P-17

### D-03
- **Text (verbatim):** "On the approach the iterated forces reach the noise level (1.20σ → 0.97σ) with a 9 pN correction inside the 95% noise interval"
- **Location:** p. 5
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** SI Fig. 23
- **Supplementary material:** fully needed, available

### D-04
- **Text (verbatim):** "when the forward model of the loop is fed with the measured amplitude, which no inversion formula can use, the approach-retract difference halves, from 17 to 8 pN r.m.s. near the surface"
- **Location:** p. 5
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** SI Note 14.7, Figs. 23c, 24c
- **Supplementary material:** fully needed, available
- **Checklist items:** P-24

### D-05
- **Text (verbatim):** "the direct SJ and hybrid forces miss the measured frequency shift by 1.7-6.4 times the noise level and the direct matrix force by up to 2.8 times, whereas the iterated forces of all three techniques reproduce it to within the noise"
- **Location:** p. 5
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** SI Table 6, Figs. 25-26
- **Supplementary material:** fully needed, available
- **Checklist items:** P-20

### D-06
- **Text (verbatim):** "The SJ and hybrid correction is again systematic: at 568 pm, it grows from about 20 pN to about 100 pN as the tip approaches the molecules, up to twice the scatter between approaches"
- **Location:** p. 5
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** SI Fig. 25f
- **Supplementary material:** fully needed, available

### D-07
- **Text (verbatim):** "At 341 pm, where the attraction reaches −5.48 to −5.95 nN, iteration deepens the SJ and hybrid force minimum by 143 pN (2.6%) in the approach of Fig. 1c, and the three techniques then agree to within 29 pN (0.5% of the force minimum) along every curve"
- **Location:** p. 5; Fig. 1c
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1c; SI Fig. 26
- **Supplementary material:** partly needed, available
- **Checklist items:** P-21, P-24

## Group E: General statements, software, significance

### E-01
- **Text (verbatim):** "Our open-source MATLAB implementation reports it together with the physical locations of the force, diagnostic warnings and noise intervals, and makes this check routine."
- **Location:** p. 7
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Methods; repository R5; Code availability
- **Supplementary material:** fully needed, not available (code)
- **Checklist items:** P-1, P-2

### E-02
- **Text (verbatim):** "On request, it gives 95% intervals from noise replicas of the measurement"
- **Location:** p. 10
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** repository R2.6, Fig. R4
- **Supplementary material:** fully needed, available
- **Checklist items:** P-21

### E-03
- **Text (verbatim):** "whatever approximations a formula makes, the loop converges to a force that reproduces the measured frequency shift"
- **Location:** p. 7 (conclusion)
- **Type:** interpretation
- **Tier:** 3, universal convergence statement
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1, 2
- **Depends on:** C-03
- **Supplementary material:** partly needed, available
- **Checklist items:** P-10, P-12

### E-04
- **Text (verbatim):** "in every test case of Fig. 2, it recovers the true force to within the noise and the data grid, even for the step, the V-shaped kink and the ill-posed regions."
- **Location:** p. 7
- **Type:** model
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2; SI Table 5
- **Supplementary material:** partly needed, available
- **Checklist items:** P-26

### E-05
- **Text (verbatim):** "Across emulated published work, experiments, and models, self-consistency improves by orders of magnitude"
- **Location:** Abstract
- **Type:** quantity
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** SI Figs. 9, 11; Table 5
- **Depends on:** C-03
- **Supplementary material:** partly needed, available
- **Checklist items:** P-10, P-18

### E-06
- **Text (verbatim):** "Used as correctors in an iteration closed by a virtual microscope, the Sader-Jarvis, hybrid, and matrix inversions converge to one force that reproduces the data to the noise level."
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 3, universal statement
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1, 2
- **Depends on:** C-03
- **Supplementary material:** partly needed, available
- **Checklist items:** P-9, P-12

### E-07
- **Text (verbatim):** "advancing quantitative force measurements from chemistry to condensed matter physics."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 3
- **Headline:** yes
- **Evidence offered in the paper:** whole paper
- **Depends on:** E-05, E-06
- **Supplementary material:** partly needed, available
- **Checklist items:** P-11

### E-08
- **Text (verbatim):** "How large the resulting errors are in published measurements, and how they can be removed, has remained open8."
- **Location:** p. 1
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** reference
- **References cited for it:** [8]
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Frequency-modulation atomic force microscopy aims..." | A-01 |
| Abstract 2: "Used as correctors..." | E-06, A-02 |
| Abstract 3: "Across emulated published work..." | E-05, E-07 |
| Conclusion 1: "Used as correctors rather than..." | E-06 |
| Conclusion 2: "The data, not the reconstruction technique..." | E-03, E-04, A-02, C-04 |
| Conclusion 3: "We suggest reporting..." | E-01 (recommendation, no separate claim) |
| Conclusion 4: "Our open-source MATLAB implementation..." | E-01 |

## Reading list

Refs 8, 13, 21 (high); 11, 12, 20, 22, 23 (main outside support or method basis). Ref. 17 is read only through ref. 8's description.
