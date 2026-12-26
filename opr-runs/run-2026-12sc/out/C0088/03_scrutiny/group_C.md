# Group C: Yield and robustness

### C-01: Mapping yield

**Claim (verbatim).** "Out of 11,608 designed resonators across the 11 active networks, 11,576 candidates were successfully identified and mapped to physical pixels, representing a total yield of 99.7%." (Sec. 5.1, p. 10; Abstract)

**Internal evidence.** Table 1 sums to 11,608 designed and 11,576 measured; 11,576/11,608 = 99.72%. Network 9 (scratched feedline) is excluded, stated in Sec. 5.1 but not in the abstract beyond "11 active networks". If network 9 had 1,056 designed resonators and counted as lost, the yield would be 11,576/12,664 = 91.4%. The paper also reports removing pathological resonators, "mean of 3" per network, about 33, close to the whole shortfall of 32; so the numbers leave little room for any other loss and the accounting of removed, missing and unassigned resonators is not given. Designed counts (1,052 or 1,056) differ from the 1,058 detectors per network of Sec. 2.1 without explanation.

**Literature.** The companion paper reports greater than 90% fabrication yield with network 9 lost, consistent with 91.4% [C-005]; its abstract gives 99% without saying what is counted. The 280 GHz LED mapping by the same collaboration mapped about 95% of 3,456 detectors [C-001].

**Alternatives.** "Mapped" could include assignments forced by the design-frequency prior; a wrong assignment counts toward the yield.

**Standard practice.** A yield is normally quoted with its denominator and, separately, an accuracy estimate (P-10).

**Strongest reading.** On the 11 working networks, 11,576 resonators were found and given a pixel, 99.7% of designed. The abstract states the 11-network denominator and Sec. 5.1 the reason, so the exclusion alone would be Minor; the rating rests on "successfully identified and mapped", for which no accuracy test is shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 1; paper: Sec. 5.1; C-005; C-001
- **Would settle it:** Fraction assigned automatically, fraction verified independently, and the yield with network 9 counted.
- **Summary:** The ratio is right for the 11 working networks after curation; it excludes network 9, as stated, and says nothing about assignment accuracy.

### C-02: Automated and robust

**Claim (verbatim).** "the automated mapping methodology demonstrates high robustness, achieving a 99.7% tracking yield" (Abstract)

**Internal evidence.** Sec. 4.3: "Final curation removes spurious detections and recovers missed features". Sec. 4.4: assignments are "refined through manual inspection ... to resolve remaining ambiguities and remove pathological resonators". Fig. 7 is described as the interface "used in the manual part of the process". Fig. 7 shows 1,034 of 1,051 assigned at the moment of the screenshot, which may be mid-process.

**Literature.** None.

**Alternatives.** The 99.7% may be largely the result of expert curation.

**Standard practice.** Report automatic and manual stages separately (P-5).

**Strongest reading.** A semi-automated, manually curated procedure assigned 99.7% of designed resonators on 11 networks.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Secs. 4.3-4.4, 5.3
- **Would settle it:** Yield and error rate of the automated pass alone, against the final curated map.
- **Summary:** The pipeline includes manual curation of detections and manual resolution of ambiguities, and the automatic share is not reported.

### C-03: Mean resonators per network

**Claim (verbatim).** "The mean number of measured resonators per network was 1052.6 ± 3.9, closely matching the design mean of 1055.3 ± 1.5" (Sec. 5.1, p. 10)

**Internal evidence.** 11,576/11 = 1052.36; population standard deviation 3.55, sample 3.72. The design values (1055.3 ± 1.5) do reproduce.

**Literature.** None.

**Alternatives.** Rounding does not explain 1052.6.

**Standard practice.** Not applicable.

**Strongest reading.** The measured mean is 1052.4, close to the designed 1055.3.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Table 1
- **Would settle it:** Recompute from Table 1.
- **Summary:** Table 1 gives a mean of 1052.4 (standard deviation 3.5, or 3.7 with n−1).

### C-04: Network 9 mapped

**Claim (verbatim).** "While mapping of Network 9 was eventually achieved through targeted high-power sweeps and manual verification, it is omitted here to provide a representative view of nominal detector performance." (Sec. 5.1, p. 10)

**Internal evidence.** Table 1 has no network 9 row. Fig. 8 shows no network-sized blank region, which is consistent with network 9 being included in that map, unlike the statistics; the paper does not say.

**Literature.** The companion sweep figure shows no data for network 9 [C-005].

**Alternatives.** None.

**Standard practice.** Give the excluded numbers next to the included ones.

**Strongest reading.** Network 9 was excluded for a stated physical defect.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 5.1; paper: Table 1
- **Would settle it:** A network 9 row in Table 1.
- **Summary:** No network 9 result is given.

### C-05: Ambiguities resolved

**Claim (verbatim).** "The mapping algorithm successfully resolved resonator-pixel coordinates, even under conditions of spectral overlap or localized LED failure, by leveraging optical spillover from adjacent pixels." (Abstract; Secs. 5.3, 6)

**Internal evidence.** No number of dead LEDs, spillover-based assignments or overlaps is given. In ambiguous clusters "the relationship between designed and measured frequencies is used as a final arbiter" (Sec. 4.4). The as-made frequencies depart from design by several percent (Fig. 7, Table 1) while the design spacing is about 0.13% (x = 1.001 to 1.0013), so a frequency prior can only arbitrate among neighbouring pixels if the offsets are smooth and well modelled; how smooth they are locally is not quantified.

**Literature.** Martsen et al. mapped by LED response with a 10σ threshold on small arrays [C-002].

**Authors' reply.** Fig. 8 is smooth on large scales, which favours the design prior; but that map was built partly with the prior and subtracts per-type medians, so it does not test the ambiguous assignments.

**Alternatives.** Spillover picks a neighbour rather than the dead pixel; two swapped neighbours would leave yield and Table 1 unchanged.

**Standard practice.** A repeat mapping or a masked-LED test gives an error rate (P-3).

**Strongest reading.** The procedure yields an assignment in these cases; its correctness is plausible but untested.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Secs. 4.4, 5.3
- **Would settle it:** Deliberately mask known working LEDs, rerun the assignment and count errors; report numbers of dead LEDs and overlaps.
- **Summary:** Assignments were made in ambiguous cases, partly from design frequencies, but none was checked and no counts are given.

### C-06: TiN more uniform than Al

**Claim (verbatim).** "The variability between designed and measured resonant frequencies in TiN has been substantially lower than in Aluminum (Al) in our testing" (Sec. 5.3, p. 11)

**Internal evidence.** No data.

**Literature.** Middleton et al. report a spread of about 20% for the 280 GHz TiN trilayer array and a similar spread for an Al array [C-001]. That is a different band and design, so it does not test "our testing" as a whole.

**Alternatives.** Design and process differences rather than the material.

**Standard practice.** Quote both numbers with one definition.

**Strongest reading.** The present TiN/Ti array has an offset statistic of a few percent.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 5.3; C-001
- **Would settle it:** Side-by-side scatter, same statistic, for comparable TiN and Al arrays.
- **Summary:** No Al data are shown; the collaboration's published 280 GHz TiN and Al arrays both spread about 20%.

## Group C summary

- Verdicts: 0 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01, C-05
- Registry changes made in this phase: none
