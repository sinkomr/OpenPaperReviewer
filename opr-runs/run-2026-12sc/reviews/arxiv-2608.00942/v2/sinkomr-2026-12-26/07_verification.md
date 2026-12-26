# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error. None could not be opened among those a Critical or Major finding or a Contradicted verdict rests on. Refs [5] and [10] were read as abstracts only. Records were looked up with `verify_citations.py`: 17 match; 7 entries have no identifier; C-001 is a Zenodo (DataCite) DOI that Crossref does not hold, and the record itself was read. Quotations for preprint-read sources were matched against the preprint text.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none | — | — | — | — |

Valid: C-001, C-003 to C-014 (13 sources). Unverified and not relied on: C-015 to C-017, C-019 to C-027.

## 2. Numbers

Recomputed with scripts written for this phase, from the deposit workbooks and the figure images in the PDF.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, I-1 | Fig. 4a = deposited phase on an even grid; factor 0.8-0.95 and smooth background | scale 0.97-1.00, constant offset only, residual 0.42-0.75° | least squares of digitised trace against phase on grid; ends fitted 1-3 K below first and last reading | finding yes; description corrected |
| C-02 | not reproduced on recorded T (1.0-2.5°) | 2.7-7.9° with offset and line; 0.8-3.1° with quadratic or cubic, scale then 0 to -0.6 or 0.2 | same fit against Tcell and Tblock | yes, stronger |
| C-02, I-1 | rows at 150/162/184/194 K recorded at 263/233/237/223 K | plain first-to-last grid 262.5/232.6/236.8/223.2; fitted grid 264.6/235.0/239.4/224.4 | row nearest each plotted value | updated to the fitted grid |
| C-02 | features "fall from 263 to 223 K" | no clear phase break at recorded T at 43 and 55 GPa; turns near 235 and 224 K at 50 and 60 GPa | local slopes of phase against Tcell | no, corrected |
| A-05, I-3 | amplitude departures at most 0.7-2.0 %; 8-9 % for 50/50 | 0.8-2.6 % at plotted values; up to about 6 % at the rows' recorded T; 7.6-9.2 % for 50/50 | quadratic fit within ±25 K, peak to peak of smoothed residual | no, corrected |
| C-01 | no step or break at plotted or recorded T | step near 249 K (43 GPa), slope change near 224 K (60 GPa) | raw amplitude against Tcell | no, corrected |
| B-02 | χ″ baseline departs from a line by 4.6-5.0 | 4.59-4.99 (22, 31, 39 GPa); 50/50 baselines curved | line fit to deposited baseline | yes |
| B-05 | recorded onsets 107-110 K; grid differs by up to 63 K | arrow rows 108.7, 109.2, 108.5, 109.0 K; 63.2 K | row of the plotting column at each arrow | yes, sharpened |
| C-04 | norm = -3.96 raw + 1.475, 19.0 raw + 0.08, 9.5 raw - 0.88 | -3.957, 19.04, 9.531 | linear fit of columns | yes |
| C-04 | 25 GPa starts 127.5 K; 6.7 K difference at 60 GPa | 127.48 K; 6.7 K | read from columns | yes |
| C-05 | 15.5 K and about 11 K | 194.0 - 178.5 = 15.5; 109 - 98.2 = 10.8 | arrow values checked on the figure | yes |
| D-01 | zero at 0.27; -2.0 and -9 | 0.160 + 1/sqrt(82.6) = 0.270; 1 - 82.6 × 0.19² = -2.0; 1 - 82.6 × 0.36² = -9.7 | Eq. 2 | -9 corrected to -9.7 |
| A-03 | 350 Ω, about 3 mH | 21.6 Ω/m × 15.8 m = 342 Ω; 2.98 mH | copper resistivity, Wheeler formula (3 mm length assumed) | yes |
| B-01 | thermometers differ by 3-5 K | medians 3.2-4.6 K | Tcell - second sensor | yes |

The Fig. 4b traces at 0.1, 48 and 60 GPa follow recorded Tcell (digitised comparison), and the Fig. 2 plotting temperatures equal Tcell, so the temperature finding is confined to Figs. 3 and 4a and what is drawn from them.

## 3. Quotations

All 29 claim texts were compared mechanically with the paper: 21 exact, 8 matching as words only (A-04, A-05, B-01, B-05, D-02, D-03, D-04, E-02; the differences are symbols, subscripts and line breaks), none missing. Those of the eight with a Critical or Major finding (A-05, D-04, E-02, B-05) were compared by eye with the extracted text and agree apart from symbols and line breaks.

## 4. Consistency

`claims.json` was built from the registry and blocks. The synthesis table was updated for B-02 and C-01. No other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 | Another thermometer record or processing justifies the axis | yes | answered with evidence (no other temperature column in workbooks or, by name, project files; RF and AC use Tcell) | — |
| C-03 | The 60 GPa RF step is on recorded temperature at 175-178 K | partly | answered with evidence | — |
| E-01 | RF alone exceeds 164 K | yes, I-4 | answered with evidence | — |
| C-01 | For small samples drive levels favour the phase, so weak amplitude is expected; both channels have features at the same places | no | verdict lowered to Unsupported; severity lowered to Major | Sec. II.B, p. 3 (phase SNR for the smallest samples): a missing amplitude maximum alone does not remove the phase measurement; what defeats the values is the axis (C-02) |
| A-05 | Same passage | yes | kept: the stated criterion is two-channel | — |
| B-02 | No Tc is read from χ″; χ′ baselines are linear | no | severity lowered to Minor | Fig. 2a and Sec. III, p. 4: onsets come from χ′ with a linear baseline, reproduced by the deposit, so every conclusion stands |
| B-04 | Fig. 5 points near 23 GPa lie below those at 10-22 GPa and on Chen's curve | yes | none; headline claim needing traces stays Major | — |
| B-05 | No rise is seen on either axis | yes | kept: the drawn fall at 44 GPa does not stand | — |
| C-04, C-05 | Steps are visible; Fig. 5 has a 175 K point near the RF value | yes; 175 K is still 3.5 K below the RF value, not above | none | — |
| D-01 | The paper calls the DFT qualitative and attributes departure from Eq. 2 to other mechanisms | partly | answered with evidence: 15 GPa lies below the second rise | — |
| D-04 | Wording is "suggest" and "may be understood"; the second rise stands | yes | kept Critical: the second rise is claim D-02 and shows neither a transition nor a dome, and the rubric requires Critical for an Unsupported headline claim | — |
| D-05 | Analogy from a related cuprate | yes | none | — |
| D-09 | "Consistent with" is weak wording | yes | none | — |
| E-02 | Two methods were applied to 60 GPa | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 4a reproduction described as scaled with smooth background | unit scale plus constant; grid ends and row temperatures restated; warming-rate observation added; figure redrawn | group_C, 05_methods, 06_synthesis, figures/fig4a_temperature_axis.png | C-02 | no |
| 2 | Said no amplitude feature at recorded temperatures; residual percentages off | small step and slope change reported; 0.8-2.6 % against 7.6-9.2 % | group_A, group_C, 05_methods, 06_synthesis | A-05, C-01 | C-01: Contradicted to Unsupported, Critical to Major, High to Medium |
| 3 | B-02 rated Major although no conclusion depends on it | Minor; moved to minor points | group_B, 06_synthesis | B-02 | severity only |
| 4 | "Phase features fall from 263 to 223 K" not true at 43 and 55 GPa; "traces slope strongly everywhere" not true of Fig. 4a | rewritten | group_C, group_A | C-02, A-05 | no |
| 5 | 60 GPa RF step on recorded temperature not acknowledged; missing deposit range above 226 K; 284 K step is of opposite sense | added | group_C, group_E, 05_methods, 06_synthesis | C-03, C-04, C-06, E-01 | no |
| 6 | Eq. 2 value -9; D-01 argument ignored the paper's reading of the departure | -9.7; argument restated at 15 GPa | group_D, 06_synthesis | D-01 | no |
| 7 | A-04 sentence on the expected sideband was garbled | rewritten | group_A | A-04 | no |
| 8 | "Regridded" heading described a process | heading states what is observed; "hand-drawn" removed | group_A, 06_synthesis | B-05, A-05 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-015 and C-019 (refs [13], [15]) underlie only checklist items P-23 and P-24, marked as unverified judgement. C-016, C-017 and C-020 to C-027 are named as not read; no verdict rests on their content. Ref. [5] (abstract only) underlies B-04 and D-02 together with the paper's own data.
