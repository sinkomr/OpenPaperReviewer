# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the paper, not the reasoning behind them)
Web access: yes

## 1. Sources

No source was found in error or could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001 to C-009 (9 sources). Records: `verify_citations.py` reports 9 matches; titles it could not compare (MathML markup) agree on reading. The C-003 record carries a corrigendum (Nature 441, 120; content not read). Re-read in this phase: full text of C-001, C-002, C-004, C-007 and C-008 (the relevant parts, from the downloaded copies); abstracts of C-002, C-003, C-006 and C-009 (re-fetched). C-005 is used only in the reference list; its recorded quotation was not re-read.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05 Δσ×t | ≈ 11 S | 11.2 S | 5×10^8 S/m × 22.3 nm; axis of Fig. 5a is ×10^2 S/µm, consistent with σ(0) from Figs. 3c and 4b | yes |
| C-05 ratio to e²/(πh) | about 10^6 | 9×10^5 | 11.2 / 1.23×10^-5 | yes |
| C-05 "one part in 10^5" | 10^-5 | about 10^-4 for 55 channels; a few percent at most for the whole substrate | 55 × 1.2×10^-5 S × order one; 3D term ≈ 0.6 (e²/2π²ħ)(eB/ħ)^1/2 = 650 S/m at 5 T × 0.5 mm = 0.3 S (formula from recall, amplitude not halved for WAL) | no, reworded |
| D-06 conductances | 0.11 S, 33 S, ×300 | 0.107 S, 32.6 S, 300 | 0.011 + 0.016 + 0.080; 1.14×10^-6 cm / 3.5×10^-8 Ω cm | yes |
| D-06 added bound | Rxy/Rxx ≈ 20 vs µB = 2.7 | 7.5/0.38 = 20 | Rxx(9 T) = (3.3×10^-8 Ω cm / 11.4 nm) × 13.2 = 0.38 Ω; 0.3 m²/Vs × 9 T | added |
| B-12 250 K terms, 11.4 nm | 4.4 and 63 µΩ cm | 4.4, 62.7; sum 67 (plot 67) | Table S1 × 250², 250³ | yes |
| B-12 other rows | 9, 9, 15 vs 170, 225, 235 | 8.9, 9.1, 15.4; with B×100: 179, 226, 232 | as above | yes; factor 100 added |
| B-12 crossover | about 18 K (three rows) | 18, 19, 17 K; corrected rows 10, 8, 15 K | A/B | yes, extended to six rows |
| C-07 exponent | 0.8-1.0 | 0.99 (22.3), 0.82, 0.77, 0.79 | ln(lφ10/lφ50)/ln 5, Figs. 5b, 5e | yes |
| C-10 ranking | four oxide systems larger, one ×10 | CaZrO3 1.2×10^-2, EuO 9×10^-3, Al/KTO 7×10^-3, LAO 2×10^-3 vs 1.2×10^-3 eV nm | Fig. 5d | yes |
| A-05 film peak width | 2-3° | about 2° | Fig. 1a is logarithmic (noise-floor count levels give about 186 px per decade at 900 dpi); width read 0.30 decade below the hump top | narrowed to about 2° |
| A-05 Scherrer | 3-4 nm | 4.3 nm | 0.9×1.5406 Å/(0.035×0.92) | yes |
| C-09 αR for m0 | 3.3×10^-12 eV m | 3.34×10^-12 | ħ²/(2 m0 × 11.4 nm) | yes |
| C-11 splitting | ≈ 3 meV | 3.3 meV | 2 × 1.2×10^-12 × (2π×3×10^17)^1/2 | yes |
| C-02 ratios | 3.6-7 | 3.6, 6.6, 6.9 | 1220/340, /185, /177 | yes |
| D-02, D-03 | 2.4×10^21 cm^-3, 25 cm²/Vs | 2.4×10^21, 25 | Fig. 6b slope; 1/(neρ) | yes |

The sign statement on Eq. 2 was checked against the typeset equation: at B much smaller than Bφ the bracket is positive, so α = -1 gives positive Δσ, against negative data.

## 3. Quotations

All 47 claim texts were matched by `build_claims.py`: 43 exact, 1 as words only (A-03, checked: the Qx subscript), 3 not found (B-09, D-02, D-04). The three were compared by hand with the layout text; they are verbatim and split only by page breaks, figures or equations. Locations of claims behind Critical and Major findings are correct.

## 4. Consistency

No difference between scrutiny blocks, synthesis table and `claims.json` was found apart from the changes below. `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-05 | p. 8: HLN is adapted to a 3D many-channel conductor with large α, and DB² removes orbital effects; a reduced substrate is such a conductor | partly | answered with evidence (3D estimate; fit-model conductance); "10^5" reworded | — |
| C-06 | many parallel channels | partly (film only) | answered with evidence (substrate sheets ≈ 2×10^4, short of 10^6) | — |
| C-07 | exponent 1/2 describes the drawn guide; a side point | yes | none; severity kept Major because the dephasing mechanism drawn from it would not stand | — |
| C-09 | value agrees with SrTaO3 and SrNbO3 reports | yes | none | — |
| C-10 | ranking is among oxides only | yes | none | — |
| C-11, C-12 | "Rashba-type" splitting is inferred; inversion is broken at the interface | yes | none | — |
| D-06, D-07, D-08 | same scheme and similar mobility as [28]; hole-like slope is visible | yes | answered with further evidence (Rxy/Rxx bound) | — |
| E-04 | the platform rests on data, not one fit | yes | none | — |
| E-01 | values above 10,000 come from reduced substrates, not the conventional interface | no | answered with evidence [C-008]; severity lowered to Major; headline flag removed | Title and abstract (p. 1) give the mobility without the LAO/STO ratio, so no headline claim rests on it; the ratio still has to be narrowed |
| A-05 | φ-scan, map and reflectivity show a good film; the width was read on a log axis | partly | answered with evidence (width re-read on the log axis); kept Major, since the conclusions call the films high quality | — |
| B-07 | p. 5 and the conclusions already name the substrate as a channel | partly | none; p. 2 still claims to resolve the link between vacancies and metallic transport | — |
| B-12 | "low-temperature transport" and Sec. S5 (T < 25 K); two B values are typos | no | answered with evidence; verdict and severity kept | — |
| D-04 | Fig. 6b is linear and negative | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-01 marked headline and Critical although it is not in the title or abstract and concerns one comparison | headline no; Critical → Major; synthesis issue moved to 3.2 and renumbered; removed from section 9 | registry, 00, group E, ref_31, synthesis, claims.json | E-01 | verdict no; severity yes |
| 2 | E-01 did not address that high LAO/STO mobilities come from reducing growth | added [C-008] pressure dependence and like-for-like point | group E, synthesis, ref_31 | E-01 | no |
| 3 | C-05 bound of 10^-5 ignored a conducting substrate | reworded; 3D estimate and unit check added | group C, synthesis | C-05, C-06 | no |
| 4 | B-12 treated three rows as unusable and did not address the low-temperature reading | factor-100 B values and 8-19 K range stated; heading softened | group B, synthesis, 05 | B-12 | no |
| 5 | A-05 film width "2-3°" read without regard to the log axis | about 2°, about 4 nm | 00, group A, synthesis | A-05 | no |
| 6 | D-06 rested partly on an assumed substrate thickness | added thickness-independent Rxy/Rxx bound and the possibility of a mis-scaled resistivity axis | group D, synthesis, 05 | D-06 to D-08 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Recalled, not sourced: the 3D quantum-correction formula used to bound the substrate case (C-05), and the T^-1/2 expectation noted in C-07 and not used for its verdict.
