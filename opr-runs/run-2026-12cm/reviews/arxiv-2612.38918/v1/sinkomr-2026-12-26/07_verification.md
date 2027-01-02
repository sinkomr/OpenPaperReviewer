# Verification log

Done in a fresh context: yes
Web access: yes (some hosts refused by the session network policy; core.ac.uk was refused in this phase and not retried)

## 1. Sources

No citation was misattributed, nonexistent or unsupported, and no source cited by the review was found unusable. Two could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-017 | Marcus 1991 (hydration free energies) | metadata | could not open | — | kept unverified; only D-09 (Cannot Evaluate) rests on it |
| C-018 | Chen, Deuterium Oxide (book) | metadata | could not open | — | kept unverified; only the record year (2022 against 2002) is reported |

Valid: C-001 to C-016 (16 sources). `verify_citations.py`: 17 records match; C-018 differs in year only, which the review already reports as a finding about the paper's reference list. Quotations of C-005 to C-009, C-012 and C-013 matched the fetched copies mechanically; those of C-001 to C-004, C-010, C-011 and C-014 to C-016 matched abstracts re-read from Europe PMC in this phase. C-007 is read as the arXiv copy and C-006 as the accepted manuscript.

Wording about two valid sources was narrower in the source than in the review (corrections 5 and 6).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03, Table 3 reproduction | e.g. H2O 299 kJ/mol | 298.9; all eight rows agree within rounding and quoted errors | ΔH(298)=ΔH−ΔCp·(Tm−298.15); ΔS=ΔH/Tm−ΔCp·ln(Tm/298.15) | yes |
| C-03 propagated errors | ±17 to ±40 kJ/mol | 16.9 to 40.4 | √(σH² + ((Tm−298)σCp)² + (ΔCp σTm)²) | yes |
| C-03, I-5 literature ΔCp, H2O ΔG | 25–38 kJ/mol | 25.0–37.9 | same relations with ΔCp 9.5 and 6.4 | yes |
| C-04, C-012 conversion | 6.4–9.5 kJ/(mol·K) | 6.44–9.50 | 1.54 and 2.27 kcal × 4.184 | yes |
| C-04 | "ten-solution values" below benchmark | eight fitted values | Table 2 has no ΔCp for the two carbonate rows | no, corrected |
| I-1, B-03 | halide differences within uncertainty | NaCl D2O +1±1.1, NaBr D2O +0.5±0.6, CaCl2 D2O −1±1.1; H2O +0.4±2, +0.4±2, −0.1±0.6 | quadrature | yes |
| I-3, E-08 | 0.1±0.6, 1.0±1.1, 13.4±0.5, 14.7±0.5 K | same | Table 2 differences in quadrature | yes |
| C-02, D-04 | isotope shifts 1.1–3 K, errors 0.4–2.2 | same | quadrature | yes |
| C-01 | ΔH/Tm = 1.391 | 1.3909 | 489.6/352 | yes |

The CD half-rise temperatures digitised from Fig. 1 were not re-read; no Critical or Major rating depends on their exact values.

## 3. Quotations

`build_claims.py` against `plain.txt`: 28 claim texts exact, 12 matching as words only, 3 not found (C-04, C-07, F-02). The three were compared by hand: each is verbatim, interrupted in the extraction by a page break or table. The 12 word-only matches involve symbols, subscripts and minus signs; those of Major or Critical claims (D-03, D-08, E-01) and A-02 were read against the text and agree. Section and page locations checked for the Critical and Major claims agree. Short quotations in the blocks ("could also contribute", "cannot be excluded", "merely guides for the eye") are verbatim.

## 4. Consistency

`claims.json` was built from the registry and blocks after the corrections. A comparison of verdict, severity and confidence for all 43 claims between the synthesis appendix and `claims.json` found no difference.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 (Critical) | All NaCl and NaBr values are nominally higher, and CD agrees for NaBr | partly | answered with evidence; rating kept | — |
| D-01 (Critical) | The D2O cation points are monotonic and collinear; the lines are only guides | no (D2O series was not addressed) | answered with evidence (adjacent differences 1±1.1 K); rating kept | — |
| D-02 (Critical) | Carbonate, the most strongly hydrated anion, lowers Tm; charge and binding are named as alternatives | yes | none | — |
| E-02 (Critical) | The abstract only says "suggesting" a relationship | yes | none: apart from the pH-confounded point there is no resolved trend | — |
| E-06 (Critical) | The same sentence admits the pH effect cannot be excluded | yes | none: the admission covers carbonate only, and no other halide or Ca shift is resolved | — |
| E-07, E-08 (Critical) | Carbonate drop is about 1 K larger in D2O | yes, in I-3 | none | — |
| D-04, D-10 (Major) | The paper states the large statistical error and asks for more data | partly | rating kept: §4 states the D2O effect without the caveat | — |
| D-03, D-05, D-06, D-07, A-04 (Major) | Offered as explanation, not measurement | yes | none | — |
| D-08, E-04 (Major) | pH caveat in §3.1 and §4 | yes | none: the abstract states ion-specific hydration as demonstrated | — |
| E-05 (Major) | ΔH and ΔS at Tm do differ between some solutions | no | answered with evidence: verdict stays Partially Supported | — |
| E-01 (Major) | Tm is higher in all five pairs | yes | none: a headline claim that stands only in narrower form is Major by rubric | — |
| C-03, C-04 (Major) | ΔG stays positive whatever ΔCp is (C-05) | yes | none: the 298 K values feed D-03 and the abstract | — |
| A-02 (Major) | The argument needs only reduced charge near the isoelectric point | no | severity lowered to Minor | §3.1, p. 5 ("reduces the net protein charge") and §4, p. 8: true for any small charge near pI, so no conclusion changes |
| A-03 (Major) | [24] shows the structure persists at pH 11; the pH effect is acknowledged | partly | verdict Unsupported → Partially Supported; severity Minor | §3.1, p. 5 and §4, p. 8 leave the pH contribution open; the consequence for carbonate is carried by D-08 (Major) |
| B-06 (Major) | The abstract claims only consistency | yes, in E-03 | severity lowered to Minor | Abstract: "consistent with stronger hydrophobic interactions"; that conclusion stands |
| C-07 (Major) | Hedged "most probably"; abstract claims only consistency | yes | severity lowered to Minor | §3.2, p. 6 and the Abstract; the Tm agreement with [4] stands |
| B-04 (Major) | NaCl stabilisation in [14] fits exclusion of chloride | no | answered in the block; rating kept (nothing measured, bromide binding reported) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-02 rated Major although no conclusion uses the value −2 | Minor | group_A, synthesis, ref_21 | A-02 | severity only |
| 2 | A-03 rated Unsupported although ref. [24] reports the fold persisting at pH 11 | Partially Supported, Minor | group_A, synthesis, ref_22, ref_24 | A-03 | yes |
| 3 | B-06, C-07 rated Major although the abstract's hedged form stands | Minor | group_B, group_C, synthesis | B-06, C-07 | severity only |
| 4 | "All ten-solution values" for ΔCp | eight fitted values | group_C | C-04 | no |
| 5 | C-013 given as finding sub-kelvin shifts and no Hofmeister order without qualification | chloride shifts (bromide not tested); iodide and perchlorate excepted; agreement only above 50 mM | group_A, group_D, synthesis, methods, ref_30 | A-04, D-07, B-03 | no |
| 6 | [14] marked "Does not support" although it reports NaCl stabilisation | Supports in part | ref_14, group_B, synthesis | B-04 | no |
| 7 | D2O cation series in Fig. 5 (collinear) not addressed; solvent abscissae called arbitrary | addressed; "unexplained" (likely OH⁻ and H⁺ values, recollection, unchecked) | group_D, synthesis | D-01 | no |
| 8 | Resolved ΔH(Tm) differences in D2O omitted | added | group_E, synthesis | E-05 | no |
| 9 | Defence points not stated for halide and isotope findings | added | synthesis, group_D | B-03, D-10 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-017 (the hydration free energies, D-09 and the x-values of Fig. 5; no Critical or Major rating depends on them) and C-018 (ref. [7], not used for any finding beyond its record year).
