# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Shan et al., Natl Sci Rev 2026 | full_text | error | unsupported | One statement (E-10, residual R-I phase) is in the preprint only; moved to C-002. Status corrected |
| C-003 | Efthimiopoulos et al. 2025 | abstract | error | unsupported | B-10 said [4] reports low-frequency Im-3 modes; the abstract does not. Reworded. Status corrected |

Valid: C-002, C-004, C-005, C-006, C-007, C-008, C-009 (7 sources).

Record lookup: `verify_citations.py` returned "matches" for all 9 entries (identifier, first author, year). Abstracts of C-003, C-004, C-005 and C-009 were re-read from OpenAlex and carry the recorded quotations. The quotations or statements for C-001, C-002, C-006 and C-008 were checked against the local copies.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-13 | 46.9 Å³/f.u. | 46.9 | (√3/2)(9.876²)(26.632) = 2249.6; /48 = 46.87 | yes |
| B-13 | a = 8.876 Å gives 37.9 | 37.9 | (√3/2)(8.876²)(26.632)/48 = 37.86 | yes |
| B-13 | rise of 25% from 37 GPa | 25% | 46.9/37.4 = 1.254; 37.4 read from Fig. s2b | yes |
| B-05 | 128.9°, 31.9° | 128.93°, 31.87° | Table S1 coordinates; cos α = 1/3 − (4/3)cos²ω | yes |
| E-11 | 131° against plotted 119° | 131.2°, 119.2° | θac = arccos(√6·4.613/13.1) = 30.40° | yes |
| E-05 | 22.0 K | 21.97 K | (308.2/1.2)·exp[−1.04·2.22/(1.22 − 0.16·1.756)] | yes |
| E-06 | 4.7, 15, 22 K | 4.55, 14.9, 21.97 | same formula, λ and ωlog read from Fig. s5 | yes |
| B-08 | equal-pressure moduli | 88/88, 94/99, 103/118; 79/95, 77/108, 68/130 GPa | third-order Birch-Murnaghan with Fig. s2 parameters | yes |
| D-07, D-02 | shielding 0.15 to 0.58 | same | read from Fig. 7a | yes |
| F-02 | 0.05 Å³ at 25 GPa | Le Bail 0.05; direct indexing 0.12 | read from Fig. 8a | partly: second method had been omitted |
| G-01 (as drafted) | angle spans 3° over the dome | 21.5° to 31.5° from 11 to 32 GPa | read from Fig. 2d | no: 3° holds only for 18.7-32.5 GPa |

## 3. Quotations

All 54 claim texts were matched against `paper_raw.txt`: 46 exact, 3 as words only (B-07, C-03, E-01) and 5 not found (A-05, C-01, E-02, E-04, E-09). The last five were compared by hand with the PDF text and differ only by line breaks, hyphenation or symbol spacing. B-07, C-03 and E-01 also agree with the text on hand comparison.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. The synthesis table was updated for B-05, E-11 and G-01; `build_claims.py` reports 0 problems.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-13 | "Average distortion" wording; run-1 data called ambiguous (p. 8); P2/c offered as the alternative | yes: none of this makes 46.9 Å³ possible at 55 GPa | none | — |
| G-03 | The text says "our indexing suggests" | yes: the indexing has an impossible volume | none | — |
| D-07 | Run-1 single-phase range (18-32 GPa) matches the shielding range; fall at 37 GPa coincides with new peaks; media offsets are stated (p. 4) | yes: no magnetization above 37 GPa, and "confined" and "exclusively" go beyond the stated offsets | none | — |
| E-10 | Calculated 5.8 K for mP16 is near the resistive 8 K at 50 GPa | yes: phase not identified and no bulk probe in it | none (attribution to Shan et al. moved to the preprint) | — |
| E-06 | Maxima agree within about 30% and "comparable" is a loose term | yes: at 20 and 40 GPa the factor is 2-3, and the text compares at 40 GPa | none | — |
| E-03 | mP16 was found by following an imaginary mode (p. 9) | yes: reported, not shown; R-3c results continue to 80 GPa | none | — |
| F-01 | 20 GPa Le Bail values also show contraction below 150 K | partly | block and synthesis now say so; verdict kept | — |
| F-02 | Both methods fall from 35 to 5 K at both pressures | partly: the 30 GPa falls exceed the offset between methods | block, summary and synthesis reworded; verdict and severity kept | — |
| F-03 | Hedged with "probably"; sparse sampling stated (p. 21) | yes: the conclusions still report the anomaly and the link | none | — |
| G-01 | Fig. 2d θac rises from about 21° to 30° while Tc rises from 4 to 14 K | no | verdict lowered (Unsupported to Partially Supported); severity Major to Minor | Fig. 2d, Figs. 1a and 6b: the stated trend is in the data; what remains is a caveat on coexistence and co-variation. The Conclusions (pp. 21-22) do not rest on a critical angle |
| B-05 | The text already gives about 30° | partly | severity Major to Minor | p. 7 and Table S1: the coordinates agree with the text, so correcting the plot leaves every conclusion standing |
| E-11 | The experimental angles are shown for comparison only | no | severity Major to Minor | p. 10 draws the trend from calculated angles only; a replot improves agreement and changes no conclusion |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | G-01 ignored the θac data below 18 GPa, where angle and Tc rise together | Block rewritten | group_G, 06, claims | G-01 | yes |
| 2 | B-05 and E-11 rated Major though the fix leaves conclusions standing | Severity Minor; synthesis issue I-2 moved to the minor points and later issues renumbered | group_B, group_E, 06, claims | B-05, E-11 | no |
| 3 | E-10 attribution cited to the published article | Cited to the preprint | group_E, ref_11, citations, 06 | E-10 | no |
| 4 | B-10 statement not in the abstract of [4] | Reworded | group_B, citations, 06 | B-10 | no |
| 5 | E-04 mentioned unnamed "published calculations" | Replaced by the value Shan et al. give | group_E | E-04 | no |
| 6 | F-02 summary said all changes are within the method difference; not so at 30 GPa | Reworded, second method added | group_F, 06, claims | F-02 | no |
| 7 | F-01 misstated the pressure variation at 20 GPa | Corrected | group_F, 06, claims | F-01 | no |
| 8 | B-06 lacked the corrected θref values; C-07 said no alternative is addressed; C-08 did not note that a0 enters as 2a0 | Added | group_B, group_C, ref_22 | B-06, C-07, C-08 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement that was wrong.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-003, C-004, C-005 and C-009 were read as abstracts only; A-01 stays Cannot Evaluate for that reason.
