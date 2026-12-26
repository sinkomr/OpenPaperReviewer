# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Homes et al., erratum, Physica C 432, 316 | metadata | could not open | — | stays unverified; cited only as existing |

Valid: C-001 to C-007 (7 sources). Records looked up with `verify_citations.py`: 8 of 8 match (two needed the year added to the reference text). Quotations for C-001, C-002, C-005, C-006 and C-007 matched the extracted text mechanically; C-003 and C-004 run across two-column layouts and were checked by eye. C-001 was also read at S4, S5, S7 and Figs. 2 to 3.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05, C-06 | exponents 0.57→0.69 (19.3 THz) | 0.55→0.67 | Fig. 4a re-digitised; the earlier y-axis zero was about 3 units off | no, corrected |
| C-05, C-06 | 0.60→0.72 (16.5 THz) | 0.60→0.72 | Fig. 4d re-digitised | yes |
| C-06 | 28%, 30% of shortfall | 27%, 29% | (0.67−0.55)/0.45; (0.715−0.597)/0.403 | corrected |
| C-06 | 38%, 28% (Fig. S2) | same | (0.72−0.55)/0.45; (0.72−0.61)/0.39 | yes |
| C-07 | R² 0.994/0.982, 0.997/0.991 | 0.998/0.983, 0.993/0.979 (19.3); 0.996/0.990, 0.996/0.990 (16.5) | refits of Fig. 4 points | ordering yes; values restated |
| C-02 | fluence ratios 1.26, 1.10 | 1.26, 1.10 | 5.59/4.45; 6.49/5.91 | yes |
| D-02 | ωΔσ2 7.9 to 4.8 | same | 21.2×0.375; 4.8×1.0 | yes |
| D-02 | fits about 3 above points | 2.8 to 3.9 (0.625–0.875 THz) | Fig. 4c curve minus marker | yes |
| D-05 | blue 21.9, 10.4, 5.0, 0.5; red 17.0, 7.4, 2.7, −1.0 | 21.7, 10.6, 4.7, 0.6; 16.9, 7.4, 2.7, −1.2 | Fig. 4c re-digitised | within 0.3 |
| D-05 | Ref. [8] 26.5, 13.8, 7.0, 2.2 | 26.6, 13.8, 7.1, 2.2 | Ref. [8] Fig. 3 c4 | yes |
| D-05 | new about two thirds of published | 0.69, 0.66, 0.67, 0.66 | (red + equilibrium offset)/(published + offset) | yes |
| Methods | 16.5 THz maximum exceeds 5.8 mJ/cm² | 6.49 > 5.77 | 7.8×0.74 | yes |
| B-06 | Fig. 2d ticks equally spaced | yes | tick labels 1.5, 1, "0" at equal steps | yes |

## 3. Quotations

All 32 claim texts were matched with `build_claims.py`: 24 exact, 6 as words only (symbols), 2 not found. B-01 (hyphenated line break) and E-04 (subscript symbol) were compared by hand and are verbatim.

## 4. Consistency

`claims.json` is built from the registry and the blocks. The synthesis table was updated for A-03, B-06, C-08 and D-03; `validate_review.py` checks agreement.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 | Temperature and fluence match; S1 says conditions are similar to Ref. [8] | yes | kept Major | — |
| B-01 | S2 gives a layered, self-consistent procedure and says it yields Figs. 2 and 3 | partly (S2 is worded for the THz data) | kept Major | — |
| C-06 | The exponent rises clearly, and the full response need not be linear | yes | kept Major | — |
| C-08 | The saturation form misses the low-fluence points, so the rejection does not rest on R² alone | no | verdict lowered (Unsupported to Partially Supported), severity Major to Minor | Figs. S2 and S1: saturation curves lie systematically below low-fluence data in all panels, so the statement holds for the simple form with that caveat |
| D-02 | Ref. [8] shows a Drude term alone fails on these data | no | answered: the test was on the earlier reconstruction; kept Major | — |
| D-03 | The ratios can be read straight from the points | no | severity Major to Minor | Fig. 4c,f: point-by-point ratios of the σ2 change are about 0.80 and 0.91, so 81% and 92% stand; only fit details and uncertainty are missing |
| D-05 | Blue is the linear analysis with the current equilibrium depth; red is within 20% of it | partly | kept Major; explanation corrected | — |
| E-01 | Measured δ and R replace the main assumption; other profiles give similar shapes | partly | kept Major; added C-005 and C-001 | — |
| E-03 | The spectral shape survives every correction | yes | kept Major | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The offset from Ref. [8] was put down to its single-layer model; Ref. [8] S4 shows the model matters little at equal depth | Cause given as pump depth 0.7 µm against 0.89 µm (inference), stated as such | group_D, group_E, ref_8, 05_methods, 06_synthesis | D-05, E-01 | no |
| 2 | Fig. 4a axis zero misread; 19.3 THz exponents and shares | 0.55→0.67; 27–29% | 00_extraction, group_C, 06_synthesis | C-05, C-06, C-07 | no |
| 3 | Saturation rejection judged on R² only | Low-fluence misfit credited; moved from Major findings to minor points | group_C, 06_synthesis | C-08 | yes |
| 4 | Superfluid ratios rated Major although the points reproduce them | Minor | group_D, 06_synthesis | D-03 | no |
| 5 | A-03 judged narrower than written; Ref. [23] does describe these lines with a Fano shape | Supported | group_A, ref_23, 06_synthesis | A-03 | yes |
| 6 | B-06 verdict rested on an axis label outside the claim | Supported; label kept as a Cosmetic point | group_B, 06_synthesis | B-06 | yes |
| 7 | Ref. [8]'s Drude test and the profile comparison in Ref. [9] preprint were not weighed | Added | group_D, group_E, ref_8, ref_9, citations.json | D-02, C-08, E-01, E-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (content of the Physica C erratum not read); only the note in E-02 and the synthesis that an erratum exists and is not cited.
