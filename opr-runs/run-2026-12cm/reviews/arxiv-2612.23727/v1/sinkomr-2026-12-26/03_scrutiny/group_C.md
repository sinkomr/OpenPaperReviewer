# Phase 3: Group C, Simulated-noise evaluation

### C-01: Noise-free: C1 best

**Check.** Fig. 2: bare 0.0050 (C1) against 0.0053 and 0.0057; stacks 0.0057 against 0.0063 and 0.0071 (read, ±0.0002). No fold-to-fold spread is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2 circles show this

### C-02: Neighbours help under simulated noise

**Claim (verbatim).** "At moderate to high noise levels, however, C3 and C5, which incorporate neighboring spectra, achieved lower MAEs than C1." (Section 3.1, p. 9; abstract)

**Internal evidence.** Fig. 2: at 15% noise, C1 to C3 is 0.0095 to 0.0077 (bare, matching the text) and about 0.0111 to 0.0091 (stacks).

**Literature.** No outside source is needed.

**Alternatives.** The gain could be plain noise averaging over nine spectra rather than learned spatial structure; the claim as written does not distinguish them.

**Standard practice.** Fold-to-fold spread is not shown (P-2); the gap between curves is large compared with the reading uncertainty.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2 shows lower mean MAE from 5% noise upward for both types

### C-03: 5×5 gives no consistent benefit

**Claim (verbatim).** "expanding the input patch from 3 × 3 to 5 × 5 did not consistently improve performance" (Section 3.1, p. 9; abstract)

**Internal evidence.** Fig. 2: C5 is worse than C3 at 0–5% noise, about equal or slightly lower in MAE above 10%, with lower slope throughout (0.75 against 0.78 at 15%, bare).

**Literature.** No outside source is needed.

**Alternatives.** C5 uses the same 3×3 kernels, so depth and parameter count may also differ; the architecture is in the missing supplement.

**Standard practice.** The comparison is like for like in data and folds.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** C5 trades slightly lower MAE at high noise for lower slope and is worse at low noise

### C-04: C3 is a favourable balance

**Check.** Fig. 2 shows C3 with much lower MAE than C1 and higher slope than C5.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** C3 lies between C1 and C5 as described

### C-05: Why C3 does better than C5

**Claim (verbatim).** "The favorable performance of C3 under noisy conditions may reflect a trade-off between the benefit of incorporating neighboring spectra and the potential for greater spectral variation" (Section 3.1, p. 9)

**Internal evidence.** No analysis relates error to spectral variation inside the patch.

**Literature.** None cited.

**Alternatives.** Network capacity, masked positions near flake edges, or training details could give the same pattern.

**Standard practice.** Stratify error by the spread of reference skewness within the patch.

**Strongest reading.** A hypothesis; the paper words it as one.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9
- **Would settle it:** MAE for C3 and C5 against within-patch variation of the reference skewness.
- **Summary:** offered as a possibility, with no test

## Group C summary

- Verdicts: 4 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: splits or merges, or none: none
