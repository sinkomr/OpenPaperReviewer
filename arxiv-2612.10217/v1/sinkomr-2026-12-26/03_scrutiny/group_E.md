# Group E: Single-qubit gates

### E-01: Best single-qubit gate error

**Claim (verbatim).** "We obtain a best single qubit gate error of (1.24 ± 0.29) × 10−5 on the 1.45 GHz qubit (Q5 )" (p. 4; Fig. 4a)

**Assessment.** Reviewer refit of Fig. 4a (29 digitized points, P = A p^m + B, r = (1−p)/2/2.2083) reproduces 1.23×10^-5 with B = 0.25. B fixed at 0.5 gives 2.0×10^-5, B = 1/3 gives 1.4×10^-5, and dropping m = 6500 and 7000 gives 2.2×10^-5 (B free = 0.54), with half the rms residual. Down-weighting the deep points gives 1.3×10^-5 with B free and leaves the other values. The decay reaches only 0.75, so B is weakly constrained; it is not reported. It is also the best of several durations, DRAG values and repeats. Strongest reading: 1.2–2.2×10^-5.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; C-004
- **Would settle it:** Raw RB data to larger depth with the asymptote measured (e.g. without the recovery inversion) and all repeats listed.
- **Summary:** The value needs a free asymptote near 0.25 fixed mainly by the two deepest points; other choices give 1.4–2.2×10^-5.

### E-02: Lowest across superconducting platforms

**Claim (verbatim).** "lowest reported across all superconducting qubit platforms" (Abstract)

**Assessment.** Rower et al. report 99.99807(7)% [C-002], i.e. 1.9×10^-5. The paper's best (1.24) and average (1.54) are below it; the refits of E-01 give 2.0–2.2×10^-5. A search found nothing lower, which is not exhaustive. Narrower claim: comparable with the best reported.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** C-002; paper: Fig. 4a
- **Would settle it:** E-01's analysis, applied to every repeat.
- **Summary:** 1.24×10^-5 is below the 1.9×10^-5 fluxonium value, but two of the alternative fits are not.

### E-03: Time-averaged gate infidelity

**Claim (verbatim).** "and an average gate infidelity over time of (1.54 ± 0.17) × 10−5" (p. 4)

**Assessment.** It averages 3–6 RB runs. If their fits also float B with data ending near 0.75, the same sensitivity applies; only one decay curve is shown, so this cannot be checked. The interval of time covered is not stated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Low
- **Blocked by:** E-01
- **Basis:** paper: Fig. 4b, p. 38
- **Would settle it:** All decay curves with fitted A, B, p and time stamps.
- **Summary:** The same fit procedure is behind it, and no fitted asymptotes or time span are given.

### E-04: 4.8 times below previous transmon best

**Claim (verbatim).** "This error is 4.8 times lower than the previous best-reported transmon gate error [34]" (p. 4)

**Assessment.** 7.42/1.54 = 4.8 [C-003]. But Ref. [14] reports an average error of (6.4±0.3)×10^-5 on a Ta-on-Si transmon [C-001], so the factor against the best earlier transmon result the reviewer opened is at most 4.2.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; C-003
- **Would settle it:** Comparison with Ref. [14].
- **Summary:** The paper's own Ref. [14] reports 6.4×10^-5, below Ref. [34]'s 7.42×10^-5.

### E-05: Q12 coherence-limited error

**Claim (verbatim).** "the 3.59 GHz qubit (Q12 ) yields an average coherence-limited single qubit gate error of (3.71 ± 0.50) × 10−5" (p. 4; Fig. 4c)

**Assessment.** Eq. (30) with Table 1 averages (T1 0.84, T2E 0.24 ms) gives about 7.6×10^-5 at 48 ns. The plotted coherence line (≈4.5×10^-5) needs T2 ≈ 0.45 ms, above Q12's listed maximum of 0.38 ms at the average T1. The error itself is as measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c, Table 1
- **Would settle it:** T1 and T2E recorded alongside each RB run.
- **Summary:** The error is half of what Table 1's coherence times allow, so 'coherence-limited' rests on unreported run-time values.

### E-06: Low frequency allows higher fidelity at all lengths

**Claim (verbatim).** "therefore a lower coherence limit, which in principle enables higher-fidelity gates for all pulse lengths" (p. 3)

**Assessment.** Fig. 4 shows Q5 worse than Q12 below about 24 ns. Extended Data Fig. 22d and Eq. (31) give the same minimum error for all anharmonicities at fixed Q and E_J/E_C; the gain available is from lower E_J/E_C. The next sentence of the paper concedes the leakage cost.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b,c, Extended Data Fig. 22
- **Would settle it:** State the claim as one about the coherence limit.
- **Summary:** The coherence limit is lower, but leakage makes short gates worse, and at fixed EJ/EC the optimum does not depend on EC.

### E-07: Leakage dominates at 20 ns

**Check.** 0.61×1.62×10^-4 = 9.9×10^-5. The caption's ±0.93×10^-4 does not match the plotted bar (about ±0.09×10^-4); noted as cosmetic in the synthesis.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Summary:** Consistent with the plotted budget; the quoted total uncertainty is a typo-sized error.

### E-08: Error budget at 48 ns

**Claim (verbatim).** "At 48 ns the averaged infidelity is (1.54 ± 0.17) × 10−5 , with 44.3% of the error attributed to leakage and 16.3% attributed to coherent errors" (Fig. 4 caption)

**Assessment.** The remaining 39.4% is 0.61×10^-5. The paper's coherence line at 48 ns is ≈1.75×10^-5 (25th–75th percentile band ≈1.3–2.0×10^-5), and relaxation alone at the average T1 = 1.96 ms gives t/(3T1) = 0.82×10^-5. Leakage of 0.68×10^-5 also far exceeds the simulated leakage at 48 ns. The authors could answer that T1 fluctuates, up to 4.30 ms (Table 1): 0.61×10^-5 is reachable if T1 was at least 2.7 ms and T2 near 2T1 during these runs. No T1 or purity curve from the session is shown. The split is used for no conclusion: the pulse-optimization outlook rests on short gates.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, Table 1
- **Would settle it:** Purity and leakage RB fits with T1 measured in the same session.
- **Summary:** The implied incoherent error is well below the plotted decoherence limit, and run-time coherence is not reported.

### E-09: Short-gate excess from pulse distortion

**Claim (verbatim).** "This discrepancy, along with the observation of an increased coherent error rate, is likely due to control pulse distortions." (p. 4)

**Assessment.** The supplement says 'We suspect' on the same point. Calibration limits, DRAG convention or parity detuning would also give excess error; none is tested. Leakage 9.8/4.1 = 2.4× the simulated value.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4, p. 39
- **Would settle it:** Measure the line's transfer function and repeat with predistortion.
- **Summary:** No distortion measurement is shown.

### E-10: Theoretical optimum for Q5

**Claim (verbatim).** "the theoretical optimum for this pulse shaping protocol in the low-anharmonicity device (Q5 ) would be 7.3 × 10−6 at 22 ns" (p. 4)

**Assessment.** Read from the embedded Fig. 4b (±5%): the total-model curve, at median coherence, has its minimum of 8.4×10^-6 near 22.5 ns, and its coherence part alone is 8.0×10^-6 at 22 ns. 7.3×10^-6 lies below both, but inside the shaded 25th–75th percentile band (about 6.4–9.6×10^-6). Narrower claim: an optimum of about 8×10^-6, with that spread.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Would settle it:** Say which T1, T2 give 7.3×10^-6.
- **Summary:** The plotted median model bottoms near 8.4×10^-6; 7.3×10^-6 is reached only within the coherence band.

### E-11: Optimum error independent of anharmonicity

**Check.** Eq. (30) at t = c_p/(α/2π) with T1 = Q/2πf01 gives Eq. (31); it depends on f01/α only, set by E_J/E_C. Fixed Q and T2E/T1 are assumptions, stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Extended Data Fig. 22, Eq. 31
- **Summary:** Eq. (31) checks out analytically.

## Group E summary

- Verdicts: 2 Supported, 6 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
