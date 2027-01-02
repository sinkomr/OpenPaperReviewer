# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Warwaruk et al., arXiv:2511.17360 | full_text | error | unsupported | A criterion for terminal viscosity was not found in it; attribution removed from C-02, methods Topic 4 and P-14. Verdict on C-02 rests on Fig. 4a and SF7. |
| C-004 | Pincus et al., arXiv:2607.10376 | full_text | error | other | Recorded quotation did not support the statement; replaced with one that does. |
| C-006 | Palangetic et al. 2014 | metadata | could not open | — | Stays unverified; no finding rests on it. |
| C-007 | Bazilevsky et al. 2011 | none | could not open | — | Stays unverified; F-04 stays Cannot Evaluate. |
| C-008 | Tirtaatmadja et al. 2006 | metadata | could not open | — | Stays unverified; no finding rests on it. |
| C-009 | Stelter et al. 2000 | none | could not open | — | Added: it was named in C-07 without a table entry. Not looked up; no finding rests on it. |

Valid: C-001, C-002 (2 sources). Records of C-001 to C-004, C-006 and C-008 matched by identifier lookup (`verify_citations.py`). Copies of the four preprints already downloaded in this run were searched for the quotations and for the statements attached to them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-06, I-1: neat λE at 175 ppm (Fig. 6b) | about 16 ms | 16-20 ms | log-log between 105 ppm (14) and 262 ppm (17.5) gives 16; cu^0.64 from 105 ppm gives 20 | yes, at the low end |
| E-06, I-1: gap at 175 ppm | about 4 times | 4.3-5.4 | 16/3.7; 20/3.7 | yes |
| E-06, I-1: c* blends over neat at equal cu | 1.3-1.4 | 1.1-1.4 | 8.0/5.9 (35 ppm); 13/11 (70); 21/16 (175); 25/17.5 (262); 30/27 (350) | no; corrected |
| I-1: 53 ppm neat (SF4) | about 60 ms | about 60 ms; λE about 10 ms | ln(0.13/0.019) = 1.9 over 0.06 s; 0.06/(3×1.9) | yes |
| E-03 | 9 and 30 | 9.0 and 30 | 3.7/0.41; 30/1.0 | yes |
| D-05 | 5.5 and 1.6 times | 5.3 and 2.1 | 24/4.5; 5.4/2.6 | no; corrected |
| B-03 | 5-8 and 1.4-2.5 times | 4.9 (7%), 8 (10%); 1.6 (5%), 2.4 (10%) | Tables 2, 3 | wording corrected |
| E-04 | 0.59, 0.64, 0.64 | 0.59, 0.64, 0.64 | log-log refits | yes |
| C-07 | 1.15, 0.94 | 1.15, 0.94 | log-log refits | yes |
| C-05 | 3500, 2×10^4 | 3550, 2.07×10^4 | 2×0.74×2400; 2×0.74×14000 | yes |

Fig. 6b and SF4 were rendered at 300 dpi and read again. Both support the gap: neat diamonds lie on the c* trend, and the 0.5c* 175 ppm trace in Fig. 3 (about 0.03 s) is consistent with 3.7 ms, against about 0.06 s for neat 53 ppm in SF4. New: the SF4 inset puts its two lowest points at c/c* = 0.3 and 0.5, while the legend gives 53 and 106 ppm. Under either reading neat solutions at or below 175 ppm have λE well above 3.7 ms. The paper says the neat solutions follow the same trend (Sec. III, p. 11) and offers no reason why they differ from the 0.5c* series.

## 3. Quotations

Claim texts compared mechanically with `build_claims.py`. Not matched there: C-05, C-06, C-07, C-08, D-02, D-06, E-04, E-07, F-03, G-01, G-02; C-04 matched only ignoring symbols. None of the unmatched is Major. C-06, D-02, E-04, E-07, F-03, G-01 and G-02 matched on letters only against a column-wise extraction. C-04, C-05, C-07, C-08 and D-06 contain symbols and were checked by eye on pp. 7-9: verbatim.

## 4. Consistency

After rebuilding `claims.json`, no difference in verdict, severity or confidence between blocks, synthesis table and `claims.json` was found by the scripts.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-08 | Zimm estimates put the shear data at Wi < 1, so no elasticity is expected there | partly (A-09) | none; Major follows from the headline rule, and is borderline | — |
| B-03 | c* series: 7% dominates; text says 0.5c* responds more strongly above 10% | yes | none: the abstract does not carry that limit | — |
| C-04 | "Weighted most heavily by the LEu fraction": the weights are intended; no result uses the sum | no | severity lowered | Sec. III, pp. 7-8: the wording, and the only numerical use is on neat stocks (weight 1); measured λE and ηE in Tables 2, 3 do not use the formula |
| D-03 | εc falls with ru; Dinic and Sharma are cited for the assignment | no | answered with evidence | — |
| D-04 | Offered as a reading, hedged; conclusions do not use it | no | severity lowered | Sec. III, p. 9 ("can be understood as") and Sec. IV, p. 12, which states D-02 and D-03 only; measured ratios in Fig. 5d stand |
| E-03 | Ratios are exactly those of Tables 2, 3 | yes | none | — |
| E-05 | Cited HEC-PEO comparison shows extensibility matters | no | answered with evidence | — |
| E-06 | Neat solutions follow the same trend; blends at matched cu isolate short chains | partly | answered with evidence | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | c* blends "1.3-1.4 times" above neat | 1.1-1.4 | group_E, synthesis | E-06 | no |
| 2 | SF4 label disagreement not noted; authors' reply not addressed | added | group_E, synthesis | E-06 | no |
| 3 | Attribution to C-003 not found in the source | removed | group_C, 05, 01, citations | C-02 | no |
| 4 | C-004 quotation did not support the statement | replaced | citations, ref_109 | E-05 | no |
| 5 | C-03 Contradicted although the c* half holds | Partially Supported | group_C, synthesis | C-03 | yes |
| 6 | C-04 severity | Major to Minor | group_C, synthesis | C-04 | severity only |
| 7 | D-04 severity | Major to Minor | group_D, synthesis | D-04 | severity only |
| 8 | D-05 and B-03 factors | recomputed | group_D, group_B, synthesis | D-05, B-03 | no |
| 9 | Stelter et al. missing from citations table | added as unverified | citations, synthesis | C-07 | no |
| 10 | Replies to D-03 and E-05 not addressed; I-5 did not note the suspect series | added | group_D, group_E, synthesis | D-03, E-05, B-03 | no |

Final sweep: after corrections, a search of the phase files found no remaining use of C-003 for the removed statement.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (the parent expression in C-04; the finding does not rest on it), C-007 (F-04, Cannot Evaluate), C-008 (none), C-009 (none).
