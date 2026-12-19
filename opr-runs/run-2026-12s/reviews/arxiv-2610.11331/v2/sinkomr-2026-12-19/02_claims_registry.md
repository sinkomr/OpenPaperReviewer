# Phase 2: Claims registry

40 claims in six groups. Headline claims (title and abstract depend on them): A-06, B-01, B-07, C-03, C-04, D-04, F-01.

## Group A: Foundations and the estimation method

### A-01
- **Text (verbatim):** "Kane’s theory for semiconductors showed that the exponent n reflects the excitation process, the scattering of photoelectrons before escape, and the origin of the emission [1]"
- **Location:** Sec. 1, p. 1; Table S6, p. 25
- **Type:** citation
- **Tier:** 1, standard textbook-level theory
- **Headline:** no
- **Evidence offered in the paper:** citation [1]; Table S6
- **References cited for it:** [1]
- **Supplementary material:** partly needed (Table S6), available
- **Checklist items:** P-26

### A-02
- **Text (verbatim):** "Gobeli and Allen [2] analyzed the spectrum of a cleaved Si surface in ultrahigh vacuum as the sum of a direct and an indirect transition"
- **Location:** Sec. 1, p. 1
- **Type:** citation
- **Tier:** 1, a cited experimental analysis
- **Headline:** no
- **Evidence offered in the paper:** citation [2]
- **References cited for it:** [2]
- **Supplementary material:** not needed
- **Checklist items:** P-26

### A-03
- **Text (verbatim):** "Here, we avoid the logarithmic transformation and scan n continuously on the 1/n-power fit (1/n-Scan)."
- **Location:** Sec. 2.1, p. 3
- **Type:** method
- **Tier:** 1, a description of what was done
- **Headline:** no
- **Evidence offered in the paper:** Eqs. 1–3; Fig. 1; Fig. 2
- **References cited for it:** [4], [5]
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-9

### A-04
- **Text (verbatim):** "The error scale, which is common to all models, is not counted in k. Our previous work [5] counted it; this shifts all AIC values by a constant and leaves the differences between models unchanged."
- **Location:** Sec. 2.1, p. 3
- **Type:** model
- **Tier:** 1, algebra
- **Headline:** no
- **Evidence offered in the paper:** Eq. 3
- **References cited for it:** [5]
- **Supplementary material:** not needed
- **Checklist items:** P-24

### A-05
- **Text (verbatim):** "Because P increases approximately in inverse proportion to the step width ∆n, the product is independent of the step width."
- **Location:** Sec. 2.2, p. 3
- **Type:** model
- **Tier:** 1, a property of a discretised distribution
- **Headline:** no
- **Evidence offered in the paper:** Eq. 4 and the definition of P; asserted
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-24

### A-06
- **Text (verbatim):** "the spread of the resulting Akaike weights (P × ∆n) quantifies the uncertainty of the estimate"
- **Location:** Abstract, p. 1 (Introduction, p. 2: "quantifies the uncertainty of the estimate through the Akaike weights"; Sec. 2.2, p. 3: "the effective width of the estimate")
- **Type:** method
- **Tier:** 2, a new uncertainty measure for a new method
- **Headline:** yes
- **Evidence offered in the paper:** Eq. 4; Fig. 2b; Au values (Sec. 4.1, Fig. S3); Figs. 3 and S5 (P × ∆n traces)
- **References cited for it:** [5], [10]
- **Depends on:** A-05
- **Supplementary material:** partly needed (Fig. S3), available
- **Checklist items:** P-3, P-23, P-24

### A-07
- **Text (verbatim):** "An exponent can be assigned to a single process when this width is below half the spacing (0.25); allowing a margin for measurement error, we set the criterion to P × ∆n ≤ 0.3"
- **Location:** Sec. 2.2, p. 3
- **Type:** method
- **Tier:** 2, a design choice that sets a pass/fail threshold
- **Headline:** no
- **Evidence offered in the paper:** Kane's exponent spacing (Table S6); Au mean P × ∆n = 0.27
- **References cited for it:** [1]
- **Depends on:** A-01, A-06
- **Supplementary material:** partly needed (Table S6), available
- **Checklist items:** P-24, P-26

## Group B: Residual metrics and criteria

### B-01
- **Text (verbatim):** "Here we present residual diagnostics that separate the two causes."
- **Location:** Abstract, p. 1 (the two causes: the data or the model)
- **Type:** method
- **Tier:** 2, a new diagnostic framework with performance implied
- **Headline:** yes
- **Evidence offered in the paper:** Table 1; Figs. 2–4; Tables 2 and S5; Sec. 4.1–4.2; S6
- **References cited for it:** [5], [7], [8]
- **Depends on:** B-02, B-03, B-04, B-05, B-07
- **Supplementary material:** partly needed (S3, S6), available
- **Checklist items:** P-6, P-7, P-8, P-13, P-14, P-25

### B-02
- **Text (verbatim):** "it increases when isolated spikes are present: because the fit minimizes the MAE, a spike remains in the residuals and raises the RMSE more than the MAE."
- **Location:** Sec. 2.3, p. 4
- **Type:** model
- **Tier:** 1, elementary property of RMSE and MAE
- **Headline:** no
- **Evidence offered in the paper:** reasoning; Table S5 (RMR under noise models)
- **Supplementary material:** partly needed (S6), available
- **Checklist items:** P-17

### B-03
- **Text (verbatim):** "When components with different thresholds overlap, a single power law deviates smoothly from the spectrum, and the residuals show positive first-order correlation even when NMAE and RMR are within their criteria."
- **Location:** Sec. 2.3, p. 4
- **Type:** model
- **Tier:** 1, textbook behaviour of DW under smooth misfit
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4 (one spectrum); S6
- **References cited for it:** [7]
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-25

### B-04
- **Text (verbatim):** "As the criterion, we use the lower bound of the 5% one-sided test for positive autocorrelation, dL ≈ 1.46 (N ≈ 50) [7, 8]."
- **Location:** Sec. 2.3, p. 4; S6, p. 24
- **Type:** citation
- **Tier:** 1, a tabulated statistical value
- **Headline:** no
- **Evidence offered in the paper:** citations [7], [8]; S6 (dL = 1.46, dU = 1.63 for two regressors; 1.42 and 1.67 for three)
- **References cited for it:** [7], [8]
- **Supplementary material:** partly needed (S6), available
- **Checklist items:** P-25

### B-05
- **Text (verbatim):** "Under shot noise, 14% of individual spectra that follow a single power law give DW below dL ; with a window of ten measurements, the probability that the rule flags such spectra is below 10−3"
- **Location:** Sec. 2.4, p. 5; Table S5, p. 24
- **Type:** quantity
- **Tier:** 1, a simulation result that can be reproduced
- **Headline:** no
- **Evidence offered in the paper:** S6, Table S5 (500 simulated spectra)
- **Depends on:** B-06
- **Supplementary material:** fully needed (S6), available
- **Checklist items:** P-11, P-17, P-25

### B-06
- **Text (verbatim):** "Even when σi varies between points, as for shot noise, the mean of DW remains close to 2 as long as the residuals are independent"
- **Location:** Sec. 2.3, p. 5; S6
- **Type:** model
- **Tier:** 1, statistical property
- **Headline:** no
- **Evidence offered in the paper:** Table S5
- **Supplementary material:** partly needed (S6), available
- **Checklist items:** P-25

### B-07
- **Text (verbatim):** "We set the criteria empirically 5–20% above these means: NMAE ≤ 5%, RMR ≤ 1.7 (upper warning level 2.0), ∆R2 ≤ 0.05, and P × ∆n ≤ 0.3."
- **Location:** Sec. 4.1, p. 6; S6, p. 23; Abstract ("With criteria set from an Au reference")
- **Type:** method
- **Tier:** 2, criteria set from ten spectra and then applied
- **Headline:** yes
- **Evidence offered in the paper:** Au spectra (Fig. S3, S4; Table 2); S6
- **References cited for it:** [9]
- **Depends on:** C-01, C-02, B-08
- **Supplementary material:** partly needed (S3, S6), available
- **Checklist items:** P-6, P-7, P-11, P-20, P-22

### B-08
- **Text (verbatim):** "Because the criteria were derived from the means, some individual Au spectra exceeded them: NMAE in 2 and RMR in 2 of the 10 measurements."
- **Location:** Sec. 4.1, p. 6; S3, p. 20
- **Type:** observation
- **Tier:** 1, a count that can be read off a figure
- **Headline:** no
- **Evidence offered in the paper:** Fig. S3; S3 text
- **Supplementary material:** partly needed (Fig. S3), available
- **Checklist items:** P-16, P-17, P-19

## Group C: Measurements on Au and on the Si series

### C-01
- **Text (verbatim):** "The residuals were close to white noise, and a single power law described the spectra within the noise."
- **Location:** Sec. 4.1, p. 6; S3
- **Type:** observation
- **Tier:** 1, standard
- **Headline:** no
- **Evidence offered in the paper:** Table 2 (mean DW 2.15); Figs. S3, S4
- **Supplementary material:** partly needed, available
- **Checklist items:** P-6, P-18

### C-02
- **Text (verbatim):** "The exponent was 1.65–2.02 (mean 1.84), slightly below the Fowler value of n = 2 for metals [9]."
- **Location:** Sec. 4.1, p. 6; S3
- **Type:** quantity
- **Tier:** 1, value with a standard benchmark
- **Headline:** no
- **Evidence offered in the paper:** Fig. S3 (n trace)
- **References cited for it:** [9]
- **Supplementary material:** partly needed (Fig. S3), available
- **Checklist items:** P-3, P-17, P-23

### C-03
- **Text (verbatim):** "For heavily doped p-type Si, DW fell below its criterion, whereas the means of NMAE and RMR remained within their criteria."
- **Location:** Abstract, p. 1; Sec. 4.2, p. 6; Fig. 3 (right); Table 2
- **Type:** observation
- **Tier:** 2, central observation of the paper
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3 right; Table 2 (DW 0.65; NMAE 4.5 %; RMR 1.34)
- **Depends on:** B-07
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-18, P-20, P-23

### C-04
- **Text (verbatim):** "These spectra therefore fall into the second row of Table 1: a breakdown of the single power-law approximation."
- **Location:** Sec. 4.2, p. 6; Table 1
- **Type:** interpretation
- **Tier:** 2, interpretation that gives the paper its title
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3; Fig. 4; Table 1
- **Depends on:** C-03, B-03, B-04
- **Supplementary material:** partly needed (S5), available
- **Checklist items:** P-8, P-13, P-25

### C-05
- **Text (verbatim):** "The change of NL during air exposure was therefore consistent with a single component."
- **Location:** Sec. 4.2, p. 6; Abstract; Conclusions; S4.3
- **Type:** interpretation
- **Tier:** 2, a result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3 left; Table 2 note a; S4.3 (two-component AIC median 9; more than 10 in 27 of 60); S6 (33 % of individual DW below dL)
- **Depends on:** B-05
- **Supplementary material:** partly needed (S4.3, S6), available
- **Checklist items:** P-8, P-13, P-14, P-21

### C-06
- **Text (verbatim):** "DW was below dL in 51 and 48 of the 60 measurements, respectively, from the start of the series (mean 1.15 and 1.17), and the moving median was below dL throughout."
- **Location:** Sec. 4.2, p. 6; S4.1; Fig. S5
- **Type:** observation
- **Tier:** 1, a count from a figure
- **Headline:** no
- **Evidence offered in the paper:** Fig. S5
- **Supplementary material:** fully needed (Fig. S5), available
- **Checklist items:** P-16, P-19

### C-07
- **Text (verbatim):** "spectra are consistent with the overlap of the indirect and direct transitions of the Si valence band [2, 3]"
- **Location:** Sec. 4.2, pp. 6–7 ("Their" is on p. 6); S4.2
- **Type:** interpretation
- **Tier:** 2, interpretation of a flagged series
- **Headline:** no
- **Evidence offered in the paper:** citations [2], [3]; DW below dL; S4.2; no two-component fit for PH or NH is shown
- **References cited for it:** [2], [3]
- **Depends on:** C-06
- **Supplementary material:** partly needed (S4.2), available
- **Checklist items:** P-8, P-13

### C-08
- **Text (verbatim):** "NMAE, RMR, and ∆R2 of PL are comparable to those of Au and NL, whereas the mean DW of PL (0.65) is far below dL"
- **Location:** Sec. 4.2, p. 7; Table 2
- **Type:** comparison
- **Tier:** 1, comparison of tabulated means
- **Headline:** no
- **Evidence offered in the paper:** Table 2
- **Checklist items:** P-17

### C-09
- **Text (verbatim):** "A two-component fit with the exponents of Section S5 improved the AIC of NL by a median of 9 (more than 10 in 27 of the 60 spectra), compared with 53 for PL"
- **Location:** S4.3, p. 22
- **Type:** quantity
- **Tier:** 1, a stated summary of fits
- **Headline:** no
- **Evidence offered in the paper:** asserted without a figure or table of per-spectrum values
- **Supplementary material:** fully needed; the per-spectrum values are not supplied
- **Checklist items:** P-10, P-16

## Group D: Two-component analysis of PL

### D-01
- **Text (verbatim):** "The AIC (Eq. (3)) decreased from 434.0 for the single power law to 378.4 for the two-component model."
- **Location:** Sec. 4.3, p. 7; Fig. 4
- **Type:** quantity
- **Tier:** 1, a reported fit result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4 legend; S5
- **Supplementary material:** partly needed (S5), available
- **Checklist items:** P-3, P-17

### D-02
- **Text (verbatim):** "DW increased from 0.86 to 1.99 (Fig. 4)."
- **Location:** Sec. 4.3, p. 7; Fig. 4
- **Type:** quantity
- **Tier:** 1, a reported fit result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4 legend and residuals
- **Checklist items:** P-17, P-18

### D-03
- **Text (verbatim):** "In the optimum, the n = 1 component sets in at 4.70 eV and the n = 2.5 component at 5.28 eV."
- **Location:** Sec. 4.3, p. 7; Abstract; Fig. 4; S5
- **Type:** quantity
- **Tier:** 2, extracted values later used in an interpretation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4 legend; S5; no uncertainty
- **Supplementary material:** partly needed (S5), available
- **Checklist items:** P-3, P-4, P-11, P-22

### D-04
- **Text (verbatim):** "A two-component fit confirmed the breakdown for the p-type sample"
- **Location:** Conclusions, p. 9; Sec. 4.3
- **Type:** interpretation
- **Tier:** 2, a verification step for a headline result
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4; Sec. 4.3; S4.3 (median ΔAIC 53 over the PL series); S5
- **Depends on:** C-04, D-01, D-02
- **Supplementary material:** partly needed (S4.3, S5), available
- **Checklist items:** P-6, P-8, P-13, P-24

### D-05
- **Text (verbatim):** "Because the constrained and free models have the same number of parameters, the improvement of the free model results from the order of the thresholds"
- **Location:** Sec. 4.3, p. 7; S5
- **Type:** interpretation
- **Tier:** 2, inference from a model comparison
- **Headline:** no
- **Evidence offered in the paper:** S5, Fig. S10 (AIC 433.4, DW 1.08)
- **Depends on:** D-01
- **Supplementary material:** partly needed (S5, Fig. S10), available
- **Checklist items:** P-9, P-24

### D-06
- **Text (verbatim):** "Within the fixed exponents used here, the direct transition from the valence band near the surface is therefore not supported as the origin of the low-threshold component."
- **Location:** Sec. 4.3, p. 7; S5
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** S5, Fig. S10
- **References cited for it:** [2]
- **Depends on:** D-05
- **Supplementary material:** partly needed, available
- **Checklist items:** P-26

### D-07
- **Text (verbatim):** "The spectrum is consistent with two possible origins that the present data do not distinguish: the valence band on the bulk side, raised toward the Fermi level by downward band bending, and surface or gap states near the Fermi level"
- **Location:** Sec. 4.3, p. 7; S4.2, S5
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** S4.2, S5 (depletion width, gap-state densities), [3]
- **References cited for it:** [3], [S1]
- **Depends on:** D-03
- **Supplementary material:** fully needed (S4.2, S5), available
- **Checklist items:** P-4, P-8, P-26

## Group E: Work function, XPS and threshold relations

### E-01
- **Text (verbatim):** "The work functions Φ of PH, NH, and NL measured by CPD agreed within 0.1 eV (4.11–4.22 eV), and PL had the largest Φ"
- **Location:** Sec. 4.4, p. 7; Table S3
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Table S3; Fig. S2
- **Supplementary material:** fully needed (Table S3), available
- **Checklist items:** P-3, P-5, P-16

### E-02
- **Text (verbatim):** "The XPS Si 2p binding energies of the four HF-treated samples agreed within 0.11 eV, suggesting that the Fermi level is pinned at a common position at the surface"
- **Location:** Sec. 4.4, p. 7; S2
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Table S2; Fig. S1; S1 (C 1s at 284.9 eV used for calibration)
- **Supplementary material:** fully needed (S2), available
- **Checklist items:** P-5, P-8, P-27

### E-03
- **Text (verbatim):** "For PH, NH, and NL, Ith exceeds Φ by 0.9–1.0 eV, consistent with emission from the valence band below the pinned Fermi level."
- **Location:** Sec. 4.4, p. 8; Table S4
- **Type:** interpretation
- **Tier:** 1, a difference of tabulated values
- **Headline:** no
- **Evidence offered in the paper:** Table S4; Fig. S2
- **Depends on:** E-01, E-02
- **Supplementary material:** partly needed, available
- **Checklist items:** P-4, P-5, P-17

### E-04
- **Text (verbatim):** "For PL, Ith ≈ Φ, which suggests emission from occupied states near the Fermi level, consistent with the low-threshold component in Section 4.3."
- **Location:** Sec. 4.4, p. 8; Tables S3, S4; S2
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Table S4 (Ith 4.60, Φ 4.80 before the series, 4.40 after one scan in series n1); S2 text
- **Depends on:** D-03, E-01
- **Supplementary material:** partly needed (Tables S3, S4), available
- **Checklist items:** P-3, P-4, P-15, P-22

### E-05
- **Text (verbatim):** "During the series, Ith of PH, NH, and NL decreased by 0.27–0.32 eV up to the CPD measurement after the series, and Φ decreased by 0.17–0.28 eV; this agreement within about 0.1 eV is consistent with the threshold following the vacuum level"
- **Location:** Sec. 4.4, p. 8; Table S4
- **Type:** interpretation
- **Tier:** 1, tabulated differences
- **Headline:** no
- **Evidence offered in the paper:** Table S4
- **Supplementary material:** partly needed, available
- **Checklist items:** P-17

## Group F: Scope, limits and significance

### F-01
- **Text (verbatim):** "The diagnostics thus identify the spectra that require a multi-component analysis without assuming an emission mechanism."
- **Location:** Abstract, p. 1; Conclusions, p. 9
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Sec. 4.2–4.3; Table 1; S6
- **References cited for it:** [1]
- **Depends on:** B-01, C-04, D-04, A-07
- **Supplementary material:** partly needed, available
- **Checklist items:** P-6, P-8, P-13, P-14

### F-02
- **Text (verbatim):** "a single goodness-of-fit value would not have distinguished the overlap of components from noisy data"
- **Location:** Sec. 5, p. 8
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Table 2 (PL against Au and NL)
- **Depends on:** C-08
- **Supplementary material:** not needed
- **Checklist items:** P-14

### F-03
- **Text (verbatim):** "simulated spectra with Ybg = 2 showed an apparent increase in n of 0.02–0.05, which is small compared with the spacing of 0.5 and with the changes of 0.1–0.3 observed in the series"
- **Location:** Sec. 5, p. 8
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence; the simulation is not shown
- **Supplementary material:** fully needed; not supplied
- **Checklist items:** P-10, P-11

### F-04
- **Text (verbatim):** "The RIKEN KEIKI AC series keeps Ybg at a few counts per second over the measurement range [15]"
- **Location:** Sec. 5, p. 8
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** citation [15]
- **References cited for it:** [15]
- **Supplementary material:** not needed
- **Checklist items:** P-5

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Our automated analysis of photoelectron yield spectroscopy (PYS) estimates…" | A-03 |
| Abstract 2: "When this model fits poorly, however, the analysis cannot tell…" (premise) | B-01, F-02 |
| Abstract 3: "Here we present residual diagnostics that separate the two causes." | B-01 |
| Abstract 4: "The exponent is scanned continuously on a 1/n-power fit…" | A-03, A-04, A-05, A-06, A-07 |
| Abstract 5: "The normalized MAE (NMAE) and the RMSE-to-MAE ratio (RMR) assess…" | B-01, B-02, B-03, B-04, B-05, B-06 |
| Abstract 6: "With criteria set from an Au reference, the diagnostics were applied…" | B-07, B-08, C-01, C-02 |
| Abstract 7: "For heavily doped p-type Si, DW fell below its criterion…" | C-03, C-04, C-08 |
| Abstract 8: "Prompted by this flag, we fitted the spectrum with a two-component model…" | D-01, D-02, D-03, D-05, D-06, D-07 |
| Abstract 9: "For heavily doped n-type Si, the change during air exposure…" | C-05, C-09 |
| Abstract 10: "The diagnostics thus identify the spectra that require…" | F-01 |
| Conclusions 1: "We have constructed a residual-diagnosis framework…" | B-01 |
| Conclusions 2: "The framework evaluates the uncertainty of the effective exponent…" | A-06, B-02, B-03 |
| Conclusions 3: "With criteria set from an Au reference, the framework found the change…" | B-07, C-03, C-04, C-05, C-06, C-07 |
| Conclusions 4: "A two-component fit confirmed the breakdown for the p-type sample…" | D-03, D-04 |
| Conclusions 5: "The framework thus identifies the spectra that require a multi-component analysis…" | F-01 |
| Intro, work function and band-bending interpretation (Sec. 4.4) | E-01, E-02, E-03, E-04, E-05 |
| Intro, cited theory and background | A-01, A-02 |
| Discussion: limits and instrument background | F-03, F-04 |

## Reading list for Phase 4

High priority from Phase 1: [1] Kane, [2] Gobeli and Allen, [3] Miyazaki et al., [5] Yagyu et al. 2026, [8] Savin and White. Added: [10] Burnham and Anderson (the ΔAIC > 10 rule that D-04 leans on) and the Greczynski and Hultman paper (E-02). All were tried; see Phase 4 for what could be reached.
