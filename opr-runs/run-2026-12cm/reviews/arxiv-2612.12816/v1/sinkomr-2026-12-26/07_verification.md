# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

No source was found in error, and every source was reached at least at abstract level.

Valid: C-001, C-002, C-003 (quotations matched against the downloaded preprints), C-004 (quotation re-read in the PMC copy), C-005, C-009, C-011 (7 sources).

Abstract only and left unverified, because the abstract does not fully support the use the paper makes of them: C-006, C-007, C-008, C-010, C-012, C-013. No verdict or severity rests on them. Phase 4 had logged no search for C-007, C-008 and C-013; a title search on OpenAlex in this phase found the records and no open copy.

All 13 identifiers match their records (`verify_citations.py`); titles it could not find in the reference string were compared by eye.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04, I-3 | T = 1.16, −1.23, −1.26, 1.56 | 1.159, −1.229, −1.263, 1.564 | (1 − 0.357·Is/(Is+I0) − βI0·0.1)/0.643 with Table 2 rows | yes |
| D-04 | T = 0.64 (B), 0.98 (ZnO-rGO) | 0.644, 0.983 | ln(1+q)/q, q = βI0·Leff, Leff = 0.084 cm | yes |
| D-04 (added) | β factor 11 and 0.39 | 11.4, 0.39 | βI0L needed for T = 0.50 and 0.19 is 0.465 and 0.587 | yes |
| D-11, I-3 | ratios 18 to 49; 2.4 | 26, 18, 49, 37; 2.40 | β(B)/β(ZnO-rGO); ln 0.19 / ln 0.50 | yes |
| E-02, I-1 | βI0 up to 20-fold; half-width 4.5 to 2 mm | 14, 18, 20-fold; about 4.5 and 2 mm | Table 2; Fig. 13c at half depth | yes |
| E-01 | βI0L ≈ 2e-6 | 2.6e-6 | 1.3e-6 cm/kW × 20 × 0.1 | no; corrected |
| B-05 | 47.87, 47.88, 47.82, 47.75 Å³ | same | (√3/2)a²c | yes |
| A-04 | 1.8 % | 1.83 % | 0.05 g / (10 g / 297.5 × 81.4 = 2.74 g) | yes |
| B-08 | 0.282 and 0.261 nm | 0.282, 0.261 | a√3/2; c/2 | yes |
| F-02 | crossing 5 to 9 kW/cm2 | about 6 (logarithmic) to 8 (linear) | Fig. 16 pixel positions between the 0.9 and 10.8 ticks | yes |
| §2, D-14 | A, B about half as much transmission as ZnO-rGO | about 0.4 to 0.65 times | Fig. 13 focal values; 0.55-0.65 at 2.63 kW/cm2 | no; corrected |

## 3. Quotations

All 49 claim texts were matched against `plain.txt`: 48 exact. F-04 differs only by a hyphen lost in extraction ("Qswitched"); checked by hand, verbatim. Source quotations for C-001, C-002, C-003, C-005 were matched mechanically against the downloaded texts; C-004 was re-fetched. Figures re-read for Critical, Major and Contradicted findings: 4, 5, 6, 9, 11, 13a-c, 14e, f, h, and 16.

## 4. Consistency

Before this phase `build_claims.py` reported no difference between blocks and `claims.json`. After the changes `claims.json` was rebuilt from the registry and blocks, and the synthesis table was updated for B-04 (severity) and E-04 (confidence).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-02 | β rises with I0 and exceeds two-photon values, so the process is cumulative, thermal contributions included (Sec. 3.6.3) | partly | answered with evidence | — |
| E-03 | ZnO bands reached by two photons or defect states; only the GO composite responds (Sec. 3.6.3) | partly | answered with evidence | — |
| E-04 | Figs. 14f and 14h both show Nd d weight just above EF | no | answered; confidence High to Medium | — |
| E-07 | B is most strained and among the strongest | yes, block | none | — |
| A-01 | Nd seen in C by XPS; lines broaden | yes, block | none | — |
| A-02 | Both phases seen and modes shift | yes, block | none | — |
| A-03 | B has the largest microstrain and extra Raman bands | yes, block | none | — |
| B-01 | Main reflections are wurtzite | yes, block | none | — |
| B-02 | Peak assigned to carbon with refs 47, 48 | yes, block | none | — |
| B-04 | B still has the smallest crystallite size, which is what the argument for B uses | no | severity lowered, Major to Minor | Sec. 3.6.3 ("sample B possesses the smallest crystallite size") and Table 1; the Abstract already claims only an optimum concentration, so every conclusion stands once the trend is corrected |
| B-05 | The sentence only says expansion "can" occur | yes, block | none | — |
| B-09 | Sec. 3.2 claims only a larger ratio in C | yes, block | none | — |
| B-13 | Fig. 10b shows D and G for the series | yes, block | none | — |
| C-01 | Tauc plots are in the supplement | yes: not supplied | none | — |
| D-04 | Unit or normalisation slip in Table 2 | yes | answered with evidence (no single rescaling) | — |
| D-05 | Valleys are large and ZnO is flat | yes, block | none | — |
| D-06 | β at 20 kW/cm2 is above that at 2.63; other samples rise | yes: the sentence is about ZnO-rGO, whose values alternate | none | — |
| D-08 | Data do show deep dips and weak humps at low intensity | yes, block; severity rests on the same missing controls as D-05 | none | — |
| D-10 | B is deepest at 20 kW/cm2 and first to cross 0.5 | yes, block | none | — |
| D-11 | Table 2 gives even more than tenfold | yes: Table 2 does not reproduce the curves | none | — |
| E-05 | Gaps fall in the same order | yes, block | none | — |
| E-08 | B has extra Raman bands and smallest size | yes, block | none | — |
| F-02 | Threshold comes from fits; the axis is hard to read | yes; a second conflict with Fig. 13 found | answered with evidence | — |
| F-03 | Benchmarks are implied by the literature | yes: none named | none | — |
| F-04 | "Promising candidates" is hedged | yes, block | none | — |
| F-05 | The 0.4 % sample does limit better here | yes, block | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-04 rated Major | Minor; moved from main problem I-5 to the minor list | group_B, synthesis, claims.json | B-04 | no (severity) |
| 2 | E-04 confidence High on a judgement experts might weigh differently | Medium; authors' reply added | group_E, synthesis, claims.json | E-04 | no |
| 3 | "About half as much" transmission overstated at 2.63 kW/cm2 | "0.4 to 0.65 times" | group_D, synthesis | D-14 | no |
| 4 | Conflict between Fig. 16 and Fig. 13 at equal intensity was missing | Added | group_F, group_E, group_D, synthesis, methods, claims.json | F-02, E-02, D-14 | no |
| 5 | Two-photon estimate 2e-6 | 2.6e-6 | group_E | E-01 | no |
| 6 | Sources listed as not read | Abstracts read; three DOIs added; C-009 and C-011 confirmed | citations.json, 04_references, synthesis, group_B | B-02 | no |
| 7 | E-02, E-03 and D-04 did not answer the authors' reply | Replies and answers added | group_E, group_D | E-02, E-03, D-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (ref 40, cited by the paper for the ESA attribution), C-007 and C-008 (refs 47, 48, the carbon assignment of the 44.5° peak), C-010 (ref 84), C-012 (ref 77), C-013 (ref 87). The review only reports what their abstracts do and do not contain; no verdict or severity rests on them.
