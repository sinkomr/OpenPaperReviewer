# Verification log

Done in a fresh context: yes
Web access: yes (no new source was needed; the sources opened earlier in this run were re-read from their saved copies, and the record lookup was run again)

## 1. Sources

No source had an error or could not be opened.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources). The record lookup returned 8 matches. Supporting quotations were found in the saved copies; the values read off Fig. 3a of C-001 (about 600 at 300 K, about 900 near 225 K) were checked on the figure.

Mercado et al. (ref. 53, value 630) was not opened; the review reports it only as the paper's own comparison value.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05, I-1: heat through HS1 flake | ≈ 8.6 mW or more | 5.4-6.0 mW (9 mW with 12 K over 9 µm) | 1650 × 126e-9 × (31 to 35e-6) × 8 / 9.6e-6; Fig. 3c model line drops about 8 K over the suspended span, 12 K includes the supported ends | no, corrected |
| B-05, I-1: largest k the power allows | ≈ 380 | ≈ 620-700 (≈ 380 with 12 K over 9 µm) | 2.2 mW × 9.6e-6 / (126e-9 × W × 8) | no, corrected |
| B-05: share of power to cold side | 0.44-0.48, Q ≤ 2.2 mW | 0.44-0.48; 2.0-2.2 mW | θc/(θh+θc), bath 164 or 109 K | yes |
| B-08: HS2 heat | 6.2 mW; ≤ 0.9 mW | 6.23; 0.54-0.90 mW | 1180 × 22e-9 × 10e-6 × 216 / 9e-6 (7.0 mW with L = 8 µm) | yes |
| B-06: rescaled to 300 K | 1100-1300 | 1096-1292 | 1650 × (300/T)^α, T 219-235, α -1 to -1.3 | yes |
| B-12 | 3.5 and 2.5 | 3.51, 2.51 | 1650/470, 1180/470 | yes |
| B-14 | 43 % | 43 % | 585/408 | yes |
| C-02 | 270 K, 290 K | 270.3, 290 | √(395 × 185); (395+185)/2 | yes |
| C-06 | ≈ 90 K, span ≈ 120 K | Si ≈ 90-100 K; WSe2 ≈ 110-125 K, ≈ 140 K with the highest point | Fig. 4e at 400 dpi | yes, caveat added |
| C-10 | 95, 135, 157 K (Si) | consistent; WSe2 ≈ 125, 125, 150-170 K | Fig. 5b at higher resolution | yes, WSe2 reading added |

## 3. Quotations

All 36 claim texts were matched against the paper's text: 33 exact, B-05 and B-09 as words only, C-10 not matched. B-05, B-09 and C-10 were compared by hand with the text layout; they differ only in how symbols, super- and subscripts are extracted. Page numbers of the claim texts were checked mechanically; wrong pages were corrected for B-06 (Discussion), B-07, B-14, C-05, C-07 to C-10, C-12, D-03 and for one quotation in A-04. Other quotations from the paper in Critical and Major blocks were found by search.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. The synthesis table was updated for A-03 and C-12. No other differences found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | hBN and WSe2 agree; HS3 separation | yes | none (wording of 0 V offsets fixed) | — |
| A-03 | δT is a standard deviation (scatter), not an accuracy, and the suspended points scatter about as stated | no | verdict lowered to Partially Supported; confidence Medium | Results p.4 and S6 p.26, Fig. S6-16a: local scatter supports 5-8 K. Severity stays Major because δT is the fit tolerance (p.5) |
| A-04 | no visible deformation; contacts aligned; HS3 separation | yes | none | — |
| B-01 | thickness is measured and geometry drawn; P fixes the input | no (review said thickness unstated) | answered with evidence; verdict and severity kept | Fig. S2-5 (97 nm), S2-3c |
| B-02 | agrees with suspended literature average | yes | none | — |
| B-05 | COMSOL reproduces the maps; P is the model input | partly | answered with evidence; heat-balance numbers corrected | — |
| B-06 | temperature effect is negligible (S12); α near 0 | no | answered with evidence; verdict kept | — |
| B-07 | lower limit 1300 is above all but one cited value | no | answered; reasoning now rests on B-05 | — |
| B-08 | a fit with and without k(T) agrees | yes | none | — |
| B-12 | compilation gives suspended/supported about 2.7 | yes | none | — |
| B-14 | thermoreflectance shows isotopic about twice natural (S13) | partly | answered with evidence | — |
| C-03 | nonlinearity is real at some biases | yes | none | — |
| C-04 | S15 already calls the dip possibly noise | no | answered; main text ignores the caveat | — |
| C-05 | step absent at 0 and 8 V, mid-span, recurs, mirrors: not a static offset or geometry | no | answered; wording of I-2 narrowed; verdict and severity kept | — |
| C-08 | flat within the suspended span | no | answered in the block; verdict kept (supported ends differ) | — |
| C-09 | mirrored profiles exclude a defect | yes | none | — |
| C-10 | the flake's own ΔT is the one held at 125 K | no | answered: holds for two runs, not the third | — |
| C-11 | HS3 temperatures are strain-separated | yes | none | — |
| C-12 | the paper says the hydrodynamic link is not yet quantitative | no | severity lowered Major → Minor | p.8: "remain to be defined quantitatively", "difficult to quantitatively evaluate"; the conclusion offers hydrodynamics only as an avenue to investigate, so no conclusion changes |
| D-01 | the model matches the maps | yes (agreement with a fit is not validation) | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Heat balance used ΔT2D = 12 K (includes supported ends) across the suspended gap | About 8 K used; 12 K shown as the alternative | group_B, synthesis, methods | B-05 | no |
| 2 | Graphite thickness and dimensions called unstated | 97 nm (S2-5), geometry in S2-3c | group_B, synthesis, extraction, methods | B-01 | no |
| 3 | Offsets treated as contradicting a standard deviation | Local scatter separated from accuracy | group_A, synthesis | A-03 | Contradicted → Partially Supported |
| 4 | C-12 severity ignored the paper's own hedge | Lowered; moved to minor points | group_C, synthesis | C-12 | severity Major → Minor |
| 5 | Blocked-by listed where the claim also fails on its own | Removed from B-06, B-14, C-04, C-05, C-12 | group_B, group_C | as listed | no |
| 6 | "P may not be total power" (S2 and S7 use it as the electrical input) | Reworded | group_B, synthesis | B-05, B-08 | no |
| 7 | Missing replies (S12 temperature effect, static-offset argument, others in section 5) | Added | group_B, group_C, synthesis | B-06, B-07, B-14, C-04, C-05, C-08, C-10 | no |
| 8 | 0 V offsets attributed to points 1 and 3 included point 2's value; D-02 length 9 µm; graphene spread "tenfold" | 16-27 K and 38 K; 8 µm; values read as 600-4900 | group_A, group_B, group_D | A-02, D-02, B-02 | no |
| 9 | Page numbers | Corrected (section 3) | registry, blocks, synthesis, extraction | listed there | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Several sources were read as preprints or repository copies, as noted in `citations.json`.
