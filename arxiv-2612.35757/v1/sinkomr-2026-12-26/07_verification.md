# Verification log

Done in a fresh context: yes
Web access: yes

Sources were checked against the copies saved in this run. The record lookup was run again (9 of 9 match).

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Bowden and Sinton 2007 [36] | abstract | could not open (full text) |  | stays unverified; A-02 stays Cannot Evaluate |
| C-006 | Schäffler 1997 [37] | abstract | could not open (full text) |  | stays unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-007, C-008, C-009 (7 sources). The quotations for C-001, C-002 and C-007 run across columns or lines and were matched by hand.

The correction notice on ref. [6] mentioned in `01_checklist_and_references.md` is a record note; no statement in the review rests on it, and it has no entry in the citations table.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-06, Fig. 3 counts | 26 ++, 3 −−, 11 mixed | same | ++: 1+5+8+4+8; −−: 0+0+2+0+1; mixed: 7+2+0+0+2 (B1, P1 lower right, P0, B2, P2) | yes |
| B-06 | 1.4%; 2.9%; 3.0% | 1.44%; 2.88%; 3.03% | 26/1807; 52/1807; 26/859 | yes |
| B-06, I-1, Fig. 6 | slope about 0.95/ms, about 26 real and 19 chance | slope 0.92/ms, intercept 29 (fit 24–96 ms); 45 − 20×0.92 = 27 | digitized points | yes, within ±5 |
| B-04, I-1, Fig. 7 | level 13–19 under a peak of 39 | same | read from the enlarged figure | yes |
| Summary | chance "about half" | about 40% (a third to a half) | 19/45 = 0.42; 13/39 to 19/39 = 0.33–0.49 | no, reworded |
| B-06, I-1 | net fraction "0 to 1%" | about 0.7–0.9% (±0.3%) | 26 − 0.715×(13 to 19) = 12–17; /1807 | no, corrected |
| B-06 sign estimate | about 30 random ++ | arithmetic right, premise not | 11/0.261 = 42 random pairs of 43, against an excess of 20–26 | removed as an estimate |
| B-08 | chance predicts "this many" (11) | about 5 | 0.26×19 | no, corrected |
| C-04, I-2 | 0.602; 4.8σ; 0.67; 0.69; 0.53 | same | 337/560; (337−280)/√140; 188/279; 105/152 and 77/112; 149/281 | yes |
| C-03 | unweighted means 0.844 ± 0.048, 0.557 ± 0.058 | same | six per-sensor fractions, population s.d. | yes |
| D-03 | 5.6% at 2π | 5.6% | 2 mV / (48.48×(1/26.68 + 1/12.57)) mV/rad = 0.352 rad | yes |
| C-06 | 7% to 25% | 6.8%, 24% | 22.3/329; 40×5×0.4/329 | yes |
| C-07 | 79%, 87%, about 390 | 79%, 87%, about 395 | 2136/2696; 1043/1195; five laser-on bins of the inset | yes |
| C-01, I-3, Fig. 4b | model below data at the smallest sizes | model is above the data near 0.03–0.047 e and below it at 0.047–0.075 e; over by 2–3× from 0.1 to 0.23 e | enlarged figure | no, reworded |

## 3. Quotations

All 33 claim texts were matched against `flat.txt`: 26 exact, 4 as words only (A-06, B-06, C-03, C-06; numbers checked by hand, correct), 3 not found (A-07 runs across a page break around Fig. 3; B-02 is two sentences joined by an ellipsis; D-06 has a line-break hyphen). All three are verbatim. The source-card quotation for [38] was a near paraphrase and was replaced by the abstract's words.

## 4. Consistency

No differences between blocks, synthesis table and `claims.json` after rebuilding `claims.json` from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 | App. C itself names a random-coincidence background and Fig. 7 shows a maximum at zero shift. | yes: an excess is shown, nothing is subtracted | none | — |
| B-06 | 1.4% is quoted at this sensitivity and could rise at lower temperature (Sec. III). | yes: that does not remove the chance share | none (estimate corrected) | — |
| B-09 | Independent carriers from one pulse are part of the time-shifted background, so the excess at zero has a common cause. | no | verdict lowered from Unsupported to Partially Supported; Major kept, since the reading of every pair still has to be narrowed | App. C, Fig. 7; App. B, Fig. 6: the excess holds for the pairs as a set, not for each one |
| C-01 | The sentence says only "consistent with a significant fraction", and Sec. IV states the undercount, the overcount and the jumps too large for one charge. A comparison of depths is needed to prefer a depth, which is not claimed. | partly | verdict lowered to Supported; severity Major removed; I-3 moved to the minor points | Abstract; Sec. IV, Fig. 4b: interface charges give the observed sizes, and about 40% of the normalised model lies under the data even where it overshoots |
| C-04 | 0.55 ± 0.059 is compatible with one half; the pooled top-row sites give 0.53; the wording is "suggestive". | partly | none; reply added to I-2. Major kept: the pooled counts of Fig. 3 are 4.8σ from one half, and Sec. IV's account of the dark events rests on the statement | — |
| D-05 | The claim is that one event "can" affect both dots. The timing excess cannot come from independent carriers, and one electron shifts neighbouring dots in the simulation. | no | verdict lowered to Supported; severity Major removed | App. C, Fig. 7; App. B, Fig. 6; Sec. IV, Fig. 4a: the statement is one of possibility and both lines of evidence support it |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Net same-sign fraction given as between zero and 1%, using a sign estimate that contradicts the established excess | about 0.7–0.9% | group_B, synthesis | B-06 | no |
| 2 | Chance share given as "about half" and "40–100%" | about 40% | group_B, synthesis | B-04, B-06 | no |
| 3 | Chance said to explain all 11 mixed pairs | about 5 of 11; confidence High to Medium | group_B, synthesis | B-08 | no |
| 4 | Two carriers from one pulse treated as separate from the chance background | B-09 rewritten | group_B, synthesis | B-09 | yes |
| 5 | Hedged consistency claim judged by a test it does not assert | C-01 Supported; note on Sec. V added | group_C, synthesis | C-01 | yes |
| 6 | "Can affect both dots" judged by the attribution of every pair | D-05 Supported | group_D, synthesis | D-05 | yes |
| 7 | Where the model falls below the data was misstated | reworded | group_C, synthesis | C-01 | no |
| 8 | PS dark fraction of Fig. 2b omitted | added (0.70) | group_C, synthesis | C-04 | no |
| 9 | Source-card quotation not verbatim | replaced | ref_38 | C-01 | no |

The Phase 5 line "No verdict changed" refers to Phase 5 only. No source was marked as an error.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 ([36]), the recombination depth (A-02, Cannot Evaluate); C-006 ([37]), carriers reaching the heterostructure and the dislocation network (mentioned under B-10; its verdict does not rest on it).
