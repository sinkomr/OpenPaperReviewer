# Phase 3: Group D, Experimental demonstration

### D-01: Plateau formation in all configurations

**Check.** Fig. 4(b) shows flat plateaus at R_H and 2R_H/3 above about 5 T in both field directions.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 4(b) shows flat plateaus at R_H and 2R_H/3 above about 5 T in both field directions.

### D-02: Low-field asymmetry is irrelevant at 9 T

**Check.** Precision readings are taken at static 9 T, well inside the plateaus.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Precision readings are taken at static 9 T, well inside the plateaus.

### D-03: Device reaches Φ ≈ 0.999999991

**Claim (verbatim).** "thus Φ ≈ 0.999999991 …, which significantly exceeds 5𝜎𝜎 (≈ 99.99994 %)." (p. 16)

**Internal evidence.** 0.5 × (6.45e-4/0.25)^3 = 8.6e-9. For one arm fault under the same Laplace prior, P(|δ| ≤ ε) ≈ ε/μ = 2.6e-3. Separately, the data exclude large faults directly: a 1 Ω excess on one element moves two pair readings by 0.25 Ω (19 µΩ/Ω) and the full array by 0.11 Ω (13 µΩ/Ω), against observed deviations below 0.1 µΩ/Ω.

**Literature.** None.

**Alternatives.** Equal faults in all elements (offset from nominal), excluded here by Figs. 4(c,d).

**Standard practice.** See P-18.

**Strongest reading.** The bridge data exclude a single-element excess resistance above a few mΩ (first order, equal-element model), and the quoted Φ is correctly evaluated from Eq. 8. It is not a fault probability.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-03
- **Basis:** paper: SM Sec. 5; Fig. 4(c)
- **Would settle it:** As B-03.
- **Summary:** Eq. 8 arithmetic is right (8.6e-9), but a single fault of the assumed size hides with probability about 2.6e-3, near 3σ, not beyond 5σ.

### D-04: CCC cross-check agrees with DCC

**Check.** The CCC point (about −0.015 µΩ/Ω) lies within the DCC pair-2 scatter; one point, on one pair.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The CCC point (about −0.015 µΩ/Ω) lies within the DCC pair-2 scatter; one point, on one pair.

### D-05: Doubling current reduces Type A uncertainty

**Check.** Error bars at 77.5 µA are visibly smaller than at 38.7 µA on pairs 2 and 3.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Error bars at 77.5 µA are visibly smaller than at 38.7 µA on pairs 2 and 3.

### D-06: Six CCC sets on the full array

**Check.** All six lie within about 0.03 µΩ/Ω of 2R_H/3, inside their k=1 Type A bars; no Type B budget is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** All six lie within about 0.03 µΩ/Ω of 2R_H/3, inside their k=1 Type A bars; no Type B budget is shown.

### D-07: ρxx data independently validate the SPQR result

**Claim (verbatim).** "to independently validate the SPQR result on this proof-of-principle chip, a comprehensive nanovoltmeter assessment of 𝜌𝜌𝑥𝑥𝑥𝑥" (p. 17)

**Internal evidence.** 771 µA: 0–0.28 mΩ; 1.157 mA: up to 1.0 mΩ, rising with current for elements 3–6. Taken after remounting, at currents above those of the bridge runs; element 6 has no 9 T point at 771 µA.

**Literature.** The guide asks Rxx near 10 µΩ at the working current [C-002]; the currents here are not the working currents.

**Alternatives.** A healthy chip passes both ρxx and SPQR whether or not SPQR can detect faults.

**Standard practice.** ρxx at the bridge currents and in the same cooldown; a case with a fault.

**Strongest reading.** No element shows ohm-scale dissipation even at currents far above those of the bridge runs (SM Sec. 7), which independently supports that this chip is quantized. It does not test whether Φ detects faults; that gap is judged under D-08.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 3-SM, 4-SM; C-002
- **Would settle it:** Rerun SPQR with one element deliberately driven into dissipation.
- **Summary:** Every element is below about 1 mΩ at high current, supporting the chip's health; the data cannot test detection, and were taken after remounting.

### D-08: Experiment confirmed a 5σ confidence level

**Claim (verbatim).** "Experimental validation with a QHARS device confirmed that this framework reasonably achieves a 5𝜎𝜎 confidence level" (Sec. V)

**Internal evidence.** One device, one topology (n=3). The number is computed, not measured.

**Literature.** None.

**Alternatives.** Any healthy array with low noise would give the same result under any criterion.

**Standard practice.** Positive controls and repeated trials (P-5).

**Strongest reading.** The chip is quantized within the bridge resolution and the formula returns a value above threshold.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** B-03
- **Basis:** paper: Sec. V, Fig. 4, SM Secs. 5, 7
- **Would settle it:** Fault-injection trials on arrays, comparing accept/reject rates with Φ.
- **Summary:** One healthy chip and no faulted case cannot validate a confidence level; the 5σ figure is Eq. 8 evaluated under assumptions, not an observed error rate.

### D-09: Per-element ρxx is not needed

**Claim (verbatim).** "one need not rely on measuring 𝜌𝜌𝑥𝑥𝑥𝑥 of every individual element before calibrating the full-array value" (p. 17)

**Internal evidence.** Sec. V itself proposes adding internal measurements because common-mode terms elude detection.

**Literature.** He et al. verify a large array by direct subarray comparison without per-element ρxx [C-001].

**Alternatives.** An external comparison with a second standard does the verification instead.

**Standard practice.** Comparison with an independent quantum standard (P-16).

**Strongest reading.** For this chip, the CCC comparison in Fig. 4(d) verifies the full-array value directly, without the SPQR argument.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-03
- **Basis:** paper: p. 17, Sec. V; C-001
- **Would settle it:** Show which faults pass the cyclic test and their effect on the full value.
- **Summary:** Common or small faults pass the cyclic test; dropping per-element checks is not justified by it, though a comparison with nominal or another array could be.

### D-10: Secondary outputs inherit the assurance

**Claim (verbatim).** "secondary non-cyclic outputs available on the same chip can be utilized with the same assurance against localized breakdown" (p. 17)

**Internal evidence.** Asserted.

**Literature.** None.

**Alternatives.** A fault weakly coupled to the tested pairs could weigh more in another output.

**Standard practice.** Sensitivity analysis per output.

**Strongest reading.** Elements shown healthy by pair readings are healthy in other configurations to the same sensitivity.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-03
- **Basis:** paper: p. 17
- **Would settle it:** Sensitivity vector of each secondary output against the tested pairs.
- **Summary:** Each output weights elements differently, and no sensitivity analysis for a secondary output is shown.

## Group D summary

- Verdicts: 5 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-08
- Registry changes made in this phase: none
