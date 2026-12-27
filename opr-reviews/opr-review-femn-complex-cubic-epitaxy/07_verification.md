# Verification log

Done in a fresh context: no (this run had no tool for spawning sub-agents, so the whole method, Phase 7 included, ran in one agent; SKILL.md allows this. The checks below were done by re-running scripts and re-reading the paper and sources, not from memory.)
Web access: yes

## 1. Sources

No source returned an error or could not be opened at the level recorded. `scripts/verify_citations.py` on `citations.json`: 7 of 7 records match; no corrections or retractions reported. Each quotation in `citations.json` was re-checked against the abstract text fetched in this run.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). All at abstract level; for C-001 the full text was blocked (HTTP 403 at onlinelibrary.wiley.com).

Note on C-001: the F-04 verdict (Contradicted) rests on it. The abstract states the composition range of the single α-Mn-type phase explicitly ("0 ≧ y < 0.7"), which settles the point the verdict uses; what the abstract does not give (substrate, deposition temperature, film form) is not used by the review.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01 | d = 6.200, 3.061, 2.061, 1.5445 Å | same | d = λ/(2 sin θ), λ = 1.253 Å, 2θ = 11.60°, 23.62°, 35.40°, 47.86° | yes |
| C-01, C-02 | single-peak a = 8.767, 8.658, 8.743, 8.737 Å; mean 8.726 Å | same | a = n·d·√2 for (n0n); mean of four | yes |
| C-01 | expected 2θ for a = 8.73 Å: 11.65°, 23.42°, 35.45°, 47.90° | same | d = 8.73/(n√2); 2θ = 2 asin(λ/2d) | yes |
| C-02 | d(101) = 6.173 Å | 8.73/√2 = 6.173 | | yes |
| C-02 | single-peak spread ≈ 0.05 Å | sample s.d. of (8.767, 8.658, 8.743, 8.737) = 0.047 Å | | yes |
| C-01 | bcc-subcell d110 = 2.058 Å | (8.73/3)/√2 = 2.058 | | yes |
| Group C header | 2π/a = 0.7197; /√2 = 0.509; /√6 = 0.294; /√3 = 0.4155 Å⁻¹ | 0.7197, 0.5089, 0.2938, 0.4155 | | yes |
| C-04 | k = −3 layer at −2.159 Å⁻¹ | −3 × 0.7197 | | yes |
| C-04 | calculated (Qu, Qv) = (∓1.527, 1.527), (±0.509, 2.545) | (h+l)·0.509 and (l−h)·0.509 for (0,−3,3), (3,−3,0), (2,−3,3), (3,−3,2) | Qu along [−101]/√2, Qv along [101]/√2 | yes |
| C-05 | h−k+l = 6 layer at 2.493 Å⁻¹ | 6 × 0.4155 | | yes |
| C-05 | calculated points (±1.527, ∓0.881 / ±0.881), (0, ±1.763) | Qu = (h−l)·0.509; Qv = (h+2k+l)·0.294 for (3,−3,0), (0,−3,3), (4,−1,1), (1,−1,4), (3,0,3), (1,−4,1) | | yes; note sign: (3,−3,0) gives Qu = +1.527, (0,−3,3) gives −1.527 |
| C-04, C-05 | observed centroid readings and offsets (0.14–0.26; 0.16–0.44 Å⁻¹) | re-read from 300 dpi rendering: 4c x-scale 143.5 px/Å⁻¹, y-scale 300 px/Å⁻¹; 4d x-scale 158.9 px/Å⁻¹, y-scale 90 px/Å⁻¹ | linear interpolation between ticks | yes, within ±0.03 Å⁻¹ reading error |
| C-06 | slice centres ≈ 0.1 Å⁻¹ (≈ 4 %) off the nearest layer | 2.159 − 2.06 = 0.099 (4.6 %); 2.493 − 2.40 = 0.093 (3.7 %) | | yes |
| A-01 | 58 = 2 × 29 = 2 × (1+4+12+12) | | | yes |
| A-02 | 0.19 nm/min × ≈ 105 min ≈ 20 nm | 19 nm / 0.19 nm/min = 100 min for the main layer | illustrative only | yes (order) |

## 3. Quotations

All 36 claim texts in `claims.json` were compared with the PDF text by a script after whitespace normalization. 33 matched as strings; the other three (A-01, B-01, B-04) differ only by extraction artefacts in the text file (a page number "3" inside the A-01 sentence; line-break hyphens in "well- defined" and "real- space"), and were confirmed against the rendered PDF pages. Claim texts that span a line-break hyphen elsewhere ("atomic- resolution", "magneto- transport", "Fe– Mn", "LaSrAlO 4(001)") reproduce the text file's spacing. Locations were checked against the page images. Quotations from sources in `citations.json` and in the reference files were compared with the fetched abstracts.

## 4. Consistency

Verdict, severity and confidence of all 36 claims were compared by script between the scrutiny files, Appendix A of the synthesis and `claims.json`: no differences. Headline flags agree between the registry and `claims.json` (D-01, D-04, F-01, F-02, F-03); see correction 7 for F-04. C-07 was marked headline in the first draft of the registry and changed to non-headline in Phase 3 because the headline it serves is F-02; the verdict was not affected.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| F-04 (Contradicted, novel phase) | "Novel" means new as an epitaxial, single-orientation film, and the paper cites [23] for the metastable phase. | yes, in F-04 (strongest reading; the text says "novel FeMn phase", not "novel epitaxial films", and the abstract says "rare") | none; confidence kept Medium because only the abstract of [23] was read |
| F-05 (Unsupported, epitaxial stabilization) | Films were grown epitaxially and the phase formed; the substrates template it. | yes, in F-05 (forming on a template is not shown to be caused by it; no control) | none |
| F-01 (Partially Supported, single-crystalline) | The cross-section and out-of-plane scan show one orientation; miscut could select one variant. | yes, in F-01 (out-of-plane and local orientation accepted; in-plane variant count untested) | none |
| C-04/C-05 (Partially Supported) | Grazing-incidence geometry, refraction and sample alignment shift centroids; the match is "close" on the scale of the plot. | partly: the review cannot exclude these, and says so (Alternatives); offsets exceed the slice half-width and the paper gives no resolution | confidence kept Medium |
| C-07 (Unsupported) | The positions match a cI58 lattice, which is all a positional comparison claims. | yes: the sentence claims the "multisite atomic arrangement", which positions cannot test (paper's Eqs. 1–2) | none |
| B-04 / F-02 / F-03 (Partially Supported) | The motif is so distinctive that simulation is unnecessary; three projections all match. | yes: credited in Section 2 of the synthesis; verdicts reflect the missing quantitative match and phase-purity check, not doubt about the identification | none |
| D-01 (Partially Supported) | Same as above for the LaSrAlO4 film. | yes | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-03 and F-05 registry texts initially quoted overlapping or concatenated sentences | each now quotes a single verbatim span | 02_claims_registry.md | F-03, F-05 | no |
| 2 | C-07 marked headline although it is a supporting statement for F-02 | headline set to no | 02_claims_registry.md | C-07 | no |
| 3 | Blocked-by entries on F-01, F-06, D-03 where the claim fails on its own evidence | removed | group_D.md, group_F.md | F-01, F-06, D-03 | no |
| 4 | Two statements resting on recall (EDS uncertainty typical size; a γ-FeMn lattice parameter) | removed or replaced by arithmetic | group_A.md, group_C.md | A-04, C-01 | no |
| 5 | Citation-verification line first set to partial | set to all: every source relied on was opened (abstract) and confirmed | run.json, 06_synthesis.md | none | no |
| 7 | F-04 ("novel FeMn phase", summary p. 7) had been flagged headline (H6 in 00_extraction.md). The validator reported that a Contradicted headline must be Critical. On re-examination the flag, not the verdict, was wrong: the title ("Epitaxial Synthesis of a Complex Cubic Phase") and abstract rest on growing and identifying the phase (F-01, F-02); the abstract's "rare" refers to how often complex cubic structures occur, and does not claim the phase is previously unknown. If F-04 fails, the novelty statement in the summary changes, while the headline stands, which is the rubric's Major. | Headline set to no; verdict (Contradicted) and severity (Major) unchanged; F-04 removed from the headline table in Section 9 with a pointer to 3.2(a) | 02_claims_registry.md, claims.json, 06_synthesis.md | F-04 | no |
| 6 | Checklist close-out used non-standard answers ("complies in part") | replaced by the four allowed answers, nuance moved to the last column | 05_methods.md | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was so marked).

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. All seven sources were read at abstract level only; the full text of [23] (C-001) was not reachable, and statements about its growth method beyond "vapor quenching" are not made.
