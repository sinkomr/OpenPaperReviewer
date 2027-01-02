# Verification log

Done in a fresh context: yes (same model and effort as recorded in run.json)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Feigel'man and Skvortsov, arXiv:1112.2874 | abstract | error | misattributed | year corrected from 2012 to 2011; argument unaffected |
| C-014 | Zimmermann et al. 1991 | metadata | could not open | n/a | stays unverified; no negative verdict rests on it |
| C-015 | Villegier et al. 2009 | metadata | could not open | n/a | stays unverified; host refused by network policy |

C-016 to C-022 were checked as records only and stay unverified; no Critical or Major finding or Contradicted verdict rests on them.

Valid: C-001 to C-010, C-012, C-013 (12 sources). Each recorded quotation was found in the downloaded copy by a text match. The passages behind A-03 and A-04 (C-001, C-002), C-007 and C-010 were read again in context. All records matched on lookup after the C-011 correction. The correction notice on C-021 concerns a background citation.

The review's cards for refs [4], [21] and [23] misdescribed how the paper uses them (row 1 of section 6). That is an error about the paper, not about the sources.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01, data/model, ω/Δ0 = 1.3 to 2.0 (S/cm) | 210/30, 290/50, 230/90, 350/200, 390/270, 520/380, 730/710 | 190/29, 297/48, 226/94, 352/203, 391/262, 526/381, 762/704 | separate pixel reading of the Fig. 4 raster | yes, within ±30 |
| E-02, model/data at 1.3 to 1.5 | 14 to 40 percent | 15, 16, 42 percent | 29/190, 48/297, 94/226 | yes |
| B-01, Topic 4 | ħ/τ = 0.076t, l ≈ 30a, k_F l ≈ 55, ratio 0.24 | same | rms = 0.25·√(π/2) = 0.313; 2π·0.1238·0.098 = 0.076; l = 2.28/0.076 = 30; k_F = 1.85 | yes; assumes n = 0.5 counts both spins and a 2D lattice |
| Topic 4 | V = 0.5: l ≈ 7.5a, k_F l ≈ 14 | same | rate ×4 | yes, but it omits V_c (row 4 of section 6) |
| B-08 | widths 6.2, 4.6, 2.3; ratios ≈ 3.8 to the legend | same | half-height abscissa / 0.833 over 1.6, 1.2, 0.6 | yes |
| B-08, Topic 4 | clean ξ0 ≈ 4.6a; about 5.5 correlation areas | same | v_F/(πΔ) = 2.283/(π·0.159); 32²/(π·7.7²) = 5.5 | yes |
| C-03 | ρ(300 K)/ρ(low T) ≈ 0.92; inverse 1.09 | 0.91 to 0.92; 1.09 to 1.10 | inset 1.93/2.11; Fig. S1(a) 4.8/5.25 | yes |
| C-07 | λ_L 0.461 µm; dirty limit 0.40 µm | same | 1/(2π·3450 cm⁻¹); √(ħ/(πμ0σΔ)) | yes |
| C-04 | exp(−Δ/k_BT) ≈ 4×10⁻⁵ | 3.6×10⁻⁵ | Δ/k_BT = 10.2 | yes |
| E-06, I-5 | V_c rms 1.25t; Fermi energy 2.5t above band bottom | 1.253t; 2.55t | √(π/2); 4 − 1.452 | yes |

Images looked at again: Fig. 4 (values and the realization band below 1.7), Fig. 1 (panel f and its legend), Fig. S1. Reading of Fig. 1(f): the legend values are 0.2, 0.6, 1.2, 1.6, and the data points sit at square-lattice distances 1, 1.41, 2, 2.24. The inference that the axis is r in lattice units holds.

## 3. Quotations

All 36 claim texts were matched mechanically: 34 exact, 1 as words only, 1 not found. C-03 and B-08 were checked against the rendered pages. B-08 had dropped the square on ξ∆ in the formula; it is corrected in the registry and the block, and the plain-text match still fails on the superscript layout. Quotations from the paper inside the blocks behind Major findings were compared with the text and agree.

## 4. Consistency

claims.json was rebuilt from the registry and the blocks. Verdicts, severities and confidences agree with the synthesis table. 36 claims: 13 Supported, 12 Partially Supported, 6 Unsupported, 5 Contradicted; 14 Major, 9 Minor, no Critical.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | [20] does keep a hard threshold in an inhomogeneous state, and the paper itself separates E_G from mean Δ and says they coincide in the weak uncorrelated limit | partly | severity lowered Major to Minor | p. 1-2, introduction ("reducing the spectral superconducting gap EG below the average pairing amplitude"); p. 2, "EG = ∆" in the Born-Anderson limit; Fig. 2(a) at ξ_V = 0. Replacing "mean Δ" by E_G leaves every result and conclusion as written; what threatens them (collective modes) is A-04 |
| A-04 | these calculations concern stronger disorder than the films have | partly | answered with evidence; block reworded | — |
| B-01, B-06 | the abstract's point is a broad P(Δ) with a hard onset, and Fig. 1(e) shows the breadth | yes | none | — |
| B-07 | p. 3 gives a general length-scale argument and Fig. 2(a), (b) show the states appear | yes | none | — |
| D-02 | ref. [31] supports 5-20 nm grains | yes | none | — |
| D-04 | twin boundaries are structural defects, where [32] does see gap patches | no | answered in block and ref card; verdict kept, since no map shows it | — |
| E-01, E-02 | the data lie within the shaded realization band | no | answered: below ω/Δ0 ≈ 1.55 the data are above the band, apart from spikes | — |
| E-05 | Figs. 1-2 show the dependence on ξ_V | yes | none | — |
| E-06 | the fitted disorder is stronger than that of Figs. 1-2 and may suit the film | partly | wording narrowed | — |
| E-07 | only order-of-magnitude agreement is claimed | yes (abstract says "consistent with", p. 5 "close agreement") | none | — |
| F-01, F-02, F-03 | the conclusion restricts itself to s-wave and calls THz a probe in a suggestive sense | yes; p. 5 still says "establishes" | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The review said refs [4], [21], [23] are cited for the weakness of collective modes and that [4] and [21] do not support it. The paper cites [4, 21-23] for the preceding sentence (modes may cause subgap absorption); the weakness sentence is unreferenced | A-04 block and registry entry (type now interpretation), I-1, section 6, triage, ref cards 4, 21, 23 (verdicts now Supports) | 01, 02, group_A, 04, 06 | A-04 | no |
| 2 | "Those are more disordered than the paper's runs" holds for V = 0.25 only, not for the fitted potential | restated | group_A, 06 | A-04 | no |
| 3 | A-03 rated Major | Minor; block says what [20] does support; moved from section 3 to section 4 | group_A, 06 | A-03 | severity only |
| 4 | k_F l for the fit used V_u alone and was treated as showing a mismatch with the film | said that V_c's scattering is not estimated | group_E, 05 | E-06 | no |
| 5 | Fig. 2 states no disorder amplitude; the 2D-lattice against 3D-film comparison had no caveat | both stated | group_B, 05, 06 | B-01 | no |
| 6 | Ref. [32]'s exception for structural defects was missing from the synthesis | added | group_D, ref_32, 06 | D-04 | no |
| 7 | Realization band not addressed | added | group_E, 06 | E-01, E-02 | no |
| 8 | B-08 quotation lacked the square on ξ∆ | corrected | 02, group_B | B-08 | no |
| 9 | C-011 year | 2011 | citations.json, 06 | F-05 | no |

Final sweep: after corrections, a search of the phase files found no remaining use of a source marked as an error in its wrong form.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: refs [1] (A-02), [2] (A-02, C-06), [15] and [16] (A-01 wording), [26] (B-02), [27] (B-09), [29] (sample growth, C-01), [30] (D-04), supplement [2] (C-01). None carries a Contradicted verdict or a Critical or Major severity.
