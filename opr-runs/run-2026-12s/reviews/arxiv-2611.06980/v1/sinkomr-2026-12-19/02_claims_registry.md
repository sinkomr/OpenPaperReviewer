# Phase 2: Claims registry

Paper: "Energy-Based Anisotropic Hysteresis Modeling for Permanent Magnets", arXiv:2611.06980v1. Page numbers are PDF pages 1 to 6.

## Group A: Context, motivation and novelty

### A-01
- **Text (verbatim):** "Derived from an energy balance, the EB model is thermodynamically consistent and vectorial by construction."
- **Location:** Introduction, p. 1
- **Type:** citation
- **Tier:** 1, a standard property of the energy-based model
- **Headline:** no
- **Evidence offered in the paper:** asserted; refs [7], [8], [9] are cited at the start of the paragraph
- **References cited for it:** [7], [8], [9]
- **Supplementary material:** not needed
- **Checklist items:** P-12

### A-02
- **Text (verbatim):** "Its constitutive law leads to well-posed FE formulations that can be solved efficiently [10]."
- **Location:** Introduction, p. 1
- **Type:** citation
- **Tier:** 1, a statement taken from the cited work
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [10]
- **Supplementary material:** not needed
- **Checklist items:** P-12

### A-03
- **Text (verbatim):** "Although anisotropic extensions of the EB model exist [11], [12], they have only been developed and validated for electrical steel sheets."
- **Location:** Introduction, p. 1
- **Type:** citation
- **Tier:** 1, a statement about the content of two cited works
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [11], [12]
- **Supplementary material:** not needed
- **Checklist items:** P-12

### A-04
- **Text (verbatim):** "To the best of the authors’ knowledge, no anisotropic EB model has been reported for hard magnetic materials."
- **Location:** Introduction, p. 1
- **Type:** significance
- **Tier:** 2, a claim of novelty that needs a literature search to support
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence (no search is described)
- **References cited for it:** none
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-12

### A-05
- **Text (verbatim):** "Most of these nonlinear models, however, are scalar along the easy axis."
- **Location:** Introduction, p. 1
- **Type:** citation
- **Tier:** 1, background
- **Headline:** no
- **Evidence offered in the paper:** asserted; the sentence follows citations [1], [2]
- **References cited for it:** [1], [2]
- **Supplementary material:** not needed
- **Checklist items:** P-12

### A-06
- **Text (verbatim):** "Even the most comprehensive anisotropic nonlinear models developed for AlNiCo are formulated in two dimensions (2D) [3], [4]."
- **Location:** Introduction, p. 1
- **Type:** citation
- **Tier:** 1, background
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [3], [4]
- **Supplementary material:** not needed
- **Checklist items:** P-12

### A-07
- **Text (verbatim):** "Both Preisach-type and Jiles–Atherton-based approaches have been applied to PMs, but they are largely scalar or empirical [5]."
- **Location:** Introduction, p. 1
- **Type:** citation
- **Tier:** 1, background
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [5]
- **Supplementary material:** not needed
- **Checklist items:** P-12

### A-08
- **Text (verbatim):** "These approaches are often computationally expensive."
- **Location:** Introduction, p. 1
- **Type:** comparison
- **Tier:** 1, background
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence; no timing or comparison is given
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-12

### A-09
- **Text (verbatim):** "Capturing these effects consistently requires a 3D vector description."
- **Location:** Introduction, p. 1
- **Type:** interpretation
- **Tier:** 1, a motivating argument
- **Headline:** no
- **Evidence offered in the paper:** a verbal argument about fields in end regions, skewed and axial-flux machines, Halbach arrays and magnetizing fixtures
- **References cited for it:** [4] (for the preceding sentence)
- **Supplementary material:** not needed
- **Checklist items:** P-12

## Group B: Anisotropic pinning and the update formula

### B-01
- **Text (verbatim):** "This work extends the energy-based vector play model to anisotropic materials by replacing the spherical pinning region of each particle with an ellipsoid, whose semi-axes represent direction-dependent pinning forces."
- **Location:** Abstract; Sec. III-A, Eqs. (6)–(7), Fig. 1, p. 2
- **Type:** model
- **Tier:** 2, a new variant within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Eqs. (6), (7), Fig. 1
- **References cited for it:** [14] (for the ellipsoid), [16]
- **Supplementary material:** not needed
- **Checklist items:** P-15, AH-1

### B-02
- **Text (verbatim):** "For anisotropic materials, only (13) satisfies both the boundary condition and the direction requirement (see Figure 2), which makes it the geometrically consistent generalization of (3)."
- **Location:** Sec. III-A, p. 2; Abstract ("geometrically consistent adaptation of the update formula"); Appendix A, Eqs. (19)–(28)
- **Type:** model
- **Tier:** 2, a new derivation within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** the derivation (9)–(13), Appendix A, Fig. 2
- **References cited for it:** [15], [16]
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-15, AH-1, AH-2

### B-03
- **Text (verbatim):** "By just replacing κ by κ in (3), as done in [16], results in"
- **Location:** Sec. III-A, p. 2 (the formula that follows is Eq. 8)
- **Type:** citation
- **Tier:** 1, a statement about what a cited work does
- **Headline:** no
- **Evidence offered in the paper:** the citation
- **References cited for it:** [16]
- **Supplementary material:** not needed
- **Checklist items:** P-12

### B-04
- **Text (verbatim):** "(ii) hrev,new lies on the line defined by h − hrev,old , as required by the VPM [15]."
- **Location:** Sec. III-A, p. 2
- **Type:** model
- **Tier:** 2, it is the premise on which the proposed update rests
- **Headline:** no
- **Evidence offered in the paper:** the citation of [15] (a thesis in which the VPM is derived for isotropic pinning)
- **References cited for it:** [15]
- **Supplementary material:** not needed
- **Checklist items:** P-7, AH-1

### B-05
- **Text (verbatim):** "In this case, the VPM is exact, not an approximation of the energy-based model [15]."
- **Location:** Sec. III-A, p. 2 (the case is a unidirectional excitation)
- **Type:** citation
- **Tier:** 2, it carries the argument that the unidirectional locus is the correct reference
- **Headline:** no
- **Evidence offered in the paper:** the citation of [15]
- **References cited for it:** [15]
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-7, AH-1

### B-06
- **Text (verbatim):** "The misalignment introduces an error that accumulates with every evaluation of (8)."
- **Location:** Sec. III-A, p. 2
- **Type:** observation
- **Tier:** 1, a demonstrable property of a formula
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3–5
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-16

### B-07
- **Text (verbatim):** "Only the proposed formula yields a unidirectional locus. The locus from (8) is not unidirectional, and the resulting J–H curve (Figure 4) is therefore not physical."
- **Location:** Sec. III-A, p. 3, Figs. 3–4
- **Type:** observation
- **Tier:** 2, the demonstration on which the update formula is justified
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3, 4 (the parameters used for them are not stated)
- **References cited for it:** none
- **Depends on:** B-04, B-05
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-16, AH-1

### B-08
- **Text (verbatim):** "Furthermore, the direct update formula (8) depends on the time discretization: both the loci of j and the J–H curves change with Nt . It is therefore not rate independent."
- **Location:** Sec. III-A, p. 3, Figs. 3–4
- **Type:** observation
- **Tier:** 1, a demonstrable property of a formula
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3, 4
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-16, AH-2

### B-09
- **Text (verbatim):** "In contrast, the results of the proposed update formula are independent of Nt ."
- **Location:** Sec. III-A, p. 3, Figs. 3–4
- **Type:** observation
- **Tier:** 2, a general property claimed from one case
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3, 4 (unidirectional excitation only)
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-16, AH-2

### B-10
- **Text (verbatim):** "The proposed update (13) thus remains consistent for all ratios κhard /κeasy , whereas (8) does not."
- **Location:** Sec. III-A, p. 3, Fig. 5
- **Type:** observation
- **Tier:** 2, a general property claimed from one case
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5 (jx against ratio for one unstated h)
- **References cited for it:** none
- **Depends on:** B-07
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-16

### B-11
- **Text (verbatim):** "For isotropic materials, κ = κI, both formulas reduce to (3)."
- **Location:** Sec. III-A, p. 2
- **Type:** model
- **Tier:** 1, algebra
- **Headline:** no
- **Evidence offered in the paper:** Eqs. (3), (8), (13)
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-15

## Group C: Anhysteresis function and parameter identification

### C-01
- **Text (verbatim):** "The anhysteretic part of the model is also given an angular dependency."
- **Location:** Abstract; Sec. III-B, Eqs. (14)–(17), Table I
- **Type:** model
- **Tier:** 1, the use of a parameter interpolation between two axis fits
- **Headline:** yes
- **Evidence offered in the paper:** Eqs. (14)–(17), Table I, Fig. 6
- **References cited for it:** [17]
- **Supplementary material:** not needed
- **Checklist items:** P-15

### C-02
- **Text (verbatim):** "each anhysteresis parameter p ∈ {Js , a, b, c} is a convex combination of its easy- and hard-axis fit"
- **Location:** Sec. III-B, p. 3 (Eq. 17 follows)
- **Type:** method
- **Tier:** 1, a description of an equation
- **Headline:** no
- **Evidence offered in the paper:** Eq. (17), Table I caption ("Geometric Interpolation")
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-15

### C-03
- **Text (verbatim):** "The only additional fitting parameter is the exponent n for every anhysteresis parameter, and the axis fits are unaffected because w = 0 and w = 1 on the easy and hard axes, respectively."
- **Location:** Sec. III-B, p. 4; Sec. IV, p. 4 ("one interpolation exponent np per parameter ... 12 parameters in total"); Table I
- **Type:** method
- **Tier:** 1, a description of the parameter count
- **Headline:** no
- **Evidence offered in the paper:** Table I lists four different exponents
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-14

### C-04
- **Text (verbatim):** "The proposed model is fitted to pulsed-field measurements of an NdFeB magnet at different inclination angles ϕ of the applied field."
- **Location:** Sec. IV, p. 4
- **Type:** method
- **Tier:** 1, a statement of what was done
- **Headline:** no
- **Evidence offered in the paper:** Figs. 6–9; the paper gives no sample, pulse or calibration details
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-5, P-8, AH-4, AH-5

### C-05
- **Text (verbatim):** "A single pinning cell is used because the measurements only include the major loop and no inner loops."
- **Location:** Sec. IV, p. 4
- **Type:** method
- **Tier:** 1, a modelling choice with a stated reason
- **Headline:** no
- **Evidence offered in the paper:** the statement; Fig. 7 shows major loops only
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-12

### C-06
- **Text (verbatim):** "J meas is the anhysteresis extracted from the measured loops as the mean of the ascending and descending branch fields at equal polarization."
- **Location:** Sec. IV, p. 4; Fig. 6
- **Type:** method
- **Tier:** 1, a data-processing step
- **Headline:** no
- **Evidence offered in the paper:** the statement; Fig. 6
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-9, P-10

### C-07
- **Text (verbatim):** "The model shows how well it can represent the measured behavior, not how well it can predict conditions it has not encountered before. This is because the same data are used for both fitting and comparison."
- **Location:** Sec. IV, p. 4
- **Type:** method
- **Tier:** 1, a statement of the paper's own limitation
- **Headline:** no
- **Evidence offered in the paper:** the statement; Eq. (18)
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-19, P-20, AH-3

### C-08
- **Text (verbatim):** "It can be observed that the ratio κhard /κeasy = 0.9127"
- **Location:** Sec. IV, p. 4; Table II
- **Type:** quantity
- **Tier:** 1, a ratio of two fitted values
- **Headline:** no
- **Evidence offered in the paper:** Table II (κx = 989.7 kA/m, κy = κz = 903.3 kA/m); no uncertainty is given
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-15

### C-09
- **Text (verbatim):** "is near 1 (isotropic materal), because the coercivity is only decreasing for high inclination angles, as seen in Figure 7"
- **Location:** Sec. IV, p. 4 (continuing the sentence of C-08)
- **Type:** interpretation
- **Tier:** 1, a reading of a figure
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7
- **References cited for it:** [18] (for other materials, in the next sentence)
- **Depends on:** C-08
- **Supplementary material:** not needed
- **Checklist items:** P-16

## Group D: Comparison with the measurements

### D-01
- **Text (verbatim):** "The model is compared to measurements taken from an NdFeB magnet and reproduces the measured loops for field inclinations of up to 30° from the easy axis."
- **Location:** Abstract; Sec. IV, p. 4 ("For small inclination angles up to 30◦ , the model reproduces the measured curves well."); Conclusion, p. 5; Figs. 6–9
- **Type:** comparison
- **Tier:** 2, agreement of a fitted model with one data set
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 7 (J–H loops), Fig. 8 (RMSE), Fig. 9 (B–H loops)
- **References cited for it:** none
- **Depends on:** C-04, C-07
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-6, P-11, P-12, P-18, P-19, AH-3

### D-02
- **Text (verbatim):** "For angles above 45◦ , however, it deviates from the measurements, which can be observed from the plot of the root mean square error (RMSE) of the fitted j shown in Figure 8."
- **Location:** Sec. IV, p. 4; Fig. 8; Conclusion, p. 5
- **Type:** observation
- **Tier:** 1, a reported limitation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-16

### D-03
- **Text (verbatim):** "A possible explanation is that the model does not represent the crystalline anisotropy explicitly: anisotropy enters only through the easy- and hard-axis anhysteretic fits and the pinning ellipsoid."
- **Location:** Sec. IV, p. 4
- **Type:** interpretation
- **Tier:** 1, a hedged explanation of a model failure
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **References cited for it:** none
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-7

### D-04
- **Text (verbatim):** "These J–H deviations are less visible when the loops are evaluated in terms of the flux density b."
- **Location:** Sec. IV, p. 4; Fig. 9 (p. 5)
- **Type:** observation
- **Tier:** 1, a statement about a figure
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-16

### D-05
- **Text (verbatim):** "Uniaxial anisotropy and angle-dependent switching are incorporated via the anhysteresis and geometrically consistent pinning description."
- **Location:** Introduction, p. 1; Secs. III–IV; Table II
- **Type:** model
- **Tier:** 2, whether the new pinning description does what it is for
- **Headline:** no
- **Evidence offered in the paper:** Table II, Figs. 7–8; no comparison with isotropic pinning
- **References cited for it:** none
- **Depends on:** B-02, D-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7

### D-06
- **Text (verbatim):** "Recoil lines are obtained inherently from the single-cell model"
- **Location:** Conclusion, p. 5; Fig. 9
- **Type:** model
- **Tier:** 1, a property of the model
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9 (modelled recoil lines); no measured recoil data
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-11

### D-07
- **Text (verbatim):** "whereas many existing PM models must switch between a major-loop description and a separate description of the recoil lines [4]."
- **Location:** Conclusion, p. 5
- **Type:** comparison
- **Tier:** 1, a statement about what a cited work does
- **Headline:** no
- **Evidence offered in the paper:** the citation
- **References cited for it:** [4]
- **Depends on:** D-06
- **Supplementary material:** not needed
- **Checklist items:** P-12

## Group E: Three-dimensional character and significance

### E-01
- **Text (verbatim):** "A geometrically consistent, three-dimensional anisotropic extension of the VPM was presented, consisting of an ellipsoidal pinning region and an angle-dependent anhysteretic function."
- **Location:** Conclusion, p. 5; Abstract; Introduction, p. 1 ("This work therefore presents a three dimensional (3D) anisotropic EB material model for permanent magnets.")
- **Type:** significance
- **Tier:** 2, a new model variant
- **Headline:** yes
- **Evidence offered in the paper:** Secs. III–IV; all examples are in two dimensions (Fig. 2) or are fixed-direction excitations
- **References cited for it:** none
- **Depends on:** B-02, C-01, D-01
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-12

### E-02
- **Text (verbatim):** "The model is by design three-dimensional, and since the isotropic VPM is already used in finite element formulations, this extension should also be usable in that context."
- **Location:** Conclusion, p. 5
- **Type:** significance
- **Tier:** 1, a hedged expectation
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence; no finite element use is shown
- **References cited for it:** none (the isotropic use is in [10])
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-12

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Modeling the anisotropic hysteresis behaviour…" | A-09 |
| Abstract 2: "This work extends the energy-based vector play model…" | B-01 |
| Abstract 3: "Special attention is paid to the geometrically consistent adaptation…" | B-02, B-04, B-07 |
| Abstract 4: "The anhysteretic part of the model is also given an angular dependency." | C-01 |
| Abstract 5: "The model is compared to measurements taken from an NdFeB magnet…" | D-01, C-04, C-07 |
| Conclusion 1: "A geometrically consistent, three-dimensional anisotropic extension…" | E-01, B-02, C-01 |
| Conclusion 2: "Recoil lines are obtained inherently from the single-cell model…" | D-06, D-07 |
| Conclusion 3: "Compared with measurements on an NdFeB magnet…" | D-01, D-02 |
| Conclusion 4: "Deviations remain at larger angles, which calls for further model extensions." | D-02 |
| Conclusion 5 (within paragraph 1): "The model is by design three-dimensional…" | E-02 |
| Introduction: "Although anisotropic extensions of the EB model exist…" and "To the best of the authors’ knowledge…" | A-03, A-04 |
| Introduction: "This work therefore presents a three dimensional (3D) anisotropic EB material model…" | E-01 |
| Introduction: "Uniaxial anisotropy and angle-dependent switching are incorporated…" | D-05 |

## Reading list for Phase 4

- [16] Prigozhin et al. (high priority; the source of the direct update (8) and of the variational EB scheme); opened in full.
- [15] Jacques, thesis (high priority; the premise of requirement (ii) and of "the VPM is exact"); reach to be attempted, otherwise recorded as not accessed.
- [14] Chen et al., IEEE Trans. Ind. Electron. (high priority; ellipsoidal pinning and the novelty claims); reach to be attempted.
- [4] Westerberg et al., JMMM (main outside support for D-07 and A-06); reach to be attempted.
