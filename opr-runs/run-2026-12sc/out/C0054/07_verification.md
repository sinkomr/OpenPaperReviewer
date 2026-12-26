# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error. Records of C-001 to C-011 were looked up with `verify_citations.py`; all 11 match (C-007: the citation table's title was compared by hand, a prefix of the record's title). The supporting quotations of C-001 to C-010 were found in the text of the opened sources. No Critical, Major or Contradicted finding rests on an outside source.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Deutscher et al. 1973 | metadata | could not open (record only) | — | stays unverified; the title note on ref. 8 is marked "record only" |
| C-012 | IRAMIS/CEA seminar abstract | none | could not open | — | stays unverified; no verdict rests on it |

Valid: C-001 to C-010 (10 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-05 | D–F inverse order of pressure and ρ | same | 6.6 < 6.9 < 7.1 (×10⁻⁶ Torr); 24 140 > 16 920 > 4 932 µΩ cm | yes |
| 05_methods refit table | b and rms, C/D/E, windows 0.30 and 0.40 K | all 18 pairs reproduced (b within 0.01) | own marker extraction from the vector graphic of Fig. 4, axes from tick marks; offset + MB + T^b least squares | yes |
| D-01 | D 2.76/2.65/2.51; E 3.12/2.89/2.67; C 2.58/1.88/1.00 | same | as above, windows 0.30/0.35/0.40 K | yes |
| B-06 | data 90% ratios about 1.17 (C), 1.24 (D) | 1.18 (C), 1.29 (D), 1.24 (E) | Fig. 1 cropped at 600 dpi; marker centres from the vector graphic interpolated to 90% of R(4 K); L_tr ∝ 1/T_c | no, corrected |
| B-01 | midpoints within about 0.01 K | largest difference 0.008 K | as above at 50% | yes |
| C-01 | MB/data factor 9–11; with 1.764 T_c 6 and 14 | 11, 10.5, 9.5; 6.1, 15, 14 | Eq. (8) over median point at 0.3 K | yes; D corrected to 15 |
| B-04 | without C_c: mean +4.2%, max 11.8% | 4.19%, 11.8% | Supp. Table 3 values over Table 1 transport values | yes |
| B-05 | χ² 19.0; 6.0 with 3.4% added | 19.0; 6.1 | Table 1 (paper prints 18.8, from unrounded values) | yes |
| B-07 | 3.8%, others at most 2.3% | 3.8%, 2.3% | √ratio − 1 | yes |
| B-11 | 2.2–3.4%; w+2s 62–69 µm | 2.2–3.4%; 62.6–63.7 µm | 32/1450, 32/950; Table 1 widths and analysis gaps | range of w+2s corrected |
| E-02 | about 49% higher | 48.6% | 4.012/2.7 | yes |

A-02 feedline gaps (a reading, not a computation): Supplementary Note 2 and Supplementary Fig. 3(d) were re-read at 300 dpi. On etched sample F the feedline is about 11 µm wide with gaps of 5.09 and 5.21 µm (drawn 10 and 6), so the metal is wider than drawn, unlike the etched grAl strips. The argument stands.

## 3. Quotations

All 45 claim texts were matched against the paper's text with `build_claims.py`: 43 exact, 2 as words only (A-01, B-11; symbols and line breaks), none unmatched. The numbers in A-01 (22–24 nm) and B-11 (none) were compared by eye and agree. C-04's text stopped before "and E" and was completed. Other quotations inside scrutiny blocks were not all matched.

## 4. Consistency

No difference between scrutiny blocks, the synthesis table and `claims.json` after the changes below; `claims.json` is built from the registry and blocks.

## 5. Defence pass

There are no Critical or Major findings. The Minor and Cosmetic findings were also checked for an answer in the paper.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | The ±0.02 K is stated to be the sweep step, and the midpoints match the data | partly | verdict raised to Supported | Table 1 caption; Fig. 1 points cross 50% within 0.01 K of each midpoint, so the misfit at 4 K does not reach the claim |
| C-04 | The floors and their effect on the scale are stated; smaller errors would only raise χ²ν | partly | verdict raised to Supported | Methods p.14 and Supplementary Note 5; the rejection of the activated fit holds |
| D-02 | The sentence names the global fit and is true of it | no | verdict raised from Unsupported to Partially Supported; severity unchanged | p.8 and Supplementary Table 5 establish the narrower statement; the comparison with ref. 9 stays unshown |
| A-02 | "Same deposition and patterning" means the grAl | no | answered; unchanged | — |
| A-03 | 2.8 nm lies in the quoted 2–3 nm | no | answered; unchanged | — |
| A-05 | "Order" means order in the expected direction | no | answered; unchanged | — |
| B-06 | The Discussion says "fitted transition" | no | answered; numbers corrected | — |
| B-11 | The effect does depend on length and geometry, and the omission is stated | partly | answered; unchanged | — |
| D-01 | The paper says an activated contribution cannot be excluded | partly | answered; unchanged | — |
| A-04 | None beyond the statement itself; figure not re-read in this phase | — | unchanged | — |
| C-10 | The Fig. 5 caption already flags the outlier | yes (Cosmetic) | unchanged | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-01 lowered for a misfit that does not touch the claim | Supported | group_B, 05, 06 | B-01 | yes |
| 2 | Data-based 90% points given as 2.07–2.09 K and ratios 1.17/1.24 | 2.11–2.16 K; 1.18/1.29/1.24 | group_B, 06 | B-06 | no |
| 3 | C-04 lowered for a limitation the paper states; claim text truncated | Supported; text completed | group_C, 02, 05, 06 | C-04 | yes |
| 4 | D-02 Unsupported although true as worded | Partially Supported | group_D, ref_9, 06 | D-02 | yes |
| 5 | MB/data factor with 1.764 T_c given as 14 for D | 15 | group_C | C-01 | no |
| 6 | w+2s given as 62–69 µm | about 63–64 µm | group_B | B-11 | no |
| 7 | Refit limits did not mention omitted negative points | added | 05 | C-02, D-01 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (the differing title of ref. 8, a record lookup); C-012 (a possible 4.5 nH/□ value noted under E-02).
