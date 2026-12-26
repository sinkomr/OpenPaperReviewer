# Verification log

Done in a fresh context: yes (a separate agent with the phase files, the review files and the paper, without the reasoning that produced them)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

No source was found in error or could not be opened among those a finding rests on. Valid: C-001 (read again in the downloaded arXiv text; the values attached to it in B-13, B-15, C-03, C-04, C-06, C-08, C-09 and D-02/D-03 were found there) (1 source).

Record only, left unverified: C-002, C-004, C-005 and C-006 to C-016. C-003 has no identifier and was not reached. C-006 to C-016 (paper references [1]-[6], [8]-[12]) were added to the table because the reference triage and synthesis report their record check. All 15 references with identifiers matched their records in this run; C-001 and C-005 returned HTTP 429 once and were confirmed on a later lookup.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-08, I-1 | sigma/Vadd about 1.6 (1.35-1.75) | 1.57 (1.35-1.75) | 35 / mean(21, 26, 20); line positions re-read from Fig. 4 and Fig. 6d | yes |
| C-09, I-1 | about 25% within +/-11 mV | 0.247 | 2*Phi(11/35) - 1 | yes |
| C-09 summary | about 1.5 spacings | 1.6 | 35/22 | no, corrected |
| C-02 | 77 diagrams, 4 blank, 81 | 77, 4, 81 | rows of Fig. 5: 5+8+10+11+10+9+8+8+7+1 | yes |
| C-03 | 69%; 78% over 486 | 69.0%; 77.6% | 377/546; 377/486 | yes |
| C-04 | about 11% | 0.108 | 0.69^6 | yes |
| C-07 | mean 19.7, sd 34.9 mV | 19.4, 35.0 mV | from the ten bar heights (sum 377), 23.6 mV bins | yes, within reading error |
| B-07 | -345, -65 mV/V | -345, -65 | (-0.67-0.02)/2; (-0.10-0.16)/4 | yes |
| B-08 | (added) medians give -830, -590 mV/V | -830, -585 | (-0.93-0.73)/2; (-0.45-0.72)/2; Fig. 2b/c re-read at 400 dpi | labels -1013, -491 are not median slopes |
| C-06 | at least 0.14 V below every position | 0.145 V | -0.105 - (-0.25) | yes |

## 3. Quotations

All 39 claim texts were compared mechanically with the paper text: 32 exact, 1 as words only (B-13), 6 not found (A-03, B-08, B-15, C-05, C-13, D-02). The seven were compared by hand with the extracted text: each is verbatim and correctly located, the mismatches coming from hyphenation at line ends and from page breaks or figure text splitting the sentence. The Sec. III temperature sentence in A-03 and the Neyens quotation in C-001 were also matched.

## 4. Consistency

Before correction the scrutiny blocks and the synthesis table agreed. `claims.json` was built from the registry and blocks after the corrections.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | The sentence is read off Fig. 2a, which plainly shows the FD-SOI arrays conducting at -1 V; the QSOI comparison rests on the raw curves. | partly | verdict lowered (Contradicted to Partially Supported), severity lowered (Major to Minor) | Fig. 2a and Sec. IV-A, p. 2-3: the negative turn-on is in the raw data, and B-01/B-02 use Fig. 2a and 2d, not the box-plot values. The Fig. 2b/c conflict remains and is reported. |
| B-08 | The FD-SOI factors are only a baseline; the paper's conclusions concern QSOI. | no | severity lowered (Major to Minor) | Abstract and Sec. V use no FD-SOI tuning factor; the explanation given for them (poor plunger control) is visible in the swing and curves of Fig. 2a, 2d. |
| C-02 | 546 is the conservative denominator; only one gate pair is mapped. | partly | severity lowered (Major to Minor); verdict kept | Sec. IV-B, p. 3-4 (377/546) and Fig. 5 right: the stated fraction uses the larger count, so a reconciliation would not lower it. The caption's "only 4 dies" does not explain 81 against 91, so the verdict stays. |
| C-03 | Success is visible diagram by diagram, and 546 counts failures. | yes, apart from the criterion | none; Blocked by C-02 removed, since the claim does not fail only because of C-02 | - |
| C-04 | A hedged prospect, followed by a statement that there is room for improvement. | no | severity lowered (Major to Minor); verdict kept | Sec. IV-B, p. 4: the paper states that the yield of fully functional devices could still be increased; abstract and Sec. V claim no array yield. |
| C-06 | The scan extends far below every position (Fig. 4; VQD from -0.25 V) and Fig. 4 shows about three spacings without a jump. | yes (C-06, I-2) | none; synthesis wording notes the margin | - |
| C-08 | The claim is hedged and is about position in volts, where 35 mV is below [7]. | yes (C-08, I-1) | none | - |
| C-09 | 35 mV is narrow against the 500 mV scan and below the values of [7] in volts. | yes (C-09, I-1) | none | - |
| D-02 | Smaller spread than the reference wafer indicates low disorder. | yes (D-02, C-08) | none | - |
| D-03 | The improvement over standard FD-SOI is large and visible. | yes (D-03) | none | - |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-03 judged Contradicted/Major although Fig. 2a supports the sentence in a narrower form | Partially Supported, Minor | group_B, 06 | B-03 | yes |
| 2 | B-08 rated Major without touching a headline or conclusion; slope mismatch not noted | Minor; median slopes added | group_B, 06 | B-08 | severity only |
| 3 | C-02 rated Major | Minor | group_C, 06 | C-02 | severity only |
| 4 | C-04 rated Major against a limitation the paper acknowledges | Minor | group_C, 06 | C-04 | severity only |
| 5 | C-03 listed as blocked by C-02 | line removed | group_C | C-03 | no |
| 6 | C-09 summary said 1.5 spacings | 1.6 | group_C | C-09 | no |
| 7 | Issue I-3 held no Major claim after items 1-2; I-2 included two claims now Minor | I-3 moved to section 4; I-2 rewritten | 06 | B-03, B-08, C-02, C-04 | no |
| 8 | Record-checked references missing from the citations table | C-006 to C-016 added | citations.json, 06 | - | no |

Final sweep: no source was marked as an error, so none remains in use. The phase files were searched for the old verdicts and values.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [14] (C-002), the paper's statement in B-06 about standard-transistor performance, which the review reports as unread; [16] (C-003), C-14 and D-04, judged Cannot Evaluate; [13] (C-004), no finding; [15] (C-005), the calibration-routine part of C-11; [1]-[6], [8]-[12] (C-006 to C-016), record match only, no finding.
