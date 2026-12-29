# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

No source was found in error. All eight records match on the record lookup (C-007 and C-009 titles compared by hand). C-001, on which Major findings draw, was opened again (OpenAlex abstract) and its quotation is there; the abstracts of C-002, C-004, C-005 and C-006 were also reopened. C-005 does not give the delay dependence, as already recorded.

Valid: C-001, C-002, C-004, C-006 (4 sources, abstracts). Unverified, as before: C-003, C-005, C-007, C-009.

## 2. Numbers

Plot points were re-extracted from the vector figures with axes set from the tick marks, without the reviewer's scripts. Half window is half of the first-point MW, interpolating between states.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-2 (old), E-10, methods | Fig. S3a bipolar = Fig. S5a 500 ns | same | all 71 S3a points of each state match, within 0.002 V and 0.015 decade | yes |
| D-02 | Fig. 7a = Fig. 10 bulk, not Fig. 3 | same up to 8x10^3 | 37 of 41 LVT points within 0.02 V; the rest lie beyond the Fig. 10 trace; Fig. 3a at 10^4 is about 0.4 and 1.75 V against 1.60 and 1.96 V | yes, range added |
| Methods Topic 2 | Fig. 8 1 us = Fig. 10 TW = Fig. S5 50 ns | same | 169 of 169 Fig. 8 points match Fig. 10; 167 match Fig. S5; Fig. 10 runs on to 2x10^9 | yes |
| C-02, E-01, Fig. 5a | 3x10^8 and 2x10^2 | 1-3x10^8 and 2x10^2 | bipolar first dips below 0.77 V at 7x10^7, stays below from 1-3x10^8 | range corrected |
| C-01, C-02, E-10, Fig. S3a | 2x10^6 and 9x10^2 | 2x10^6 and 6x10^2 | unipolar MW 0.65 V at 6.4x10^2 against half of 1.33 V | 9x10^2 corrected |
| E-02 | 7x10^4, 2x10^8, 10^3.5 | 7.1x10^4, 2.1x10^8 | ratio 2.9x10^3 = 10^3.47 | yes |
| E-06, E-07, I-3 | Fig. 9: 3x10^3 and 3x10^4 | 3x10^3, 3x10^4 | ratio 10; the lower amplitude is shorter | yes |
| E-07 | Figs. 5 and 9 differ by 10^5 | 3x10^4 to 10^5 | (1-3x10^8)/(3x10^3) | corrected to 4-5 orders |
| E-09 | 3x10^8 (50 ns) | 2x10^8 | same run as Fig. 8 1 us | corrected |
| F-01 | bulk 5x10^3, TW above 10^6 | 7-8x10^3, 2x10^8 | bulk MW 0.70 V at 7x10^3, 0.37 V at 8x10^3, half 0.68 V | corrected |
| E-03 | about 9 readings per decade | 8.7-9.4 | 20 readings per 2.13-2.31 decades | yes |
| C-05 | HVT 1.5-0.8, 1.65-0.97, 1.13-0.5 V | 1.49-0.80, 1.64-0.96, 1.13-0.49 V | point values | yes |
| C-08 | first HVT 1.26 and 0.80 V; LVT 1.0 and 1.65 V near 3x10^4 | same | read on the Fig. S4 render | yes |

## 3. Quotations

All 34 claim texts were matched mechanically: 31 exact. B-02 and C-04 match on words only (a page break or symbols) and E-06 was not matched because "cycling-pulse" breaks across lines; C-04 and E-06 were checked by hand and are verbatim. B-02 is a Supported claim and was not hand-checked beyond the word match. One quotation in the synthesis was not verbatim ("symmetric convergence" for "symmetric HVT and LVT convergence") and was corrected.

## 4. Consistency

No difference in verdict, severity or confidence between blocks, synthesis table and `claims.json` before or after the changes. Appendix B of the synthesis printed "et al. et al."; corrected.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 | The read dependence is shown over orders of magnitude; that is the point | yes (narrower form stated) | none | — |
| C-03, E-04 | Delay dependence and prior work support incomplete relaxation | yes, as support, not as test | none | — |
| C-04 | Fig. S4 shows order does not matter under its conditions | yes: two bipolar orders, no unipolar run | none | — |
| C-05 | The paper says the read restores switching only partially | no | severity lowered Major to Minor | Sec. S6, p.31: "partially restoring switching"; the bipolar/unipolar contrast and the mechanism stand with partial restoration |
| C-06 | SS changes little and prior work shows restoration | yes | none | — |
| E-02 | 3.5 orders is "approximately four"; same device keeps variation out | yes (one device, order unstated) | none | — |
| E-03 | The trend matches the Fig. 6 picture and SS also differs with delay | partly; SS belongs to E-04 | none: the "further evidence" itself does not discriminate | — |
| E-05, F-04 | Table 1 gives concrete checks | yes | none (headline rule) | — |
| E-07 | Fig. 5 at -3.5 V lasts to 10^8; -3.5 V shows no SS damage | yes; added that -3.5 V also closes fully earlier | answered with evidence | — |
| E-10 | A supplementary explanation; no conclusion depends on it | no | severity lowered Major to Minor | end of Sec. 2.3, p.16: Sec. S6 is used only as "a further example of the importance of cycling pulse timing and voltage", which E-09 supports without the mechanism |
| F-01 | The paper says "probably" | yes: figure label, caption and p.19 drop the hedge | none | — |
| F-02 | The diagnostic is "rapid" closure; Fig. 4c is slow | no | answered in part: block and I-1 amended; severity kept because no rate, passing control or recovery test is given | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-05 rated Major | Minor, with defence; moved to section 4 | group_C, synthesis, claims.json | C-05 | no |
| 2 | E-10 rated Major | Minor, with defence; old issue I-2 moved to section 4, issues renumbered I-1 to I-4 | group_E, synthesis, claims.json | E-10 | no |
| 3 | S3a unipolar half window 9x10^2 | 6x10^2 | group_C, group_E | C-01, C-02, E-10 | no |
| 4 | Fig. 5a bipolar stated as 3x10^8 | 1-3x10^8; Figs. 5/9 gap 4-5 orders | group_C, group_E, synthesis | C-02, E-01, E-07 | no |
| 5 | Fig. S5a 50 ns 3x10^8 | 2x10^8 | group_E | E-09 | no |
| 6 | Bulk and TW half windows | 7-8x10^3 and 2x10^8 | group_F | F-01 | no |
| 7 | Fig. 7a match stated without range | range and continuation added | group_D, synthesis | D-02 | no |
| 8 | Fig. 4c objection ignored "rapid" | qualified | group_F, synthesis | F-02 | no |
| 9 | Paraphrase in quotation marks; "et al. et al."; body-contact wording for C-001 | fixed | synthesis | E-08, F-01 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-003 and C-007 (whether absent SS change implies recoverability, A-03); C-005 (the opposite delay dependence, reported in E-02 as the paper's own account); C-009 (the paper's prior conference report, E-04, record only). No Critical or Major severity and no Contradicted verdict rests on any of them.
