# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error. None of the sources cited by the review failed to support its statement after the changes below. Could not open (to the level needed):

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | Imada et al., ref 9 | abstract | could not open | — | kept unverified; abstract lacks the 500 µeV figure; no finding rests on it |
| C-014 | Levy-Falk thesis, ref 20 | none | could not open | — | unverified; B-13 stays Cannot Evaluate |
| C-015 | Zhao thesis, ref 21 | none | could not open | — | unverified; no finding rests on it |

Valid: C-001 to C-012, C-016, C-017 (14 sources). C-011 to C-017 were added in this phase (refs 7, 8, 9, 20, 21, 26, 27 were cited in prose without table entries). Record lookup: 14 match, 2 have no identifier (theses), 1 mismatch (C-001, first-author name order only; title and year agree). C-008's quotation was a generic opening sentence and was replaced by one on environment-dependent spectral diffusion.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-10, I-1: Fig. 5(c) widths | 1.06, 1.44, 3.2, 1.19, 1.54 meV | 1.07, 1.45, 3.17, 1.18, 1.53 meV | pdftocairo SVG paths of p. 7; 1.377 pt/nm from tick labels; half-maximum crossings above a near-minimum baseline | yes; rounding updated |
| C-10: Fig. 3(b) orange width | 1.45 meV | 1.45 meV | SVG of p. 4; 601 pt/eV | yes |
| C-10: sampling | about 0.3 meV | 0.27-0.31 meV | median point spacing | yes |
| E-02: hBN height ratios | 22-36 | 22-36 (three 5(c) spectra), 36.5 (3b orange), 15 (670 nm) | peak over maximum in 130-215 meV | yes |
| E-02: ZPL/C=C area, hBN | 2.3-3.5 | 2.0-3.4 (670 nm: 1.55) | sum ±6 meV over sum 130-215 meV | corrected; 706 nm spectrum ends before the C=C region and is excluded |
| E-02, E-03: hBN ZPL fraction | 22-30 % up to 0.23 eV | 23-31 % up to 0.21 eV | ±6 meV over -6 to 208 meV, the range the reference panel covers | corrected to matched window |
| E-01: PS height ratio | about 15 | 15.3 | orange pixels of the embedded raster of ref 23 Fig. S7; 1/0.066 | yes |
| E-02: PS ZPL/C=C area | 2.2 | 2.3 (3.4 with 0.01 baseline) | same digitisation | corrected to range |
| E-02, E-03: PS ZPL fraction | 0.21 | 0.26-0.28 | same digitisation, -6 to 208 meV | **no; corrected** (strengthens the finding) |
| E-01: 0-100 meV band over C=C | PS 9, hBN 8-13 | PS 7.8, hBN 5-12 | same | corrected |
| E-01: hBN above PS maximum at 300 K | about 8 of 42 | 5 above 7, 8 above 6 (PS top bin 5.5-6.5) | bars of Fig. S2: 2,2,8,2,10,10,3,1,2,0,2 = 42 | corrected to 5-8 |
| Fig. 6 counts | 75; 132; 23+12+14=49; 10/29 | same | bar heights in the embedded raster and a 300 dpi render | yes |
| E-02: 10 of 29 above 20 | 34 % | 34.5 % | 6+1+1+2 = 10; bins 1,3,4,6,2,3,6,1,1,2 = 29 | yes |
| C-13 | at most 37 % | 37 % | 49/132 | yes |

## 3. Quotations

All 54 claim texts were matched with the paper's text: 48 exact, 1 as words only (E-08, superscript reference numbers; numbers checked by hand), 5 not found by the plain-text match (A-04, B-01, B-10, C-06, E-03). B-01, B-10, C-06 and E-03 were found in `-raw` or column-cropped extraction. A-04 runs from p. 4 to p. 5 around Fig. 4 and was checked by eye on both pages: verbatim.

## 4. Consistency

`claims.json` was rebuilt from the blocks. The synthesis rows for A-04, A-07, E-03 and E-04 were updated with their blocks. The claim that the ZPL/VBL ratio is undefined as height or area was wrong: p. 9 calls it an "amplitude ratio".

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 | Lifetime is not shortened and dots are bright; the text only says "indicate" | no | verdict raised to Partially Supported; severity lowered to Minor | pp. 4-5 and Fig. 6(c): no lifetime shortening; conclusion (p. 9) claims isolation and investigation, not a preserved yield, so a caveat leaves it standing |
| A-06 | Maps show background far sparser than GQD spots; control shapes differ | partly | none (Major kept): the control map states no temperature, count or ZPL distribution | — |
| A-07 | C114 has these modes in polystyrene (ref 23); lines are sharp and resolved; control spectra lack them | partly | verdict to Partially Supported; severity to Minor | p. 6 with Fig. 3(b) and ref 23; SI p. 18, Fig. S7(c): shapes differ; isolation and diversity rest on antibunching and spectra, not on this sentence |
| C-10 | Setup resolution is about 0.7 meV (ref 23), which is "hundreds of µeV"; p. 8 speaks of a class of emitters | no | answered with evidence (Major kept): every plotted representative is 1.1 meV or wider | — |
| D-05 | Ref 12 shows site-dependent molecular ZPLs on hBN | yes | none (Major kept) | — |
| E-01 | At 300 K hBN ratios exceed PS; vibronic replica visibly drops (p. 9) | yes (300 K); area check for 12 K | none (Major kept) | — |
| E-02 | Ratios above 20 exceed the PS value of 15; paper notes the overlap difficulty | yes | answered with evidence (Major kept): areas match PS; the stated difficulty does not temper the conclusion | — |
| E-03 | The 300 K like-for-like comparison shows a larger ZPL share against the sideband | no | verdict raised to Partially Supported (Major kept) | p. 5, Fig. S2 |
| E-04 | Worded "probably"; defects left to be identified | no | severity lowered to Minor | conclusion, p. 9: "probably due to", "next step will be to identify the nature of defects", controlled-defect experiments planned; measured ratios stand without the mechanism |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | PS ZPL fraction 0.21; area and fraction windows unmatched | 0.26-0.28; hBN 23-31 %, areas 2.0-3.4 | 03 group_E, 04 ref_23, 06 | E-01, E-02, E-03 | E-03 (with row 5) |
| 2 | Ratio said to be undefined as height or area | amplitude ratio, p. 9 | 00, 03 group_B and E, 05 | E-01, E-02 | no |
| 3 | "about 8 of 42" | 5 to 8 of 42 | 03 group_E, 06 | E-01 | no |
| 4 | A-04 Unsupported, Major | Partially Supported, Minor | 03 group_A, 06 | A-04 | yes |
| 5 | E-03 Unsupported though E-01 accepts the 300 K ratios | Partially Supported, Major | 03 group_E, 06 | E-03 | yes |
| 6 | A-07 Unsupported, Major; room-temperature fit components treated as equal to resolved lines | Partially Supported, Minor; Wigger description corrected | 03 group_A, 01, 04 ref_uncited, 06 | A-07 | yes |
| 7 | E-04 Major although the paper hedges it | Minor | 03 group_E, 06 | E-04 | severity only |
| 8 | Terrylene ring count left open | eight rings (formula from general knowledge) | 03 group_E, 06 | E-08 | no |
| 9 | Seven cited sources missing from the table | C-011 to C-017 added; ref_26_29 updated | citations, 04, 06 | D-05, B-11, B-13 | no |
| 10 | p. 5 PS statistics (68 molecules, 2-4.5) differ from Fig. S2 (about 71, up to 6.5) | added as a minor point | 06 | — | no |
| 11 | Ref 23's 0.7 meV resolution not weighed | added to C-10 and I-1 | 03 group_C, 06 | C-10 | no |

Final sweep: no source is marked as an error, so no use of one remains.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: ref 9 (C-013), the 500 µeV figure on p. 2, not used by any finding; refs 20 and 21 (C-014, C-015), polystyrene statistics and intersystem-crossing rates on p. 6 (B-13 is Cannot Evaluate; B-11 holds without them, since the triplet decay rate of about 0.057 per µs in ref 19, C-005, is far faster than switching on a scale of seconds).
