# Group E: Fabrication splits in ζ

### E-01: 1496 qubits on 16 wafers

**Claim (verbatim).** "We use this platform to assess 1496 flux qubits across 16 wafers to assess fabrication recipes." (Abstract; Sec. V; Fig. 5)

**Internal evidence.** Stated in abstract, Sec. V and Fig. 5 caption. The vector data of Fig. 5 contain 1480 point markers inside the 0 to 150 axis; the remaining 16 are presumably above the axis, which is not said. Mean diamonds lie above the mean of the drawn points (for example EBL-BOE 50 against 42), consistent with off-scale values. Wafers per split are given only for BLP (4).

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** P-19: give wafers, chips and qubits per split.

**Strongest reading.** About 1500 flux qubits from 16 wafers were measured.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Abstract; Sec. V; Fig. 5
- **Summary:** Consistent throughout; counts per wafer are missing.

### E-02: No ζ change with Jc

**Claim (verbatim).** "the Jc split data (red) shows a lack of change in ζ across a 2.5x variation in Jc" (Sec. V, p.5)

**Internal evidence.** Means from the figure: Jc100 25.0, Jc150 26.5, Jc200 21.8, Jc250 20.3, pooled BLP about 24.9. No trend is large, but Jc250 is about 18% lower than BLP. Appendix B reports PKW = 0.1 for BLP and Jc groups together.

**Literature.** None.

**Alternatives.** One wafer per Jc (apparently), so a modest dependence could hide in wafer scatter.

**Standard practice.** P-20: non-significance is not equivalence.

**Strongest reading.** Any Jc dependence over 2.5× is within about 20%, comparable to group-to-group scatter.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; App. B
- **Would settle it:** An interval on the Jc slope.
- **Summary:** No clear trend; "lack of change" is stronger than shown.

### E-03: TBE mean 33% higher

**Check.** Mean diamonds: TBE 33.7 against pooled BLP about 24.9, a ratio of 1.35; medians 21 against 17 (1.25). The stated 33% matches the means. It is one group, apparently one wafer.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Summary:** The mean ratio recomputes.

### E-04: Corroborates thicker-electrode benefit

**Claim (verbatim).** "We corroborate that thicker bottom electrodes, shown in Ref. [15], result in an improvement." (Sec. I, p.1)

**Internal evidence.** Mean ζ is higher for TBE, but the fitted σ is 0.92 against 0.97 for BLP, inside the band (Fig. 6), and Appendix B calls TBE "mixed": it beats only one BLP wafer and two Jc splits. Sec. V nevertheless says TBE "had a statistically significant improvement over BLP in ζ", which App. B supports for one BLP wafer of four. The text itself notes that σ showed no improvement.

**Literature.** [15] thickened both electrodes (bottom 100 nm, top 150 nm) and found a two-thirds reduction in TLS density [C-011]; the paper describes bottom-electrode thickness only and finds no comparable density change.

**Alternatives.** Wafer-to-wafer variation could give the ζ difference.

**Standard practice.** P-26.

**Strongest reading.** One TBE group has a higher mean τD; the density reduction of [15] is not reproduced.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6; App. B; C-011
- **Would settle it:** Replicate TBE wafers matched to the conditions of [15].
- **Summary:** ζ mean rises but density does not, under different electrode conditions from [15].

### E-05: 85% improvement with EBL

**Claim (verbatim).** "Changing the lithography technique to EBL from the BLP deep UV (DUV) process resulted in an 85% improvement" (Sec. V, p.5)

**Internal evidence.** From the Fig. 5 vector data: EBL mean diamond 38.5 against BLP diamonds 23.3, 28.6, 23.4, 26.9 (weighted 24.9), a 55% increase; medians of drawn points 25.7 against 16.8, 53%. Even against the lowest BLP wafer the mean ratio is 1.65. EBL-BOE gives 101% (mean) and pooling EBL with EBL-BOE about 48% (drawn points). No reading of the figure gives 85%. Diamonds include off-scale points, so truncation does not explain it.

**Literature.** None.

**Alternatives.** A different statistic (for example a geometric mean or a percentile) might give it, but none is named; the 33% for TBE uses means.

**Standard practice.** P-17.

**Strongest reading.** EBL raises mean ζ by about 55% over BLP.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5; Sec. V
- **Would settle it:** State the statistic and data behind 85%.
- **Summary:** The figure gives about 55%, not 85%.

### E-06: BOE further improves performance

**Claim (verbatim).** "with some evidence that the addition of a buffered oxide etch (BOE) wafer pre-clean (green, right) further improves device performance." (Sec. V, p.5)

**Internal evidence.** EBL-BOE has mean 50 ± 12 (95% diamond) against EBL 38.5 ± 5; medians 38.7 against 25.7. A rank test on the drawn points gives p ≈ 0.03 (this review), weaker than the p < 0.01 implied by App. B; off-scale points are missing from that calculation. The group has 57 drawn points, about one 60-qubit chip.

**Literature.** [8] found no significant change in strong-defect density with HF-based cleaning before junction deposition, in a Nb-on-Si process [C-006].

**Alternatives.** Wafer or chip variation; lower background loss after cleaning.

**Standard practice.** P-19, P-25.

**Strongest reading.** The one EBL-BOE group outperforms the EBL group; "some evidence" is what this is.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; App. B
- **Summary:** The hedged wording matches the evidence.

### E-07: Small junctions: fewer low values

**Check.** EBL-Man has mean 73, median 66, and no drawn point below about 15, against several percent below 10 in most other groups. It has only 42 drawn points.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Summary:** Visible in the data.

### E-08: Scaling with junction area

**Claim (verbatim).** "junctions with one fifth of the area were measured to corroborate the scaling of performance with junction area." (Sec. I, p.1)

**Internal evidence.** Mean ζ rises 1.9× over EBL (2.9× over BLP) for a fivefold area reduction. EBL-Man also differs in geometry (Manhattan) and Jc (700 A/cm²). The area of the series junctions is not discussed. Fitted σ for EBL-Man (1.01) differs from EBL (0.80).

**Literature.** [8] found defect density scaling with junction area at fixed EJ [C-006].

**Alternatives.** Jc, geometry and lithography change together.

**Standard practice.** Two areas with other factors fixed, or more.

**Strongest reading.** Smaller Manhattan junctions gave longer τD, in the expected direction.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. V; Figs. 5, 6
- **Would settle it:** An area series within one process.
- **Summary:** Direction agrees; scaling law is not tested.

### E-09: Clear ranked order

**Claim (verbatim).** "Statistical tests of the data provide a clear ranked order in wafer performance: EBL-Man > EBL-BOE > EBL > TBE > Jc = BLP" (Sec. V, p.5; App. B)

**Internal evidence.** Appendix B itself reports EBL against TBE as null (PW = 0.14), TBE as null against most BLP and Jc groups, and the ordering asserts EBL > TBE > Jc = BLP as "clear". No test establishes EBL > TBE or TBE > BLP as a class. A rank test on the drawn points gives TBE below p = 0.05 against only one BLP wafer (BLP3).

**Literature.** None.

**Alternatives.** Wafer scatter; 66 pairwise tests with no stated multiplicity correction.

**Standard practice.** P-20, P-21.

**Strongest reading.** EBL-Man ranks first, then EBL-BOE, then EBL, which App. B reports above every BLP and Jc split; TBE is not resolved from EBL and beats only some baseline groups.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: App. B; Sec. V
- **Would settle it:** Report a partial order with multiplicity-corrected intervals.
- **Summary:** The paper's own tests do not separate adjacent ranks.

### E-10: No outlier wafers

**Claim (verbatim).** "This demonstrates the wafer metrics are consistent enough that there are not outlier wafers without changing the fabrication process beyond varying Jc ." (App. B, p.7)

**Internal evidence.** PKW = 0.1 is a failure to reject, which does not demonstrate consistency. On the drawn points (this review) the four BLP wafers alone give p between about 0.03 and 0.08, depending on how near-equal marker positions are tied, and BLP plus Jc about 0.11 to 0.18.

**Literature.** None.

**Alternatives.** Real wafer differences of 20 to 30% would be compatible with these data.

**Standard practice.** P-20: give the wafer-to-wafer variance.

**Strongest reading.** No strong heterogeneity is detected among BLP and Jc groups.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: App. B
- **Would settle it:** An estimated wafer-level variance with its interval.
- **Summary:** Absence of significance is read as consistency.

### E-11: Definition of PW

**Claim (verbatim).** "This test outputs PW , the probability that the pair of data sets are sampled from different probability distributions." (App. B, p.7)

**Internal evidence.** A Wilcoxon p-value is the probability, if the two sets come from the same distribution, of a difference at least as large as observed; it is not the probability that they are from different distributions. The sentence also conflicts with the use of small PW as significant. The PKW definition ("probability that the null-hypothesis is true") has the same error.

**Literature.** Standard definition of a p-value (no outside source opened).

**Alternatives.** None.

**Standard practice.** P-20.

**Strongest reading.** PW and PKW are p-values.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: App. B
- **Would settle it:** Correct the two definitions.
- **Summary:** Both definitions invert or misstate the meaning of a p-value.

## Group E summary

- Verdicts: 4 Supported, 4 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
