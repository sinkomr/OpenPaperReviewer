# Group B scrutiny

### B-01: Saturation limit

**Check.** 4,194,176 = 32767 × 128, the top of a signed 16-bit DAC times the 2^7 of Eq. 2. Fig. 3 shows traces clipping there.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Consistent with Eq. 2 and Fig. 3.

### B-02: Saturation selection effect

**Check.** The paper states this as a limitation of its own selection; discarding a whole saturated detector necessarily removes its clipped jumps.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from the selection rule.

### B-03: 2025 I–V cut

**Claim (verbatim).** "25 detectors are excluded from the 2025 observations" (Sec. 3.1, p7)

**Internal evidence.** Fig. A1 counts, over 10 I–V sets, how often each TES was judged bad. Reviewer's count from the figure of bars at 10 of 10: about 10 on ASIC 1 and 15 on ASIC 2, total 25. So the rule appears to be 'bad every time', which is not stated; detectors bad 8 or 9 times out of 10 are kept. Fig. 2 shows one set with 88 of 256 flagged.

**Literature.** Not applicable.

**Alternatives.** The kept, often-bad detectors could contribute spurious events (P-14).

**Standard practice.** The rejection criterion and its threshold should be stated.

**Strongest reading.** 25 detectors were excluded, consistent with Fig. A1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Matches Fig. A1 under an unstated 10-of-10 rule.

### B-04: 2023 I–V cut

**Check.** No 2023 I–V statistics are shown, so the number cannot be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.1; Fig. A1
- **Would settle it:** The 2023 counterpart of Fig. A1.
- **Summary:** No 2023 data shown.

## Group B summary

- Verdicts: 3 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
