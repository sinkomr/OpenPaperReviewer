# Group D: First-principles size-dependence calculation

### D-01: Calculations capture the size dependence and support the observation

**Claim (verbatim).** "First-principles-based calculations that include phonon-phonon and phonon-boundary scattering capture this size-dependent behavior and support our experimental observation." (Abstract; p. 4; Fig. 3)

**Internal evidence.** The calculation uses the interatomic force constants of Yang et al. [22], the relaxation-time approximation and Matthiessen's rule (p. 4). Curve values read from Fig. 3 (±0.03): 1.87 (159 nm), 1.94 (198), 2.12 (341), 2.24 (465), 2.30 (583), 2.35 (689). Measured medians (read): 1.82, 1.82, 1.90, 1.97, 2.22, 2.26. The calculated ratio k(689)/k(159) is 1.26; the measured one is 1.23 (90% range about 1.02–1.49, C-02). Every measured 90% interval reaches the curve (two, at 341 and 465 nm, only just). So the curve follows the data. Two limits: the six values are also consistent with no thickness dependence (C-02), so the test of the size dependence is weak; and the absolute level depends on the chosen force-constant set.

**Literature.** The paper states calculated bulk κ values of 1–4 W/m·K (p. 1). [C-006] reports 4.0 ± 0.1 W/m·K along [001] and a κ-phase temperature dependence of about T^−0.5 to T^−0.7. The curve here is close to the measured level (about 7% above); a calculation from [C-006] would be about twice the data at 689 nm. [C-011] (abstract only) describes a model with mode-dependent phonon-boundary scattering added to phonon-phonon lifetimes, which is the approach the paper follows.

**Alternatives.** Agreement could arise from a favourable choice among published calculations, and the weak size dependence follows from any short-lifetime spectrum; a calculation with a different choice would give a similar weak slope at different absolute values.

**Standard practice.** A comparison of calculation and measurement states the bulk value, the boundary-scattering model and the converged k(L), and shows the k-vs-MFP accumulation (P-27, P-28). The main text gives the method in one sentence; details are in SI Sec. S8 (not supplied).

**Strongest reading.** A relaxation-time calculation with Yang's force constants predicts a mild increase of k between 159 and 689 nm (a factor 1.26) and a level within about 7% of the measured k; the measured medians agree with it.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, p. 4; C-006; C-011
- **Summary:** The calculated curve follows the six measured values; the test is weak because the data also allow no trend.

### D-02: Boundary scattering added by Matthiessen's rule

**Check.** The treatment [37] [C-011] includes mode-dependent lifetimes from phonon-phonon and phonon-boundary scattering and is a standard way to calculate k(L). The main text gives no specularity, projection of velocity on the film normal or number of surfaces; those are said to be in SI Sec. S8. For a standard method this does not change the verdict.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The stated approach is a standard one [37]; its parameters are in the SI.

### D-03: Four of six points capture the calculation; measured 12% lower

**Claim (verbatim).** "Four of the six measured points capture the calculations within their uncertainties. The measured thermal conductivities are, on average, 12% lower than the calculations." (p. 4)

**Check.** From the reads in D-01 the ratios measured/calculated are 0.97, 0.94, 0.90, 0.88, 0.96, 0.96; the mean is 0.935, i.e. 6.5% lower (reading uncertainty about ±2%), and (calculated − measured)/measured averages 7.0%. The 341 and 465 nm intervals reach the curve only at their ends (2.13 vs 2.12; 2.24 vs 2.24), so "four of six" is consistent with my read. The 12% does not reproduce; how it was defined is not stated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, p. 4 (values read, ±2%)
- **Would settle it:** the calculated values at the six thicknesses and the definition of the 12%.
- **Summary:** "Four of six" agrees with the figure; the 12% reads as about 7% (±2%).

### D-04: The discrepancy is likely due to defects or the transition layer

**Claim (verbatim).** "This discrepancy likely results from internal defects and/or the thin transition layer that contains other Ga2 O3 phases, which introduce additional phonon scattering." (p. 4)

**Check.** The statement is hedged ("likely") and is not tested. A discrepancy of 7–12% is smaller than the combined uncertainty from C (±5%, B-03), r_spot (±4%) and the data intervals (about ±10–20%), and smaller than the spread between published bulk values (1–4 W/m·K), so the existence of any discrepancy is itself within error. Alternatives: the force-constant set, the relaxation-time approximation, the fixed-parameter treatment (B-02).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; Fig. 3
- **Would settle it:** a calculation including the transition layer, or measurements on films with deliberately different defect content; and a statement that the discrepancy exceeds the combined uncertainty.
- **Summary:** An untested explanation for a difference that is within the stated uncertainty.

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01 (C-03)
- Registry changes made in this phase: none
