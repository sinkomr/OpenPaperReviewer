# Verification log

Done in a fresh context: yes
Web access: yes (OpenAlex and Crossref APIs and the record script only; publisher and repository hosts are blocked)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Izawa et al. 2019 [30] | metadata | could not open | — | stays unverified; G-05 remains Cannot Evaluate |
| C-007 | Moriyama et al. 2024 [31] | metadata | could not open | — | stays unverified; D-03 only |
| C-008 | San Marchi 2005 [38] | none | could not open | — | stays unverified; A-03, D-02 rest on consistency |
| C-011 | EN 10088-2 | none | could not open | — | stays marked as not opened; no verdict rests on it alone |
| C-013 | Zhang et al. 2008 [29] | metadata | could not open | — | stays unverified |
| C-014 to C-021 | [26], [60], [64], [77], [58], [68], [65], [54] | metadata | could not open | — | added to the table (they were mentioned but not listed); no verdict rests on them |

Valid: C-001, C-002, C-003, C-004, C-005, C-009, C-010, C-012 (8 sources). All 19 records with a DOI match (`verify_citations.py`); C-008 and C-011 have no identifier. C-001 was checked against the full text of the preprint (Ni 8.74 and about 12 wt%, reduction of area 73.5 to 58.2 %, martensite below 1.3 % at room temperature). The quotation for C-012 was replaced with one that shows the material studied. C-002, C-003, C-009 and C-010 were checked against the recorded quotations; the abstracts for C-004, C-005 and C-012 were fetched again.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-01, A-01 | Md30 −47.4 and −103.7 °C | −47.45, −103.73 | Eq. 1 with Table 1 | yes |
| Synthesis 3.2, I-2 | −64, −78, −93, −122 °C | −63.9, −78.4, −92.9, −121.9 | −47.45 − 29×(Ni−9.43) | yes |
| 05_methods, Topic 2 | "1 wt% difference" gives contrast about 11 °C | 1 wt% gives about 27 °C; 11 °C needs 11.0 wt% (+1.57) | same | no, corrected |
| B-02 | HEI 9.7 and 2.2 % | 9.70, 2.22 | (ε0−εH)/ε0 | yes |
| B-02, synthesis 4 | shell 440–600 MPa stronger | 442, 591 | shell 6.2 % of 5×1.5 mm; 27.3 and 36.5 MPa divided by 0.062 | yes |
| F-05 | about 80 extra points | 79 | 4.9/0.062 | yes |
| D-01, synthesis 4 | about 500 and 1100 wppm | 517, 1136 | content / shell volume fraction 0.060 (erfc, 14×4×0.85 mm) | yes |
| E-02 | p about 0.01, 0.002 | 0.012, 0.0024 | Welch, n = 3 | yes |
| G-08 | −689 USD/t | −689 | 16 + 244 − 167 − 783 | yes |
| C-03, C-05 | 17 MPa; 123 and 133 MPa | 17.3; 123, 133 | Eqs. 3, 5, 6 | yes |
| E-06 | void about 110 µm (±20) below top of field | about 105–135 µm (its centre about 120) | 50 µm scale bar on the enlarged panel | yes |

## 3. Quotations

All 43 registry claim texts were matched against `plain.txt` by `build_claims.py`: 40 exact, A-03 as words only (the square root is lost in extraction), E-06 and G-06 not found because the sentences break across columns or pages; both were checked by hand in the text and are verbatim. The quoted phrases in the Major findings ("remain unclear", "so the fractography alone does not single out one mechanism", "may also contribute") are in the paper where stated.

## 4. Consistency

`claims.json` was built from the registry and the blocks. No difference in verdict, severity or confidence was found between the blocks and the synthesis table before corrections; F-06 confidence was then changed in both. E-03, E-06 and E-07 were compound sentences whose verdicts covered one clause only; their registry texts were narrowed to that clause.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 (Major) | Same producer, EN 1.4404, composition measured | partly | answered; verdict and severity kept | — |
| E-03 (Major) | §3.3 already says "in this field" and "could be related" | yes: the abstract drops the hedge | none | — |
| E-06 (Major) | §3.4: edge cracks trigger a shear band in which voids form, so deep voids are expected | no | answered in the block and synthesis: such voids would not be a sign of enhanced plasticity | — |
| E-07 (Major) | §3.4 also argues from brittle α′ fracture and allows plasticity | partly | answered in the block | — |
| G-01 (Major) | §2.2 and §3.5 state the surface-layer limit and the lower absolute elongation | partly | answered: title and Conclusion 6 do not carry the limit | — |
| G-02 (Major) | Uptake and strength work against it; SFE and twinning argued against | partly | answered in the block | — |
| G-03 (Major) | "can act"; α′ forms in uniform strain; uniform elongation falls | partly | answered in the block | — |
| G-04 (Major) | An outlook asks for deep-charging tests | yes | none: two sheets still cannot set a design rule | — |

Severity was re-rated on the rubric's tests for each; all eight stay Major. No verdict or severity was lowered.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Methods said a 1 wt% Ni difference gives a contrast of 11 °C | 11.0 wt% instead of 9.43 | 05_methods.md | A-01 | no |
| 2 | A-01 said the 11 and 12 wt% cases were both more stable than 316plus "or close to it" | each case stated separately | group_A.md | A-01 | no |
| 3 | Three claim texts held clauses the verdict did not judge | narrowed to the judged clause | 02_claims_registry.md, group_E.md, claims.json | E-03, E-06, E-07 | no |
| 4 | Authors' replies from the paper were not addressed | defence notes added | group_A.md, group_E.md, group_G.md, 06_synthesis.md | A-01, E-06, E-07, G-01, G-02, G-03 | no |
| 5 | F-06 rested partly on a recalled correlation at Medium confidence | Low; marked as recalled | group_F.md, 06_synthesis.md | F-06 | confidence only |
| 6 | "roughly ten times more α′" understated the near-fracture ratios | "roughly ten times or more as much" | 06_synthesis.md | F-02 | no |
| 7 | Eight mentioned sources had no citations entry; C-012 quotation did not show the material | entries added; quotation replaced | citations.json, 06_synthesis.md | D-03, E-06, E-07, F-05, F-06, G-03 | no |

Final sweep: no source was found to be in error, so no use of an erroneous source remains.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [30] (the −80 °C bound, G-05; correlation in G-02); [31], [54] (chromium and uptake, D-03); [38] (diffusivity and activation energy, A-03, D-02); [29] (nickel equivalent, G-02); EN 10088-2 range (context for A-01); [26], [60] (hydrogen in α′, G-03); [64] (hydrogen and SFE, F-05); [77] (E-07, read through the paper's own account); [58] (E-06); [68] (F-06, recalled values); [65] (title only, reference triage). The D-01 integration of the plotted spectra, the F-07 values read from Fig. 9e and the check of all 75 reference records were not repeated in this phase.
