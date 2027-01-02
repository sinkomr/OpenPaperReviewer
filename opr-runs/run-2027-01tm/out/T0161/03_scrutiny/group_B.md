# Phase 3: Group B, Zero-field µSR

### B-01: Rise of λ_ZF

**Claim (verbatim).** "zero-field µSR detects spontaneous internal magnetic fields below Tc" (Abstract; Fig. 2(b))

λ_ZF is flat at about 0.0170 µs⁻¹ over seven temperatures from 1.0 to 2.0 K and rises to about 0.021 µs⁻¹ at 0.07–0.1 K, with individual errors near 0.0004–0.0007 µs⁻¹ (Fig. 2b). The five points from 0.07 to 0.7 K all lie well above the normal-state level. σ_KT is flat. The change is roughly six or more times the point errors, from one powder batch and one run.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(b)
- **Summary:** λ_ZF rises by about 0.004 µs⁻¹ below T_c against errors of a few 10⁻⁴ µs⁻¹.

### B-02: TRS breaking

**Claim (verbatim).** "zero-field measurements reveal spontaneous internal magnetic fields, demonstrating TRS breaking in SrPd2 As2" (Sec. I; Sec. III B; abstract)

**Internal evidence.** The relaxation increase begins between 0.9 and 1.0 K, where T_c lies (B-01). **Literature.** ZF-µSR with this signature is the usual evidence for broken TRS [C-010]. **Alternatives.** Stray-field or flux effects are limited by active compensation; a drift of nuclear terms is limited by the flat σ_KT (though λ and σ_KT can be correlated in Eq. 1, and which parameters were fixed is not stated). The LF run does not by itself exclude static extrinsic sources (B-03); the temperature onset does most of that work. **Standard practice.** A second sample or a second probe would strengthen a tier-3 claim; the paper has neither. **Strongest reading.** A static or quasistatic field of order 5 µT appears at T_c in this powder; the usual interpretation is TRS breaking.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b); C-010
- **Summary:** The standard µSR signature is present and onsets at T_c.

### B-03: LF decoupling argument

**Claim (verbatim).** "a very small longitudinal field of 5 mT fully decouples the muons spins from the relaxation channel associated with the spontaneous internal field [see Fig. 2(a)] which negates the extrinsic effects to be the origin of the increase in λZF" (Sec. III B, p. 4)

A 5 mT longitudinal field is about a thousand times the 0.005 mT inferred field and about sixty times the nuclear field implied by σ_KT (0.073 µs⁻¹ / 0.852 µs⁻¹ mT⁻¹ ≈ 0.086 mT). It decouples any static field of that size, whatever its source: superconducting, dilute frozen moments or trapped flux. The control shows the relaxation is static or slowly fluctuating, which is useful, but not that it is intrinsic. The argument against extrinsic origin is the onset at T_c (B-02).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(a); C-010
- **Would settle it:** State that the LF result shows staticity only; for extrinsic sources, show field history independence or a second batch.
- **Summary:** Decoupling shows the fields are static or slow; static extrinsic fields decouple too.

### B-04: Spontaneous field size

**Check.** γ_µ = 2π × 135.53 MHz/T = 0.852 µs⁻¹ mT⁻¹, so 0.004/0.852 = 0.0047 mT. The figure gives Δλ ≈ 0.0042 µs⁻¹. No uncertainty is quoted (about ±0.001 mT would follow from the point errors).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Δλ/γ_µ = 0.0047 mT reproduces the value.

### B-05: Comparison of field values

**Check.** The CaPd2Ge2 µSR paper [C-004] quotes 0.006 mT for La7Pd3 and 0.009 mT for Zr3Ir, and gives 0.034(2) mT for CaPd2Ge2, as this paper does. The La7Rh3 and CaPd2As2 values were not checked in a full text. All are of the same order as 0.005 mT.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The checked values agree with those quoted in another opened source; La7Rh3 and CaPd2As2 were not checked.

### B-06: PCA evidence

**Claim (verbatim).** "the temperature dependence of the PC scores exhibits a pronounced change in the first PC for T ≲ Tc , signaling the onset of spontaneous timereversal-symmetry breaking" (Sec. III B, p. 5; Fig. 2(c))

PC1 and PC2 change below T_c (Fig. 2c), so the spectra change shape there; that is established. It is a re-analysis of the spectra behind B-01, not independent evidence, and PCA does not identify TRS breaking as the cause, which the paper's own next sentence acknowledges. The inset shows about 60–65 % of the covariance in the first two components. The joint data set of 'known TRS breaking superconductors', the pre-processing and the scores of the other materials are not given. The method paper [C-005] supports PCA as a transition detector.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c); C-005
- **Would settle it:** List the joint data set and pre-processing, and show PC scores for a non-TRS-breaking reference.
- **Summary:** PC1 changes below T_c, but it is the same data and cannot identify the cause.

## Group B summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
