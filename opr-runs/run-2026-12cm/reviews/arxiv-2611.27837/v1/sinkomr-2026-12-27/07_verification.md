# Verification log

Done in a fresh context: yes
Web access: yes (not needed beyond record lookups; the three opened sources were read from the copies downloaded in this run)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Vendik and Zubko 1997 (paper ref. [62]) | none | could not open | — | kept as unverified; B-02 (Minor) notes the intended Eq. 9 is recalled |
| C-005 | Kuanr et al. 2009 (ref. [67]) | none | could not open | — | kept as unverified; nothing rests on it |
| C-006 | Cullity and Graham 2008 (ref. [61]) | none | could not open | — | kept as unverified; nothing rests on it |

Valid: C-001, C-002, C-003 (3 sources). Records match on Crossref (`verify_citations.py`); each quotation was found in the arXiv copy. C-004 to C-006 were missing from the citations table and were added. Works listed only in the Phase 1 triage, and not used to support a statement, were not added. The recollection that STO is tetragonal and twinned below about 105 K (C-03) stays marked as recalled.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01 | Eq. 3 product real; Eq. 4 width term should be a difference | same | det of [[ωp − iκp/2, c],[c′, ωm − iκm/2]]: root ((ωm−ωp)/2 − i(κm−κp)/4)² + cc′ | yes; equations also read on the page image |
| D-02 | about 7% suppression at γ = 0.2 GHz; 0.8 GHz for 30% | 6.6%; 30.0% | numerical eigenvalues, κm = 2, κp = 0.6 | arithmetic yes; the inference from it was wrong (correction 1) |
| D-02 | slope dips 0.075 to 0.047, about 35%, over 1.1 GHz | about 0.072 to 0.051, about 30%, 1.1-1.3 GHz | reading of Fig. 3d at 400 dpi | approximately; updated |
| D-02 (new) | simulated dip in Fig. 5a | about 0.07 to 0.03 GHz/mT, about 0.5 GHz wide | zero crossing of the embedded image's inset, fitted over 0.4 GHz windows | new |
| D-02 | no coalescence interval for γ < 0.35 GHz | none for any γ | with κm ≠ κp the argument of the root has a nonzero imaginary part except at zero detuning | no; corrected |
| D-03 | g about 0.87 GHz | 0.873 | √(0.8² + (1.4/4)²) | yes |
| E-01 | Fig. 6e spacing 1.50, 1.55, 1.69, 1.79, 1.85 GHz at 0 to ±40 V | 1.47, 1.53, 1.67, 1.76, 1.81 (means of ±V) | sinusoid fit to each digitized column; Fig. S21b traces give 1.47-1.89 | yes, within ±0.05 |
| E-01, E-06 | ε ratio 0.66 measured, 0.69 model; ε(4 K) = 18800 | 0.66; 0.687; 18787 | (1.50/1.85)²; Eqs. 6-8 with the temperature term | yes |
| E-03 | 13.7, 14.4, 15.5, 16.5, 17.3 GHz; 70-105 MHz/V | dips at about 13.0, 13.7, 14.6, 15.5, 16.3; 70-100, mean 80 | dip positions in Fig. S21b and Fig. 6e. The stated list follows transmission maxima, not the dips the text speaks of | rates yes, frequencies no; corrected |
| E-03 | model 25 and 100 MHz/V, first and last step | 24 and 96 | mode p = 6 with the model spacings | yes |
| E-04, E-05 | model spacing 2.2 GHz against 1.50 (about 1.5 times) | 2.19; 1.46 | c/(2L√ε), L = 0.5 mm; Fig. S19 caption and image | yes |
| D-05 | 1.1 against 1.35 GHz (5 K); 3.2 against 2.7 GHz (30 K) | 1.1, 1.35; 3.2, 2.65 | Fig. S18 peak and dip positions | yes |
| E-06 | correlation +0.63 matching, −0.46 offset | +0.64, −0.48 | digitized columns of Fig. 6e and 6f | yes |
| E-08 | traces identical, 0.4 px rms; correlations −0.87, 0.98, 0.98, −0.73 | 0.44 px; −0.88, 0.98, 0.99, −0.70 | independent pixel tracing of the embedded Fig. S21a and Fig. 6e | yes |
| B-04 | reference anisotropy field 57-63 mT; predicted 8.0-8.7 GHz | 57-63; 7.9-8.7 | Kittel formula, 28-29.4 GHz/T | yes |
| A-02 | 2Kc/Ms = 37.6 mT | 37.9 mT | 2 × 32.2/1700 T | no; corrected |
| A-04 | volume uncertainty about ±7 | 7.0 | √(0.1² + 0.1² + 0.067²) × 45 | yes |

The figure in `figures/` was opened: it shows the two traces labelled −20 V and −30 V, as its caption says.

## 3. Quotations

All 35 claim texts were matched with `build_claims.py`. 32 are exact. B-04 matches as words only and C-09 and E-04 were not matched; all three were checked by hand and are verbatim across a page break or line numbers in the extracted text. The B-06 quotation and the preceding sentence on p. 6 ("increase") were checked.

## 4. Consistency

No claim differed between its block and the synthesis table before the changes below. `claims.json` was built from the registry and the blocks. The Group E summary counts were updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-03 | "Predominantly" is hedged, and nothing in the conclusions uses the attribution | no | severity lowered, Major to Minor | abstract (p. 1) and sec. 6 (p. 13) make no linewidth or radiative-damping statement; coupling rests on Figs. 3-5 (secs. 4.1-4.2), so those conclusions stand once the attribution is dropped or caveated |
| C-05 | The simulation with a dissipative term reproduces the slope suppression (Fig. 5a) | no | answered with evidence; verdict and severity kept: no fit, and line-shape distortion not excluded | — |
| D-01 | Typesetting errors; the simulation used the dissipative matrix, and γ and g come from measured intervals | partly | severity lowered, Major to Minor | Fig. 5a (p. 10) shows the suppression that the printed Eq. 3 would not give; sec. 4.3 (p. 9) takes γ and g from Δf, not from Eq. 4, so correcting the equations changes no conclusion |
| D-02 | With γ = 0.2 GHz the paper's own simulation shows a slope suppression as strong as the data (Fig. 5a) | no; the review claimed the opposite | finding rewritten; verdict and severity kept, since the simulated dip is narrower than the measured one, the S21 expression is missing and there is no fit | — |
| D-05 | p. 9 states a simplified approach that overestimates coupling | yes | none: the stated limitation concerns coupling strength, not mode frequencies | — |
| E-04 | The comparison is of a trend, and p. 12 notes the model's limits; direction and spacing growth agree | partly | verdict raised from Unsupported to Partially Supported, matching E-05 and the narrower statement the review itself establishes; severity kept | — |
| E-05 | p. 12 states half-wave-only, idealized modes | yes | none: sec. 6 says "successfully captured" without the caveat | — |
| E-07 | p. 11 says the Fe magnetism is unchanged and the coupling terms are held constant; "control of coupling" means of the hybrid spectrum | yes | none: sec. 6 claims control of the coupling, which is not measured | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-02, I-1 and the summary said γ = 0.2 GHz is too small to give the suppression shown, from eigenvalues alone; the paper's simulation (Fig. 5a) gives a deeper one | argument replaced by width mismatch, unstated S21 expression and no fit | group_D, synthesis | D-02 | no |
| 2 | Statement that a coalescence interval is absent only below γ = 0.35 GHz | none exists for unequal widths | group_D, synthesis | D-02 | no |
| 3 | E-03 listed maxima as the tracked mode; "holds only at high bias" | dip positions and rates restated | group_E, synthesis | E-03 | no |
| 4 | D-01 rated Major | Minor; moved to sec. 4 of the synthesis | group_D, synthesis, ref_22 | D-01 | severity |
| 5 | C-03 rated Major | Minor; I-5 moved to sec. 4 | group_C, synthesis | C-03 | severity |
| 6 | E-04 Unsupported, inconsistent with E-05 | Partially Supported | group_E, synthesis | E-04 | verdict |
| 7 | 37.6 mT | 37.9 mT | group_A | A-02 | no |
| 8 | Three sources named in the review were absent from the citations table | added as C-004 to C-006 | citations.json, synthesis | — | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-004 (the intended form of Eq. 9, B-02), C-005 (mentioned under B-06 only), C-006 (the area method's textbook source, A-02). No Major finding or Contradicted verdict rests on them.
