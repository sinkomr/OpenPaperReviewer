# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Records: `verify_citations.py` matched all 11 entries with identifiers that were in the table (C-001 to C-011). C-012 has no identifier. C-013 and C-014 were added in this phase and checked on Crossref. Quotations: C-001, C-002 and C-004 found mechanically in the saved full text; C-003 checked by hand (superscripts break the match); C-006 to C-011 found in the OpenAlex abstracts. No source was found in error.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Lim et al. 1999 | metadata | could not open | none | kept unverified; D-05 stays Cannot Evaluate |
| C-012 | Research Square rs-10926472 | none | could not open (network policy) | none | kept unverified; no judgement rests on it |
| C-013 | Zaikov et al. 2000 | metadata | not opened | none | added (was named without an id) |
| C-014 | Guo and Zhang 2008 | metadata | not opened | none | added (was named without an id) |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008, C-009, C-010, C-011 (10 sources).

## 2. Numbers

Figure values re-read from the embedded Fig. 3a, 3b, 3d, 2b and 4a images (about ±15 % on slopes, ±0.5 kOe on fields).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01 slopes, 300 to 240 K | 350-500 ppm/T | 350-500 (steepest single segments up to 560) | 300 K (56-10)/1 kOe = 460; 290 K 50/1 = 500; 280 K 460; 270 K 370; 260 K 350; 250 K (88-50)/1 = 380; 240 K 400 | yes |
| D-01 plotted peak / slope | about 10 | 9.8-10.3 | 4500/460, 4900/500, 4600/460, 3700/370, 3600/350, 3800/380, 3950/400 | yes |
| D-01 integral of Fig. 3d / step, 300 to 250 K | 9.0-9.7 | 9.0-10.1 (upper value depends on including baseline points) | sum of points × 0.05 T; 290 K: 657-678 ppm over 70 ppm | yes |
| D-01 highest plotted point | about 4900 | about 4900 (290 K) | Fig. 3d | yes |
| D-03 ratio to Mn3Sn | 30-50 | 23-50 | 350/15 to 500/10 | no: changed to 20-50 |
| D-06 | 1700 ppm/T | 1700 | 0.17 ppm/Oe × 10^4 | yes |
| C-07 peak / M / MR at 240 K | 38.5 / 34.5 / 32.5 kOe | same | Figs. 3d, 2b, 3b | yes |
| C-07 Fig. 3c value at 240 K | 34.1 kOe | 34.1 (H_SR 33, H_MR 31) | Fig. 3c | yes |
| F-02, F-03 line fits | χ² 0.81, 1.65 | 0.81, 1.65 | weighted least squares, 9 points | yes |
| C-01 sweep differences (40 kOe minus 0) | -110 (320 K), -370 ppm (350 K) | about -110, -360 | Fig. 4a pixel reading | yes |
| F-01 shift | 0.73±0.25 cm^-1 | 0.73±0.25 | 201.39-200.66; √(0.16²+0.19²) | yes |
| A-02 excess of Mn, Sn | 10-14 % | 9.5 %, 14 % | 6.57/6, 6.84/6 | yes |

## 3. Quotations

All 36 claim texts were matched against the paper text by `build_claims.py`: 34 exact; C-08 and E-03 not matched because of words broken across lines ("fieldinduced", "spinreorientation" in the extraction). Both were read in the text and are verbatim.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` was left after rebuilding `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 (Critical) | Fig. 3a, not 3d, could be mis-scaled | yes in part: abstract gives 120 ppm, and Fig. 4a steps are of order 100 ppm, which a tenfold larger strain would not fit | none; verdict and severity hold | — |
| D-02 (Critical) | [29] is a laboratory alloy; commercial Fe-Ga may be below 500 ppm/T | partly | answered with evidence: Fig. 4b of [29] gives about 500-800 ppm/T even for undoped samples | — |
| D-04 (Critical) | 500 ppm/T may still rank high | yes: no comparison supports a ranking | none | — |
| F-04 (Critical) | Error bars are conservative; the energy points scatter much less and show a break | no | answered: on scatter alone the break is marginal (F = 5.1 against 5.8 at 5 %), linewidth shows none; confidence High to Medium | — |
| D-03 (Major) | 500 still far exceeds Mn3Sn | yes | none; headline claim holds only against one linear coefficient | — |
| F-02 (Major) | as F-04 | no | answered in block; confidence High to Medium | — |
| F-03 (Major) | The dip is visible in the points | yes | none | — |
| C-07 (Major, headline) | Fig. 3c shows the three fields agree within about 3 kOe | partly | answered with evidence: Fig. 3c does not give the peak position the claim names; peak minus MR is 6 kOe at 240 K; confidence High to Medium | — |
| C-01 (Major) | The conclusions use isothermal steps and transition temperatures, not differences between sweeps | no | severity lowered to Minor | Fig. 3a (sharp systematic steps on single isotherms), Figs. 2b and 3b (independent step fields), Fig. 4a (step temperatures). No headline claim has to change, so by the rubric this is a caveat |
| G-02 (Major) | A 60-130 ppm step near room temperature is a useful basis | yes: "giant" and device suitability rest on D-01 and untested reversibility | none | — |

Contradicted verdicts: D-01, D-02 as above. E-01 re-read on Fig. 4a (dip of about 15-20 ppm near 125 K): holds. F-05: the reply "both are near TSR" (p. 9; shaded bands of Fig. 4c,d) is sound, because neither feature is resolved; verdict changed from Contradicted to Unsupported.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-05 judged Contradicted from positions of unresolved features | Unsupported, confidence Medium | group_F, synthesis | F-05 | yes |
| 2 | "Nothing is left for a second slope"; scatter argument not addressed | added the test; confidence Medium | group_F, synthesis, methods | F-02, F-04 | no |
| 3 | C-01 rated Major though no conclusion changes | Minor; synthesis item I-4 moved to Section 4 | group_C, synthesis | C-01 | no (severity) |
| 4 | Authors' Fig. 3c agreement not stated | added; confidence Medium | group_C, synthesis, methods | C-07 | no |
| 5 | Ratio to Mn3Sn did not cover the slope range | 20-50 | group_D, synthesis | D-03 | no |
| 6 | "About 200 ppm for oriented material" overstated [29] | 188 ppm, directionally solidified sample | group_C | C-06 | no |
| 7 | Fe-Ga comparison relied on one doped alloy | added undoped values of [29] | group_D | D-02 | no |
| 8 | Two earlier studies named without citation ids | added C-013, C-014 | citations.json, checklist, synthesis | none | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (the Terfenol-D 13000 ppm/T value, D-05; not used for any Critical or Major finding); C-012 (only that the preprint exists; no novelty judgement); C-013 and C-014 (only that [20] lists earlier work).
