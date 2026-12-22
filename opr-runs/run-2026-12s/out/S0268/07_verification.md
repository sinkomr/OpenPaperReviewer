# Verification log

Done in a fresh context: yes (a separate agent with the review files and the phase files)
Web access: yes

## 1. Sources

No source had an error or could not be opened.

Valid: C-001 to C-007 (7 sources). Record lookup: 7 of 7 match; for C-001, C-002 and C-007 the title differs only in markup and was compared by eye. Abstracts of C-001, C-002, C-003, C-006 and C-007 were re-read at OpenAlex, and the arXiv PDFs of C-004 and C-005 re-opened. The published version of [15] was not opened, as the review states. Other references of the paper, and the record lookup of [23] reported as failed, were not re-checked.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-07 | 21 curves; 2.8 and about 29 mA/mm at 10 V | 21; 2.80, 28.6 | vector paths of Fig. 3a; curve n is VG = 8 - 0.5 n | yes |
| C-07, C-03, C-05 | 29 mA/mm at +2 V, 8.8 at 0 V | 29.4, 8.7 | vector path of Fig. 3b | yes |
| C-03 | 1 mA/mm at -1.26 V; 3.4 at -0.7 V | -1.27; 3.5 | same | yes |
| C-02 | V/I 385, 327, 252; slope 152 | 387, 327, 252; 152 | top curve, 0.25, 0.5, 1 V; 3 to 5 V | yes |
| E-03 | 222 MW/cm2; 622 and 620 ohm mm | 222.2; 622; 619.7 | 6600^2/0.196; 0.196/31.5e-4; 71.6+17400x0.0315 | yes |
| E-03, E-02 | about 213; 4% | 214; 3.8% | 222/(1+1.2/31.5) | yes |
| E-04 | 409 and 395 MW/cm2 | 409, 396 | 839^2/1.72e-3; 660^2/1.10e-3 | yes |
| A-04, B-01 | 52; 14.8k ohm/sq | 51.7; 14.8k | 1/(q n mu t); 1/(q ns mu) | yes |
| B-08 | 61, 78 ohm mm | 61.4, 78.0 | 19.88+16.6x(1.5+LG) | yes |
| E-01 | 8.2; 36; 10.0; 30 | 8.20; 36.2; 9.98; 29.8 | 149x5.5 um; 545^2/RON,sp; 149x6.7 um | yes |
| D-02 | 2.34 to 2.36 MV/cm | 2.35, 2.36, 2.34 | VBR/LGD | yes |

The E-04 point coordinates were checked against a 600 dpi image of Fig. 5b, not re-extracted.

## 3. Quotations

All 37 claim texts were matched by script: 28 exact, 3 as words only (D-05, E-05, E-11), 6 not found (B-05, B-06, B-07, C-02, E-01, E-02). The six were compared by eye with the extracted text: they differ by column order, line-break hyphens and flattened subscripts only. The numbers in D-05, E-05 and E-11 agree with the paper.

## 4. Consistency

No claim differed between its block, the synthesis table and claims.json before the changes below. claims.json was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-07 | A mislabelled VG range changes no reported value: 54 mA/mm is the top measured curve, and SS and on/off come from Fig. 3b | no | severity lowered Major to Minor | Abstract, second sentence: the DC values are given with no gate bias; Sec. IV rests on breakdown and figure of merit only. C-01, C-04 and C-05 are Supported, so no conclusion has to change. The inconsistency itself is not answered and the verdict stays |
| C-02 | The fit window is drawn on Fig. 3a, and differential RON is in use for benchmarking | partly | answered with evidence (synthesis notes the drawn window); Major kept: the text gives no definition and V/I is 252 ohm mm at 1 V | - |
| E-03 | Sec. III says RON,sp uses measured RON, and the fit was to measured RON | no; the block suggested the value might come from the fit | answered; suggestion removed. Major kept: no curve, bias or definition for the device behind a headline figure | - |
| E-04 | The record is meant for multi-kV MODFETs; 222 itself is unaffected | yes (block and synthesis) | none; Major kept: the sentence states no voltage class and the paper's own Fig. 5b has two MODFET points near 400 MW/cm2 | - |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-07 rated Major although no conclusion changes under it | Severity Minor, reason added; moved from main problems to minor points; issues renumbered | group_C.md, 06_synthesis.md, claims.json | C-07 | no |
| 2 | E-03 raised a fit-derived RON without grounds against the statement in Sec. III | Sentence and alternative reworded | group_E.md, 06_synthesis.md | E-03 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none of those the review relies on. The published version of [15] (E-10, Minor) was not opened; the comparison there is with the arXiv version and says so.
