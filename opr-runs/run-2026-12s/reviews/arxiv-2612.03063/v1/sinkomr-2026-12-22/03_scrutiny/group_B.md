# Group B: Raman charge analysis

### B-01: Tentative mode assignment

**Check.** [C-003] (arXiv text read) finds the out-of-phase ν27 combination the most intense κ-dimer Raman band, masking in-phase ν3; its calculation is for the κ-Hg(SCN)2Cl geometry. The paper calls the assignment tentative. No polarization or isotope test on these crystals. A survey [C-005] lists published κ-HgBr Raman ν2 near 1494 cm⁻¹, about 12 cm⁻¹ above the paper's upper band, and κ-HgCl ν3 entries at 1462–1464 cm⁻¹, close to the paper's stronger band (older assignments, which [C-003] argues against for κ salts). The paper does not discuss these.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A tentative assignment with a cited calculation behind it.

### B-02: Fitted ν27 values

**Check.** The values match Fig. 2a and d. Baseline treatment, fit window and widths are not stated, and the κ spectra dip below zero away from the peaks. The ±0.55 cm⁻¹ is a mean fit error, not a reproducibility; this matters for B-04, not for reporting the fitted numbers.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fitted positions as reported.

### B-03: Reference test of Eq. (2)

**Claim (verbatim).** "Two ρ = +0.5 references test the transfer of Eq. (2) to the Raman-active mode…" (Sec. 3.2)

**Internal evidence.** Eq. (2) at ρ = 0.5 gives 1468; 1468 − 1466.3 = 1.7 and 1468 − 1463.8 = 4.2 cm⁻¹. Both references sit at one charge, so only the offset is tested, which the paper says. β′-(ET)2ICl2 is not κ-type. The Cu[N(CN)2]Br spectrum was taken on another day with a different aperture, Si-calibrated.

**Literature.** Eq. (2) is for the infrared ν27 of flat molecules [C-004, abstract]. [C-003] uses 1468 cm⁻¹ and 140 cm⁻¹ per e for ν27 in its Raman simulation.

**Alternatives.** Structure-dependent offsets of order 10 cm⁻¹ [C-005].

**Standard practice.** A calibration series at more than one charge (P-5); not available here, and stated.

**Strongest reading.** The offset at ρ = 0.5 is a few cm⁻¹ for two salts.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Offsets recompute and the untested slope is stated.

### B-04: Bromide Type A has smaller molecular charge

**Claim (verbatim).** "The charge-sensitive Raman mode indicates a smaller molecular charge, and thus a higher effective Hg content, in Type A than in Type B for the bromide" (Abstract)

**Internal evidence.** Δν27 = 1462.5 − 1460.9 = 1.6 cm⁻¹, Δx = 2 × 1.6/140 = 0.023, Δρ = 0.011. The quoted uncertainty of the difference is 0.55·√2 = 0.78 cm⁻¹, so 2.1σ, from fit errors only. The number of crystals per type and the spread between crystals or locations are not given. The difference is below the 2.6 cm⁻¹ resolution (fitting can do better than the resolution, but then repeatability has to be shown). The fitted ν2 band, also charge sensitive [C-004], moves by +0.3 cm⁻¹ for Br where a shift of about 1.4 cm⁻¹ would follow at the ν2 slope of 120 cm⁻¹/e (calculation: 0.011 × 120); for Cl it moves by −1.6 cm⁻¹, as large as the bromide ν27 difference. ν2 is a weaker, coupled mode [C-004] whose fit error is not given, so this is an absence of support and not evidence against. A weak ν3 admixture, which the paper notes would bias ν27, could differ between samples.

**Literature.** [C-005] puts the absolute reliability of C=C frequencies at about ±0.045 e, four times Δρ; relative comparisons within one compound can be tighter but need replicates.

**Alternatives.** Crystal-to-crystal scatter, baseline and two-peak fit correlation, laser-spot heterogeneity, structural differences (the two bromide types also differ in stacking, A-04) shifting ν27 without a charge change. None is excluded.

**Standard practice.** Replicate crystals with a scatter-based error (P-20, P-27).

**Possible reply.** The paper states the 2σ size, calls the Raman values provisional (Sec. 4) and notes that elemental analysis orders the bromide the same way. The stated provisos concern calibration and fit error, not scatter between crystals, and the abstract still says "indicates". The elemental data come from an unavailable source. The rating stands.

**Strongest reading.** In these spectra the fitted Br-A peak lies 1.6 cm⁻¹ above Br-B, a marginal difference that hints at, but does not show, a lower charge in Type A.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.2, Fig. 2a, Sec. 2; C-004; C-005
- **Would settle it:** ν27 from several independently grown crystals of each type, measured in alternation, with the between-crystal standard error.
- **Summary:** A 2σ fit-error difference with no replicate scatter and no matching ν2 shift.

### B-05: Chloride tendency

**Check.** Δν27 = 0.6 ± 0.78 cm⁻¹: the sign agrees with the EPMA ordering in Table II, and the paper states the difference is not resolved. "Consistent" holds in sign only; the elemental difference (≈0.30) is far larger than the Raman one (0.009), which the paper notes.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Stated as unresolved, with the sign as observed.

### B-06: Relative differences independent of calibration

**Claim (verbatim).** "These relative differences do not depend on the calibration, but the absolute xeff Raman does." (Sec. 3.2)

**Internal evidence.** Eq. (3) gives Δx = 2Δν27/(slope) with slope 140 cm⁻¹/e. The intercept cancels in a difference; the slope does not, and the paper says the slope is untested.

**Alternatives.** A 98–141 cm⁻¹/e range of slopes across modes and compounds [C-005] shows slopes are calibration choices.

**Standard practice.** Carry slope uncertainty into differences (P-4).

**Strongest reading.** Sign and ordering are independent of the offset and of any positive slope; the size of Δx is not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (3)
- **Would settle it:** state that only the sign and Δν27 are calibration-independent.
- **Summary:** Differences in x scale with the calibration slope.

### B-07: Absolute uncertainty ±0.1

**Check.** The listed terms are 0.02–0.06 in x (reference offsets), ±0.045 e = ±0.09 in x [C-005], and 0.04–0.09 (chloride mismatch). ±0.1 is a fair rounded estimate, not a propagated one, and the possible ν3 bias is not quantified.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent in size with the listed contributions.

### B-08: Agreement with structural x

**Check.** 2.92, 2.90 against 2.89/2.90; 2.87, 2.86 against 2.78 (+0.09, +0.08) and 2.82 (+0.05, +0.04). [C-001] gives 2.90 ± 0.02 and 2.82 ± 0.02. Refs. [1], [6] were not opened in full. With ±0.1 on x the agreement cannot discriminate much.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Numbers agree with the cited values as stated.

### B-09: Infrared value cannot serve as reference

**Claim (verbatim).** "The infrared ν27 of κ-HgBr itself, ≈ 1454 cm−1 [11], corresponds to ρ ≈ 0.6 and therefore cannot serve as an infrared–Raman reference." (Sec. 3.2)

**Internal evidence.** (1538 − 1454)/140 = 0.60, x = 2.80: below the structural 2.89 and the Raman 2.92. The reason given for setting it aside is that it disagrees with the expected charge, which is what a test of the calibration would look for. The same compound then supports Eq. (2) applied to Raman (B-08).

**Literature.** [C-005] lists 1454 cm⁻¹ for κ-HgBr at 300 K, citing sources other than [11]; the full text of [11] was not reached.

**Alternatives.** Infrared bandshape effects, a real Davydov splitting between infrared and Raman components, or a failure of Eq. (2) for this compound.

**Standard practice.** Test alternatives before discarding a discrepant datum (P-8).

**Strongest reading.** The infrared value disagrees with Eq. (2) by about 0.05 e, and the reason is unknown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.2
- **Would settle it:** infrared and Raman ν27 on the same crystals.
- **Summary:** The discrepancy is set aside without an independent reason; the paper's stated ±0.1 covers its size.

### B-10: Raman above elemental values

**Check.** Differences 0.15, 0.33, ≈0.12, ≈0.41.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputes from Table II.

### B-11: Preliminary XPS

**Check.** No spectrum, fit or sample detail is shown, and the paper calls the test preliminary.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.2
- **Would settle it:** the Hg 4f spectra with fits.
- **Summary:** No data shown.

## Group B summary

- Verdicts: 7 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-02, B-04, B-05
- Registry changes made in this phase: none
