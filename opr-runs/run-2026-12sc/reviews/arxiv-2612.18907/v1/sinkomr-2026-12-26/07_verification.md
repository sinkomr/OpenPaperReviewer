# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Blonder et al. 1982 | abstract | error | unsupported | It was cited for the Dynes-broadened BTK form, which it does not contain. Reworded in C-06 to "standard BTK form with Dynes broadening added"; quotation replaced; status corrected. |

Valid: C-001, C-002, C-003, C-004, C-005, C-007, C-008, C-009, C-010, C-012 (10 sources). `verify_citations.py`: 11 records, 11 match. Full texts of C-001 to C-004 and C-007 were searched for the statements attached to them; abstracts of C-005, C-006, C-008, C-009, C-010 and C-012 were read through api.openalex.org. C-001 was read as the arXiv version; the published version was not opened.

## 2. Numbers

Independent code was written for the BTK model, the BCS gap equation and the pixel reading of Figs. 2b and 3a.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03, E-01, I-1 | 2Δ0/kBTc = 5.4 at 0.60 K | 5.42 | 0.28 / (0.08617 × 0.60) | yes |
| D-03 | BCS with Δ0 0.14, Tc 0.86: 0.135, 0.127, 0.115 meV | 0.136, 0.130, 0.116 | numerical gap equation; the review used a tanh form | yes, updated |
| D-03 | points off by 2.5, 7, about 100 bars | 2.4, 7.5, 86 | bars of 10 % | yes, updated |
| D-03 (new) | weak-coupling best fit, 0.33 to 0.49 K | Tc 0.71 K, Δ0 0.11 meV, χ² 21 for 8 points | Δ0 = 1.764 kBTc; free Δ0 and Tc: χ² 2, Tc 0.54 K, ratio 6.2 | added |
| E-01 | 3.0 to 3.8; 3.4 to 5.1; 4.5 | 3.04 to 3.78; 3.35 to 5.08; 4.51 | ratio at 1.07, 0.86, 0.97, 0.64, 0.72 K | yes |
| C-03, C-06 | stated parameters give 1.125 and 1.205 | 1.125 and 1.205 | own BTK, thermal convolution at 0.33 K | yes |
| C-05, C-06 | scale factor about 0.155 | 0.163 with baseline 0.998 (rms 0.0003); 0.149 with baseline 1 | least squares to the plotted curve | yes, about 0.16 |
| C-05, I-4 | refits give 0.12 to 0.20 meV | 0.15 to 0.21 meV | own refits over windows of 0.18 to 2 mV, baseline 1; rerun of the review's script gives 0.12 only from one of three starting points in one window, with a slightly worse residual than the 0.15 solutions | no: corrected to 0.15 to 0.2 |
| D-02 | raw dips 0.31 to 0.38 mV, peaks about 0.12 to 0.18 mV, up to 0.60 K | dips 0.31 to 0.39, peaks 0.12 to 0.19 | pixel reading of the figure file | yes |
| D-02 | at Z 0.52, Γ 0.055, small gaps give one maximum | maximum at zero bias at 0.55, 0.57, 0.60, 0.61, 0.64 K | own BTK | yes (a larger Z can give split maxima; said in I-5) |
| D-01 | dip depth 0.022 to 0.0035 between 0.33 and 0.60 K | 0.021 to 0.002 | pixel reading | no: corrected |
| C-02 | 50 µΩ, 40 A | 50 µΩ, 40 A | 1/20 000 S; 2 mV / 50 µΩ | yes |
| Methods, Topic 5 | second derivative 50 to 200 | 90 to 375 depending on smoothing | finite difference on digitized data | reworded to "order 100 or more" |

## 3. Quotations

All 30 claim texts were matched with `build_claims.py --paper plain.txt`: 25 exact, 1 as words only (D-03, symbol ∆(T)), 4 not found (A-04, A-05, B-02, C-04). The four were checked by hand and are verbatim; they are split by hyphenation, a footnote or a column break.

## 4. Consistency

`build_claims.py` rebuilt `claims.json` from the registry and blocks after the changes; no problems. The synthesis table was updated for C-06, D-03, D-05 and E-01.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-03 | The claim is limited to low temperature and to "broadly consistent"; the line is a guide; the junction Tc may be about 0.7 K, where a weak-coupling curve comes closer. | in part | answered with a fit (above); confidence High to Medium, because the rescue fails only by a moderate misfit and the bars have no stated origin; Contradicted and Critical kept | — |
| E-01 | The claim is only "consistent with"; Tc choice is stated; the junction Tc lies between 0.64 and 0.97 K, which includes 0.86 K and allows 3.5. | no: the review treated the junction Tc as about 0.6 K | verdict Unsupported to Partially Supported; severity Critical to Major | Sec. III (ratio sentence with both Tc values; "increasingly difficult to resolve reliably") with Figs. 1 and 3a (signal at 0.64 K, flat at 0.97 K). A narrower form stands: weak coupling is allowed, not shown. |
| E-02 | Only "broadly" consistent. | yes | summary reworded; Major kept | — |
| C-02 | "Consistent with" is weak, and junction-specific contributions are acknowledged (Sec. III). | yes | none: dips two thirds of the peak height are not analysed | — |
| C-03 | "Reasonably well described" refers to the dominant central features, which the text says (Sec. III). | yes | none: the dips are not named and the scale factor is not stated | — |
| C-05 | The value is given as approximate and matches the raw peaks near 0.15 mV. | yes | none; refit range narrowed to 0.15 to 0.2 meV | — |
| C-06 | A weight factor is normal in soft contacts, and with it the stated values reproduce the curve. | in part | verdict Unsupported to Partially Supported; Major kept | Fig. 2b: the stated values fit the curve once scaled (Phase 7 calculation) |
| C-08 | The paper points to Fig. S1; its absence is a limit of this review. | yes | none | — |
| D-02 | A closing gap is expected physically, and thermal smearing can hold peak positions. | yes | none | — |
| D-05 | Fits are drawn at every temperature. | no | verdict Unsupported to Partially Supported; Major kept | Fig. 3a solid lines; the narrower statement is that a single-gap curve is drawn at each temperature |
| E-03 | Raw spectra are a direct measurement. | yes | none | — |
| E-04 | Anisotropy caveat is stated. | yes | none: the caveat does not cover scale factor or Tc | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-01 took the junction Tc to be about 0.6 K, though its signal persists at 0.64 K and no data exist up to 0.97 K | block rewritten; Major, Partially Supported, Medium | group_E, synthesis | E-01, E-02 | yes: E-01 |
| 2 | Refit range 0.12 to 0.20 meV and "±25 %" | 0.15 to 0.2 meV | group_C, 05_methods, synthesis | C-05, C-06 | no |
| 3 | C-06 did not say the stated parameters reproduce the curve when scaled | added; verdict changed | group_C, 05_methods, synthesis | C-06 | yes |
| 4 | D-05 judged a method statement Unsupported although fits are drawn | Partially Supported | group_D, synthesis | D-05 | yes |
| 5 | D-03 comparison leaned on 0.60 K, outside the range the paper relies on; authors' best rescue not tested | uses 0.49 K; fits and reply added; confidence Medium | group_D, synthesis | D-03 | no (confidence only) |
| 6 | "Suppression complete near 0.6 K"; dip depth 0.0035 at 0.60 K | "weak by 0.6 K"; about 0.002 | group_D, synthesis | D-01 | no |
| 7 | BTK 1982 cited for Dynes broadening | reworded; quotation replaced | group_C, citations.json | C-06 | no |
| 8 | Second-derivative estimate 50 to 200 | order 100 or more | 05_methods | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. The books [7] and [11] were not read and nothing rests on them.
