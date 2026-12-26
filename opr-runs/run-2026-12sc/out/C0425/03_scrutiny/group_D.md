# Phase 3: Group D: Penetration depth at low temperature

### D-01: TDO calibration

**Claim (verbatim).** "was converted into the change in penetration depth using the calibration factor G = 2.27 /Hz for our experimental setup[28]." (Sec. III.D, p. 5)

**Internal evidence.** The same 2.27 Å/Hz appears in ref. [28] for 6R-SnNbSe2 "for our system", citing an earlier paper for it [C-010]; the paper drops the Å. No NiBi3 dimensions, demagnetisation factor or calibration measurement are given.

**Literature.** The conversion from frequency to λ involves the sample's effective dimension and demagnetisation factor [C-006].

**Alternatives.** If the two samples had the same geometry, G would carry over; nothing says so.

**Standard practice.** G from the NiBi3 sample geometry, or a reference measurement (P-9).

**Strongest reading.** ∆λ is proportional to ∆F; its absolute scale for this crystal is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III.D; C-010; C-006
- **Would settle it:** Derive G for the measured crystal, with dimensions.
- **Summary:** G is the value quoted for another sample's study; a TDO calibration depends on sample size and demagnetisation.

### D-02: Sharp rise in ∆λ at Tc

**Claim (verbatim).** "A sharp increase in ∆λ(T ) is observed near the superconducting transition temperature, Tc ≈ 4.0 K" (Sec. III.D, p. 5, Fig. 5a inset)

**Internal evidence.** ∆λ rises from about 1000 Å at 3.0 K to saturation at about 32 000 Å at 4.0 K, matching the other probes' Tc.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5a inset
- **Summary:** The inset shows a steep rise ending at 4.0 K.

### D-03: BCS exponential fit and its gap ratio 4.12

**Claim (verbatim).** "the BCS model fits the experimental data very well, giving a coefficient of determination of R2 = 99.77%." (Sec. III.D, p. 5, Fig. 5b)

**Internal evidence.** The text (p. 5) says the fit gives 4.12 with λ(0) from the critical-field analysis. Eq. (8) with λ(0) = 181.8 nm and 4.12 gives 30 Å at t = 0.4 and 89 Å at 0.525; the plotted curve has about 42 and 125 Å. The amplitude was evidently free (≈ 1.4 × 181.8 nm), and the 3.53 inset curve uses another (≈ 0.8 ×). This review digitised 28 of the points: with amplitude only, R² = 0.997 (4.12) and 0.971 (3.53), reproducing the paper. Adding the constant offset that a TDO measurement leaves undetermined gives R² = 0.995 for 3.53, 0.997 for 4.12 and 4.65, with λ(0) running from 170 to 370 nm. The range is T/Tc = 0.39–0.53, above the Tc/3 where Eq. (8) applies.

**Literature.** The constant-gap exponential form holds only well below Tc/3 [C-006].

**Alternatives.** A power law a + bTⁿ with n ≈ 3.4 gives R² = 0.997.

**Standard practice.** Stated free parameters, offset, fit range and data to lower T (P-4, P-8).

**Strongest reading.** The exponential form does fit these points well, as claimed; it does not determine the gap ratio, which can be roughly 3.5–4.7 for suitable amplitude and offset.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (8); paper: Fig. 5b
- **Would settle it:** ∆λ down to ≤ 0.1 Tc with all fit parameters reported.
- **Summary:** The curve requires λ(0) ≈ 250 nm, not the value the text fixes; once amplitude and zero are free, ratios from 3.5 to 4.6 fit about equally.

### D-04: Linear and quadratic laws fail

**Claim (verbatim).** "both the linear and quadratic power-law models fail to describe the low-temperature penetration depth as accurately as the exponential BCS model." (Sec. III.D, p. 5, Fig. 5c; abstract)

**Internal evidence.** R² values are 99.77, 98.98 and 98.03 %. From the digitised points, this review gets for a + bT: R² = 0.988 (rms 3.0 Å); for a + bT²: 0.994 (rms 2.1 Å); for the exponential: 0.997 (1.6 Å). The plotted T² curve (about 42 to 120 Å) is visibly not the least-squares one (about 36 to 125 Å). The point-to-point scatter is 1–2 Å. No error bars or reduced χ² are given, and the range is narrow.

**Literature.** Power-law tests are made at T well below 0.3 Tc [C-006].

**Alternatives.** A T² law from impurity-scattered nodes is not excluded over 0.39–0.53 Tc.

**Standard practice.** Free-exponent fit and data at low T (P-7, P-8).

**Strongest reading.** The comparison as worded holds (the exponential form has the smallest misfit), but the abstract's statement that ∆λ has no linear or quadratic dependence does not follow: T² and exponential forms are not decisively separated in this window.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b,c
- **Would settle it:** Free-exponent fit on data below 0.3 Tc.
- **Summary:** A linear law fits slightly worse; a least-squares quadratic fits about as well as BCS, unlike the curve plotted.

### D-05: Strong evidence for a full gap from ∆λ

**Claim (verbatim).** "These results provide strong evidence that NiBi3 is a fully gapped superconductor with conventional s-wave pairing symmetry." (Sec. III.D, pp. 5–6; abstract)

**Internal evidence.** The lowest temperature used is about 0.39 Tc, and the alternatives are close (D-03, D-04).

**Literature.** Shang et al. find a fully gapped superfluid density by µSR and preserved time-reversal symmetry [C-001]. Gap structure is read from λ(T) below about 0.25–0.3 Tc [C-006].

**Alternatives.** Small or anisotropic gaps and nodes whose contribution shows only at low T.

**Standard practice.** Data to low T (P-8).

**Strongest reading.** Consistent with s-wave, full-gap behaviour already reported in ref. [17].

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-04
- **Basis:** paper: Fig. 5b,c; C-001; C-006
- **Would settle it:** TDO to below 0.5 K.
- **Summary:** The ∆λ data are consistent with a full gap, which µSR supports, but from 0.39 Tc upward they are not strong evidence.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03
- Registry changes made in this phase: none
