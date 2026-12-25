# Phase 3: group C, Process comparison and reproducibility

### C-01: variants 1 and 2 have lower internal loss

**Claim (verbatim).** "variants 1 and 2) results in higher T1 /Te , indicating reduced intrinsic phonon losses compared to the other fabrication variants." (App. H, p. 16)

**Internal evidence.** T1/Te is not by itself a measure of internal loss, since at fixed κi it falls as Te grows. Using κi instead: at Te of 150–700 µs variant 1–2 points have T1 near Te (κi small), while variants 4–7 lie three to thirty times below. Variant 8 (ratio 0.42, Te 4–7 µs) has κi of order 2×10^5 s^-1, far above variant 2. The ordering therefore holds.

**Literature.** None.

**Alternatives.** Gap differences between variants are covered by the κi check only where Te overlaps.

**Standard practice.** Comparing κi would be the direct statistic.

**Strongest reading.** Variants 1 and 2 have lower internal loss than variants 4–8.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 11
- **Summary:** A check with κi = 1/T1 − 1/Te from Fig. 11 gives the same ordering.

### C-02: gain assigned to shadow-mask and restoration

**Claim (verbatim).** "the implementation of shadow-mask metalization and the surface restoration techniques it enables (variants 1 and 2) results in higher T1 /Te" (App. H, p. 16)

**Internal evidence.** Every lift-off variant (7, 8) is on LNOS and every SC1-thinned variant is shadow-masked LNOI. Shadow-masked LNOS (variant 6, ratio 0.11(7)) is no better than lift-off LNOS (0.13(14), 0.42(16)). Within LNOI, variants 4 and 5 are a matched pair (same gap, 1700 nm, and shadow mask; only the final SC1 clean differs): 0.36(17) against 0.09(6), n = 6 each, which supports the cleaning step. Variant 2 against 4 suggests thinning also helps, with a different gap (2800 against 1700 nm).

**Literature.** None.

**Alternatives.** The substrate (oxide-isolated against silicon handle release), wafer quality or gap could cause the difference.

**Standard practice.** A process attribution needs a one-change-at-a-time control (P-6).

**Strongest reading.** On LNOI with shadow masks, the final SC1 clean (matched pair) and probably SC1 thinning go with lower internal loss; the gain from shadow masking itself is not isolated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table IV
- **Would settle it:** Lift-off devices on the same LNOI wafer with the same SC1 steps and gaps.
- **Summary:** The SC1 clean has a matched control within LNOI; shadow-mask against lift-off is confounded with the substrate or shows no gain.

### C-03: reproducibility

**Claim (verbatim).** "The reproducibility of these results across devices, designs, and deliberate variations of the fabrication flow are detailed in Appendix H." (Sec. II, p. 3)

**Internal evidence.** 16 resonators at 2800 nm (0.86(15)); 6 at 4760 nm, T1 1.8–4.9 ms; one at 360 nm. Metallization yield is 10–80 % (App. F).

**Literature.** None.

**Alternatives.** Selection of working or high-Q resonators.

**Standard practice.** State the unit of replication and exclusions (P-20, P-22).

**Strongest reading.** Long lifetimes recur across a set of resonators from one wafer type.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table IV
- **Would settle it:** Numbers of chips and cooldowns, and the rule for which resonators were measured.
- **Summary:** Reproducible at 2800 nm; 4760 nm spreads by 2.7 times; chips, cooldowns and selection rules are not given.

### C-04: retention after air exposure

**Claim (verbatim).** "Our devices were exposed to atmosphere for extended periods between cooldowns with no additional cleaning after the shadow-mask metallization, yet retained the long lifetimes reported here." (Sec. IV, p. 5)

**Internal evidence.** No data, durations or number of cooldowns.

**Literature.** None.

**Alternatives.** Not testable from the paper.

**Standard practice.** Stability claims need repeat measurements.

**Strongest reading.** The authors report retention; it is not documented.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV
- **Would settle it:** T1 of named devices across cooldowns, with air-exposure times.
- **Summary:** No before-and-after data or durations are given.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
