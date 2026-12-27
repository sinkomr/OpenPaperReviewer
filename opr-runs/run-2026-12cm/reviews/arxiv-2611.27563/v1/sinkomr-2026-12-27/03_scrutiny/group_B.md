# Group B: shape transition

### B-01: critical size

**Check.** Fig. S1 places each colony's onset at ε = 0 with flat baselines below. Refitting the points recovered from the figure with a free onset shift moves the onset by at most 3 % in the full-range fit. The 19 % spread between colonies is stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S1
- **Summary:** Onset sizes are well defined by the records, with their spread stated.

### B-02: continuous onset and fitted exponent

**Claim (verbatim).** "The amplitude q rises from zero continuously, with no detectable jump at onset. Fitting q ∝ εβ to each colony gives β = 0.52 ± 0.05." (p.2)

**Internal evidence.** I recovered the 1,222 plotted points of Fig. S1 and refitted them. With the onset fixed at the paper's ε = 0 and all ε > 0, β = 0.545, 0.49, 0.535, 0.58, 0.455, 0.54: mean 0.52, SD 0.044, which reproduces the quoted value. The fit uses the whole record, up to ε ≈ 0.9, well beyond the near-onset regime. With ε ≤ 0.1 and fixed onset the mean is 0.48 with SD 0.13; with the onset also free, single-colony exponents run from 0.25 to 1.2.

**Literature.** Not applicable.

**Alternatives.** A rounded (imperfect) bifurcation would look continuous too; Fig. 3(c) shows q ≈ 0.04 ± 0.035 just below onset, which fits either noise or slight rounding.

**Standard practice.** P-10: the fit window and the covariance of onset and exponent should be reported.

**Strongest reading.** As written: no jump is resolved, and the stated fit gives 0.52 ± 0.05. It is an effective exponent over the record.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S1
- **Summary:** The stated fit reproduces; near-onset data alone constrain the exponent much less tightly.

### B-03: collapse of the data

**Claim (verbatim).** "The normalized amplitude √ Q = q/C collapses the data onto Q ≃ ε [Fig. 2(b)]." (p.2)

**Internal evidence.** C is fitted per colony with the exponent fixed at 1/2 (SM I B), so the collapse removes each colony's amplitude by construction and is partly built in. The fitted C values from the recovered points are 0.62, 0.42, 0.54, 0.53, 0.90 and 1.05, a factor of 2.5 that the main text does not mention. The model with similar growth slopes would give similar C.

**Literature.** Not applicable.

**Alternatives.** Any set of concave curves of similar shape would look collapsed after one free factor each.

**Standard practice.** State the spread of the rescaling constant.

**Strongest reading.** The six records share a shape close to square root; their amplitudes differ by up to 2.5 times.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** none
- **Basis:** paper: SM I B, Fig. S1
- **Would settle it:** the table of C per colony beside each colony's measured Δg slope.
- **Summary:** The collapse uses a fitted factor per colony, and those factors differ by 2.5 times.

### B-04: square-root singularity

**Claim (verbatim).** "whose amplitude displays a continuous bifurcation with classical square root singularity" (Abstract)

**Internal evidence.** B-02: the full-record exponent is 0.52 ± 0.05 over six colonies, with no resolved jump. Near-onset fits are noisier but compatible with 1/2 when the onset is fixed.

**Literature.** A square-root branch is the generic form for a symmetric supercritical instability, and the paper's Eq. (6) gives it (D-04).

**Alternatives.** An exponent over ε up to 0.9 is not by itself the critical exponent; it may reflect how Δg grows with size. It still agrees with the predicted value.

**Standard practice.** A near-onset fit with a stated window would strengthen it (P-10).

**Strongest reading.** The data are consistent with a continuous square-root onset.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b), Fig. S1
- **Summary:** Continuous onset with exponent compatible with 1/2; the critical window itself is only loosely sampled.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
