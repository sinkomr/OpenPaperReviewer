# Phase 2: Claims registry

## Group A: General theory of multiple conditioning

### A-01
- **Text (verbatim):** "Indeed, to enforce the Langevin condition, we require …"
- **Location:** Sec. II, Eq. 8
- **Type:** model
- **Tier:** 1, standard linear-response identity
- **Headline:** no
- **Evidence offered in the paper:** Eq. 7
- **References cited for it:** [56]
- **Supplementary material:** not needed
- **Checklist items:** P-17

### A-02
- **Text (verbatim):** "conditioning on multiple velocities leads to an imbalance on the mean value of the thermal force and history force acting on the particle"
- **Location:** Sec. II, Eqs. 11-15
- **Type:** model
- **Tier:** 2, new use of a standard Gaussian identity
- **Headline:** yes
- **Evidence offered in the paper:** Eqs. 11-15
- **References cited for it:** [42]
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-17

### A-03
- **Text (verbatim):** "the resulting expression for the fluctuations becomes"
- **Location:** Sec. II, Eq. 17; App. A
- **Type:** model
- **Tier:** 2, new expression within linear Gaussian theory
- **Headline:** yes
- **Evidence offered in the paper:** Eqs. A1-A6
- **References cited for it:** [15]
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-17

### A-04
- **Text (verbatim):** "We derive the necessary theoretical expressions to compute the mutual information between the history of a non-Markovian Langevin process and its future statistics."
- **Location:** Abstract; Eqs. 18-19
- **Type:** model
- **Tier:** 2, new framing of a Gaussian result
- **Headline:** yes
- **Evidence offered in the paper:** Eqs. 18-19, Fig. 2
- **References cited for it:** [42], [43], [58]
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-17

## Group B: Exponential-kernel example

### B-01
- **Text (verbatim):** "We find the simulation agrees well with the theoretical predictions for the multiple conditioning."
- **Location:** Sec. II, Fig. 2; App. B
- **Type:** comparison
- **Tier:** 1, routine method, value or statement
- **Headline:** no
- **Evidence offered in the paper:** Figs. 2, 6
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-18

### B-02
- **Text (verbatim):** "We also see at short times the mutual information is large as we can predict the state of the bath well."
- **Location:** Sec. II, Fig. 2
- **Type:** quantity
- **Tier:** 1, routine method, value or statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2, Eq. 19
- **Depends on:** A-04
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-18

### B-03
- **Text (verbatim):** "Then, we again recursively define the mean and standard deviation via …"
- **Location:** App. B2, Eqs. B11-B12
- **Type:** method
- **Tier:** 1, routine method, value or statement
- **Headline:** no
- **Evidence offered in the paper:** Eq. B12
- **Supplementary material:** not needed
- **Checklist items:** P-17

### B-04
- **Text (verbatim):** "⟨x(t)|v(0) ≈ 0, v(−1) ≈ 0.5⟩"
- **Location:** Fig. 2, right axis label
- **Type:** quantity
- **Tier:** 1, routine method, value or statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-18

## Group C: Hydrodynamic theory and method

### C-01
- **Text (verbatim):** "With access to this mean velocity, we can apply the machinery of the previous section to obtain …"
- **Location:** Sec. III, Eqs. 23-28
- **Type:** model
- **Tier:** 2, application of established hydrodynamic theory
- **Headline:** no
- **Evidence offered in the paper:** Eqs. 23-28
- **References cited for it:** [41], [59]-[63]
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-27

### C-02
- **Text (verbatim):** "The resulting mean trajectory after conditioning is shown to be …"
- **Location:** Sec. III, Eq. 25; also Eqs. 29, C2-C6
- **Type:** citation
- **Tier:** 1, routine method, value or statement
- **Headline:** no
- **Evidence offered in the paper:** Eq. 25, App. C
- **References cited for it:** [41], [71]
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-27

### C-03
- **Text (verbatim):** "As a consequence of the hydrodynamic theory, the predicted trajectory, xp , we subtract off is …"
- **Location:** Sec. III, Eqs. 29-30
- **Type:** method
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Eqs. 29-30
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-17

### C-04
- **Text (verbatim):** "the two agreeing to within 2.2% everywhere and converging to the same value for larger values of t"
- **Location:** App. D, Fig. 7
- **Type:** method
- **Tier:** 1, routine method, value or statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7
- **Supplementary material:** not needed
- **Checklist items:** P-9

## Group D: Conditional mean trajectories

### D-01
- **Text (verbatim):** "We extract experimental trajectories with velocities close to 0 by conditioning v(0) < 0.1∆v."
- **Location:** Sec. III
- **Type:** method
- **Tier:** 1, routine method, value or statement
- **Headline:** no
- **Evidence offered in the paper:** text only
- **References cited for it:** [41]
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-22

### D-02
- **Text (verbatim):** "Indeed, when such trajectories are isolated from experimental data, we do see mean trajectories."
- **Location:** Sec. III, Fig. 3
- **Type:** observation
- **Tier:** 2, new measurement within established theory
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-6, P-21, P-23

### D-03
- **Text (verbatim):** "The six average trajectories from the six time series are taken as independent measurements of the conditional trajectory."
- **Location:** Sec. III
- **Type:** method
- **Tier:** 1, routine method, value or statement
- **Headline:** no
- **Evidence offered in the paper:** text only
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-20, P-23, P-26

### D-04
- **Text (verbatim):** "the double conditioning does indeed provide access to nontrivial states of the fluid"
- **Location:** Sec. III
- **Type:** interpretation
- **Tier:** 2, new protocol on established physics
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3, both signs
- **References cited for it:** [42]
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-13

### D-05
- **Text (verbatim):** "We attribute this to a necessary artifact of the conditioning process."
- **Location:** Sec. III, Fig. 3
- **Type:** interpretation
- **Tier:** 1, routine method, value or statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3 right panel
- **References cited for it:** [41]
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-24

## Group E: Conditional fluctuations

### E-01
- **Text (verbatim):** "Circles are from experimental results and the solid black line is from theory."
- **Location:** Figs. 4-5
- **Type:** comparison
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Figs. 4, 5
- **References cited for it:** [68]
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-11, P-23, P-24

### E-02
- **Text (verbatim):** "by conditioning on more than one velocity, we can model the fluid environment more effectively"
- **Location:** Sec. III
- **Type:** interpretation
- **Tier:** 2, expected consequence of memory
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 4, 5
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-21

### E-03
- **Text (verbatim):** "and predict the future velocity of the particle with reduced fluctuations"
- **Location:** Sec. III
- **Type:** observation
- **Tier:** 1, routine method, value or statement
- **Headline:** no
- **Evidence offered in the paper:** Figs. 4, 5 (position)
- **Depends on:** E-02
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-18

### E-04
- **Text (verbatim):** "It is also clear that we expect diminishing returns; the difference between conditioning on 4 vs 2 velocities is less than the difference on conditioning between 1 and 3."
- **Location:** Sec. III
- **Type:** comparison
- **Tier:** 1, routine method, value or statement
- **Headline:** no
- **Evidence offered in the paper:** Figs. 4, 5
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-21

### E-05
- **Text (verbatim):** "there appears to be such a correlated noise source around 10µs in Fig. 4 and 5"
- **Location:** Sec. III
- **Type:** interpretation
- **Tier:** 1, routine method, value or statement
- **Headline:** no
- **Evidence offered in the paper:** visual
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-25

### E-06
- **Text (verbatim):** "Our inability to reduce the fluctuations indefinitely is a sign of our inability to access the truly microscopic fluctuations."
- **Location:** Sec. III
- **Type:** interpretation
- **Tier:** 1, routine method, value or statement
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Depends on:** E-02
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Group F: Interpretation, significance and availability

### F-01
- **Text (verbatim):** "we observe and mathematically describe the non-equilibrium relaxation of both a Brownian probe particle and its surrounding bath"
- **Location:** Abstract
- **Type:** observation
- **Tier:** 2, new observation within known theory
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3
- **Depends on:** D-04
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-14

### F-02
- **Text (verbatim):** "The resulting formalism is then applied to experimental data for a Brownian particle in an incompressible Newtonian fluid."
- **Location:** Abstract
- **Type:** method
- **Tier:** 1, routine method, value or statement
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3-5
- **References cited for it:** [41]
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-14

### F-03
- **Text (verbatim):** "By conditioning at multiple times, we validate the work in [42], demonstrating the ability to access nontrivial bath states."
- **Location:** Sec. IV
- **Type:** comparison
- **Tier:** 1, routine method, value or statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **References cited for it:** [42]
- **Depends on:** D-04
- **Supplementary material:** not needed
- **Checklist items:** P-14

### F-04
- **Text (verbatim):** "Recent results demonstrate that the equivalence of the two descriptions is a consequence of the fact that one cannot learn about the state of hidden degrees of freedom with a single measurement [42]."
- **Location:** Sec. II
- **Type:** citation
- **Tier:** 1, routine method, value or statement
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [42]
- **Supplementary material:** not needed
- **Checklist items:** P-14

### F-05
- **Text (verbatim):** "due to the Gaussian nature of the governing thermal force, access to the second moments is necessarily sufficient to construct all such conditional correlations"
- **Location:** Sec. IV
- **Type:** model
- **Tier:** 1, routine method, value or statement
- **Headline:** no
- **Evidence offered in the paper:** Gaussian theory
- **References cited for it:** [42]
- **Supplementary material:** not needed
- **Checklist items:** P-12

### F-06
- **Text (verbatim):** "With greater certainty of the particle’s past, we can make more accurate predictions for the particle’s future."
- **Location:** Sec. IV
- **Type:** interpretation
- **Tier:** 1, routine method, value or statement
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 4, 5
- **Depends on:** E-02
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-14

### F-07
- **Text (verbatim):** "The data used in this study are available at Ref. [70]."
- **Location:** Data availability
- **Type:** method
- **Tier:** 1, routine method, value or statement
- **Headline:** no
- **Evidence offered in the paper:** [70]
- **References cited for it:** [70]
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-10

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "We present experimental results…" | F-01, D-02 |
| Abstract 2: "By sub-sampling an equilibrium…" | F-01, D-04 |
| Abstract 3: "We derive the necessary…" | A-04 |
| Abstract 4: "At the center of this analysis…" | A-01, A-02, A-03 |
| Abstract 5: "The resulting formalism…" | F-02 |
| Abstract 6: "The presented results should prove useful…" | outlook, not testable now; no claim |
| IV: "We have developed, through theoretical analysis…" | A-02, A-03, B-01, D-02 |
| IV: "By conditioning at multiple times, we validate…" | F-03 |
| IV: "The key to this development…" / "The value in this work…" | A-01 |
| IV: "At the same time… Experimental investigations… exist" | F-03, F-05 |
| IV: "Furthermore, due to the Gaussian nature…" through "…these calculations" | F-05 |
| IV: "The equivalence of R(t) and Reff(t)…" | A-02, F-04 |
| IV: "With greater certainty…" / "This is unsurprising…" | F-06 |
| IV: "This ability… opens the door" and the rest of the outlook | outlook; no claim |
| IV: "In several of our recent works…" | prior work; no claim |
| IV: "As evident from Section III, the statistics necessary…" | E-02 |

## Reading list

[41], [42] (high in Phase 1); [71] (high; no open copy reachable, so the theory was checked by independent calculation; the Huang et al. preprint only reports using it). [43] as a medium-priority source.
