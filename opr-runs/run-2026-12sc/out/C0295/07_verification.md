# Verification log

Done in a fresh context: yes
Web access: yes

Sources were read from the copies downloaded earlier in this run (not re-fetched in Phase 7); records were looked up with `verify_citations.py` (9 of 9 match, no notices). The code repository was not accessed.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Prêle et al. 2016 [27] | metadata | could not open | — | keep as unverified; no finding rests on it |
| C-009 | Ganon and Hoffman 1993 [36] | metadata | could not open | — | keep as unverified; no finding rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources); each recorded quotation was found in the downloaded text.

## 2. Numbers

Figs. 7, 8 and 12 were re-extracted from the PDF's vector drawings with a new script; axes were fitted to the printed tick labels and, for Figs. 7 and 8, tick marks.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Extraction, D-01 | 292 events (2023), 362 (2025) | 291, 357 | unique markers; 1 and 5 markers are drawn as separate fill and outline paths and had been counted twice | no, corrected |
| I-1, E-04, F-02, methods | 9 of 654 | 9 of 648 | 291 + 357; 9/648 = 1.4 % | no, corrected |
| D-07, I-3 | 51 (14 %) below 4.0×10^5; 66 (18 %) below 4.2×10^5; minimum 2.4×10^5 | 46 (13 %); 61 (17 %); 2.39×10^5 | 46/357, 61/357 | no, corrected; conclusion unchanged |
| D-07 | two-quantum group 9 % | 36 events, 10 % | 36/357 | sentence rewritten |
| C-05, methods | 18 % more than 0.2 quanta off | 17 % | 60/357, quantum = main-group median | no, corrected |
| D-01 | 83 % of 2023 in 3.5–5.5×10^5 | 83 % | 242/291 | yes |
| D-02 | medians 4.77, 9.51; 4.72, 9.59; ratios 1.99, 2.03 | 4.77, 9.51; 4.72, 9.51; 1.99, 2.02 | 9.51/4.72 | 2025 upper median corrected |
| D-03 | 8–9 % above nominal | 8.2 %, 9.3 % | 4.72/4.362, 4.77/4.362 | yes |
| D-05 | s.d. 2.9 and 3.9×10^4; below 4.0×10^5 5 % and 14 %; 0.55–0.85×10^6 2 % and 6 % | 2.9, 3.9; 4 %, 13 %; 2 %, 6 % | 13/291, 46/357, 7/291, 23/357 | tail shares corrected |
| D-10 | dashed lines about 0.46 and 0.49×10^6 | 0.458, 0.489 | vector positions | yes |
| E-03 totals and peak bin | 278/310, 329/312; 135/96, 98/82 | same | bar heights | yes |
| E-03 windows | 4.2–5.3×10^5: 83/76 % (2023), 69/74 % (2025); below 4.0×10^5: 6/20, 30/22 | same | bar heights | yes |
| E-03 width (new) | — | 2025 IQR 5.6 (with) against 5.3×10^4 ADU (without); 2023 3.2 against 5.1 | linear interpolation within bins, plotted range only | added |
| A-07 | 4.36×10^5 | 4.362×10^5 | 1.040 V / (20/65535 V) × 128 | yes |
| C-06 | probability 0.008, about 125 samples, 0.8 s | 0.0080, 125, 0.80 s | erf(100/(10^4·√2)); 1/p; 125/157 | yes |
| F-06 | 75 events per dataset against 29 and 26 | 75; 29.1, 25.5 | 15×5; 291/10, 357/14 | yes |
| E-05 | 9 of 9 lower; three z > 2 fall to 0.06, 0.05, 0.31 | same | Table 2 | yes |

## 3. Quotations

All 44 claim texts were matched mechanically against the paper's text: 41 exact, 3 as words only (A-09, C-07, D-06; checked by eye, verbatim), 0 not found.

## 4. Consistency

`claims.json` was built from the registry and the blocks; `build_claims.py` reports no mismatch. The synthesis table rows for D-07 and E-03 were updated with the changes below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-05 (I-1) | Clusters at multiples of a step show real jumps are picked out (Sec. 4) and Fig. 6 shows transition segments removed | yes, Topic 3 and C-05 | none; Major stands, since neither measures rejection of false detections and Sec. 5 repeats the claim | — |
| D-07 (I-3) | No second peak lies below the main one; the sentence may mean no distinct population, and part of the tail is scatter; it is a side remark | partly | reply added to the block; confidence High to Medium. Major stands: unexplained low amplitudes bear on the success of correction (F-02) | — |
| E-03 (I-2) | The 2025 peak bin, about the dashed "expected range", is higher with the tree; events outside 0.3–1.0×10^6 are not plotted, so tails of the two samples cannot be compared | partly | verdict Contradicted to Partially Supported; confidence High to Medium; Major stands | Fig. 12, right panel: 98 against 82 in the peak bin, inside the dashed lines. The narrower claim (2023, and the 2025 peak bin) holds |
| E-04 (I-2) | All nine tabulated residuals fall and Fig. 11 shows it | yes | none | — |
| F-02 (I-1) | Figs. 9–11 and Table 2 show correction; Sec. 4.1 leaves a study of residual biases to future work | yes; the abstract and Sec. 5 do not carry that caveat | none | — |
| F-03 (I-1) | Run times show scalability; examples show continuity | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Event totals double-counted some markers | 291 and 357; dependent counts and shares redone | 00, 03 (D, E, F), 05, 06 | D-01, D-05, D-07, E-04, F-02, F-06 | no |
| 2 | 2025 two-quantum median and off-grid share | 9.51×10^5, ratio 2.02; 17 % | 03 (C, D), 05 | C-05, D-02 | no |
| 3 | E-03 judged Contradicted although the 2025 peak bin supports a narrower form | Partially Supported, Medium; synthesis wording narrowed | 03 (E), 06, claims.json | E-03 | yes |
| 4 | D-07 confidence did not reflect that "substantial population" is a judgement | Medium; reply stated | 03 (D), 06 | D-07 | no |
| 5 | Figure caption said blue bars exceed red below 0.42×10^6; not true of every bar | "most blue bars below 0.41×10^6" | 06 | E-03 | no |
| 6 | A-03 and [4] omitted that [4] also quotes r < 0.036 from BK18 | stated; verdict stands, since neither cited paper is the source and a tighter bound exists | 03 (A), 04 ref_4, citations.json | A-03 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [27] (C-008; cited by the paper for operating-point theory, A-05 and A-06, which the review judges from its own loop model) and [36] (C-009; cited for constrained realizations, E-02, judged on the absence of a spectral test).
