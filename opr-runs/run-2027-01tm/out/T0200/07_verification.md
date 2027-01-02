# Verification log

Done in a fresh context: yes
Web access: yes (record lookup by script; source texts were read from the copies downloaded in this run)

## 1. Sources

No source was found in error and none could not be opened. All ten records match (`verify_citations.py`). For C-001 to C-009 the recorded quotation was matched in the downloaded text; for C-010 the passage on ρxx dependence was read.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010 (10 sources).

Not in the table: the benchmark sources printed on the core checklist cards (cited here only by card id; no verdict rests on them), and the paper's references [15], [43], [44], [45], which are named as not opened and carry no verdict.

## 2. Numbers

Digitized inputs were reproduced by rerunning the digitizing script and comparing with Fig. 4A–C.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-05, I-1: Rxy/M fall, -0.93 | 5.4 | 5.4 | (2.56/6.9)/(0.99/14.4) | yes |
| E-05, I-1: Rxy/(M·Rxx) fall | 1.75 | 1.15; 1.75 only after removing 0.35 kΩ/T | 5.39/(14.6/3.1); (2.525/6.9)/(0.64/14.4)/4.71 | no, corrected |
| E-05: exponent α | 1.1; 1.4 | 1.09; 1.36 | ln 5.39/ln 4.71; ln 8.23/ln 4.71 | yes |
| E-05, I-1: -0.95 constancy | ±20 %, 60–900 mT | 0.84–1.27 over 60–900 mT; 0.84–1.07 over 100–900 mT | Rxy/(M·Rxx) over value at 100 mT | no, corrected |
| E-05: low-field ratio, -0.93 | added | 1.77 | (2.36/(3.7×14.2))/(2.56/(6.9×14.6)) | — |
| E-11, I-4: σxy(1 T)/σxy(0.1 T) | 5–8 | 5.1–8.3 | factors 0.5, 1, 2 at -0.93 and -0.95 | yes |
| E-10, I-4: field for 4–5 meV | 5–20 T | 4.3–22 T | E/(g × 0.0579 meV/T), g = 4–16 | yes |
| I-1: RTH and Rxy peaks; slope | 2.4, 2.8 kΩ; 0.35 kΩ/T | as read | Fig. 4H | yes |
| D-03: Středa shift | Δν ≈ 0.044 | 0.044 | 2.42×10¹⁰ × 12 / 6.6×10¹² | yes |
| E-07: chirality | (3√3/2) sinθ cos²θ, staggered | same | triple product | yes |
| C-03: Rxy ratio | about 100 | 100 | (10/1)² | yes |

## 3. Quotations

All 40 claim texts were matched by script: 38 exact, B-04 as words only, E-06 not found because the symbol R_TH is lost in text extraction. Both were checked against the text of the paper and are verbatim.

## 4. Consistency

No difference found between scrutiny blocks and the synthesis table before the changes below. `claims.json` was built from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-05 | The residual peaks at low field, where Rxx is nearly flat, so ρxx scaling cannot remove it; "consistent with" is hedged | partly | answered with evidence and wording narrowed: RMCD temperature differs, so the excess is not isolated. Critical kept | — |
| E-07 | Wording is "point to"; Fig. 4G is an illustration | yes | none; the headline claim has no calculated or measured texture | — |
| E-03 | Coercive field is far below the hump field | yes | none | — |
| E-04 | Dim regions lie outside the probed channel | partly | reply added; Major and Contradicted kept at Medium confidence, as intensity varies along connected features | — |
| E-06 | RTH is defined by the stated decomposition | yes (blocked by E-05) | factual wording on Fig. 4B humps corrected | — |
| E-08 | A competing C = -1 state is stabilized by field | no; the block said the text did not address it | block corrected; Major to Minor | p.6, "a competing C= -1 Chern insulator remains close in energy"; the model statement stands with its energies still to be shown |
| E-10, E-11 | Agreement is claimed only qualitatively, at low field | yes, in I-4 | none | — |
| C-03 | Zero-field maps agree but finite-field boundaries differ | yes | none | — |
| C-05 | "Near ν = -1" covers fillings where TCW is clearly negative | partly | reply added; Major to Minor | p.30, Fig. S10E and caption: negative with error bars excluding zero from -1.06 to -1.01; the AFM reading of that side stands with a caveat at -1.00 |
| C-07, C-09 | Text says "consistent with" and "tentative phase diagram" | yes | none; the abstract states the order without that hedge | — |
| F-01, F-02 | Statements are broad framing | yes | none | — |

Contradicted verdicts also checked: C-06 (transport hysteresis at base temperature, Fig. S14D, also starts near -0.95; kept) and E-09 (calculation at ν = -0.995, where no hysteresis is measured, so it does not contradict; changed to Unsupported).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ratio 1.75 given without saying it followed linear-term removal | 1.15 (1.75 after removal) | group_E, synthesis | E-05 | no |
| 2 | -0.95 constancy overstated | about 16 %, 100–900 mT | group_E, synthesis | E-05 | no |
| 3 | Rxx said to account for most of the hump | it accounts for most of the fall above the peak; low-field excess stated separately | group_E, synthesis | E-05 | no |
| 4 | "The text does not address" the C = 0 conflict was false | p.6 reply recorded | group_E, synthesis | E-08 | severity Major to Minor |
| 5 | C-05 severity too high for the rubric's test | Minor; removed as blocker of C-07 | group_C, synthesis | C-05, C-07 | severity Major to Minor |
| 6 | E-09 called Contradicted without an inconsistent datum at the relevant filling | Unsupported | group_E, synthesis | E-09 | Contradicted to Unsupported |
| 7 | Imprecise statement on Fig. 4B humps against Fig. 4I | reworded | group_E | E-06 | no |
| 8 | [43] described from memory | described by its registry title only | group_A | A-07 | no |
| 9 | Verification line | partial to all | synthesis, run.json | — | — |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Several sources were read as arXiv versions, and only the relevant passages were read.
