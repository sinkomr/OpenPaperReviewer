# Phase 3: Group A, Device and physical assumptions

### A-01: Doping of the device

**Check.** Established gateless doping; plateaus in Fig. 4(b) are consistent with it. Uniformity is not measured separately.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Established gateless doping; plateaus in Fig. 4(b) are consistent with it. Uniformity is not measured separately.

### A-02: No proximity-induced deviation

**Check.** Fig. 4(d) values agree with 2R_H/3 within about 0.03 µΩ/Ω; contact-error arithmetic (10/12906)^3 ≈ 5e-10 checks.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 4(d) values agree with 2R_H/3 within about 0.03 µΩ/Ω; contact-error arithmetic (10/12906)^3 ≈ 5e-10 checks.

### A-03: Breakdown can only add resistance

**Claim (verbatim).** "an element-level dissipative breakdown must add resistance, so 𝛿𝛿𝑖𝑖 ≥ 0" (p. 7)

**Internal evidence.** An argument from entropy production: dissipation implies ρxx > 0, hence δ ≥ 0.

**Literature.** The CCEM graphene guide writes ΔR_xy = s·ρxx and states that s "may take on negative or positive values" [C-002]; the BIPM guidelines draft says the variation can differ in magnitude and sign [C-003]; a proportionality Δρxy/ρxy ∝ ρxx is reported for graphene [C-006].

**Alternatives.** A positive ρxx with negative s lowers the Hall resistance that a series element contributes.

**Standard practice.** An s-parameter measurement (P-15) is standard; none is given.

**Strongest reading.** Dissipation makes ρxx positive; the sign of the element resistance change is not fixed by it. The later Laplace prior is symmetric, so Eqs. 1–8 do not use δ ≥ 0.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002; C-003; C-006
- **Would settle it:** Measured s for these contact pairs.
- **Summary:** Hall-resistance deviation is s·ρxx with s of either sign, so positive dissipation does not fix the sign of δ.

### A-04: μ_i ≈ 1 Ω is a conservative breakdown scale

**Claim (verbatim).** "conservatively estimated as approximately 1 Ω based on prior breakdown studies [2], [27] – [29]" (p. 8)

**Internal evidence.** No derivation or measured fault distribution. SM Sec. 4 argues that breakdown is abrupt and jumps beyond the ohm range, so 1 Ω is a low estimate for a broken element, and calls a mΩ threshold arbitrary.

**Literature.** The CCEM guide requires Rxx at about 10 µΩ to hold nΩ/Ω uncertainty [C-002]. Alexander-Webber et al. [29] define breakdown at Vxx = 10 µV, ρxx ≈ 0.01 Ω [C-006]. The BIPM draft supports an abrupt rise of ρxx by orders of magnitude at the critical current [C-003]. [27] was not reached.

**Alternatives.** Partial dissipation, a poor contact or a hot spot can give µΩ to mΩ errors that matter at nΩ/Ω and are 10^3–10^5 times smaller than μ_i.

**Standard practice.** P-14 asks for a threshold tied to the target accuracy.

**Strongest reading.** Narrower statement established: 1 Ω is a reasonable low scale for an element in abrupt, hard breakdown (SM Sec. 4; [C-003]). It is not a level below which quantization is metrologically safe, and no source opened here gives the 1 Ω figure. P(A) scales as μ^-n, so Φ is sensitive to this choice.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-002; C-003; C-006; paper: SM Sec. 4
- **Would settle it:** Φ recomputed with μ_i set by the accuracy target (ρxx ≤ 10 µΩ and measured s).
- **Summary:** Plausible as a low scale for hard breakdown, but not a metrological threshold: the guide asks ρxx near 10 µΩ, and the cited study read uses an onset near 0.01 Ω.

### A-05: Laplace prior is the rigorous, conservative choice

**Claim (verbatim).** "making the most mathematically rigorous distribution the Laplace distribution" (p. 9)

**Internal evidence.** Given a mean |δ| = μ, the maximum-entropy density on the real line is Laplace. That constraint is not stated as measured. SM Sec. 1 argues the heavy tail makes P(A) an upper bound.

**Literature.** [31] was not read beyond its record.

**Alternatives.** For ε ≪ μ, P(A) ≈ (density at zero × 2ε)^n / |det S|. Any prior with more weight near zero (many small faults) gives a larger P(A). A Laplace density at zero (0.5/μ) exceeds a Gaussian of σ = μ (0.40/μ) because of its peak, not its tail.

**Standard practice.** A prior-sensitivity calculation would be normal; none is shown.

**Strongest reading.** Laplace is a defensible choice given only a scale. It is not shown to be conservative.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. 1–7; SM Sec. 1
- **Would settle it:** Φ under a prior with a realistic population of small faults.
- **Summary:** Laplace is maximum-entropy for a fixed mean absolute size; for ε≪μ the bound depends on the density at zero, not the tails, so conservatism is not shown.

### A-06: Arm failures are independent

**Claim (verbatim).** "because the failures are independent, to find the joint probability of the entire device’s state, one multiplies the individual probabilities of all 𝑛𝑛 arms" (SM Sec. 1; Eq. 1, p. 9)

**Internal evidence.** Stated as an assumption ("Assuming the n subarrays…"); no test.

**Literature.** No source given.

**Alternatives.** Shared central shunt (1 MΩ, 1 GΩ, 1 TΩ designs), common drive current near the critical current, temperature, field and doping drift act on all arms together.

**Standard practice.** Correlation measurement or a common-cause term would be expected.

**Strongest reading.** The product is valid for independent faults only; common-cause faults are not suppressed with n.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 1; SM Sec. 1; Fig. 1
- **Would settle it:** A common-cause fault term in the model, or data on fault correlations.
- **Summary:** Independence is assumed; shared shunt, common current, temperature and growth non-uniformity couple the arms, and the n-th power relies on it.

## Group A summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04, A-05, A-06
- Registry changes made in this phase: none
