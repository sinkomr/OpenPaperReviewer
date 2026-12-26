# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the review folder, not the reasoning that produced them)
Web access: yes (some hosts blocked by network policy; the data repository among them)

## 1. Sources

Record lookup (`verify_citations.py`): 15 matches; C-022 has no identifier; C-031 has no Crossref record (a dataset DOI). C-008 carries a publisher correction and no finding rests on it. Titles that the script could not compare (markup in the record) agreed by hand. Quotations of full-text sources were matched against the downloaded texts; C-011 and C-040 were re-read as abstracts through api.openalex.org.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Fukaya et al. 2025 | metadata | could not open (not attempted beyond the record) | - | kept as unverified; nothing rests on it |
| C-018 | Kounta et al. 2023 | metadata | could not open (not attempted beyond the record) | - | unverified; E-07 rests on C-017 |
| C-022 | Barone and Paterno 1982 | none | could not open (book; no identifier) | - | unverified; B-02 formulas |
| C-031 | data deposit | metadata | could not open (host blocked) | - | unverified; F-01 stays Cannot Evaluate |

Valid: C-003, C-005, C-006, C-009, C-010, C-011 (abstract), C-017 (preprint), C-024, C-025, C-026, C-027, C-040 (abstract), C-041 (13 sources).

## 2. Numbers

Data points of Figs. 3 and 4 and the curve of Fig. 4(a) were taken from the vector drawing in the PDF (`pdftocairo -svg`).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, C-01 | departures up to about 1.3 µV (13 %) | 1.14 µV (11 %) | marker minus Eq. 6 or plotted curve, 2.9-4.0 K: -1.14 at 3.5 K, +1.10 at 3.8 K | no, corrected |
| C-01 | rise 1.4 µV (15 %), 3.6 to 3.7 K | 1.39 µV (14 %) | 11.21 - 9.82 | yes, percentage corrected |
| C-03 | marker radius about 0.25 µV | 0.36 µV | 2.25 pt / 6.27 pt per µV | no, corrected |
| I-2, E-04 | D = 3.3e-7 m2/s; ℓ about 0.005 nm | 3.32e-7; 0.0050 nm | D = ξ² 2πkBT/ħ; ℓ = 3D/vF, vF = 2e5 m/s | yes |
| I-2, E-04 | ξN about 2.2 nm at ℓ = 0.25 nm | 2.20 nm | sqrt(ħ vF ℓ / (6πkBT)) | yes |
| B-01 | ξ 0.28-0.31 nm; IcRN(0) 195 µV | 0.282-0.313; 192 µV | unweighted log fit, four fit ranges | yes |
| B-01, B-02 | 1.0 nm: Jc 2.5-3.7e9 A/m2, w about 4-6 λJ | 2.2-3.0e9; 4.1-4.7 | IcRN/ARN; λJ with 216 nm | no, corrected |
| B-03 | current scale about 180 nA; Ic about 50 nA (25-50) | 176 nA; 42-48 nA (18-48); ħIc/ekT 0.2-0.5 | 2ekBT/ħ; fit extrapolated to 4.5 nm, ARN 14.6 fΩ m2 | yes, range widened |
| B-04 | 320 ± 15; 0.5-2.5 nm 232 µΩ cm | 324 ± 15; 234 | linear fits | yes |
| B-05 | 0.5-2.5 nm intercept +0.97 ± 0.20; Pt below 4 µΩ cm | +0.92 ± 0.19; 3.85 | linear fit; 0.5 fΩ m2 / 13 nm | yes, value updated |
| A-05 | shift 0.23, 0.47, 1.0 mT; "no more than the 0.7 mT offset" | 0.23, 0.46, 1.03 mT | µ0 M d / deff, deff about 110 nm | numbers yes; wording corrected |
| E-01 | dashed curve is a 3D orientation average | 0.68, 0.51, 0.23, 0.105, 0.006 | cos[Q0d (nx²-ny²)] averaged over the sphere, times exp(-0.245 Q0d) | yes |
| E-01 | in-plane average J0 reverses at 2.4, reaches -0.40 | 2.405; -0.403 | numerical | yes |
| B-02 | estimate with tanh-corrected thickness 41-82 mA | arithmetic yes, wrong quantity | tanh form applies to applied flux; coth form for self-generated current gives 24-48 mA | no, finding withdrawn |
| C-02 | 9.3, 1.67, 0.28 µV at 4.2 K | 9.27, 1.67, 0.28 | Eq. 6 | yes |
| A-02 | -2 %, -12 %, -28 % | -1.8, -11.7, -27.5 % | Table S1 | yes |

## 3. Quotations

All 26 claim texts were compared with `raw.txt` by `build_claims.py`: 21 exact, 4 as words only (B-05, C-02, D-03, D-04; symbols) and 1 not found (E-01; a figure interrupts the sentence). The five were checked by hand and are verbatim.

## 4. Consistency

No verdict, severity or confidence differed between the scrutiny blocks and the synthesis table on entry. `claims.json` was built from the blocks after the corrections.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 (Major) | The text claims only that no dip "of the kind predicted" appears (III, p. 4), and the overall trend is monotonic. | yes: the block and I-1 say the 0-π conclusion survives | none; the abstract and V still say "smooth and monotonic", a headline statement that has to be narrowed | — |
| E-04 (Major) | Mn5Si3 is a magnetic metal, so the analogy with disordered ferromagnets implies spin splitting, in which the mean free path can set the decay length. The sentence is hedged ("suggests", "most likely"). | partly | answered with evidence in the block and I-2; confidence High to Medium; severity kept because this is the only explanation offered for the paper's central result and the forecast for epitaxial barriers rests on it | — (IV leaves the magnetic phase open and does not argue pair breaking) |

No severity of a Major finding was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-02 used the applied-field thickness for λJ to say the estimate sits above the measurement | objection withdrawn; alternatives kept as a note | group_B, synthesis | B-02 | yes: Partially Supported (Minor) to Supported; confidence Medium |
| 2 | E-01 was judged against an average over drawn in-plane angles, although the caption says the drawing is two-dimensional and the plotted curve is a correct three-dimensional average | judged on the three-dimensional average, formula given; "averaging unstated" kept as a note | group_E, 05_methods, synthesis | E-01 (E-03 wording) | yes: Partially Supported (Minor) to Supported; confidence High to Medium |
| 3 | E-04 did not address the exchange-splitting reply | reply stated and answered | group_E, synthesis | E-04 | no; confidence High to Medium |
| 4 | C-01 figure readings slightly large | values from vector drawing | group_C, 00_extraction, 05_methods, synthesis | C-01 | no |
| 5 | C-03 marker radius; fit uncertainty versus repeatability not considered | corrected and added | group_C, synthesis | C-03 | no; confidence High to Medium |
| 6 | 1.0 nm Jc and w/λJ | corrected | group_B | B-01, B-02 | no |
| 7 | A-05 "no more than the offset" although 1.0 mT exceeds 0.7 mT | "comparable to" | group_A, synthesis | A-05 | no |
| 8 | Small numerical updates (B-03, B-04, B-05, 0.5 nm readings); garbled phrase in A-03 | updated | group_A, group_B, 00_extraction, synthesis | A-03, B-03, B-04, B-05 | no |
| 9 | C-026 conditions recorded as 4.2 K (Fig. 3 is at 1.8 K); C-010 quotation did not show the quoted value | corrected | ref_26, ref_10, citations | B-05, E-05 | no |
| 10 | Fig. 4(a) crop had no temperature axis | re-cropped with axis, caption says so | figures/fig4a.png, synthesis | C-01 | no |
| 11 | Sources named in the review but missing from the source table (C-008, C-018, C-022, C-031) | added as unverified | citations, synthesis | - | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-022 (large-junction and Airy formulas used in B-02 and A-06 as the paper cites them); C-018 (second source for E-07, which rests on C-017); C-031 (deposit contents, F-01); C-008 (no statement). Paper references listed in Phase 1 as background were checked as records only. The thin-electrode λJ relation used in B-02 is background knowledge without an opened source; the B-02 verdict also holds with the paper's own thickness.
