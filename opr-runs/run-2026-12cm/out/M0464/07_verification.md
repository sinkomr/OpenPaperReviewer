# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open among those a statement rests on. C-001 was confirmed as a record only and stays unverified; no verdict rests on it.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010 (9 sources). Record lookup: 10 of 10 match (C-001 to C-010). Each recorded quotation was found in the text of the version read (preprints, the copies Phase 4 downloaded), and the statements the review attaches to it were checked against that text. The title difference noted for ref. [78] in the reference triage was confirmed by identifier lookup.

## 2. Numbers

Figs. 3, 4c, 6b, 7 and 8c are vector graphics in the PDF, so their values were re-read from the drawing coordinates, calibrated on the axis ticks. The Fig. 7 theory curves come out at 0.996 q ħ/(mr) with ħ/m = 1.628×10⁻⁹ m²/s, which checks the calibration.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-06, Fig. 7, q = 3 | 0.90 (0.87–0.93) | 0.91 (0.87–0.95) | mean of v/(qħ/mr), 6–22 µm, symbol-box centre; triangle centroid would give 0.88 | yes, within reading; corrected |
| C-06, q = 2; q = 4 | 1.01; 0.96 | 0.98; 0.96 (q = 1: 0.97) | as above | q = 2 corrected |
| C-06, quanta for q = 3 | about 2.7 | 2.72 | 3 × 0.906 | yes |
| C-02, Fig. 4c | points within about 5% | mean 0.97, range 0.90–1.05 | v/(ħ/mr), 23 points | no; corrected |
| B-02, χ = 1 | √n 0.34–0.40; v 1.31–1.39 | 0.36–0.38; 1.32–1.46 | interpolation on the five curves | partly; corrected |
| B-02, χ = 1.5 | √n 0.16–0.24; v ≈ 1.8 | 0.17–0.23; 1.71–1.85 | as above; theory 0.167, 1.667 | corrected |
| B-03, r+ | about 1.00, rising to 1.1 | 0.97–1.02 (χ = −1) to 1.01–1.11 (χ = 1.25) | √n + v/2 | yes |
| C-03, Fig. 6b | centred 0.95–1.0; 0.79–0.84 at 3 µm | 0.90–1.00 for offsets ≤ 2 µm; 0.90–0.95 (x0 = ±3), 0.79–0.84 (y0 = ±3) | Γm/h from the 34 markers | only along y0; corrected |
| C-07, Fig. 8c | 0.02 at −3; 0.11 at +3 | 0.03–0.04; 0.105 | markers within 0.2 of ȳ = ∓3; theory 0.100 | no at −3; corrected |
| A-01, synthesis 7 | 8.5 rad | 8.5 | 6.3×10⁻³ × 2.2×10⁻⁶ / 1.628×10⁻⁹ | yes |
| A-06 | ħ/µ 0.14–0.24 ms; 2π/ωz 0.59–0.83 ms; 2πr/v 16 ms | same | µ/ħ = (ħ/m) g̃ n = 4.2–7.3×10³ s⁻¹; 1/1.7 and 1/1.2 kHz; 2π·2 µm / 0.8 mm/s | yes |
| A-04 | Z0 = −0.556, Z = −0.56 | same | −133/239; 2 cos²(0.345π) − 1 | yes |
| A-05 | Teff 87.5 and 564 µs; 2.19 and 2.30 µm | same | 80 + 4.34 + 3.18; 500 + 4.34 + 25 + 35; × 25 and 4.07 mm/s | yes |
| B-04, B-05, B-06 | 0.028; ξ 0.33–0.44 µm; 4.35×10¹² m⁻² | same | (0.5/3)²; 1/√(2g̃n); (c0 m/ħ)² | yes |
| A-02, C-03 point-vortex check | 0.1% at r ≥ 2.5 µm; 0.996 | same, only for a centred difference; otherwise up to +7% and 0.93–1.04 | numerical finite difference, |rT| = 2 µm | yes, condition added |

## 3. Quotations

All 22 claim texts were matched against the paper's text: 22 exact. The short quotations in the scrutiny blocks used for findings were compared with the extracted text; none was mislocated.

## 4. Consistency

No difference in verdict, severity or confidence between the blocks, the synthesis table and `claims.json`, which was rebuilt from the blocks. Counts: 15 Supported, 6 Partially Supported, 1 Unsupported; 7 Minor.

## 5. Defence pass

There is no Critical or Major finding. The Minor findings were also checked for whether they should be higher.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-06 | q = 2 and 4 follow the lines; the abstract's quantization claim rests on the q = 1 data of Figs. 4 and 6 | yes, C-06 and synthesis | none; stays Minor | — |
| C-05 | The statement is a caption on preparation; no conclusion rests on a single multiply charged core | yes, severity Minor | none | — |
| B-02 | "Agree" is meant at the level of the overall shape and collapse | yes; B-01 is Supported | none; stays Minor, numbers corrected | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 7 ratios read from a raster crop | q = 1–4: 0.97, 0.98, 0.91, 0.96; q = 3 "about 9% low" | group_A, group_C, synthesis, extraction | C-06, A-02 | no |
| 2 | Fig. 4c points said to be within about 5% | mean 0.97, single points 0.90–1.05 | group_C | C-02 | no |
| 3 | Offset described as larger than the signal; 0.1 mm/s is an upper bound | reworded as a bound | group_C, methods | C-02 | no |
| 4 | Fig. 3b readings, and "about 10%" for √n | re-read; √n excess 10–35% at large χ | group_B, synthesis, extraction | B-02, B-03 | no |
| 5 | Fig. 6b: 0.8 given for all contours 1 µm outside the core | 0.8–0.95 | group_C, synthesis, extraction | C-03 | no |
| 6 | Fig. 8c value at ȳ = −3, and +3 presented as anomalous | 0.03–0.04 at −3; +3 is on theory | group_C, synthesis, extraction | C-07 | no |
| 7 | Point-vortex check did not say what happens if the difference is not centred | condition added | group_A, group_C | A-02, C-03 | no |
| 8 | Low inner points of q = 3, 4 not noted | added as a further sign consistent with a cluster | group_C | C-05 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-001 (Takeda et al.), named as the basis of the fringe analysis in the checklist and references; no verdict rests on it.
