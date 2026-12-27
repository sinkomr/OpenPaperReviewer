# Group C: Raman analysis

### C-01: Charge count

**Check.** With Hg2+ and X−, 4ρ + 2x − 8 = 0 gives x = 4 − 2ρ. x = 2.89 gives ρ = 0.555, i.e. 1.11 holes per dimer, as stated. The assumption of fully ionised Hg2+ is stated openly. Oike et al. describe the same 11 % hole doping from x = 2.89 [C-004].

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-02: Assignment of the lower band to the ν27-derived mode

**Check.** Girlando [C-002, full text] finds that in a centrosymmetric dimer the out-of-phase b1u ν27 combination is the most intense Raman band and that the in-phase ag ν3 "is almost completely masked" in backscattering from the ET layers, "especially in the parallel or unpolarized spectra". The paper applies this to the same κ-type geometry and labels the assignment tentative. The two-band spectra in Fig. 2(a) match that description.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-03: Possible ν3 contribution biases ν27 upward

**Check.** Girlando's simulation parameters put ag ν3 at 1479 cm−1 and b1u ν27 at 1468 cm−1 at ρ = 0.5 [C-002, Table B.1], 11 cm−1 apart, matching "≈ 10 cm−1 higher". An unresolved component on the high side of a fitted single Lorentzian pulls its centre upward. The paper states this bias openly. Its relevance to the A − B differences is taken up in D-01.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-04: Fitted ν27 values

**Check.** The four values match the labels in Fig. 2(a) and the points in Fig. 2(d). The spectra are shown as data points with fits; the κ-HgCl spectra are noisier than the bromide ones. The six panels show visibly different noise and line shapes, with no sign of duplicated data (P-6). Baseline treatment and fit range are not stated, and residuals are not shown (P-14, P-42). These values are the fit output; whether ±0.55 cm−1 is their full uncertainty is judged in C-09.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-05: Girlando used the same parameters

**Check.** Girlando's Table B.1 lists b1u ν27 with ωi(0.5) = 1468.0 cm−1 and Δi = 140.0 cm−1 [C-002], matching Eq. (2) at ρ = 0.5 (1398 + 70 = 1468). These are parameters adopted in a phenomenological simulation, i.e. taken over from the IR relation, not an independent Raman calibration; the paper does not claim otherwise, and states that slope and linearity are untested.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-06: The two ρ = +0.5 references lie below Eq. (2)

**Check.** Eq. (2) at ρ = 0.5 is 1468 cm−1. Fig. 2(b) gives 1466.3 cm−1 for κ-(ET)2Cu[N(CN)2]Br (1.7 below) and Fig. 2(a) gives 1463.8 cm−1 for β′-(ET)2ICl2 (4.2 below). Recomputed values agree. The κ-(ET)2Cu[N(CN)2]Br reference was measured on a different day with a different confocal hole, which the paper states.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-07: IR ν27 of κ-HgBr ≈ 1454 cm−1 from [11]

**Claim (verbatim).** "The infrared ν27 of κ-HgBr itself, ≈ 1454 cm−1 [11], corresponds to ρ ≈ 0.6 and therefore cannot serve as an infrared–Raman reference." (Sec. 3.2)

**Internal evidence.** The arithmetic holds: (1538 − 1454)/140 = 0.60.

**Literature.** Only the abstract of [11] could be read [C-001]; it gives Eq. (2) but not a κ-HgBr frequency. Whether [11] reports ≈ 1454 cm−1 for κ-HgBr could not be checked.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** If [11] reports 1454 cm−1, the arithmetic is right. Worth noting: an IR value giving ρ ≈ 0.6 (x ≈ 2.8) for κ-HgBr, against structural x = 2.89–2.90, would itself show that Eq. (2) misplaces this compound by ≈ 6 cm−1, a scale larger than the A − B differences.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. 3.2 p. 5; C-001
- **Would settle it:** the full text of [11], or the authors quoting the table or figure in [11] that gives the κ-HgBr value.

### C-08: Provisional Raman-derived Hg contents

**Claim (verbatim).** "…provisional effective Hg concentration xRaman from Eq. (3) (absolute uncertainty ≈ ±0.1)." (Table II; Sec. 3.2; Sec. 4)

**Internal evidence.** Recomputed with Eq. (3): 1462.5 → ρ = 0.539, x = 2.921; 1460.9 → 0.551, 2.899; 1459.1 → 0.564, 2.873; 1458.5 → 0.568, 2.864. Table II (2.92, 2.90, 2.87, 2.86) agrees. The uncertainty budget is reasoned openly: reference offsets of 1.7–4.2 cm−1 (0.02–0.06 in x), a ±0.045 e scatter among ρ = +0.5 salts (≈ ±0.09 in x), and an excess of 0.04–0.09 over the structural chloride x. ±0.1 covers these. The paper calls the values provisional and "effective", and restricts Eq. (2) to ρ ≈ 0.53–0.57, a range that contains all four results.

**Literature.** Eq. (2) and its flat-molecule intercept are as in [11] [C-001, abstract]. The ≈ 20 cm−1 and ±0.045 e scatter is as in [13] [C-003, full text], whose authors conclude that such relations are better suited to charge differences than to absolute site charge, which matches the paper's caution.

**Alternatives.** Structural influences on ν27 (cell size, stacking) could shift absolute values; they are inside the ±0.1 budget, which is built from exactly that scatter.

**Standard practice.** P-22, P-23: the calibration's own uncertainty is carried into the absolute value. Done, at the level of a stated estimate.

**Strongest reading.** As written: provisional, effective x values of 2.86–2.92 with an absolute uncertainty of about ±0.1, which do not distinguish the four types from one another or from the structural values.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-09: Bromide difference ≈ 2σ, chloride unresolved

**Claim (verbatim).** "With independent errors of ±0.55 cm−1, a difference carries ±0.78 cm−1: the bromide difference is about twice its uncertainty, whereas the chloride difference is not resolved." (Sec. 3.2)

**Internal evidence.** Arithmetic: √2 × 0.55 = 0.78; 1.6/0.78 = 2.1; 0.6/0.78 = 0.8. Correct for the stated error. But ±0.55 cm−1 is the "mean fit standard error", a statistical error of the line centre. The spectra are "averaged over at least three locations on each crystal", and the scatter between locations is not reported; the number of crystals per type is not stated (Q-1); whether the four types were measured on the same day against the same Si calibration is not stated (Q-3); no laser-power check is given (A-03). Any of these could equal or exceed 0.55 cm−1. The relevant shift (1.6 cm−1) is also smaller than the 2.6 cm−1 resolution, so baseline and fit-range choices (not described) can move it.

**Literature.** Not applicable.

**Alternatives.** Location-to-location, crystal-to-crystal and day-to-day scatter; laser heating; fit-model dependence. None is quantified.

**Standard practice.** P-17, P-20, P-44: the uncertainty used for a difference should include the scatter between independent measurements (locations, crystals), not only the fit covariance.

**Strongest reading.** Relative to the fit error alone, the bromide difference is ≈ 2σ and the chloride ≈ 0.8σ; the significance of the bromide difference against the full measurement scatter is not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 2 p. 2; Sec. 3.2 pp. 4–5
- **Would settle it:** ν27 for each location and each crystal (several crystals per type, same day), giving the between-location and between-crystal standard deviation.

### C-10: Relative differences do not depend on the calibration

**Claim (verbatim).** "These relative differences do not depend on the calibration, but the absolute xRaman does." (Sec. 3.2)

**Internal evidence.** The frequency differences (1.6 and 0.6 cm−1) do not. The quoted Δx (0.023, 0.009) do: Δx = 2Δν/140 depends on the slope, which the paper itself says is "not tested". The paper's own numbers suggest the slope matters: the structural Br − Cl difference in x (2.89/2.90 vs 2.78/2.82, i.e. 0.08–0.11) would under Eq. (3) correspond to 5.6–7.7 cm−1, while the measured Br − Cl difference in mean ν27 is ≈ 2.9 cm−1.

**Literature.** Priya et al. [C-003] give 141 cm−1/e from charge-ordered states, close to 140; that supports the slope for intramolecular charge differences, not for small bulk doping changes.

**Alternatives.** Structural (halide) effects on ν27 could also explain the Br − Cl mismatch, which the paper suggests ("smaller chloride cell").

**Standard practice.** P-22: the slope uncertainty should be carried into Δx.

**Strongest reading.** The frequency differences and their ordering are independent of the calibration; their conversion to Δx depends on an untested slope.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (3); Sec. 3.2 p. 5; Table II
- **Would settle it:** a slope measured on Raman for several κ salts of known, different charge, or Δx quoted with a slope uncertainty.

### C-11: Eq. (2) reproduces the bromide, overshoots the chloride

**Check.** Eq. (2) predicts 1460.3 (x = 2.89) to 1461.0 cm−1 (x = 2.90) for κ-HgBr; measured 1460.9 and 1462.5. For κ-HgCl it predicts 1452.6 (x = 2.78) to 1455.4 cm−1 (x = 2.82); measured 1458.5–1459.1, i.e. x higher by 0.04–0.09 (recomputed 2.864–2.873 minus 2.78–2.82). Priya et al. report Hg2.90Br8 and Hg2.82Cl8 with δ = 0.10 ± 0.02 and 0.18 ± 0.02 [C-006, full text], and they cite δ = 0.22 for the chloride from the Chernogolovka group, consistent with x = 2.78 attributed to [6]. [6] itself was read only at abstract level [C-005]. "Possibly because of the smaller chloride cell" is offered as a possibility.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-12: Raman exceeds elemental values; x is an effective estimate

**Check.** From Table II: 2.92 − 2.77 = 0.15, 2.90 − 2.57 = 0.33, 2.87 − 2.75 = 0.12, 2.86 − 2.45 = 0.41, i.e. 0.1–0.4, largest for Type B, as stated. The conclusion that xRaman is "an effective, charge-based estimate" is a cautious reading. Note that the elemental values for Type B (2.45–2.57) are far below the structural values (2.78–2.90) [C-006], which points to the standardless elemental analysis as a large part of the discrepancy (P-38).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-13: Preliminary XPS

**Claim (verbatim).** "A preliminary X-ray photoelectron spectroscopy test on non-fresh crystals of all four types shows one dominant Hg 4f doublet without a systematic Type A/Type B difference, consistent with one dominant Hg environment…" (Sec. 3.2)

**Internal evidence.** No spectrum, binding energy or fit is shown. "Non-fresh" crystals and the surface sensitivity of XPS mean the result may not represent the bulk.

**Literature.** Not applicable.

**Alternatives.** Surface degradation or contamination could dominate the Hg 4f signal.

**Standard practice.** P-1, P-49: data supporting a statement are shown; sample history is given.

**Strongest reading.** The authors report a preliminary observation that cannot be assessed.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.2 p. 2
- **Would settle it:** the Hg 4f spectra of the four types with fits, on freshly cleaved crystals.

## Group C summary

- Verdicts: 9 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-04, C-09 (D-01, D-02)
- Registry changes made in this phase: none
