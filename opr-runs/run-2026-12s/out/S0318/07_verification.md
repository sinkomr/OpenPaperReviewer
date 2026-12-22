# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error. Could not open:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | [43] Jiao et al. | metadata | could not open | — | kept as unverified; F-05 stays Cannot Evaluate |
| C-008 | Blundell, textbook | none | could not open | — | kept, marked unverified in 05_methods; no verdict rests on it |
| C-009 | Rodríguez-Carvajal 1993 | metadata | could not open | — | kept, marked unverified; no verdict rests on it |
| C-010 | Mydosh, textbook | none | could not open | — | kept, marked unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources). C-001 and C-002 abstracts re-read through OpenAlex; C-003 to C-006 quotations and uses checked against the preprint texts opened in this run. Records: `verify_citations.py` matched 7 entries; the Crossref lookup for C-007 returned HTTP 429 once and matched on a retry by hand. The 166.2° angle for La2.7Pr0.3 is not quoted from C-003 by the reviewer; it was recomputed from its coordinates (below).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05 | 29, 80, 90, ~100% of Ho, Er, Tm, Yb in impurity | 28.8, 79.9, 90.5, 103% | Ln in 100 g = 30/M (M = 653.9 to 656.3); in oxide 2×wt/M(Ln2O3) (LaYbO3: wt/359.95); NiO neglected | yes |
| B-05 | paper's 23-55% reproduced | 23.1, 46.2, 49.7, 55.2% | 2n/(2n + 0.3(100 − n)), n = mol% of oxide | yes |
| A-08 | in-plane Ni-Ni 3.841 Å; 146°, 140° | 3.841; 146.4°, 140.2° | sqrt(a²+b²)/2; 2 asin(1.9204/d) | yes |
| A-08 | Tb 178-180° (O3), 163° (O4) | ~180°, 163° | same, d = 1.910 (within error of half of 3.823), 1.933 | yes |
| A-08 | Pr0.3 Ni-O 1.923, 1.933 Å; 166.2° | 1.92, 1.93-1.94; 166.2° | C-003 Extended Data Table 2 coordinates; 180 − 2 atan(0.0433×5.459/(0.0954×20.509)) | yes |
| C-08 | HE 5.6 T; slope ~0.14 (Tb) emu/mol/Oe | 5.6; 0.136 (Dy 0.20) | 3kB·13.2/(1.5·µB·7); 0.3×9×5585/111000 | yes |
| D-04 | a quarter of the Tb rise at 13 K; Dy 14% | 25%; 14% | pixel positions in Fig. 5c,d | yes |
| D-06 | dipole energy of order 0.1 K | 0.099 K | (µ0/4π)(9 µB)²/(8 Å)³/kB | yes |
| E-04 | TDW rises 3 to 20 K | 3 (Tb) to 20 K (Yb) | markers in Fig. 7c,d | yes |
| D-07 | low-field moments "about half of all Tb" | about half is the 7 T value (7.2e3/15.1e3); near 1.1 T it is far lower | Fig. 4b | no, corrected |
| B-01 (random) | χ(2 K) = 0.281 | 0.280 | 0.3×7.55²/8/(2+5.65) + 0.001 | yes |
| F-01 (random) | Gd about +29% | +29% | 0.485/0.375 | yes |
| A-09/A-10 (random) | −0.37, −0.04, −0.25%; b −0.24% | same | from Fig. 2b and Table 1 values | yes |
| G-04 (random) | ratios 1.23, 1.6, 1.48 | 1.23, 1.60, 1.48 | 13.2/10.7, 4.8/3.0, 10.5/7.08 | yes |

## 3. Quotations

All 51 claim texts matched against a non-layout text extraction: 49 exact, B-05 as words only (page number inside the sentence), B-03 not found by the program. B-05 and B-03 were checked by hand against pp. 6-7 and p. 7 and are verbatim. The Table 1 values and the E-04 markers were checked against the text and figure.

## 4. Consistency

After the changes below, `build_claims.py` rebuilt `claims.json` from the blocks with no problems, and Appendix A of the synthesis was updated to match. The Group D summary count was updated. Verdicts: 23 Supported, 15 Partially Supported, 10 Unsupported, 2 Contradicted, 1 Cannot Evaluate. Severities: 7 Major, 21 Minor.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-08 | the reference column is a literature refinement, not ours | yes (A-08 block): the comparison is what carries the claim | none; the shrinkage is stated without a hedge and an orbital interpretation rests on it (Major) | — |
| B-05 | the text already asks for caution with these samples | no | none: the caution does not give the right fraction or cover it | — |
| B-06 | Sec. 5 says "probably" for Ho to Yb | partly | none: with 80 to 100% of Er, Tm, Yb outside the lattice the hedged statement still lacks a basis (Major) | — |
| C-03 | hedged "likely"; Sec. 5 says "plausible scenario" | no | severity lowered Major to Minor | Sec. 3.3, p. 8 and Sec. 5, p. 18: the conclusion already says only "plausible"; long-range order is rated separately in D-06 |
| C-08 | a tentative, simplified model giving estimates | partly | severity lowered Major to Minor | Sec. 3.3, p. 9 and Sec. 5, p. 18 (mechanism unresolved); neither abstract nor conclusions use the values |
| C-09 | same model, same hedge | no | severity lowered Major to Minor | same passages; no conclusion uses the ratio |
| D-04 | wording is "possible AFM order"; area increases markedly | yes | none: the abstract's 13 and 11 K rest on it | — |
| D-06 | three kinds of evidence; single crystals awaited (p. 12) | yes | none: the abstract states long-range order without hedge | — |
| D-07 | only NiO detected, no oxide matches, large magnetization | partly | verdict lowered Unsupported to Partially Supported (the narrower statement about the magnetization holds); severity stays Major | Sec. 3.4, pp. 11-12; Figs. 4b,c, 5a,b: these make a trace impurity unlikely for the magnetization |
| E-04 | the anomaly survives; the text says "slightly higher" (p. 15) | yes | none: "only slightly" in the abstract does not stand for shifts up to 20 K | — |

No finding is Critical.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Severity higher than the rubric's test for a tentative model that no conclusion uses | Major to Minor; replies added; issue moved to minor points and later issues renumbered | group_C, synthesis, claims.json | C-03, C-08, C-09 | no |
| 2 | Verdict contradicted the block's own narrower statement; "low-field moments about half of all Tb" was wrong | Partially Supported; moment stated at 7 T | group_D, synthesis, claims.json | D-07 | yes |
| 3 | Blocked-by listed although B-06 does not fail because B-05 fails | line removed | group_B, claims.json | B-06 | no |
| 4 | "Below 15 to 20 K" not supported for Dy (no data 13-30 K) | onset wording corrected | group_D | D-04, D-06 | no |
| 5 | Sm preprint described as showing no magnetometry without noting that its author statement mentions susceptibility | wording made precise | group_G, ref_31, synthesis, citations.json | G-01 | no |
| 6 | C-003 quotation did not support the main use of the source | replaced with the Table 2 caption; note extended | citations.json | A-08 | no |
| 7 | Spin-glass alternative would have left the main issues with item 1 | sentence added to I-1; summary and section 8 adjusted | synthesis | D-06 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (premise of F-05, rated Cannot Evaluate; synthesis section 6); C-008, C-009, C-010 (standard-practice benchmarks in the checklist and methods). The indium remark under B-04 is recollection, marked as such. No Contradicted verdict or Major finding rests on an unverified source.
