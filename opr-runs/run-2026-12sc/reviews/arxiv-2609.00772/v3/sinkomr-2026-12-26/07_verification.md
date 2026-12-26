# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source ended as error or could not open.

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources).

- The record lookup reported one mismatch: C-002, year 2009 on arXiv against 2010 in the reference. The published article is Supercond. Sci. Technol. 23, 065004 (2010), per its Crossref record and reference [3] of C-001; the year is right. Venue and volume were added.
- C-001 (full text, preprint): the statements on margin conditions, one quantum per pulse, three-dimensional addressing and the citation of Johnson et al. were found in the text.
- C-003 (abstract): the recorded quotation concerned error rates only; replaced by one on kinetic-inductive storage.
- C-004 (abstract, re-read from OpenAlex): reports thermal-noise-limited and extrinsic-noise-limited escape.
- C-005 (full text, preprint): the coherence statement is in the abstract.
- C-006 was unverified before this phase; opened at BIPM and confirmed (0.1 and 7.1.4).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04, E-04, I-1 | htron step 36.0 mΦ0 | 35.9 | dip rows in Fig. 9b: 64.3 px mean in the enlarged crop, 1.79 px per mΦ0 | yes |
| D-02, D-05 | 6.95 µA per step | 6.95 | 99 px at 14.25 px per µA | yes |
| D-04 | 42%, 30%, 18% low | 42.4, 29.9, 17.8 | 36/62.5, 43.8/62.5, 36/43.8 | yes |
| E-04 | 43.8 step: 7 mΦ0 further apart, 42 over six | 7.8 and 47 | 43.8 − 36.0 = 7.8; × 6 | no; corrected |
| E-01 | 11.0, 7.6, 29.9% low | same | 4.63/5.2, 20.8/22.5, 43.8/62.5 | yes |
| E-02, I-1 | 3.8 mΦ0 (4.2, 3.4 for 10.1, 10.3 GHz) | 3.76, 4.28, 3.40 | Φ = arccos((f/f_max)²)/π at 9.557 and 9.850 GHz, over 11 steps | yes |
| I-4, D-05 | 14 quanta; 0.70 mA for 100 | 14.4; 0.695 | 100/6.95; 100 × 6.95 µA | yes |
| D-06 | SJJ 37 or 45 quanta per polarity | 37, 45 | 0.17/0.0046; 0.17/0.0038 | yes |
| A-05 | NΦ0/Ic in henries | H | Wb/A; expression re-read on a 200 dpi rendering of p.4 | yes |
| F-07 | lines = 2√devices | same | 2N lines, N² devices | yes |
| B-12 | 24 K per µA | 23.8 | Φ0·1 µA/(2πk_B) | yes |
| B-04 | 0.73 Φ0 return excursion | 0.73 | 0.55 − (−0.18) | yes |

Fig. 9b and Fig. 5b were looked at again; the 36 mΦ0 step and the absence of a 0.4 Φ0 feature at 0 mA hold.

## 3. Quotations

All 52 claim texts were matched against `paper_plain.txt`: 47 exact; E-02, E-03 and E-04 (table rows) matched as words only; A-05 and B-09 not matched. The five were checked by hand against the layout text and are verbatim. The paper quotations in the Major findings (A-03, F-05, the Table 1 caption, D-04) were checked by hand against the same text.

## 4. Consistency

No claim differed between its scrutiny block, the synthesis table and `claims.json` before this phase. After the three confidence changes `claims.json` was rebuilt and compared again.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | A persistent current in a closed loop lasts, so all designs hold for hours | partly | answered with evidence; confidence High to Medium; Major kept | — (p.9 scopes the demonstration to the SJJ cell, but p.12 extends it to all) |
| D-04 | 43.8 is within the stated 30% goal and kinetic inductance explains the miss | yes (Fig. 9b reads 36, 42% low) | none | — |
| E-01 | The caption's figures are approximate and come from the table's own data | yes (htron figure data) | none | — |
| E-04 | The table may come from another device or calibration | yes (neither is stated) | none | — |
| D-05 | A junction-free loop is limited only by the trace | yes (no trace Ic or saturation sweep) | none | — |
| D-06 | More capacity follows from the design, by p.11 | yes | confidence High to Medium; Major kept | — |
| F-04 | Abstract says "proposed"; "pave the path" claims no working array | no | answered with evidence; confidence High to Medium; Major kept | — (no passage states that selection is untested) |
| F-05 | The grid is labelled proposed (Fig. 2 caption, abstract, p.12) | yes | none: p.3 also says cells were laid out in a grid and "can" be controlled | — |
| F-09 | "Suitable candidates" is hedged and 20 h was shown | yes (two cell types were not timed) | none | — |

No severity was changed. On a fresh reading of the rubric's tests each Major finding requires a conclusion to be narrowed or given evidence it lacks.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-04 gave 7 and 42 mΦ0 for differences that are 7.8 and 47 | numbers corrected | group_E | E-04 | no |
| 2 | A washboard barrier value was stated from memory without saying so | marked as recollection | group_A | A-05 | no |
| 3 | Topic 2 attributed "model omissions" to the JCGM guide | attribution narrowed; the rest marked as judgement | 05_methods | — | no |
| 4 | C-006 cited but not opened | opened and confirmed; verification now all | citations.json, synthesis, run.json | — | no |
| 5 | C-002 reference lacked venue and volume; C-003 quotation did not match its use | completed and replaced | citations.json | A-03, D-05 | no |
| 6 | The persistent-current reply to A-03 was not addressed | answered; confidence Medium | group_A, synthesis, claims.json | A-03 | no (confidence only) |
| 7 | Reply to F-04 not addressed; array evidence in C-003 unused | answered, C-003 added; confidence Medium | group_F, synthesis, citations.json, ref_12, claims.json | F-04 | no (confidence only) |
| 8 | D-06 confidence High for a judgement experts might weigh differently | Medium | group_D, synthesis, claims.json | D-06 | no (confidence only) |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. "[Tinkham]", the paper's own unlisted reference, was not checked; no finding rests on it. Published versions of C-001, C-002 and C-005 were not opened, and C-003 and C-004 were read as abstracts.
