# Phase 2: Claims registry

## Group A: samples and design

### A-01
- **Text (verbatim):** "The sample contained three superconducting niobium layers separated by SiO2 insulating ones."
- **Location:** p. 1
- **Type:** method
- **Tier:** 1, routine fabrication
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1; text
- **References cited for it:** [31], [32]
- **Supplementary material:** not needed
- **Checklist items:** P-3

### A-02
- **Text (verbatim):** "This criterion is satisfied when34 σ = −1."
- **Location:** p. 2, Eqs. (2), (5)
- **Type:** model
- **Tier:** 1, algebra on Eq. (1)
- **Headline:** no
- **Evidence offered in the paper:** Eqs. (1), (2), (5)
- **References cited for it:** [22], [34]
- **Supplementary material:** not needed
- **Checklist items:** P-4

### A-03
- **Text (verbatim):** "When condition (2) is satisfied, the root-mean-square deviation of f(x) from g(x) over [0, 1] is minimized34 at α = 0.377."
- **Location:** p. 2
- **Type:** model
- **Tier:** 1, numerical result that can be recomputed
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [34]
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-4

### A-04
- **Text (verbatim):** "This possibility was tested experimentally in the present work (Ma/MJ ≈ 0.6)."
- **Location:** p. 3
- **Type:** method
- **Tier:** 1, design choice
- **Headline:** no
- **Evidence offered in the paper:** none shown
- **References cited for it:** [34]
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-21

### A-05
- **Text (verbatim):** "Previous tests31,35 showed that the simulations were accurate to within 8% for the fabrication process"
- **Location:** p. 3
- **Type:** citation
- **Tier:** 2, underpins design and Fig. 4
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [31], [35]
- **Supplementary material:** not needed
- **Checklist items:** P-24

### A-06
- **Text (verbatim):** "Thus, the expected accuracy in realizing the target values (4) and (2) is approximately 10%."
- **Location:** p. 3
- **Type:** model
- **Tier:** 2, used to judge the fits
- **Headline:** no
- **Evidence offered in the paper:** 8 % simulation and 5 % Ic figures
- **Depends on:** A-05
- **Supplementary material:** not needed
- **Checklist items:** P-22

## Group B: transfer function

### B-01
- **Text (verbatim):** "We report the successful implementation of a superconducting sigma neuron in which the input and output signals are represented by magnetic flux."
- **Location:** Abstract
- **Type:** observation
- **Tier:** 2, device demonstration
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1, 2
- **References cited for it:** [22]
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-17

### B-02
- **Text (verbatim):** "The experimental TF of the fabricated sample (see black dots in Fig. 2) is well described by the quasiperiodic dependence (1) (red curve), with coefficients σf it = −1.04 and αf it = 0.36, close to the target values."
- **Location:** p. 3, Fig. 2
- **Type:** quantity
- **Tier:** 2, central quantitative result
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2
- **References cited for it:** [34]
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-18, P-26

### B-03
- **Text (verbatim):** "The derivative at the period boundary is as small as f ′ (0) = −0.03. The observed deviations from the target values do not exceed 5%"
- **Location:** p. 3
- **Type:** quantity
- **Tier:** 2, figure of merit
- **Headline:** no
- **Evidence offered in the paper:** fit coefficients
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-4

### B-04
- **Text (verbatim):** "the transfer function of the sample was quasiperiodic and could be approximated by a logistic function with a deviation of roughly 0.3% within a single quasiperiod."
- **Location:** Abstract; p. 3
- **Type:** quantity
- **Tier:** 2, headline number
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2 inset
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-16

### B-05
- **Text (verbatim):** "The root-mean-square deviation is 3.4 · 10−3 , very close to the theoretical minimum of 3.1 · 10−3reported in Ref. 34."
- **Location:** p. 3
- **Type:** comparison
- **Tier:** 2, comparison of two fits
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2 inset; Eq. (3)
- **References cited for it:** [34]
- **Depends on:** B-04, A-03
- **Supplementary material:** not needed
- **Checklist items:** P-27

### B-06
- **Text (verbatim):** "Tf b = 54.1 µA, which is 4.2 times larger than the amplitude of the logistic component of the first prototype33 and 10 times larger than that for the second one31."
- **Location:** p. 3
- **Type:** comparison
- **Tier:** 2, improvement factor
- **Headline:** no
- **Evidence offered in the paper:** current value only
- **References cited for it:** [31], [33]
- **Supplementary material:** not needed
- **Checklist items:** P-4

### B-07
- **Text (verbatim):** "in the present work we have Tcl = 0.87 mA, which is 2.5 and 4 times smaller than that for the first33 and second31 prototypes"
- **Location:** p. 3
- **Type:** comparison
- **Tier:** 2, sensitivity gain
- **Headline:** no
- **Evidence offered in the paper:** current value
- **References cited for it:** [31], [33]
- **Supplementary material:** not needed
- **Checklist items:** P-4

### B-08
- **Text (verbatim):** "This was achieved mainly by shortening the sections of inductors L, Lout, and Lsq located outside the overlap regions, which do not contribute to flux transfer."
- **Location:** p. 3
- **Type:** interpretation
- **Tier:** 2, design attribution
- **Headline:** no
- **Evidence offered in the paper:** micrographs
- **Depends on:** B-06
- **Supplementary material:** not needed
- **Checklist items:** P-9

### B-09
- **Text (verbatim):** "It was f ′ (0) = 0.47 for the first design33 and f ′ (0) = 0.29 for the second one31."
- **Location:** p. 3
- **Type:** citation
- **Tier:** 1, earlier values
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [31], [33]
- **Supplementary material:** not needed
- **Checklist items:** P-3

### B-10
- **Text (verbatim):** "a specially designed system of cascaded RC filters was added to suppress noise, substantially improving measurement quality and enabling the magnetic flux stabilization accuracy to be enhanced to about 3 · 10−4 Φ0."
- **Location:** p. 3
- **Type:** method
- **Tier:** 1, instrument performance
- **Headline:** no
- **Evidence offered in the paper:** none shown
- **Supplementary material:** not needed
- **Checklist items:** P-20, P-21

### B-11
- **Text (verbatim):** "Fitting the experimental TF of sample 2 to Eq. (1) gives σ = −1.06±0.01 and α = 0.375±0.007, again very close to the target values (2) and (4)."
- **Location:** p. 5
- **Type:** quantity
- **Tier:** 2, second device
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2 inset
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-18

### B-12
- **Text (verbatim):** "the TF of the sample 2 is approximated by the logistic function (3) with a root-mean-square deviation of 5.3 · 10−3."
- **Location:** p. 5
- **Type:** quantity
- **Tier:** 2, second device
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2 inset
- **Depends on:** B-11
- **Supplementary material:** not needed
- **Checklist items:** P-27

## Group C: crosstalk and its suppression

### C-01
- **Text (verbatim):** "When current Icl flows through the control line, “return currents” flow from the “turning points”, spread across the entire area of the screen and induce an additional component to the output flux33,39."
- **Location:** p. 4
- **Type:** citation
- **Tier:** 2, mechanism
- **Headline:** no
- **Evidence offered in the paper:** description
- **References cited for it:** [33], [39]
- **Supplementary material:** not needed
- **Checklist items:** P-9

### C-02
- **Text (verbatim):** "increasing the screen dimensions from 0.1 × 0.25 mm to 0.4 × 1 mm (see also the lower inset of Fig. 3) reduced Msq by approximately an order of magnitude, but this was still insufficient"
- **Location:** p. 4
- **Type:** citation
- **Tier:** 2, earlier result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3 (f′(0) = 0.33)
- **References cited for it:** [31]
- **Supplementary material:** not needed
- **Checklist items:** P-7

### C-03
- **Text (verbatim):** "Fig. 3 shows that using CL and CL∗simultaneously (red curve) reduces the slope of the TF. The derivative at the period boundary decreases by nearly a factor of two"
- **Location:** p. 4, Fig. 3
- **Type:** observation
- **Tier:** 2, measured comparison
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **References cited for it:** [39]
- **Supplementary material:** not needed
- **Checklist items:** P-7

### C-04
- **Text (verbatim):** "For the sample on Fig. 1 target shape of TF was achieved without using CL∗ due to the already sufficiently small RCM-interaction. Therefore, the experimental curves in this case differ only slightly."
- **Location:** p. 4
- **Type:** observation
- **Tier:** 2, supports sufficiency claim
- **Headline:** no
- **Evidence offered in the paper:** not shown
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-9

### C-05
- **Text (verbatim):** "We demonstrate that crosstalk between the readout and control elements can be effectively suppressed by arranging them orthogonally"
- **Location:** Conclusion
- **Type:** interpretation
- **Tier:** 2, causal attribution of the main improvement
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1, 2; p. 4
- **References cited for it:** [31], [34]
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-9, P-10

### C-06
- **Text (verbatim):** "Thus, the proposed Ω-CL method allows for the miniaturization of a sample without the need to alter the neuron itself to preserve the target shape of TF."
- **Location:** p. 5
- **Type:** interpretation
- **Tier:** 2, headline method
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2 inset (sample 2); Fig. 4
- **Depends on:** B-11, C-09
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-9, P-10

### C-07
- **Text (verbatim):** "The distance between “turning points” was reduced tenfold and became smaller than the neuron dimensions."
- **Location:** p. 4
- **Type:** method
- **Tier:** 1, geometry
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2 inset
- **Supplementary material:** not needed
- **Checklist items:** P-4

### C-08
- **Text (verbatim):** "the dependence |Msq(∆w)| rapidly reaches a plateau at ∼ 12 fH once the displacement exceeds the vertical dimension w0."
- **Location:** p. 5, Fig. 4(c)
- **Type:** model
- **Tier:** 2, simulation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(c)
- **Supplementary material:** not needed
- **Checklist items:** P-24, P-25

### C-09
- **Text (verbatim):** "For an Ω-shaped CL (Fig. 4(b)), |Msq| also increases sharply before reaching a plateau at ∆w > w0 (black dots in Fig. 4(c)), but its magnitude is much smaller: 0.40 ± 0.05 fH."
- **Location:** p. 5
- **Type:** model
- **Tier:** 2, quantitative design claim
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(c)
- **References cited for it:** [31]
- **Supplementary material:** not needed
- **Checklist items:** P-24, P-25

### C-10
- **Text (verbatim):** "In this case, |Msq| < 0.05 fH over the entire range (see the blue dots in Fig. 4(c)). This is one more order of magnitude smaller than that for a single Ω-shaped CL and appears to be comparable to the numerical accuracy."
- **Location:** p. 5
- **Type:** model
- **Tier:** 2, quantitative design claim
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(c)
- **Depends on:** C-09
- **Supplementary material:** not needed
- **Checklist items:** P-25

### C-11
- **Text (verbatim):** "Thus, neuron placement on the symmetry axis of the superconducting screen is not a limiting factor in the design of flux-based neuron arrays if the CL shape is optimized."
- **Location:** p. 5; Abstract
- **Type:** significance
- **Tier:** 2, scaling claim
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4
- **Depends on:** C-09, C-10
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-12, P-24

### C-12
- **Text (verbatim):** "implementing a novel method using a bent control line geometry."
- **Location:** Conclusion
- **Type:** significance
- **Tier:** 2, novelty
- **Headline:** no
- **Evidence offered in the paper:** Figs. 2, 4
- **References cited for it:** [39]
- **Supplementary material:** not needed

## Group D: background and context

### D-01
- **Text (verbatim):** "The advantages of this approach are a simple circuit architecture3 and a low energy dissipation, which can potentially be reduced to the fundamental limit of kT ln 2 per operation22."
- **Location:** p. 1
- **Type:** citation
- **Tier:** 1, background
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [3], [22]
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "We report the successful implementation…" | B-01 |
| Abstract 2: "The experimental sample was…" | A-01, B-01 |
| Abstract 3: "The dimensions and shapes…" | A-02, A-06, A-04 |
| Abstract 4: "As expected, the transfer function…" | B-02, B-04 |
| Abstract 5: "The main design challenge…" | C-01 |
| Abstract 6: "Several methods for suppressing…" | C-03, C-05, C-06, C-09 |
| Abstract 7: "These approaches can be used…" | C-06, C-11 |
| Conclusion 1: "In conclusion, we have successfully…" | B-01 |
| Conclusion 2: "Using wxLL and 3D-MLSI modeling…" | A-05, B-06, B-07, B-08 |
| Conclusion 3: "We demonstrate that crosstalk…" | C-05, C-03, C-06, C-12 |
| Conclusion 4: "The presented assessments… offering prospects…" | C-11 (an outlook; its testable part is the array statement) |

## Reading list for Phase 4

Refs. 31, 34, 33 (high priority), then 39, 22, 3, 38, 35, 41.
