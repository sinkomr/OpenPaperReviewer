# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the method, not the reasoning that produced them)
Web access: yes (record lookups this phase; source texts were the copies saved in this run; some publisher hosts are refused by the network proxy)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Al Mohtar et al., Thin Solid Films 2017 (ref. [43]) | metadata | could not open | none | stays unverified; no verdict rests on it |
| C-009 | ASTM D7984 | none | could not open | none | added to the table; named in checklist item P-18 as unverified judgement; no verdict rests on it |
| C-010 | Corrigendum to ref. [2] | metadata | could not open | none | added to the table; background only |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). Record lookup: C-001 to C-008 match; C-010 found by DOI (C-009 has no DOI). Supporting quotations of C-001, C-002, C-005 and C-006 were checked against the saved source texts in this phase. C-003, C-004 and C-007 rest on abstracts read in Phase 4, and their recorded quotations were not re-fetched.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-10, C-02 | mean free path 67 nm (N2), 188 nm (He) | 66.5, 188 | kT/(√2πd²p), 293 K, 1 bar, d = 0.37 and 0.22 nm | yes |
| C-02 | ratios 90 and 32 | 90, 32 | 6000/67; 6000/188 | yes |
| B-10 | N2 gas term 22.8 (2.3 µm), 24.4 (6 µm) | 22.8, 24.4 | 25.5/(1 + 4·67/L) | yes |
| C-01, C-02 | He factor 0.89 (6 µm), 0.75 (2.3 µm) | 0.89, 0.75 | 1/(1 + 4·188/L) | yes |
| A-06, C-01 | pore chord 2.3 µm | 2.25 | 2·16.45·0.986/0.0144 nm | yes; 2.2 and 2.3 were both used, now 2.3 |
| C-01, I-3 | Knudsen share of He shortfall | 17 of 36 (6 µm), 37 of 36 (2.3 µm) | free 152; mean measured 116; predicted 135 and 115 | "much of" replaced by these shares |
| B-10, I-2 | N2 minus vacuum 2.5, 2, 5, 2 | 2.5, 1.9, 5.1, 2.2 | Fig. 4c bars re-read from the embedded image | yes |
| D-01 | 2.5 wt% k∥ 24.1, 26.2, 26.2, 25.8 | same | Fig. 4b re-read | yes |
| B-08 | Fig. 4d k∥ 26.2, 24.1 for 1PEG, 2PEG | same; S13 agrees with 4b | Figs. 4b, 4d, S13 re-read | yes |
| C-07 | f·k_wall 29–72 mW m⁻¹ K⁻¹ | 29–72 | 0.0144 × 2000–5000 | yes |
| B-07 | ratios 1.21, 1.05, 0.98, 1.25 | same | 26.2/21.7, 24.1/22.9, 26.2/26.8, 25.8/20.7 | yes |
| C-05 | 3.1–5.0 W m⁻¹ K⁻¹ | 3.08–4.95 | 0.11×28; 0.15×33 | yes |
| A-05 | Fig. S2 reaches about 27 nm | about 27 (low end about 6.5) | page 24 re-read | yes |

Physics of B-10. Additivity was tested, not assumed. Gas occupies about 98.5 % of the volume and the walls conduct several times to a hundredfold better than gas, so for heat crossing walls in series the walls add negligible resistance, and solid paths act in parallel. Filling the pores should therefore add close to the rarefied gas value to the vacuum value. Radiation is present in both runs and does not change the difference to first order. The finding stands: either the vacuum values are high, the N2 values low, or evacuation or gas filling was not as described. Which one cannot be told from the paper.

## 3. Quotations

All 36 claim texts were matched against `plain.txt` by `build_claims.py`: 34 exact. A-11 and D-03 were not found only because of hyphenation across lines ("d-spacing", "polymer-intercalated"); both were checked by hand and are verbatim. The paper phrases quoted in the synthesis ("comparable to or even lower", "several orders of magnitude", "plausible explanation", "causes") were checked on pp. 14–15.

## 4. Consistency

`claims.json` was built from the registry and the blocks after all corrections. The synthesis table was edited to match for C-01 and C-06, the only claims that changed.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 (Major) | p. 14 says 18 ± 2 is the vacuum value; a vacuum value is a legitimate property | yes, in part | none: the abstract and conclusion give no atmosphere | — |
| D-01 (Major) | p. 14 says "comparable to or even lower than" air for 1.5 and 2.5 wt%; three of four k⊥ N2 values at 2.5 wt% are below | no | answered with evidence in D-01 and I-1: the conclusion drops "comparable to", and the LFA values are in question | — |
| B-10 (Major) | error bars are large; gas, solid and radiation need not add in a structured foam; "only slightly lower" reports what was measured | partly | answered with evidence: bars cannot close a gap of about 18–21; additivity tested (section 2); incomplete evacuation added as an alternative | — |
| C-02 (Major) | for N2 at 6 µm the correction is only about 4 %, and pores of tens of µm give ratios of hundreds | partly | answered with evidence; verdict and severity kept, since He at 6 µm is lowered 11 % and the premise feeds the conclusion's interfacial-resistance statement (C-03) | — |
| C-01 (was Major) | the sentence is hedged ("This suggests"); He transport is reduced; a fine pore architecture hindering gas includes rarefaction | partly | severity lowered to Minor; verdict kept | Abstract, fifth sentence ("finely structured pore networks … impede heat transport through … gas phases"), and p. 14 "This suggests": the conclusion survives with rarefaction as the mechanism. The separate interfacial-resistance statement is rated under C-03 |
| C-03 (Major) | a gas–wall temperature jump is an interfacial resistance | yes, in C-03 | none: the paper offers it as additional to rarefaction, which it dismisses, and the Conclusion states it flatly | — |
| C-04 (Major) | ambient k near the gas value does show a small solid term | yes | none: no variation of wall or pore size; gas suppression not shown in both directions | — |
| C-07 (Major) | p. 14 makes the same f·k_wall argument, names tortuosity and interfaces too, and says "plausible explanation" | partly | answered with evidence in C-07 and I-4; kept, because the Conclusion says "causes" | — |
| C-10 (Major) | tortuosity and junction resistance are standard and bridges and many interfaces are visible (p. 14, Fig. 2) | yes | none: the Conclusion assigns them a role in the result with no estimate of their size | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-06 was judged Contradicted, but "walls oriented perpendicular to heat transport" holds for the walls' alignment axis, which is the sense that supports the paper's expectation | Partially Supported, Minor, Medium; block, synthesis and group count updated | group_C, 06, claims.json | C-06 | yes |
| 2 | C-01 severity higher than the rubric's test supports | Major to Minor | group_C, 06 | C-01 | no |
| 3 | C-01 said the Knudsen values "bracket most" He readings (two of four) and I-3 "covers much of the shortfall" | stated shares at 6 and 2.3 µm; N2 concession added | group_C, 06 | C-01, C-02 | no |
| 4 | Summary said the below-air values are not established because of the LFA mismatch, although the k∥ values come from MTPS | reworded to separate the two methods | 06 | B-01, D-01 | no |
| 5 | Pore chord given as both 2.2 and 2.3 µm | 2.3 µm | group_B, group_C, 06 | B-10, C-01, C-02 | no |
| 6 | The Knudsen use in [C-001] is for mesoporous walls, not macropores | wording made exact | group_C | C-01 | no |
| 7 | C-002 quotation did not show the "over 10" ratio it is cited for | replaced by the sentence that does | citations.json | B-09 | no |
| 8 | ASTM D7984 and the corrigendum to ref. [2] had no table entry; [42] not mentioned as read by abstract | added C-009, C-010; note in section 6 | citations.json, 01, 06 | none | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (ref. [43], not judged); C-009 (the ASTM benchmark in checklist item P-18, labelled unverified); C-010 (that ref. [2] has a corrigendum, record only). No verdict or severity rests on any of them.
