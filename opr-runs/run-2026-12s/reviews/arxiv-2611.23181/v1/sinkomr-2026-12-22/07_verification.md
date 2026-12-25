# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Klepp and Parthé 1982 | metadata | could not open | — | stays unverified; no verdict rests on it |
| C-006 | Wang et al. 2022 | metadata | could not open | — | stays unverified; no verdict rests on it |
| C-009 | Bouvier et al. 1991 | metadata | could not open | — | stays unverified; D-09 uses only its title |
| C-007 | Pecharsky and Gschneidner 1999 | abstract | error: the review attributed to it the role of temperature spacing and protocol | unsupported | statement narrowed to what the abstract says; removed as a basis of E-07; status corrected |

Valid: C-001, C-002, C-003, C-005, C-008 (5 sources). C-001 had one added detail that the source does not state (no HoAlGe transition along b up to 70 kOe), in 04_references/ref_27.md; removed.

Records: the lookup script matched all 9 entries. C-001, C-005 and C-008 were checked against the downloaded full texts; the abstracts of C-002, C-003 and C-007 were re-fetched from OpenAlex.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-07, HoAlGe c, mean −∆SM 10–15 K | 0.6 J/kg-K | 0.63 (script), 0.64 (own extraction) | −(5.585/0.26454) ∫[M(15)−M(10)]dB / 5 K, 0–7 T, Fig. 6c vectors; Fig. 9f viewed, about 6 | yes |
| E-07, same check on a, b | 24.9, 6.6 | 24.93, 6.60 | same script | yes |
| E-02, HoAlGe a | 25.6, 24.5 | 25.61, 24.48 | scripts/mce.py rerun | yes |
| E-02, E-03, DyAlGe a | 3.2; −0.9, +0.6, +1.9, ≈0, −2.3 | 3.19; −0.85, 0.59, 1.9, 0.05, −2.28 | scripts/dy.py rerun | yes |
| C-07 | M(14 T): b 9.0, a 8.9 µB | 9.04, 8.86 | Fig. 6 vectors; Fig. 6b viewed | yes |
| D-08 | γ ≲ 0.15 J/mol-K² (Dy) | low-T CP/T about 0.1–0.2 | Fig. 7a inset viewed; γ ≤ CP/T as T→0 | yes |
| D-09 | 27 % | 26.9 % | 6.2/23.05 | yes |
| D-10 | 67 % | 67 % | 15.8/23.56; Fig. 8d viewed | yes |
| B-06 | 15.7, 13.5 K | 15.73, 13.49 | 35 or 30 × 7.08/15.75 | yes |
| C-03 | 0.056 emu/mol | 0.0559 | 0.70 × 5585 / 70000 | yes |
| D-06 | HoAlGe lower peak about 8.5 K at 2 T | about 8.1 K at 2 T, 8.4 K at 3 T | Fig. 7b viewed | no; text corrected |

## 3. Quotations

All 49 claim texts were matched against three text extractions of the paper, first with the build script and then ignoring spaces and hyphens with the parallel-bar symbols normalised. All but F-08 matched. F-08 had dropped the word "magnetic" from "the respective second magnetic transition"; corrected in the registry and block. The build script still cannot match 11 texts and matches F-08 on words only, because of symbols and line breaks; these were matched by the second method. Quotations inside the block prose were not all checked.

## 4. Consistency

claims.json was rebuilt from the registry and blocks after the corrections. The synthesis appendix was updated to match. Counts: 20 Supported, 9 Partially Supported, 11 Unsupported, 7 Contradicted, 2 Cannot Evaluate; 6 Major, 23 Minor.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-07 | At 7 T, b and c moments are well below a | no | answered with evidence: the sentence speaks of the highest applied field, 14 T along b | — |
| C-08 | a is the easy axis regardless; a saturates near 4 T, b near 11 T | partly | none: the claim rests on anisotropy of the saturation magnetization, which fails for HoAlGe b; headline claim holding in narrower form is Major | — |
| D-04 | The sharp step and peak indicate first order; [27] judges it likely | no; the block wrongly said no source spoke to it | verdict lowered in weight (Unsupported to Partially Supported), severity Major to Minor | Figs. 3a, 7a show the features; p. 10 draws the first-order conclusion for HoAlGe only, so hedging the abstract leaves every conclusion standing |
| D-08 | The lines are fits to the data shown | yes | none | — |
| D-09, D-10 | 5.7 and 11.88 are the entropies at TN1, dotted in Fig. 8, and p. 8 says full entropy need not be released near ordering | no | answered with evidence: the text presents them as the recovered entropy and compares compounds with them | — |
| E-01 | The abstract writes ∆SM unsigned: 4.75 and 23 are the largest magnitudes | partly | verdict raised to Supported (severity Major to none) | abstract; Fig. 9a,d; p. 8 gives the signed 3.5 and 23. The sign slip in the conclusion is kept as a wording point |
| E-07 | Panel f may use other isotherms; no conclusion depends on it | no | severity Major to Minor; verdict unchanged | p. 8 ("highest value … only for B ∥ a"); Fig. 6c itself still gives a sign change along c, so the stated conclusions survive a corrected panel |
| F-04 | p. 9 calls the analysis preliminary | no | severity Major to Minor | p. 9 ("A preliminary analysis … more detailed analysis are needed"); abstract and conclusion do not use the frequencies |
| F-07 | The claim is only that multiple phases exist; the 7 T range and guide lines are stated | no | verdict raised to Supported (severity Major to none) | Sec. III E, p. 9; Figs. 4a, 6a, 11. FP label and range kept as caveats |
| F-08 | The sentence concerns Fig. 11, to 7 T, and is hedged | no | severity Major to Minor; verdict stays Contradicted (Fig. 4a) | p. 3 and p. 6 already report significant hysteresis at more than one transition; the conclusion (p. 10) does not use the classification |
| F-10 | The paper says family membership and "potential platforms" | yes | none; added the calculation in [27] as further basis | — |
| B-05, E-03 (Contradicted, Minor) | Slip of wording; "twice" counts two temperature regions | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "No source opened establishes the order" for DyAlGe; [27] calls it likely first order | block, synthesis, citations | group_D, 06, citations.json, claims.json, ref_27 | D-04 | yes: Unsupported → Partially Supported; Major → Minor |
| 2 | Abstract's unsigned "∆SM" judged as if signed | rejudged | group_E, 06, claims.json | E-01 | yes: Partially Supported → Supported; Major → none |
| 3 | 7 T limit and hedge stated by the paper not credited | rejudged | group_F, 06, claims.json | F-07 | yes: Partially Supported → Supported; Major → none |
| 4 | Severity above what the rubric's tests give | lowered | group_E, group_F, 06, claims.json | E-07, F-04, F-08 | severity only: Major → Minor |
| 5 | F-08 claim text missing a word; argument used b-axis loops for an a-axis statement | text restored, basis now Fig. 4a and Secs. III B | 02, group_F, claims.json | F-08 | no |
| 6 | C-007 attribution | narrowed | 05, group_E, citations.json, 06 | E-01, E-07 | no |
| 7 | HoAlGe b statement not in [27] | removed | ref_27 | — | no |
| 8 | [27] calculation on orthorhombic band structure not used | added | group_F, 06, citations.json | F-10 | no |
| 9 | D-06 peak temperatures; authors' replies for C-07, D-09, D-10 missing; "[27] not compared" overstated; "[45] is a review" unchecked | corrected | group_C, group_D, group_E, 06 | C-07, D-06, D-09, D-10, E-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the unsupported statement.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-004 (what [10] supplies, in the reference notes), C-006 (the record of [23], listed as not opened), C-009 ([32] as a Gd-compound study, from its title, in D-09). No verdict or severity rests on them.
