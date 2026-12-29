# Verification log

Done in a fresh context: yes
Web access: yes

Same model and effort as the other phases. The checker had the phase files, the paper and the downloaded sources, not the reasoning that produced them.

## 1. Sources

No source was found in error or could not be opened. Records of all 18 entries matched by identifier (verify_citations.py). Recorded quotations were matched against the downloaded texts (C-001 to C-005, C-007 to C-009, C-012, C-013, C-015, C-017) or the OpenAlex abstract (C-006, C-010, C-011, C-014, C-016, C-018).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | — | — | — | — | — |

Valid: C-001, C-002, C-003, C-004, C-005, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-014, C-015, C-016, C-017, C-018 (17 sources). C-006 (ref 35) stays unverified: its abstract holds no defect-density comparison and the full text was not reached.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05, I-3: Fig. 2d fit asymptotes | 0.64, 0.62, 0.79e11 | 0.64, 0.61, 0.80 | pixel positions at 600 dpi on the log axis | yes, within 0.02; values updated |
| C-02, C-05: cause of A3 offset | "may be" fit window | window effect | p = 1.31 refit of digitised points: A1 0.64 and A3 0.77 over their own windows; A1 0.76 over 0.97-2.2e11 | no; corrected |
| C-01: A3 mobility near 1e11 | below A1 and A2 (0.6 against 0.8-0.9e5) | A1 0.73, A2 0.91, A3 0.73e5 | mu = sigma/(ne) from Fig. 2d | no for A1; corrected |
| F-03, E-06: Fig. 5d | C 0.617-0.827, mean 0.73; means 0.61, 0.70, 0.73 | same; B 7 points, A1 5, C 5 | marker readings at 500 dpi | yes |
| F-03, F-04: Fig. 6e | 6.14 to 5.00e10, 19% | same | 1.14/6.14 | yes |
| F-06 | tau_q 2.14 ps, ratio near 20; intercepts 3.6, 6.6 | 2.17 ps; 3.6, 6.7 | slope = -3.39 ps T / tau_q | yes |
| F-07 | 204 ueV, 95% 150-280 | 206, 152-284 | least-squares refit of five points | yes |
| D-03 | 0.02/0.33 V at 0.32 V; 0.12/0.37 at 0.45 V | same | Fig. 4d-e | yes |
| A-02 | about -0.5 to +0.7 nm | upper end 0.7 confirmed | Fig. 5a | yes |
| B-06 | 7.5 against 12.5 kohm at 5 T | same | Fig. 3e | yes |
| B-07 | resistance "somewhat lower" | 61 to 54 ohm/sq at equal density | Fig. 3c-d, zero field | stated more exactly |

## 3. Quotations

All 40 claim texts were matched by build_claims.py: 35 exact, 5 as words only (E-02, E-05, F-01, F-03, F-09; subscripts and units), none missing. The words-only five were compared by eye with the text of pages 1 and 10-13 and agree. The p. 3 sentence added to A-01 is verbatim.

## 4. Consistency

claims.json was rebuilt from the registry and blocks; the validator found no mismatch with the synthesis table after repair.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | The paper reports more consumption with HDP (p. 3, p. 10) and monitors layers by ellipsometry | partly | answered with evidence (p. 3 places A1's consumption before deposition); severity kept Major; confidence High to Medium, as the ALD STEM is unseen | — |
| F-01 | The Results name HDP SiO2 correctly; the abstract is a naming slip | yes, I-1 | none: with HDP SiO2 the comparison also changes deposition method and cap | — |
| F-02 | Same slip; np is flat for the SiO2 device | yes, I-1 | none | — |
| F-03 | The abstract reports what the measured Al2O3 device did | yes, I-2 | answered with evidence (ALD SiO2 mean at 1.5 K added) | — |
| F-04 | Fig. 5d shows the 1.5 K distributions | yes, I-2 | none | — |
| C-01 | Curves overlap where all three exist; the range limit is stated | no | verdict lowered to Supported; severity Major to none; confidence Medium | p. 6 ("in the density range before the surface channel formation") and Fig. 2d: A3 agrees with capless A1, so the curves do nearly overlap |
| C-02 | A3's data follow A1's, so the plotted np gap is a fit artefact | no | answered with evidence; verdict and severity kept (one device each, narrow A3 range, plotted value uncorrected); confidence High to Medium | — |
| C-03 | The sentence says only "suggest", and the data are alike | no | verdict Unsupported to Partially Supported; severity Major to Minor; block removed | Fig. 2d data: A3 agrees with A1 in a common window, so the premise holds; the inference stays hedged |
| C-05 | The underlying data are comparable | no | verdict Contradicted to Partially Supported; severity Major to Minor | Fig. 2d data points (A3 against A1, 0.97-2.2e11): a corrected fit leaves the conclusion standing |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A3 mobility said to lie below A1 and A2 near onset; it matches A1 | restated; C-01 re-judged | group_C, synthesis | C-01, C-02 | yes (C-01) |
| 2 | A3 percolation offset treated as possibly physical and untestable | refit shows a fit-window effect | group_C, synthesis, 05_methods, ref_21 | C-02, C-03, C-05 | yes (C-03, C-05) |
| 3 | B-07 said no mobility change is shown after the collapse | Fig. 3c-d show about 10% | group_B, synthesis | B-07 | yes: Unsupported to Partially Supported (severity Minor) |
| 4 | A-01 omitted the paper's statement that A1 was consumed before deposition | added | group_A, synthesis | A-01 | no (confidence Medium) |
| 5 | "HDP and ALD SiO2 coincide" held for mobility only | restricted; ALD SiO2 np added | group_F, synthesis | F-01, F-03, F-04 | no |
| 6 | E-04 gave an abstract-only source more than its abstract says | reworded | group_E | E-04 | no |
| 7 | C-002 quotation cut mid-sentence; C-006 note | completed | citations.json | — | no |

Final sweep: no source is marked as an error, so none is in use as one.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (ref 35, Wilk et al.). E-05 (Cannot Evaluate) is the only claim whose judgement depends on it being unread; no Contradicted verdict or Critical severity rests on it.
