# Verification log

Done in a fresh context: yes
Web access: yes (some hosts blocked by the session's network settings, including orca.cardiff.ac.uk)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Ekimov et al. 2004 | full_text | error | other (incomplete description: onset near 1.7 K at 4 T omitted) | patched; A-02 re-judged |
| C-005 | Manifold et al. 2021 | full_text | error | unsupported (review called the films 2-inch; no wafer size is stated) | patched everywhere; F-02, F-03, F-05 re-checked |
| C-003 | Takano 2009 | abstract | could not open (full text) | — | stays unverified; A-03 rests on C-002 |
| C-007 | Bernard et al. 2004 | metadata | could not open | — | relation checked through C-006 |
| C-008, C-012, C-013 | Mortet et al. | metadata | could not open | — | listed as unread |
| C-010 | Bautze et al. 2014 | metadata | could not open | — | MEMS part of A-04 rests on the title only |

Valid: C-002, C-004, C-006, C-009, C-011 (5 sources). C-004 was confirmed for its abstract only (full text of [17] not reached: publisher page refused, orca.cardiff.ac.uk not allowed).

Records: verify_citations.py matched 12 of 13 on the first run; C-004 (HTTP 429) matched on retry. Abstracts of C-003, C-004, C-009 and C-011 were re-read through OpenAlex. C-002 and C-006 quotations were compared with the saved full texts, and C-005 Fig. 2 was looked at again.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03 | 0.05 K; about 0.2 K | 0.05; 0.24 K | 4.03−3.98; 4.03−3.79 | yes |
| C-03 summary | "0.17 K spread within one wafer centre region" | 0.17 K is mid (2.3 cm) minus centre | 4.19−4.02 | value yes, wording corrected |
| C-04, D-02 | 2.95; 3.98, 4.16, 3.29 K | 2.953; 3.983, 4.160, 3.288 K | scripts/dig.py rerun | yes |
| D-05 | 4.6 cm, about 1.8 inch | 1.81 inch | 2×2.3/2.54 | yes |
| E-06 | steps 6–9%; 1.9 cm⁻¹ | 6.3, 6.5, 8.7%; 1.90 | from Table 2 | yes |
| F-06, Topic 4 | 1.18, 1.01, 0.82, 0.71, 0.54 | 1.18, 1.01, 0.82, 0.71, 0.54 | Table 2 / (ratio×1.763e23) | yes |
| B-02 | 35,714; f = 0.613 for 36,421 | 35,714 at f = 0.6 | 0.002f/(0.03+0.006f) | yes |
| E-08 | 445.9, 449.7, 453.2 cm⁻¹ | 445.93, 449.72, 453.21 | ln(8.44e30/n)/0.048 | yes |
| E-09 | 0.16% vs about 1% | 0.16%; 0.95–1.03% | scripts/cmp.py rerun | yes |
| F-02 | "most films" at 12821 | about 20 of 26 points | count on C-005 Fig. 2 | yes |

## 3. Quotations

build_claims.py matched 42 of 46 claim texts exactly and A-06 as words only. A-04, F-03, F-06 and A-06 (not Critical or Major except F-03 and F-06) were checked by hand against the layout text: all verbatim and correctly located; the mismatches come from line-break hyphens, a footnote splitting the abstract and reference numbers. D-05's claim text was verbatim but had dropped the sentence's opening hedge; it was restored. Source quotations in citations.json for C-001 and C-005 were found in the saved texts.

## 4. Consistency

No claim differed between its block, the synthesis table and claims.json before the changes below. claims.json was rebuilt from the registry and blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-03 | The values are as measured, and a second centre piece repeats 4.02 K (p. 9) | partly | answered with evidence; Major kept | — |
| C-08 | The sentence says only "does not necessarily enhance" | no | severity lowered Major → Minor | Sec. 4, p. 17, with Table 1 and Fig. 2b: no gain at 30k and lower Tc and Hc2 at 36k, so the sentence stands; only "non-monotonic" and "optimum" need a caveat |
| D-05 | The text says "suggest" (p. 9) and "along the selected radial direction indicate" (p. 17) | no | answered; Major kept, confidence High → Medium; claim text now includes the hedge | — (close call: reading the hedge as a stated limitation would make it Minor) |
| E-06 | Raman values are for relative use (p. 14); ZCP scatter is stated (p. 17) | partly | answered with evidence; Major kept | — |
| F-02 | [18] Fig. 2 peaks at 12821 and higher ratios are mostly lower | partly | answered; "no suppression" softened; confidence High → Medium; Major kept | — |
| F-03 | The 4-inch maximum is clearly above 12k | no | conceded in the block and summary; verdict rests on the 2-inch baseline; confidence High → Medium; Major kept | — |
| F-05 | p. 16 gives the [17] values beside its own; the 4-inch 12k film is below all of them | partly | answered with evidence (18k nearly matches two of three points); Major kept | — |
| F-06 | Conclusion says "suggesting"; p. 14 limits Raman values to relative use | partly | answered; Major kept | — |

Severity changes: C-08 only (Major → Minor), for the reason and passage in its row.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "Above 4 T" treated as only a forecast in [3] | Onset data noted | 03 A, ref_3, 06, citations.json, claims.json | A-02 | yes: Unsupported → Partially Supported (Minor) |
| 2 | [18] films called 2-inch | Wafer size stated as not given | 03 B, C, F, ref_18, 06, citations.json | B-02, C-01, C-03, F-01, F-02, F-03, F-05 | no |
| 3 | "No suppression" above 12k in [18] overstated | Loosely consistent, too few and uncontrolled | 03 F, ref_18, 06 | F-02 | no (confidence Medium) |
| 4 | F-03 summary said the 4-inch side was also unestablished | 4-inch maximum above 12k is supported | 03 F, claims.json | F-03 | no (confidence Medium) |
| 5 | F-05 missed that the 4-inch 18k film nearly matches two [17] points; relied on the [18] spread | Added; summary rewritten | 03 F, 06, claims.json | F-05 | no |
| 6 | C-03 summary called the 2.3 cm piece part of the "centre region" spread | Reworded | 03 C, claims.json | C-03 | no |
| 7 | C-08 rated Major | Minor | 03 C, 06, claims.json | C-08 | severity only |
| 8 | D-05 claim text omitted the hedge | Restored; defence added | 02, 03 D, 06, claims.json | D-05 | no (confidence Medium) |
| 9 | [8] wording in synthesis implied its abstract gave the value | Reworded | 06 | A-03 | no |

02, 04 (ref_3, ref_18), 05 and the phase files were searched after the changes. 05 cites [C-005] only for the spread and thickness variety, which the source supports. The only remaining "2-inch" wording next to [18] is the paper's own quoted sentence and the review's statement that [18] does not establish it.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-003 (the 11 K value rests on C-002 instead); C-007 (Eq. 1, E-04, checked through C-006; its validity range unchecked); C-008, C-012, C-013 (the Mortet methods, E-06 and Topic 4); C-010 (MEMS in A-04). Full text of [17] (C-004, abstract only) leaves the three boron and Tc values, their growth ratio and the flat central inch unchecked (F-01, F-04, F-05, F-06, F-08).
