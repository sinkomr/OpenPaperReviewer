# Verification log

Done in a fresh context: yes
Web access: no new fetches in this phase; sources were checked against the copies downloaded in this run, and records with `verify_citations.py` (live lookups)

## 1. Sources

No source has a result of error. One could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-014 | Menushenkov et al. (2016) | metadata | could not open | — | stays unverified; no verdict rests on it |

Valid: C-001 to C-013 (13 sources). All 14 records match. Recorded quotations were matched mechanically against the downloaded texts; C-001 and C-009, broken by page layout, were checked by hand. C-003 (C-05, F-06) and C-006 (E-01, sensitivity) were reopened: the gap statement, the x = 0.34 ARPES doping and the conversion of the published fit coefficients hold.

## 2. Numbers

The review's scripts were rerun on copies (Eq. 2, Table II, |v| normal to the contour, Fig. 3 axis calibration against the ticks: all as described).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1 velocities | 4.5, 6.7; 11.8, 8.1 eV Å | 4.51, 6.68; 11.82, 8.10 | \|∇ε\| on contour at −50 meV | yes |
| I-1 width ratios | 1.48; 0.79 | 1.48; 0.79 | mean at ΓX / mean at ΓM | yes |
| I-1 width × v ratios | 1.00; 1.15 | 1.00; 1.15 | same, after × v | yes |
| I-1 correlations | +0.05, −0.60, −0.50, −0.29, +0.40 | same | Pearson r, 2.5° grid | yes |
| I-1 half anisotropy | ratio 1.2; r −0.09 | 1.22; −0.095 | v → mean + 0.5 (v − mean) | yes |
| B-04 | −0.84 beyond ±30° | −0.84 | Pearson r | yes |
| B-05 | +0.70 (150–210°) | +0.72 (150–190°) | digitized data end near 190° | no, corrected |
| B-07 | +0.57 (20–70°) | +0.42 (25–65°: +0.73) | Pearson r | no, corrected |
| I-2/E-01 filling | 0.63; 0.24 | 0.626; 0.238 | 2 × occupied fraction | yes |
| E-01 E0 | 0.2411 | 0.2411 | −0.288 − E_F(0.37) | yes |
| B-02 sensitivity | velocity ratio 1.23 | 1.23 | 6.66 / 5.41 | yes |
| E-04 | "same ratio" | 2.6 in Fig. 4, 2.3 recalculated | 0.085/0.033; 0.829/0.359 | no, corrected |
| E-06 | 0.79, 0.75; 0.77, 0.73 | same | flattest point on R–Γ | yes |
| I-2 of draft (model) | \|Im Σ\| spread 3% | 3.4%, 2.8% | grids 64–128 | yes |
| D-02 | ten times smaller; 0.20–0.29 Å⁻¹ | same | sim.py | yes |
| D-03 | BKBO ratio 1.5–2.2 for Q 0.45–1.0 | 1.52–2.24 | sim.py | yes |

## 3. Quotations

All 41 claim texts were matched against the paper text: 40 exact. A-01 is split by Table I across a page break and was checked by hand: verbatim.

## 4. Consistency

`claims.json` was built from the registry and blocks; verdicts, severities and confidences in Appendix A were updated to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | MDC peak height 1/(π\|Σ''\|) is independent of v, so the intensity modulation shows a rate modulation | no | answered with evidence; verdict and severity kept (needs constant matrix elements and lifetime-dominated widths; BPBO signs disagree at Table II velocities) | — |
| B-03 | same | no | answered: the anticorrelation would then be automatic, not observed | — |
| C-02 | velocity cannot modulate peak height, so a matrix-element-free modulation is many-body | no | answered with evidence; kept | — |
| C-03 | proportional at fixed velocity is the usual shorthand | yes | none | — |
| C-01 | BPBO maxima follow the crystal through a slit rotation; more geometries in the Supplement | yes | none | — |
| D-01 | Fig. 3 reproduces the angular patterns | partly | verdict lowered to Partially Supported; severity Critical → Major | Fig. 3c–d, 3g–h against 3a–b, 3e–f: the resemblance stands as a qualitative one |
| D-03 | good agreement at this Q; Δ and Q are stated to be tuned | partly | verdict lowered; Critical → Major | p. 4 and Fig. 3c–d: a resemblance at this Q stands, not a determination of Q |
| D-04 | same for BPBO | partly | verdict lowered; Critical → Major | Fig. 3f and 3h: intensity and width phases agree; magnitudes do not |
| D-06 | the model's intensity modulation is absent without coupling | no | verdict lowered to Partially Supported; severity stays Major | Fig. 3d, 3h with Eq. 6: the coupling produces the modulation; an angle-dependent rate is still not shown |
| E-01 | BaPbO3-side band overlap need not give filling equal to y | partly | none; confidence already Medium | — |
| E-05 | the BKBO peak is higher above the Γ value, hence more prominent | no | Contradicted → Partially Supported; Major → Minor; confidence High → Medium | Fig. 4a, 4b: the rise from Γ is larger for BKBO, so only the local sharpness differs; the doping argument on p. 5 rests on height (E-04), which stands |
| E-06 | "reasonable" agreement is hedged; shoulder criterion is a choice | yes | none | — |
| E-07, F-01, F-02 | each is worded as support, consistency or suggestion | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Peak-height argument for a rate modulation not addressed | reply and answer added | group_B, group_C, 06 | B-02, B-03, C-02 | no |
| 2 | Model claims rated as not standing in any form although Fig. 3 shows a qualitative resemblance | lowered as in section 5; draft issue I-2 became Major issue I-3 | group_D, 06 | D-01, D-03, D-04 | yes |
| 3 | "Width pattern is band velocity, not the density wave" omitted Re Σ and the zero-coupling flat intensity | restated | group_D, 05, 06 | D-01, D-06 | D-06 yes |
| 4 | E-05 read "prominent" in one sense only | lowered; moved to minor points | group_E, 06 | E-05, E-07 | yes |
| 5 | D-05 cited a re-implementation correlation that does not test neighbour sheets | removed | group_D | D-05 | no |
| 6 | Numbers in section 2 marked "no" | corrected | group_B, group_E | B-05, B-07, E-04 | no |
| 7 | Intensity contrast described as measured from a "plot baseline" | reworded | group_B | B-01 | no |
| 8 | Blocked-by on claims that are judged on their own evidence | removed or narrowed | group_D, group_E, group_F | D-01, D-03, D-04, E-07, F-01 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 (the paper's reference [19]); no verdict rests on it.
