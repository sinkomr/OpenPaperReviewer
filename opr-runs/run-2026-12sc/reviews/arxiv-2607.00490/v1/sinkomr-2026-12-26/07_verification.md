# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

All 11 records match (scripts/verify_citations.py). No source is in error.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Jensen et al. 2007, cited by the paper for Eq. (2) | metadata | could not open | none | stays unverified; no finding rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-011 (10 sources). The quotations of the eight full-text sources were matched mechanically against the downloaded copies. The abstracts of C-008 and C-011 were opened again in this phase. C-007 appears only in the sources table. The abstract of C-011 does not print ε_r = 11.45, and the review says so.

## 2. Numbers

The re-implementation (run.py, run2.py, run3.py, not part of this folder) was run again. Eqs. (2), (16), (23) and the port assignment were compared with rendered pages 3 to 6: Eq. (2) has one θ = βl_c, Eq. (16) has no (ε_r - 1), Eq. (23) has no factor 2, and the port text conflicts with Eq. (2). The code's matrix order and its stub terms (Eqs. 30-31) match the printed forms once the ports are relabelled.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, A-02 | Res. 1, 2, 7 with one θ: 9.0, 15.8, 25.0 ×10³ | 9.0, 15.8, 25.0 | run2.py | yes |
| I-1, A-02 | with θ_e, θ_o: Table II within 3% | 17.0 to 192.1 ×10³; largest gap 2.9% (Res. 6) | (30.7 - 29.8)/30.7 | yes |
| A-02 | sweep 18.1-19.6 (one θ); 43.7 to 10.6 (two) | same | run2.py | yes |
| A-01 | f_r within 20 MHz (no pad), 46 MHz (pad) | 19, 46 MHz | 8.01 - 7.991; 6.206 - 6.16 | yes |
| A-03 | ε_eff 1.38, Z0e 103 Ω as printed; 5.01, 54.3 Ω corrected | same | run.py, d = 5 µm | yes |
| A-04 | 101.6 and 50.8 Ω; L = 388.8 nH/m | same | run.py | yes |
| A-05 | abs(S'21) 0.007-0.02 as printed | 0.0069-0.021 | run.py | yes |
| C-04 | Res. 7: 25%; other nine below 16% | 24.9%; largest other 15.6% | (54.1 - 43.3)/43.3 | yes |
| C-02 | 23% at l_s = 3000 µm | 23% | (11.6 - 9.4)/9.4, Fig. 7(b) | yes |
| D-05 | 14-81% | 14-81% | model over measured Q_c, Fig. 11(b) | yes |
| D-04, D-07 | 6.074, 6.116 GHz; 91 MHz low | same | 6.167/√1.031; 6.21/√1.031; 6.165 - 6.074 | yes |
| D-11 | h_s ≈ 14 µm to reach 20×10³ | between 12 µm (24.2) and 15 µm (18.4) | run3.py, Res. 6 | yes |
| B-02, B-03 | 0.70, 1.70 Ω at d = 1 µm | 0.70, 1.70 | 57.15 - 56.45; 57.15 - 55.45, Fig. 6(c) | yes |
| D-06 | 45 MHz | 45 MHz | 6.210 - 6.165 | yes |
| D-10 | 1.5% | 1.5% | 1 - 1/√1.031 | yes |
| D-12 | tilt about 310 µrad, four times [7] | about 310; 4.1 | 2.5 µm over about 8 mm along the gradient; 310/76 | yes |
| D-13 | 97, 103 MHz; 5.9, 8.1 ×10³ | same | Fig. 12(b,c) end points | yes |

## 3. Quotations

All 41 claim texts were compared with the paper. build_claims.py on plain.txt matched 29 exactly and 6 on words only, and did not find 6. The twelve unmatched or words-only texts (A-04, A-05, A-06, A-07, B-03, C-01, C-02, C-03, D-09, D-11, D-13, E-05) were all found by a letters-only comparison with pdftotext output (plain and -raw); the numbers that carry findings were checked against the text or rendered pages. None was mislocated among those checked.

## 4. Consistency

claims.json was built from the registry and blocks after the repairs; build_claims.py reports 0 problems. Synthesis Appendix A rows for D-02 and D-07 were updated to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | Typographical errors; Eqs. (17)-(18) give each mode its own ε_eff, and the results are right | yes, A-01 | kept Major: a headline claim that holds only after correction is Major under the headline rule; reply added to the block | — |
| A-02 | Eq. (2) is the textbook form cited to [17]; the computations evidently used two lengths | yes, A-02 | kept Major: it is what narrows A-01, and the text states θ = βl_c | — |
| C-04 | Nine of ten cases are below 16%; Res. 7 may be a misprint | yes, C-04 | kept Major: Fig. 7(b) also exceeds 20% | — |
| D-04 | p. 11 states that L_k is omitted and gives its size; 1.5% is still close | partly | kept Major, Medium confidence: the abstract and Sec. V do not carry the caveat; reply added | — |
| D-05 | Sec. V claims overall trends; p. 11 admits gaps above 10×10³ | yes, I-4 | kept Major: the abstract says Q_c aligns closely | — |
| D-11 | "Can be attributed" is hedged, and Res. 6 is at the widest spacing | yes, D-11 | kept Major: the paper's Fig. 12(c) does not reach the measured value | — |
| E-04 | Secs. II-D and V say "extensibility" and give the formulas | partly | kept Major: the abstract states application without the qualifier; reply added | — |
| D-02 | The sentence says the variants incorporate the parameters, not that each is varied; position is checked against HFSS | no | verdict lowered (Contradicted to Partially Supported); severity lowered (Major to Minor) | Sec. IV, p. 9 (the sentence), Sec. III-B and Fig. 7, Sec. V, p. 12 ("varying geometries"). Table II does list all four, and no conclusion says coupler position or length was tested by measurement, so each stands with a caveat |
| D-07 | "This behavior" is the downshift from simulation, which L_k does explain; p. 11 says model and simulation both need it; no conclusion ranks the model above the simulation | partly | verdict lowered (Contradicted to Partially Supported); severity lowered (Major to Minor) | p. 11 (shift applies to "either the proposed model or the simulation"); Sec. V, p. 12 (agreement with both). The weight of the omission for the abstract's claim stays in D-04 |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-02 judged Contradicted, Major, though the sentence is literally true of Table II | Partially Supported, Minor; issue moved to Section 4; issues renumbered | group_D.md, 06_synthesis.md, claims.json | D-02 | yes |
| 2 | D-07 judged Contradicted, Major, though part of the sentence holds and no conclusion rests on it | Partially Supported, Minor; kept in the D-04 issue text and Section 4 | group_D.md, 06_synthesis.md, claims.json | D-07 | yes |
| 3 | A-01 had no Blocked by line though it fails only through A-02 to A-04 | line added | group_A.md, claims.json | A-01 | no |
| 4 | Defences of A-01, D-04 and E-04 not addressed in their blocks | added | group_A.md, group_D.md, group_E.md | A-01, D-04, E-04 | no |
| 5 | C-04 summary read as if Table II stated the bound | reworded | group_C.md, 06_synthesis.md, claims.json | C-04 | no |
| 6 | Claim block titles cut off mid-sentence | replaced with short titles | group_A.md to group_E.md | all | no |
| 7 | C-007 note did not say that nothing rests on it | note added | citations.json | none | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 ([17]); only the statement that it could not be opened.
