# Review of "Demonstration of 250-nm Linewidth Shift Registers With 363168 Josephson Junctions and Evaluation of Flux Trapping"

| | |
|---|---|
| Paper | arXiv:2612.39372v1 |
| Notices on the paper | none found on the arXiv page |
| Review | standard; 2026-12-25 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports 90 792-bit, 363 168-junction AC-biased SFQ shift registers in a 250 nm process, their clock margins, and 180 thermal cycles of the first 3276 cells. The size, density and margins of the chip shown are established. So is the central count: those cells worked over 2.0–4.0 mA in 174 of 180 cooldowns. Three statements go further than the data. The upper margin is said to vary by about ±0.25 mA, but Figs. 7 and 8 show working amplitudes ending anywhere from 4.0 mA to at least 5.0 mA. The six dead cooldowns are put down to the cryocooler without a reported observation of a fault. And with one layout and one field, the test does not show where flux went. The most important point is the first, because it follows directly from the paper's own figures.

**In plain language.** The team built a very large superconducting memory-like chain on a small chip and showed that it works. They cooled it many times and it usually behaved the same in the middle of its operating range. Near the top of that range it behaved much more variably than the text says. Why it sometimes failed completely is not shown.

## 2. What the paper establishes

- The register's junction count and density (A-02, A-03, A-07), and the layout with ground-plane openings and slit moats (A-05, A-06).
- Data travels the whole register with the expected delay, so every cell of the chip shown works (B-02, B-04).
- Full-register margins of about ±35% (B-03); a lower margin that does not depend on length (B-05); an upper margin about 10% lower at full length than at 936 bits, in the sweep shown (B-06).
- At about 1 µT, the first 3276 cells worked from 2.0 to 4.0 mA in 174 of 180 cooldowns (C-02). Decoding every marker in Figs. 7 and 8 reproduces each count given in the text (C-02, C-03), and the clustering and binomial figures recompute (C-05, C-08).
- The cycling record is plotted cycle by cycle, which makes the result checkable, and the paper states the range of cells tested and that the lower margin was not probed.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The upper margin varies far more than stated (C-04)

The text and conclusion give a cooldown-to-cooldown variation of about ±0.25 mA. At cell 936, over the 174 working cooldowns, operation ends at 4.0 mA in 5, at 4.25 mA in 119, and continues to the 5.0 mA top of the sweep in 34; in 15 more it fails at 4.5 mA and works again at 4.75 and 5.0 mA. Cell 3276 shows the same pattern (5, 133, 26, 9). One further cooldown ends at 4.75 mA at each tap. Fig. 6 puts the upper ends at 4.4 and 4.2 mA. A distribution of thresholds with the sweep extended, and the pass criterion, would resolve it.

![Highest working amplitude per cooldown](figures/upper_margin.png)

*The points sit mostly at 4.25 mA but often at 5.0 mA, the end of the sweep. Redrawn by this review from the markers of Figs. 7 and 8 of Tolpygo et al., arXiv:2612.39372v1.*

#### I-2: The six dead cooldowns and the flux-immunity conclusion (D-04, D-05)

The conclusion attributes the six failures to cryocooler issues. Sec. IV.C offers only that five of them cluster, which shows they are not independent; no temperature, field or contact record is given, and cycle 47 lies outside the cluster. The conclusion that openings and moats did not compromise the monitored cells therefore holds in a narrower form: 2.0–4.0 mA, 174 of 180 cooldowns, about 1 µT, one chip, with the other six unexplained. The paper does report the figure with all six counted as flux trapping (3.3%), which limits how bad the alternative could be. Logs for those cycles would settle it.

## 4. Minor and cosmetic points

- A-04: "3.3 times the number of JJs of the shift registers previously used for flux trapping characterization" holds against [16]; the paper's own [1] used registers of up to about 809 thousand junctions for flux-trapping diagnostics [C-001]. The conclusion names [16]; the abstract should too.
- A-08: the text gives a 16 µm moat row pitch and four cells per moat; Table I and Fig. 3 give 8 µm, and the caption says six cells.
- A-09: "less than 2% of the circuit area" does not follow from the dimensions; about 5.6% of the cell area results. It would be under 2% only relative to the whole chip.
- B-01: two chips are said to work; data from one are shown.
- B-07: the last-tap margin step is not shown to scale with the cells added.
- C-06: clustering does not show the common cause is external.
- C-07: the 1.7% bound applies to 2.0–4.0 mA, after a post-hoc exclusion.
- D-01: that the moats took up the flux is likely from earlier work on slit moats [C-002] [C-005], not shown here: there is no variant without moats, no field sweep and no cell-resolved thresholds, and the monitored cells hold only about 150 flux quanta. The conclusion claims only that the moats did not compromise operation.
- D-02: the upper-margin changes are attributed to trapping outside moats on the strength of a simulation of a different cell that mainly treats lower thresholds [C-004].
- D-03: a statement that trapping leaves the lower threshold unaffected cannot rest on a sweep that never reached it.
- Cosmetic wording: "effective sequester" and "its is interesting" (Sec. IV.C).

## 5. Concerns raised at intake

None (standard review).

## 6. References

[16], [25] and [27] support their use. [1] supports the design and method, and shows larger earlier registers than the abstract's comparison allows for. [13] supports only in part the use made of it for upper-margin changes. All five were read in preprint or open-access form. The DOI records of 22 references match, with no notices; six without a DOI were not looked up.

## 7. Methods

Margin measurement and the cycle-by-cycle record are sound. The gaps are the unstated pass criterion, a sweep that brackets neither threshold reliably, the after-the-fact exclusion, the absence of a control or field dependence, inconsistent moat geometry, and no data statement.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Per-cooldown thresholds, swept from below 1.9 mA to past failure, with the pass criterion (C-04, D-03).
2. Temperature, field and wiring logs for cycles 21, 25, 26, 27, 29 and 47 (D-04, D-05).
3. Cycling at several fields, ideally with variants lacking moats or openings, or cell-resolved thresholds (D-01, D-02).
4. Drawn moat dimensions and area fraction (A-08, A-09).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: 363 168-junction registers at 4.17×10⁶ JJs/cm² | established |
| A-06: ground-plane openings and slit moats in the cells | established |
| B-03: full-register margins about ±35% | established |
| B-05: lower margin independent of length | established |
| B-06: upper margin about 10% lower at full length | established |
| C-02: 174 of 180 cooldowns operational at 2.0–4.0 mA | established |
| D-05: moats and openings did not compromise the monitored cells | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Largest circuits to date | 1 | Supported | none | Medium |
| A-02 | Size and density of the register | 2 | Supported | none | High |
| A-03 | Density ratio | 1 | Supported | none | High |
| A-04 | Junction-count ratio against earlier registers | 1 | Partially Supported | Minor | High |
| A-05 | Process | 1 | Supported | none | Medium |
| A-06 | Openings and moats in the cell | 1 | Supported | none | High |
| A-07 | Cell shrink beyond linewidth scaling | 1 | Supported | none | High |
| A-08 | Moat row pitch and sharing | 1 | Contradicted | Minor | High |
| A-09 | Moat area fraction | 1 | Contradicted | Minor | Medium |
| A-10 | First measurement of the resistively shunted register | 2 | Supported | none | Medium |
| A-11 | Earlier evidence on slit moats | 1 | Supported | none | High |
| B-01 | Two chips operational | 1 | Cannot Evaluate | Minor | Medium |
| B-02 | Data propagation with expected delay | 1 | Supported | none | High |
| B-03 | Full-register margins | 2 | Supported | none | High |
| B-04 | All junctions functional | 1 | Supported | none | High |
| B-05 | Lower margin independent of length | 1 | Supported | none | High |
| B-06 | Upper margin falls with length | 1 | Supported | none | High |
| B-07 | Last-tap decrease matches added cells | 1 | Unsupported | Minor | Medium |
| C-01 | Field and flux number | 1 | Supported | none | High |
| C-02 | 174 of 180 cooldowns | 2 | Supported | none | High |
| C-03 | Operation near and above the upper margin | 1 | Supported | none | High |
| C-04 | Size of the upper-margin variation | 2 | Contradicted | Major | High |
| C-05 | Failures are clustered | 1 | Supported | none | High |
| C-06 | Common external cause | 2 | Partially Supported | Minor | Medium |
| C-07 | Bound on flux-trapping failures | 2 | Partially Supported | Minor | Medium |
| C-08 | Rate if failures are counted | 1 | Supported | none | High |
| D-01 | Moats sequester flux | 2 | Partially Supported | Minor | Medium |
| D-02 | Upper-margin changes from trapping outside moats | 2 | Unsupported | Minor | Medium |
| D-03 | Trapping affects only the upper threshold | 2 | Unsupported | Minor | High |
| D-04 | Six dead cooldowns attributed to the cryocooler | 2 | Unsupported | Major | High |
| D-05 | Moats and openings did not compromise operation | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Semenov et al. 2017, doi:10.1109/TASC.2017.2669585 (read as arXiv:1701.03837) | full_text | confirmed |
| C-002 | Golden et al. 2025, doi:10.1109/TASC.2025.3530390 (read as arXiv:2501.03343) | full_text | confirmed |
| C-003 | Tolpygo and Semenov 2020, doi:10.1088/1742-6596/1559/1/012002 | full_text | confirmed |
| C-004 | Meninger and Tolpygo 2025, doi:10.1109/TASC.2025.3527936 (read as arXiv:2411.02749) | full_text | confirmed |
| C-005 | Kapur et al. 2026, doi:10.1103/7n7l-k65c (read as arXiv:2602.18345v2) | full_text | confirmed |

The checklist cards' own benchmark sources are not cited by any finding of this review.

## Appendix C: Limits of this review

- Only the preprint version of the paper was read; no supplementary material exists.
- No raw data: per-cooldown results were decoded from the embedded figure images, and checked against the counts in the text.
- References [2], [3], [26] and [28] and the other background references were not opened.
- For [1], [13], [16] and [27], preprint versions were read, and only the passages bearing on their use.
- Data from the second chip are not in the paper.
