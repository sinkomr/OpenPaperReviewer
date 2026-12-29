# Verification log

Done in a fresh context: yes
Web access: yes (some hosts could not be resolved from this session)

## 1. Sources

Every source cited in phases 1 to 6 has an entry in `citations.json`. Record lookup (`verify_citations.py`): 8 matches.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Idriss 2021 | metadata | could not open | none | stays unverified; no verdict rests on it |
| C-006 | Murugan et al. 2026 | metadata | could not open | none | stays unverified; A-10 stays Cannot Evaluate |

Valid: C-001, C-002, C-003, C-004, C-007, C-008 (6 sources). C-001 reopened at PMC (published version): quotation present, no tunnelling between filaments described. C-003 and C-004 abstracts reread from OpenAlex. C-002 and C-007 quotations matched in the preprint text. C-008: the passage is about Mn intermetallic compounds whose Mn 2p positions are reported unshifted from pure Mn; the quotation and note now say so.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, Fig. 2 ratios | mostly 20 to 90 | 10 to 127 | LRS/HRS current at ±0.2, ±0.5 V by pixel reading; 110 nm cycle 1000 gives 90 to 127 | yes |
| B-03, Fig. 8 labels | 75, 75, 80, 120, 110, 110 | same | read from figure | yes |
| B-03, Figs. S4b/S5b | 92, 50, 80, 120, 51, 186 | same | 5800/63, 1350/27, 2550/32, 2400/20, 8700/170, 12100/65 | yes |
| B-04, HRS change | 5 to 10 times | 2 to 4 (25 nm), 4 to 8 (110 nm) | cycle 1 / cycle 1000 HRS current | no, corrected |
| C-04, Fig. 3k Vo··/Oo | about 0.15 | about 0.2 | height × half-height width at 600 dpi: (49 × 150)/(296 × 120) = 0.21 | corrected; still far from 0.86 |
| E-01, Fig. 4b sim/exp | HRS 0.81 to 0.23; LRS 1.10 to 1.28 | same | pixel reading, e.g. +1.0 V 1.91/8.35 mA | yes |
| E-04, Eqs. 1-2 | ξ 0.550, 0.657, 1.07 eV; Vp 0.4025, 0.540 V | same | kT(ln r + r/√8), r = N/1e20, T = 300 K | yes |
| E-05, Eq. 7 at 0.8 V | about 1e37 A | 9.6e36 A | x = 0.5 × 0.8/0.4025; 2.14e-3 x exp(1.47e4 (1 − x)); printed form checked on the page image | yes |
| E-05, peak width | about 16 mV | 15.6 mV | half maximum of (x e^(1−x))^m | yes |
| E-05, κ | m* = 0.5; 3.07, 2.90 nm⁻¹ | same | √(2 m* φ)/ħ, φ = 0.20 eV; 0.5 mₑ gives 1.620 nm⁻¹ | yes |
| E-05, windows and Vset | 39.9, 51.7 mV; 0.819, 1.101 V | same | Eqs. 11 and 9 with g_tun = 0.8 nm | yes |
| A-01 | 0.50 and 0.54 Å/pulse | same | 25/500, 870/16000 | yes |

The figure `figures/fig3k_3d.png` had lost the axis label and sample names of panel d; it was cropped again from the page.

## 3. Quotations

All 41 claim texts matched the paper's text (`build_claims.py`): 38 exact, 3 as words only (A-02, C-08, E-05; symbols and superscripts), 0 not found. Short quotations used in Major and Critical blocks ("placed at measured bias", "numerical proof of concept", "restricted to V < 0", "the possibility of such a conduction process") are in the paper.

## 4. Consistency

Verdict, severity and confidence agree between blocks, synthesis appendix and `claims.json` (rebuilt from the blocks).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-10 | Forming is "usually" needed (p. 10), so forming-free is itself an enhancement | no | answered in block: not like for like; no comparison device | — |
| C-05 | As-grown films are the before-switching baseline; the Conclusion says only "plausible defects" | partly | kept Critical: abstract says "evidently observed"; baseline lacks electrode processing and probing; XPS cannot see a filament | — |
| C-09 | Composition follows from doping, vacancies and XPS | yes | none | — |
| D-02 | Spike matches a model; Conclusion claims only a possibility; model is a proof of concept | partly | kept Critical: abstract says "observed"; the proof-of-concept caveat (p. 18) concerns bidirectional filament dynamics. Added the paper's statement that the SET spike disappears after 10 cycles in the thinnest films | — |
| D-03 | Reset steps and bumps recur | yes | none: recurrence is not evidence of tunnelling | — |
| E-02 | Loop shape and spike are reproduced; proof of concept | yes | none | — |
| A-07 | The paper says the signal is very weak | partly | none: it still says the valence is "evidently observed" | — |
| A-08 | The claim says only "expected" | yes | none: narrower form already given | — |
| B-03 | "10²" is an order of magnitude; labels are 75 to 120 | no | answered in block and synthesis; still Major, since "over 10²" and "across 10³ cycles" are not shown | — |
| B-04 | Six devices still switch at cycle 1000 | yes | number corrected | — |
| B-09 | Multi-step reset shows intermediate states | yes | none | — |
| C-02 | "Dominant" is relative to metallic Mn | yes | none: Mn4+ exceeds Mn3+ in both fits | — |
| C-03 | Energies match metallic Mn | yes | none | — |
| C-04 | Vo· grows, so vacancies accumulate | no | answered in block; the plotted Vo··/Oo ratio still does not follow | — |
| C-08 | The sentence is hedged ("could possibly") | partly | kept Major: the model relies on Ti2O3 "as noticed from XPS" (p. 17). Ti fit and Table S1 description corrected | — |
| D-01 | Text reports recurrence over 1000 cycles | yes | none | — |
| D-04 | Labels only; the model uses donor and acceptor correctly | no | severity lowered to Minor | p. 17 (Nd for the vacancy filament, Na for the metal-ion filament) and Eqs. 1-2, symmetric in the two: correcting the labels leaves every conclusion standing |
| D-05 | Each sweep ends at positive top bias, which draws Mn′Ti to the top | no (the review asserted a conflict) | conflict removed; kept Major because the rise is not quantified | — |
| E-01 | A single read voltage might agree | yes | none: no voltage in Fig. 4b gives 0.4% in both states | — |
| E-04 | Densities of this size are plausible for filaments | yes | none: they are fit outputs | — |
| E-05 | Typographical errors; Eqs. 9 and 11 reproduce the table | yes | none: the simulation cannot be reproduced from the paper | — |
| E-06 | Figs. 2 and 8 do show resistance rising with thickness | no | verdict lowered (Contradicted to Partially Supported), severity Minor, confidence Medium | Fig. 2a-c (the comparison the paper names) and initial values in Fig. 8: the broad trend holds apart from 220 nm and cycle 1000; no conclusion rests on strict monotonicity |
| E-07 | Gap changes the window; the variability account is a hypothesis | no | severity lowered to Minor; verdict kept | p. 22 ("It could be hypothesized") and Sec. 4, which does not use g_tun or set-voltage variability |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-06 judged Contradicted from Figs. S4b, S5 alone | Rewritten using Figs. 2 and 8 | group_E, synthesis, claims.json | E-06 | yes: Contradicted/Major to Partially Supported/Minor |
| 2 | E-07 rated Major | Minor; spike height rises slightly with g_tun | group_E, synthesis, claims.json | E-07 | severity |
| 3 | D-04 rated Major for swapped labels | Minor | group_D, synthesis, claims.json | D-04 | severity |
| 4 | Stated conflict in Mn migration direction | Removed | group_D, methods, extraction, synthesis | D-05 | no |
| 5 | Vacancy ratio "about 0.15" | About 0.2, with the Vo· growth noted; figure re-cropped | group_C, synthesis, figure | C-04 | no |
| 6 | Ti fit and Table S1 described wrongly (Ti3+ "components not shown") | Small shoulder noted; table puts main-peak energy under Ti3+ | group_C, methods, synthesis | C-08 | no |
| 7 | HRS change between cycles overstated | 2 to 4 and 4 to 8 times | group_B | B-04 | no |
| 8 | "No unswitched control" for XPS | "No unswitched-electrode control" (as-grown films exist) | synthesis | C-05 | no |
| 9 | Replies not addressed | Added to blocks | group_B, group_D, group_E, synthesis | B-03, B-07, B-10, C-04, D-01, D-02, E-05 | no |
| 10 | C-008 quotation did not mention the metal | Quotation and note extended | citations.json | C-03 | no |

Final sweep: no source was marked as an error, so none is left in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (ref. 37), only the description of what the paper cites it for in C-04; C-006 (ref. 12), A-10 (Cannot Evaluate) and the reference card. No Contradicted verdict or Critical severity rests on either.
