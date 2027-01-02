# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source in `citations.json` was found in error or could not be opened at the level recorded.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001 to C-015 (15 sources). The record script matched all 15. Full text was rechecked for C-001 and C-004 (figures and text), C-002, C-003, C-011 and C-014 (text search); the abstracts of C-005, C-006, C-007, C-008 and C-013 were reopened through OpenAlex; for C-009, C-010, C-012 and C-015 the recorded quotation was compared with the statement it supports and not reopened. C-005: the abstract ties the specific heat to d(chi T)/dT; "the susceptibility does not diverge" is an inference from it, now worded as such.

Statements about the paper's reference list were rechecked. [12], [27], [28], [34], [35], [45], [46]: no matching record in a new Crossref and OpenAlex title search or a new web search; the cited volume and page of [27], [35] and [46] belong to other papers; the DOI printed for [12] returns no record. [7], [10], [11], [25] and [32] differ from their records as the review says ([7] also in its title). These remain "not found", not proof that no such work exists.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05 | Fig. 2(a)/2(b) about 4 | 4.2, 3.9 | 3.6/0.85; 9.0/2.3 | yes |
| B-05 | Yan: about 5 emu/g at 2 T, 15 emu/g at 6 T | 4.9, 14.8 | 0.24x20000/983 g/mol; 2.65x5585/983 | yes |
| F-05 | area of Fig. 7(a) at 4-7 T: 26, 44, 63, 85 J/kg | 26, 44, 63, 85 | sum of points read from Fig. 7(a) x 2 K | yes |
| F-05 | bound from Fig. 2(b): 6, 10, 15, 21 J/kg | 6.2, 10.1, 15.0, 20.7 | trapezoid of (upper envelope - 50 K curve) | yes |
| F-01 | MnBi4Te7 at 7 T: 32 against 39 J/kg | 32, 40 | areas of Fig. 7(d) and Fig. 2(e) | yes |
| C-04 | M = 27 emu/g; 360 T | 26.8; 3.6x10^6 Oe | 30000^0.319; 20000^1.207 x 18000^0.319 | yes |
| C-08 | M = 6.4 H^0.207; 43 emu/g at 1 T; measured at most 0.93 | 6.45; 43; 0.93 | 168/(6.9x10^6)^0.207; 9.4/70000^0.207 | yes |
| D-04 | factor 10; factor 1.7 | 9.9; 1.7 | 29.5x4.65x10^5 / 1.4x10^6; y(H/x)^0.211 against Fig. 2(e) near 12 K | yes |
| D-08 | about 7 emu/g by 0.15 T | 7.2 of about 10 | read from Fig. 2(e), 5 K | yes |
| E-01 | sigma 1.88, 1.53, 1.78, 1.90 | 1.876, 1.529, 1.784, 1.897 | quadratic in Delta sigma, d = 3, n = 1, G = 2.4375 | yes |
| F-10 | 5, 6, 7 T: +18, +9, +7 J/kg/K | +18, +13, +9 | T x step/2 K in Fig. 7(a) | no for 6 and 7 T; corrected |
| F-11 | +0.4 and -1.8 against -3.6 and +18 | +0.4, -1.7 | T x slope of Fig. 7(d) | yes |

Axis ranges of Figs. 3(c), 4(b), 6(a) and 6(b) and the signs of Figs. 7(b) and 7(e) were reread on the embedded images.

## 3. Quotations

All 50 claim texts were matched against the PDF text: 45 exact. D-03, D-07, F-05, F-08 and G-03 were checked in fragments and by eye; each is verbatim apart from page, column and symbol breaks. Quotations from sources were not all compared character by character.

## 4. Consistency

`claims.json` was rebuilt from the blocks; the bookkeeping check reports no problem. Every Critical or Major claim appears under exactly one issue heading of the synthesis. Headline severities follow the rule: C-11, D-05 and E-04 have no narrower form supported by the paper's own evidence (Critical); G-02 keeps its magnetocaloric part (Major).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-11 | Exponents agree with 3D Ising and with neutron work | yes | none | — |
| D-05 | Neutron work also reports a crossover | yes (not the paper's evidence) | none | — |
| E-04 | The two fitted sets do differ | yes | none | — |
| B-05, F-05 | Only Fig. 2(b) is wrong, so 3 J/kg/K holds | yes; the paper says the entropy is calculated from its isotherms | none | — |
| C-04 | Fig. 5(b) passes; Fig. 3(c) is an axis-label slip | yes; no single rescaling is shown and H/M exceeds all data | wording clarified on the M value | — |
| C-05 | High-field extrapolation is an effective order parameter | yes | none | — |
| C-08, D-04 | Axis slip; two branches still collapse | yes | none | — |
| D-01, D-02 | Standard two-sided method [39, 52] | yes | none | — |
| D-08 | Fig. 2(e) is a decreasing-field sweep with hysteresis | no | answered: curves start at zero moment | — |
| E-01 to E-03 | sigma below 2 means intermediate range | yes | none | — |
| F-10 | Peaks at 1-4 T are sharp and grow to 3 T | yes | kept Major: 5-7 T contradict Fig. 7(a) | — |
| F-11 | The described broad, smooth, field-dependent trend is what a correct derivative would show | no | verdict lowered to Partially Supported, severity Major to Minor | Fig. 7(d): its derivative is smooth, spread over 5-40 K and grows with field, so the text's conclusion (Sec. 3.4) survives a recomputed Fig. 7(e) |
| G-02 | Both responses differ between the compounds | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-11 judged Contradicted, Major | Partially Supported, Minor; I-4 rewritten | group_F, synthesis | F-11 | yes |
| 2 | D-06 Contradicted on an abstract alone, with the claim worded "near" | Partially Supported (Minor kept); full text noted as unopened | group_D, synthesis, ref_22 | D-06 | yes |
| 3 | F-10 derivative values at 6 and 7 T; "zero" overstated | 13 and 9 J/kg/K; range 8-18; within 0.4 of zero | group_F, synthesis | F-10 | no |
| 4 | C-04: factor of 4 in M said not to remove the M problem | M alone could be reached on the Fig. 2(a) scale; field and H/M cannot | group_C, synthesis | C-04 | no |
| 5 | A-02: [C-004] cited as agreeing with the 1.41 nm step (it reports 1.31 nm, for MnBi4Te7) | Both source values stated | group_A | A-02 | no |
| 6 | [7] said to have wrong authors only | Title also differs | synthesis | none | no |
| 7 | G-06 named [10]-[12] though [9]-[12] are cited | Corrected | group_G | G-06 | no |
| 8 | D-08 sweep-direction reply unanswered; awkward wording about the authors of [24] | Answered; reworded | group_D | D-08 | no |
| 9 | C-005 statement worded more strongly than its abstract | Reworded as inference | synthesis, citations | C-05, C-11 | no |
| 10 | Minor wording: [39], [52] scope; ref_24 claim id | Corrected | synthesis, ref_24 | none | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Several sources were read as abstracts or preprints only, as marked in `citations.json`.
