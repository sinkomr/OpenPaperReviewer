# Group C: Penetration depth and superfluid density

### C-01: Seen in inset

**Check.** Inset of Fig. 5a shows the step ending near 5.65 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Seen in inset.

### C-02: Plotted curve does not use the stated λ(0)

**Claim (verbatim).** "The fit gives a superconducting gap ratio of 2∆0 /kB Tc = 3.82, which is higher than the weak-coupling BCS value of 3.53." (Sec. III D; Fig. 5a)

**Internal evidence.** With λ(0) = 101.9 nm fixed, Eq. 10 with 3.82 misses the digitised Fig. 5a data by about 10 Å rms. With λ(0) = 70.7 nm (Eq. 7 with the stated Hc1) the best gap ratio is 3.8, so the fit appears to have used about 70 nm. With 101.9 nm fixed, a ratio near 4.1-4.3 also describes the data. The range extends to t = 0.53, beyond the low-temperature, constant-gap limit in which the exponential form is derived (C-005).

**Literature.** C-005 derives Eq. 10 as a low-temperature limit.

**Alternatives.** Restricting to t < 0.35 leaves the gap undetermined if an offset and prefactor are both free.

**Standard practice.** P-11.

**Strongest reading.** The data are compatible with a gap ratio of about 3.8-4.3, depending on λ(0).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 10; paper: Fig. 5a
- **Would settle it:** The fit parameters, range and λ(0) used.
- **Summary:** Curve does not use the stated λ(0); 3.82 is reproduced with about 70 nm.

### C-03: Only T² was tested; a free power law fits equally well

**Claim (verbatim).** "∆λ(T ) is best described by an s-wave BCS model and does not have any power law dependency with T" (Abstract; Sec. III D)

**Internal evidence.** Fig. 5a compares only with T². Refits of the digitised data give a free power law (with offset) with n ≈ 3.3-3.9 that fits as well as or better than the exponential form for t ≤ 0.53 and t ≤ 0.40. For t ≤ 0.35 alone, powers from about 1.2 to 2 also fit as well as the exponential. T and T² are disfavoured only when the range up to 0.53 Tc is used.

**Literature.** C-005 notes that a T⁴ law is nearly indistinguishable from exponential.

**Alternatives.** A high-n power law and an exponential cannot be separated over this range.

**Standard practice.** P-12.

**Strongest reading.** Over 0.26-0.53 Tc, T² and lower powers describe the data worse than an exponential; high powers are not excluded, and the lowest-temperature data alone do not discriminate.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a
- **Would settle it:** A free-exponent fit reported with range dependence, and data below 1 K.
- **Summary:** Only T² was tested; a free power law fits equally well.

### C-04: Nodes disfavoured in the measured window; s-wave symmetry not determin

**Claim (verbatim).** "These results provide strong evidence that In2Bi is a fully gapped superconductor with conventional s-wave pairing symmetry." (Sec. III D; Title; Abstract)

**Internal evidence.** The flattening of Δλ over 0.26-0.53 Tc, with an effective exponent well above 2, argues against line nodes, though the data below 0.35 Tc alone do not settle it (C-03). No phase- or TRS-sensitive probe addresses pairing symmetry. Fig. 7 implies that about a third of γn remains as a linear term at low temperature (D-10), which the paper does not discuss.

**Literature.** C-001 argues for multiband superconductivity, which can be fully gapped.

**Alternatives.** Anisotropic s, s+s or other nodeless states, including odd-parity fully gapped states, give the same Δλ.

**Standard practice.** P-6.

**Strongest reading.** No evidence for nodes down to 0.26 Tc; s-wave is consistent, not demonstrated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a; C-005
- **Would settle it:** Δλ and C below 0.5 K, and a phase- or TRS-sensitive probe.
- **Summary:** Nodes disfavoured in the measured window; s-wave symmetry not determined.

### C-05: Figure does not correspond to the stated λ(0); gap value is λ(0)-dependent

**Claim (verbatim).** "The superfluid density ρs (T ) reveals a fully gapped superconductivity with a gap 2∆0 /kB Tc = 4.02." (Abstract; Fig. 5b)

**Internal evidence.** Fig. 5b shows ρs(0.5) ≈ 0.88 and a floor near 0.05 above Tc. With Δλ from Fig. 5a and its inset, λ(0) = 101.9 nm would give about 0.93 and 0.10; λ(0) of about 55-70 nm reproduces the figure. Refits of Eqs. 8-9 to ρs built from Fig. 5a give 4.02 for λ(0) = 62 nm, 4.2 for 71 nm and 4.6 for 101.9 nm.

**Literature.** C-005: ρs depends directly on the λ(0) chosen.

**Alternatives.** The gap value shifts with λ(0), which the paper does not vary.

**Standard practice.** P-5, P-11.

**Strongest reading.** A nodeless single-gap curve describes ρs; 4.02 is reproduced with λ(0) near 62 nm, not the stated 101.9 nm, and the value moves to about 4.6 with the latter.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-13
- **Basis:** paper: Eq. 12; paper: Fig. 5
- **Would settle it:** ρs recomputed with a consistent λ(0) and its uncertainty.
- **Summary:** Figure does not correspond to the stated λ(0); gap value is λ(0)-dependent.

## Group C summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03, C-05
- Registry changes made in this phase: none
