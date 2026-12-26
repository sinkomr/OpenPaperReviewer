# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Zhao et al., IVNC 2018 | abstract | could not open (values not in abstract) | — | stays unverified; A-05 remains Cannot Evaluate |
| C-008 | Livengood et al., 2009 | metadata | could not open | — | stays unverified; marked so in 05_methods; no verdict rests on it |
| C-009 | Utsumi, 1991 | metadata | could not open | — | stays unverified; A-04 rests on arithmetic on the printed formula |
| C-010 | Shepherd and Peria, 1973 | metadata | could not open | — | stays unverified; B-09 rests on [10] |
| C-011 | Gomer, 1993 (book) | none | could not open | — | stays unverified; B-06 rests on arithmetic |

Valid: C-001, C-002, C-003, C-004, C-006, C-007 (6 sources). The record lookup gave 10 matches; C-011 has no identifier. For the sources behind Major or Contradicted findings: the abstracts of C-001 and C-004 were fetched again and the recorded quotations are verbatim; the validation passage of C-002 (current against field, factor of two over four orders, quantitative comparison not yet possible) and the 1.0 / 4.5 µA passage of C-006 were re-read in the copies saved during this run; the abstracts of C-003 and C-007 were fetched and contain their quotations. No 50 µA value appears in the abstract of C-004.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02 maximum ratios | 16, 3.0, 3.2 | 16.3, 2.99, 3.24 | marker coordinates, I = (I/V²)·V²: 9.82/0.603, 0.901/0.301, 3.35/1.03 µA; checked by eye against a 300 dpi render | yes |
| D-02 means | 7.5, geometric 5.4 | 7.5, 5.4 | (16.3+2.99+3.24)/3; cube root of the product | yes |
| D-03 common-voltage ratios | 0.32, 4.3, 0.43 | 0.32, 4.26, 0.43 | at 450, 595, 400 V | yes |
| D-03 last points | 16, 5.6, 3.7 | 16.3, 5.59, 3.66 | last marker of each curve | yes |
| Synthesis, F-01 gap to failure currents | 100 to 1000 (10² to 10³) times | about 19 to 1700 | 190/9.82 = 19; 1560/0.901 = 1730; Si 51 to 550 | no, corrected |
| B-10 / synthesis measured maxima | 0.3–1.0 and 0.9–9.8 µA | same | as above | yes |
| E-03 Fig. 2 temperatures | 295 K at 1 µA; 506 K at 166 µA | same within reading error | Fig. 2 at 300 dpi | yes |
| B-06 | 930 K, not 901 K | 930 | 0.3 × 3100 | yes |
| A-04 | 4.83; 2.20 | 4.83; 2.20 | (3100×3.95)/(1690×1.5); square root | yes (the page render confirms the root covers only the 2) |
| C-02 | 67.5 ± 6.1 nm; 15.67 ± 0.29 µm; 6.29 ± 1.0° | same | population SD of the six group means | yes |
| D-08 | about 2.2 (He); 2.5–3.6 (Ga) | 2.16; 2.51–3.60 | 200 V windows | yes |
| C-06 | ball about 20 µm | about 19–20 µm | against the Fig. 3b scale bar | yes |

## 3. Quotations

All 39 claim texts were matched against paper_raw.txt: 36 exact. A-05, C-02 and D-09 were not matched (symbols and line breaks); none is Critical or Major, and each was compared by eye with the paper's text and is verbatim. The phrases quoted from p. 4, p. 8 and p. 9 in the changed blocks were checked by eye.

## 4. Consistency

No verdict, severity or confidence differed between the draft's blocks, synthesis table and `claims.json`. After the changes below, `claims.json` was rebuilt from the registry and the blocks, and Appendix A was updated to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-01 (with B-10) | The claim concerns the ratio, not absolute currents, and the mean measured ratio (7.5, or 5.4 geometric) lies in 3.8–9.4; absolute temperatures are declared unreliable (p. 4) | partly | answered with evidence: all three group ratios lie outside the window, its lower anchor is inapplicable; qualitative agreement is a different claim. Critical kept | — |
| D-02 | Fig. 4 shows averages; per-emitter ratios may differ; every group gains several-fold and the mean is about 7 | partly | verdict lowered (Contradicted to Partially Supported), severity lowered (Critical to Major), confidence High to Medium | Fig. 4 (p. 7): each group's maximum ratio is about 3 or more and their mean is 7.5, so a several-fold gain with mean about 7 survives; the range 4–10 does not |
| E-03 | The sentence says "suggests"; the simulated temperatures are not trustworthy, so they cannot refute it; the interpretation is stated as unproven | no | verdict lowered (Contradicted to Partially Supported), severity lowered (Critical to Major) | p. 4 (temperatures "cannot be trusted quantitatively"; Si emitters fail for reasons additional to bulk heating) and p. 9 ("suggestive rather than proven"); Fig. 5d shows a collapse consistent with melting, so the claim survives as a hypothesis |
| E-04 | The paper presents it as a suggestion, calls the mechanism unproven and proposes the UHV test | partly | severity lowered (Major to Minor); verdict Unsupported kept | p. 9 ("suggestive rather than proven"), p. 8 ("If our interpretation is correct") and p. 10 (item 1): a limitation the paper states |
| D-03 | "Common measurement range" may mean something else | yes, extended with the last-point reading (16, 5.6, 3.7) | Major kept; confidence High to Medium (per-emitter data and averaging rule not shown) | — |
| D-01 | The authors observed every emitter individually | yes: only averages are shown | none | — |
| B-04 | p. 4 already calls criterion 1 a conservative lower bound | yes: the anchor is some 50 times the current these pillars reached | none | — |
| B-08 | The spread states which limit binds | yes: two assumed thresholds, breakdown not modelled | none | — |
| D-05 | A cleaning test gave a factor of about 3 | yes (D-06): no data, material or direction given | none | — |
| E-02 | The paper calls the difference consistent and typical over the set | yes: no counts, one example each | answered with evidence (anode observation); Major kept | — |
| F-02 | The geometry-matched experiment and 3D model do fill the two gaps | yes: validation missing | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-11 was judged Contradicted, but the sentence is comparative: Ga and Ne do not saturate as acutely as He, which the Fig. 4 caption and the marker data support | Supported, no severity, Medium | group_D, 05_methods (P-6), 06 | D-11 | yes |
| 2 | B-07 was judged Contradicted although the comparison it states is true and only the quoted 2.72 is wrong | Partially Supported, Minor | group_B, 06 | B-07 | yes |
| 3 | D-02 re-rated in the defence pass | see section 5 | group_D, 06 | D-02 | yes |
| 4 | E-03 rested on a model output the paper says is not quantitative | see section 5 | group_E, 06 | E-03 | yes |
| 5 | E-04 is a stated limitation | Minor | group_E, 06 | E-04 | no (severity only) |
| 6 | "100 to 1000 times" (and "50–1000") below simulated failure currents | about 20 to 1700 times | 00_extraction, group_F, 06 | F-01 | no |
| 7 | The anode observation was vaguely worded; crops show 5c has the same anode as 5b and 5d, not 5a, so the paper's 5a/5c comparison does not show anode damage | stated in E-01, E-02, methods and synthesis | group_E, 05_methods, 06 | E-01, E-02 | no |
| 8 | An unread source was cited as standard practice without a mark | marked unverified | 05_methods | C-05 | no |
| 9 | Synthesis issues regrouped to match the new severities; garbled sentence on the arXiv listing wording; B-09 added to the minor list | rewritten | 06 | — | no |

No source was found in error. Final sweep: a search of the phase files found no source marked as an error in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (the 6 µA value in A-05), C-008 (the existence of a helium-ion damage study, C-05 and checklist P-10), C-009 (the form of Utsumi's expression in the original, A-04), C-010 (the Ge measurements, B-09), C-011 (Gomer's rule, B-06). No Critical finding and no Contradicted verdict rests on any of them.
