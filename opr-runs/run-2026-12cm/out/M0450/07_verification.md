# Verification log

Done in a fresh context: yes (a separate agent with the phase files, not the reasoning behind the review)
Web access: yes

## 1. Sources

Record lookup (`verify_citations.py`): 10 of 10 entries in `citations.json` match; 58 of 58 identified references of the paper match. Quotations were compared with the arXiv texts the review opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Regge 1972 | metadata | could not open | — | stays unverified; B-04 remains Cannot Evaluate |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-010 (9 sources, read as arXiv versions). C-001's quotation was checked by eye (math symbols defeat the text match). C-010's recorded quotation did not show what it was cited for and was replaced (correction 6).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-2, D-02: k_BT/h | 917 Hz | 917 Hz | 44 nK × k_B / h | yes |
| I-2, D-02: single-mode S maximum, ε_dd = 0.6 and 1.8 | ≤1.5; ≤4.6 | 1.48; 4.74 | Eqs. (1)–(2), η_dd = 4.2, k_BT/ħω_z = 4.75 | 1.8 value corrected to ≤4.7 |
| I-2: compressibility S(0) | 0.6–2 | 0.6 (single-mode) to about 1.8 (TF axial, μ minus zero-point) | 917 / (⅔ × 773) = 1.8 | yes |
| I-2: data at ε_dd = 0.6 (Fig. 3a) | 5–9; maxima 8.6 to 21.8 | 8.6, 11.8, 16.8, 21.8 at kℓ_z 0.45, 0.45, 0.73, 0.81 | read from figure | yes |
| I-2: at kℓ_z = 5 | about twice non-dipolar | data 1.8–2.1; line 0.87 | non-dipolar Eq. (2), μ = 640 Hz | yes |
| D-07: Δ² from each maximum | 0.11, 0.08, 0.15, 0.14 | 0.11, 0.08, 0.15, 0.14 | 4.75 (kℓ_z)² / S | yes |
| D-07: at kℓ_z ≈ 1.17 | reproduces inset | 0.76, 0.55, 0.39, 0.30 | same formula | yes |
| D-07/D-08: inset points | 0.78 to 0.30 | 0.78, 0.80, 0.55, 0.38, 0.30 | read from Fig. 3a inset | yes |
| D-08: Eq. (1) at kℓ_z = 1 | 1.5–3.8 | 1.50–3.78 | 0.319 + 2.1/ε_dd | yes |
| C-05: GP and data at ε_dd = 1.47 | 1.77, 1.56; excess 40% high | 1.76, 1.56; 35–38% | 0.76/0.56 − 1 | corrected to about 35% |
| D-11: model share of edge excess | 30–40% | 31–39% | Fig. 3c end points | yes |
| B-02: μ/ħω_z | 3–8 | 2.5–4 | (μ − ħω_z/2)/ħω_z at each trap frequency | no, corrected |
| D-06: MTF² in fit window | 0.6–0.36 | 0.56–0.36 | paper's MTF at kℓ_z = 2.1, 3.4 | corrected |
| D-09: √(2k_BT/ħω_z) | 3.08 | 3.08 | √(2 × 4.75) | yes |
| C-03: μ ratio; healing length | 2.2; 0.22–0.32 µm | 2.17; 0.22–0.32 µm (zero-point removed) | ħ/√(mμ) | yes |
| A-05: recoil distances | 110 nm, 1.1 µm | 110 nm, 1.13 µm | stated formulae | yes |
| E-05: annulus minus disc contrast | 0.05–0.1 | about 0.04–0.14 | read from Fig. 4c | corrected to 0.05–0.15 |

## 3. Quotations

All 36 claim texts were matched by `build_claims.py`: 23 exact, 6 as words only, 7 not found. The 13 inexact ones fail through symbols, line breaks and two-column interleaving. A second match against `pdftotext -raw` left only A-05, D-09 and E-04 unmatched; all three were read in the paper's text (p. 8, p. 4, pp. 4–5 around the Fig. 4 caption) and agree apart from symbol layout.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. The synthesis table was updated for C-05, D-04 and D-05; no other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-05 (was Major) | The discrepancy is plotted openly; η_dd sweep and ε_dd ≤ 1.0 agree; no result rests on the GP heights | partly | severity lowered to Minor | Fig. 2a, 2b and insets: peak and growth are measured directly, so the conclusions stand; only "good agreement" needs "up to moderate ε_dd" |
| C-06 | The dip below n0 at 3–5 µm is an oscillation that a 1/x tail cannot give; GP uses the full kernel | partly | answered with evidence; Major kept | — |
| D-02 | The estimates are quasi-2D, which understates softening | partly | ε_dd = 1.8 comparison no longer used as evidence; the ε_dd = 0.6 gap remains; Major kept | — |
| D-04 | Growth with ε_dd under identical processing, with curves coinciding at high k, shows a large dipolar effect | no | verdict raised from Unsupported to Partially Supported; Major kept | Fig. 3a: peak 8.6 to 22 across ε_dd. The gap to the non-dipolar line still does not measure softening |
| D-05 | Δ ≲ √(μħω_z) is far below k_BT, so thermal occupation outweighs zero-point | partly | verdict raised from Unsupported to Partially Supported; Major kept (same root as D-02) | p. 4, Eq. (2) and the Δ bound: thermal over quantum holds at 44 nK; equilibrium origin is not shown |
| D-11 | The paper says linear response is not quantitative and reports the underestimate | no | added to I-3; Major kept, because the equilibrium input and cut-off are not covered by that caveat | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | μ/ħω_z given as 3–8 (501 Hz value divided by 193 Hz) | 2.5–4 | group_B | B-02 | no |
| 2 | Wilson et al. sentence attributed to the abstract | introduction | group_B | B-04 | no |
| 3 | C-05 excess "about 40%", GP 1.77; Major | about 35%, 1.76; Minor; I-2 (old) moved to minor points | group_C, synthesis | C-05 | severity only |
| 4 | S estimate at ε_dd = 1.8 used as evidence, value ≤4.6; "equilibrium allows" | ≤4.7, stated as not decisive; wording now "estimate" at weak dipolar strength | group_D, synthesis, 05_methods | D-02 | no |
| 5 | D-04 and D-05 rated Unsupported although a narrower form is shown | Partially Supported | group_D, synthesis | D-04, D-05 | yes |
| 6 | C-010 quotation did not show a harmonic trap | replaced with the abstract's sentence | citations.json | F-02 | no |
| 7 | MTF² range; annulus–disc contrast offset | corrected | group_D, group_E | D-06, E-05 | no |
| 8 | Run record gave one effort for all phases | Phase 7 recorded separately as shown to that agent | run.json, synthesis | none | no |

Final sweep: no source is marked as an error; a search of the phase files found no remaining copy of the corrected values.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (Regge 1972): B-04 (Cannot Evaluate) and the attribution of the linear-response construction in D-10.

Note added after Phase 7: the separate run-record entry for Phase 7 (row 8) was merged back. The tool's session record gives the effort level as medium for the session in which the Phase 7 sub-agent ran; the figure 1.5 shown to that agent is taken to be the same setting in numeric form (an inference).
