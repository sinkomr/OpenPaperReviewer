# Phase 3: Group C, Trimer model and exchange parameters

### C-01: Exchange constants

**Claim (verbatim).** "gives antiferromagnetic J1(Fe–Ni) = −143 ± 15 K and J2(Fe–Fe) = −72 ± 8 K." (Abstract; Sec. 5, Table 2)

**Internal evidence.** An independent implementation reproduces Table S2 to five digits, and a refit to points digitized from Fig. 3b and to the Fig. 3c curves gives J1 = −143.9 K, J2 = −72.3 K, c = 0.117, n = 0.753. But SI S2.4 starts every fit at J1 = −145 to −160 K and J2/J1 = 0.503–0.51. A multi-start search finds a second minimum at J1 = −17.7 K, J2 = −34.7 K (J2/J1 = 1.96), c = 0.118, n = 0.723. With the offset M0 free it fits clearly worse (χ² 1095 against 661; χT part 871 against 529) and needs M0 = −1.0 × 10−5 emu, opposite in sign to the paper's and as large as the holder offset the paper states (±1 × 10−5 emu). With M0 = 0, one of the paper's own systematic variants, the two are equal (1362 against 1346). The quoted ± 15 and ± 8 K have no stated basis and do not cover the paper's own range of −113 to −157 K.

**Literature.** For Fe2Ni oxo-acetates the exchange constants were fitted in ref. [C-006]; only its abstract was read, which gives no Fe–Ni value and no numbers.

**Alternatives.** The second solution has the other singlet–triplet near-degeneracy, at J2/J1 = 2, so its low-temperature behaviour is almost the same. The authors could answer that their branch is preferred by Δχ² ≈ 430 once the required offset M0 is free. That margin was obtained on digitized points, with isotherms taken from the paper's own model curves (which favours the paper's branch), and it vanishes at M0 = 0; only a search on the raw data can settle it.

**Standard practice.** P-13 and P-14 are not met.

**Strongest reading.** Both exchange couplings are antiferromagnetic; −143 and −72 K is the best set found with M0 free, but not the only minimum, and its quoted uncertainty is narrower than the paper's own systematic range.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI S2.4; Table S3; Fig. 3; C-006
- **Would settle it:** Refit the raw data from starting points covering J2/J1 from 0 to at least 5 and report every minimum with χ².
- **Summary:** The fit is reproduced, but an unreported second minimum ties it at M0 = 0, and ±15 K is narrower than the paper's own range.

### C-02: Robustness of the ratio

**Claim (verbatim).** "The ratio J2/J1 = 0.502–0.505 is the robust result." (Sec. 5)

**Internal evidence.** Within the branch found, the ratio stays at 0.500–0.505 across Table S3 (the n = 1 row, gap 0.28 K, implies 0.500, just outside the quoted range). Forcing 0.497 or 0.506 on the digitized data raises χ² sharply, so it is sharply defined inside that branch.

**Literature.** Not needed.

**Alternatives.** J2/J1 ≈ 1.96 (C-01): the next level is then near 35 K instead of 147 K, which changes χT only at intermediate temperatures. It fits worse with M0 free (Δχ² ≈ 430 on the digitized data) and equally well with M0 = 0. The authors could answer that M0 is required (SI S3); that rests on fits that did not include this branch.

**Standard practice.** P-13 is not met.

**Strongest reading.** If J2/J1 is near 0.5, it is within about 0.005 of 0.5.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table S3; SI S2.4
- **Would settle it:** The same global search on the raw data, and a measurement that distinguishes the two (inelastic neutron scattering or high-field magnetization for the next level).
- **Summary:** The ratio is stable near the starting region; a second minimum at 1.96, tied at M0 = 0, was not examined.

### C-03: Quality of the fit

**Claim (verbatim).** "Magnetization data from 1.8 to 400 K and up to 5 T, corrected for a measured holder background, are reproduced by an exact trimer model with antiferromagnetic J1(Fe–Ni) = −143 ± 15 K and J2(Fe–Fe) = −72 ± 8 K" (Sec. 8)

**Internal evidence.** Table S3 gives χ² = 635 for 96 χT points, about 6.6 per point, against 226 for 584 field readings; the pooled reduced χ² of 1.28 hides this. Read from Fig. 3b, the curve lies above the data by about 0.16 at 2 K and below it by about 0.11 at 30 K.

**Literature.** Not needed.

**Alternatives.** Missing physics (trimer mixture, distribution of J, Ni anisotropy, a second phase) or a history-dependent sample.

**Standard practice.** P-9 fails; the formal errors, scaled by 1.28, are therefore too small.

**Strongest reading.** The model captures the overall χT curve and the isotherms to a few per cent, but not χT within its errors.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b; Table S3
- **Would settle it:** Show residuals for χT and M(H) separately and find a model whose χT residuals are within the stated errors.
- **Summary:** Isotherms are matched closely; χT misses by about 12–15 % at 2 K and 6 % at 30 K.

### C-04: Origin of the excess moment

**Claim (verbatim).** "The likely origin is the Fe-rich additional paramagnetic phase." (Sec. 6.5)

**Internal evidence.** A second phase adds to χ; n instead divides the whole model, trimers included. With n fixed at 1 and the S = 5/2 fraction free to stand for added paramagnet, χ² rises from 861 to 1832 (Table S3). The guest-free mass assumption makes the excess a lower bound.

**Literature.** Not needed.

**Alternatives.** Wrong composition (more Fe or Ni per gram), iron oxide or hydroxide impurity, a mass or calibration error, or a wrong model. The authors could answer that the paper says only "likely"; a second phase would mimic a global factor only if its χ(T) and M(H) resembled the trimers', which is not shown.

**Standard practice.** P-11 and P-12 are not met.

**Strongest reading.** The measured moment is larger than the nominal compound gives under this model; the cause is unknown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table S3; Sec. 6.5
- **Would settle it:** ICP and TGA on the measured pellet, a re-weighed mass, and Mössbauer for a second Fe phase.
- **Summary:** A global rescaling is not what an added phase does, and the paper's own n = 1 fit with a free paramagnetic fraction fails.

### C-05: Effect of the excess on J1, J2 and ρ

**Claim (verbatim).** "This extra admixture of paramagnetic phase only weakly affects the extracted values of J1, J2, ρ" (Sec. 6.5)

**Internal evidence.** Table S3: fixing n = 1 moves J1 from −142.7 to −156.6 K and J2 from −71.7 to −78.3 K (about 10 %, inside the quoted ±15 and ±8 K), and ρ from 0.503 to 0.500.

**Literature.** Not needed.

**Alternatives.** The n = 1 fit is only a proxy for the effect of an added phase (C-04), and it stays on the paper's branch.

**Standard practice.** Adequate for the statement within that branch.

**Strongest reading.** Within the paper's branch, J1, J2 and ρ shift by about 10 % or less.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table S3
- **Summary:** Table S3 shows J1 and J2 moving by about 10 % and ρ by 0.003 when n is fixed.

### C-06: Uncoupled fraction

**Check.** 5 % of Fe follows from 0.108/2. It is a fit component, not an observed species; Table 2 gives 0.07–0.21 and it correlates with n.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 2; Table S3
- **Would settle it:** Mössbauer spectroscopy.
- **Summary:** A model-dependent value with a range of 0.07–0.21.

### C-07: Ground state and gap

**Claim (verbatim).** "the ground state is a spin singlet with a triplet only Δ ≈ 1.5 K above it" (Abstract; Sec. 5)

**Internal evidence.** Table 2 gives Δ from 0.3 to 1.6 K; the abstract quotes 1.5 K alone. Both minima found here put the singlet lowest with the triplet at 1.35–1.43 K. A D(Ni) of tens of kelvin, which the fit does not constrain (−0.8 ± 29 K), would split the triplet by about 2–3 K.

**Literature.** Not needed.

**Alternatives.** A free S = 1 plus other paramagnets; disfavoured but not tested on raw data with a distribution of J. The authors could answer that every fit with n free gives 1.35–1.71 K (Table S3) and that the low end of the range comes from the poor n = 1 fit; the normalization is nevertheless unexplained, and no second technique checks the gap.

**Standard practice.** A second technique (P-6) is absent.

**Strongest reading.** Within an ideal-trimer model the data favour a near-degenerate singlet–triplet pair with the singlet slightly lower.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 2; Table S3
- **Would settle it:** Heat capacity below 2 K in field, or inelastic neutron scattering.
- **Summary:** A near-degenerate singlet–triplet appears in both solutions, but the gap ranges over 0.3–1.6 K and rests on one technique.

### C-08: Holder scale sensitivity

**Check.** Table S3 gives J1 of −143.4 and −142.0 K. The insensitivity exists because M0 is free; fixing M0 = 0 moves J1 to −113 K, which the paper reports.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S3
- **Summary:** Table S3 shows it; the free offset M0 absorbs the change.

### C-09: Numerical check of the model

**Check.** An independent level-sum and 108-state diagonalization give 0.58408, 0.72072, 0.89046 and 2.76588 at 2, 10, 50 and 300 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S2
- **Summary:** Independently reproduced.

### C-10: Effect of the excess on the gap

**Claim (verbatim).** "only weakly affects the extracted values of J1, J2, ρ and Δ (Table 2)." (Sec. 6.5; judged here for Δ)

**Internal evidence.** Table S3: fixing n = 1 moves Δ from 1.51 to 0.28 K, a factor of five, and c from 0.108 to 0.212. Table 2 itself lists gap 0.3–0.5 K for n = 1.

**Literature.** Not needed.

**Alternatives.** The authors could answer that the n = 1 fit is strongly disfavoured (χ² 1832 against 861), and that the other variants in Table S3 give 1.35–1.71 K. The sentence, however, is about what the excess does to Δ, and n = 1 is the fit without the excess. Table 2 states the range, but the abstract and Sec. 8 quote Δ ≈ 1.5 K alone.

**Standard practice.** P-5: the choice changes a headline number.

**Strongest reading.** Δ ≈ 1.4–1.7 K holds among fits with n free; it does not survive removing the normalization.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 2; Table S3
- **Would settle it:** Fit with an explicit second phase of measured amount.
- **Summary:** Table S3 shows the gap moving from 1.51 to 0.28 K when the normalization is fixed.

### C-11: Size of the excess moment

**Claim (verbatim).** "The fit also requires a global normalization n = 0.73, i.e. the measured moment is 1.38 times what 3.5 mg of guest-free C24H12Fe2NiO15 can produce." (Sec. 6.5)

**Check.** 1/0.726 = 1.377. A refit to the digitized data gives n = 0.753. Table S3 gives 0.66 with M0 = 0 and a much worse fit with n = 1. The statement holds within the model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 2; Table S3
- **Summary:** The fits with free normalization need about this excess.

## Group C summary

- Verdicts: 4 Supported, 5 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-04, C-07
- Registry changes made in this phase: none
