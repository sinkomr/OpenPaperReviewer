# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Shen et al., arXiv:2508.07740 | full_text | error | unsupported | patched: the review said it finds interfaces secondary; it says via structure is secondary and interfacial conductance matters up to about 30 MW/m^2-K. A-08 reworded; argument survives |
| C-010 | Jiang et al., TDTR tutorial, arXiv:1807.01258 | full_text | error | unsupported | patched: A-04 had called sample heat capacity a principal uncertainty; the source says that of the transducer. It does list layer heat capacity as a required input. Quote replaced; verdict unchanged |

C-011 (record only) was not opened; no finding rests on it.

Valid: C-001 to C-008 (8 sources). Quotations for C-001 to C-008 matched the OpenAlex abstracts; C-009 and C-010 quotes matched the saved full texts. Record lookup: 10 of 11 matched; C-001 was rate-limited at Crossref and confirmed via OpenAlex.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, Topic 3: marker κ | 0.5-1.8 at 23-180 nm; ~16 at 10 µm; 200-290 at 1-3 µm | 0.48-1.78; 14.6-16.2; 200-288 | pixel colour matched to the Fig. 9(a) colour bar, ×4, 600 dpi | yes |
| C-02: ×4 reading | assumed | confirmed | contour colours give bar×4 = 0.24, 1.06, 3.2, 8.5, 31 for contours 0.3, 1, 3, 10, 30 | yes |
| C-02: contour positions | 33, 66, 125, 250 nm | 33, 66, 126, 257 nm | paper equation, B = 2.56e4 nm, f = 0.3; contours read at 33, 66, 125, 251 nm | yes |
| I-1, C-02: markers off by > 2x | 16 of 28 | 15 of 28 (one more at 1.99) | max(data/model, model/data) over the Topic 3 rows | corrected |
| C-02: 10 µm, f = 0.32 | 129 | 129 | same equation | yes |
| C-02: f = 1, w = 50 nm | ~0.6 | 0.62 | same equation | yes |
| C-06 | 3.2-fold (up to 3.33) | 3.26-3.31 | κ(0.3B)/κ(B) at w = 50 nm, f = 0.3 and 0.8 | yes |
| A-04: implied C_die | 1.66 J/cm^3-K | 1.655-1.664 | (C - 3.45f)/(1 - f), five layers | yes |
| A-04: C_die = 1.2 | M3 C ≈ 1.65, κ +20% | 1.65, +22% | 0.2×3.45 + 0.8×1.2; 2.02/1.65 | yes |
| A-02: penetration depth | 420, 130, 94 nm | 418, 132, 94 nm | sqrt(1.1/(π f 2e6)) at 1, 10, 20 MHz | yes |
| A-08: zero-TBR estimates | 1.13-1.23; 1.31-1.52 | same | 0.95/(1-f); 0.95(1+f)/(1-f), f = 0.16-0.23 | yes |
| D-02: predicted medians | 1.55, 1.02, 1.06, 1.08, 1.07 | 1.56, 1.00, 1.04, 1.07, 1.06 | pixel sampling of Fig. 10 | yes within ±0.1 |
| D-02, I-4: predicted M1 span | 1.51-1.56 | 1.53-1.59 (5-95%) | same | corrected |
| D-03, D-04: 20x medians M1-M5 | 1.34, 0.94, 0.94, 0.91, 0.61 | 1.33, 0.93, 0.91, 0.89, 0.62 | pixel sampling of Fig. 11(a) | yes; M5 has ~38% black pixels, a colour not on the bar |
| D-04: 5x medians M1-M5 | 1.48, 1.24, 1.21, 1.13, 0.96 | 1.47, 1.22, 1.18, 1.13, 0.97 | pixel sampling of Fig. 11(b) | yes |
| D-04: 5x above 20x | 10-55% or more | 11-31% (M1-M4), 56% (M5) | ratios of the medians | restated |

Fig. 5(c), Fig. 6(c) values and the paper's equation were re-read from rendered pages and agree.

## 3. Quotations

All 29 claim texts matched the paper text exactly (`build_claims.py`). The equation, the "assumed formula" wording and the Fig. 9 and Fig. 12 caption statements relied on were checked on the rendered pages.

## 4. Consistency

No mismatch between blocks, synthesis table and `claims.json` after repair; `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | Fig. 6(d) shows near-zero sensitivity to underlying layers | yes | none (headline claim holds only in narrower form) | — |
| A-04 | C follows from composition (Fig. 5) | yes | none | — |
| A-08 | refs [6], [8] report TBR-limited stacks | partly | answered with evidence (C-005, C-007 added); C-009 reworded | — |
| B-03 | three parameters against five values is not underdetermined | partly | reworded; confidence High to Medium; severity kept (feeds the maps) | — |
| C-01 | the markers in Fig. 9(a) show over 40 points | yes | none | — |
| C-02 | agreement on a log scale over four decades; colour decoding unreliable | yes, after adding contour-colour and marker-size checks | answered with evidence | — |
| C-03 | contours and markers share a scale and agree broadly | yes | none | — |
| C-04 | w0 is only a parameter of an "assumed formula" | no | severity lowered Major to Minor | Sec. III, "The assumed formula has the form of:" and the parameter definition after it. No conclusion beyond the fit, already Critical under C-02, rests on w0 |
| C-05 | stated as what "the model further reveals" | yes | none (design rule needs measurement) | — |
| C-07 | Fig. 9(c) shows strong sensitivity to B | yes | none | — |
| D-02 | predicted levels are within measurement scatter | no | answered with evidence: true for M2-M4, not contrast or all layers | — |
| D-03 | prediction lies between 5x and 20x maps | no | answered with evidence (5x medians added); verdict and severity kept for contrast and M1-only comparison | — |
| D-04 | point values agree within bars (Fig. 6(c)) | partly | added that M1-M4 lens differences are comparable to the bars; kept, since M5 differs by over 50% | — |
| E-02 | "may underestimate" is hedged and inhomogeneity includes sources | yes | none: the source and κ are confounded | — |
| E-03 | resolution matters for the result | yes | none | — |
| E-04 | offered as an outlook | yes | none | — |
| E-06 | a workflow is demonstrated | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-009 misdescribed on interfaces | reworded; status corrected | group_A, citations | A-08 | no |
| 2 | C-010 misdescribed on heat capacity | reworded; quote replaced | group_A, citations | A-04 | no |
| 3 | 16 of 28 markers | 15 of 28 | group_C, synthesis | C-02 | no |
| 4 | Predicted M1 span and medians | 1.53-1.59; new medians | group_D, synthesis | D-02, D-03 | no |
| 5 | Map comparison omitted the 5x values | added; summaries reworded | group_D, synthesis, methods | D-02, D-03, D-04 | no |
| 6 | "Which expression is used" not stated | paper names the EMT model | group_D | D-01 | no |
| 7 | B-03 identifiability overstated | reworded; confidence Medium | group_B, synthesis | B-03 | no |
| 8 | C-04 severity | Major to Minor; moved to minor list | group_C, synthesis | C-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the two misdescribed statements.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (background reference [1]); no finding rests on it. References [10]-[12] were not checked and support no finding.
