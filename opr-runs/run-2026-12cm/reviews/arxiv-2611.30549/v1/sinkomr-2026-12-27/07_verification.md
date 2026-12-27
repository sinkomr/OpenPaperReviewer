# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Sieffert et al. 2025 | abstract | could not open | — | stays unverified; its values are not relied on |
| C-009 | Choi et al. 2017 | abstract | could not open | — | stays unverified |
| C-010 | Ojeda et al. 2003 | abstract | could not open | — | stays unverified |
| C-012 | Ding et al. 2020 | metadata | could not open | — | stays unverified |
| C-013 | Liu et al. 2023 | metadata | could not open | — | stays unverified |
| C-016 | Escobar-Alarcón et al. 1999 | metadata | could not open | — | added to the table; stays unverified |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-008, C-011, C-014 (9 sources). Records of all sources but the removed one matched (`verify_citations.py`, 15 matches). C-015 (Toby 2006) was named in the checklist only as not used; the mention was deleted and the entry is marked removed. Full texts reread here: C-001, C-003, C-004 (submitted version). Abstracts reread here through OpenAlex: C-002, C-005 to C-011, C-014.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01 mean ρ, σ | 190.6 Ω·cm, 5.25×10^-3 S/cm | 190.58; 5.247×10^-3 | mean of 20 R□ (2.242×10^5 Ω/□) × 8.5×10^-4 cm | yes |
| E-01 spread | 29-421, sd 116, sem 26, median 169, factor 14 | 29.3-420.7, 116.5, 26.0, 168.7, 14.3 | per-area R□ × 8.5×10^-4 cm, Table SM1 | yes |
| E-01 uncertainty | √ΣΔ²/20 = 1.44×10^2; mean Δ 3.85×10^2 Ω/□ | 1.433×10^2; 3.85×10^2 (ρ: 0.12) | Table SM1 Δ column | yes (1.43) |
| E-01 geometry factor | 1.33; ρ about 144 | 1.325; 143.8 | method of images, point probes at ±0.635 and ±1.905 mm, centred on a 6 mm insulating square; image sum to ±160 | yes |
| E-02 ratio and bound | 4.8; 909 Ω·cm | 4.77; 909 | 5.25/1.1; 1/1.1×10^-3 | yes |
| C-04 mass share of Nb2O5 | about 43 % | 43.5 % | 265.81/(265.81+345.68) | yes |
| D-05 laser | 3.7 mg, 250 s, 20-70 MJ/g | 3.68 mg, 250 s, 20-68 | 1 cm2 × 8.5 µm × 4.33 g/cm3; 2500 lines of 1 cm at 0.1 m/s; 0.3-1 kW | yes |
| D-05 furnace | 9-26 MJ/g (10 g) | 8.6-25.9 | 1-3 kW × 86400 s / 10 g | yes |
| F-06 share of theoretical | about 21 % | 20.6 % | 80/387.7 | yes |
| Fig. 11A peak positions | 22.9°, 28.8° | 22.95°, 28.85° | pixel positions on a 300 dpi crop against the axis ticks | yes |

Figures viewed here: 6A, 9A (heights about 1.0×10^4, 5×10^3, 3×10^3, 2×10^3 counts, as stated), 11A, and Table SM2 as a page image.

## 3. Quotations

All 38 claim texts were matched against the paper's text: 34 exact. C-04, C-05, E-04 and F-06 failed only on line or page breaks and hyphenation and were checked by hand: verbatim. E-04's location was widened to pp. 16-17. Other quoted phrases in the files were matched mechanically; the unmatched ones are headings in quotation marks, figure-label lists and an elided quotation with a typographic apostrophe.

## 4. Consistency

Before the changes below, the blocks and the synthesis table agreed. `claims.json` was built from the registry and blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 (Major) | positions, relative intensities and EDX 1:5 all fit Ti2Nb10O29 | no | answered in the block: an average ratio can be met by a mixture | — |
| B-05 (Major) | Ti-rich clusters show TiO2; "residual TiO2" is stated | partly | answered in the block; EDX uncertainty caveat added | — |
| C-04 (Major) | the claim itself names the Nb-enriched contribution and TT-Nb2O5 | no | answered: p. 15 presents it as a residue, the data allow a large share | — |
| C-05 (Major) | 6 µJ shows the same variation; conclusions do not rely on layers | no | severity lowered to Minor | p. 12, Fig. 10C; conclusions pp. 18-19 state only "TiNb2O7 layers and Nb-enriched contribution", which stands |
| C-07 (Major, Unsupported) | wording is limited to detection; features are at noise level | no | verdict to Partially Supported, severity to Minor | p. 14 ("detectable ... by XRD"), pp. 18-19 ("main detected crystalline phase"); the 6 µJ result stands in that form |
| C-08 (Major) | XRD matches and Raman shows TNO (Fig. 11C) | no | kept Major: p. 19 says "phase-pure" without composition or detection limit; Raman error corrected | — |
| D-02 (Major, Contradicted) | "complete Ti diffusion" means no free TiO2, which the data show | partly | verdict to Partially Supported, severity to Minor | p. 12 (no TiO2 bands), p. 15 (less complete reaction away from the glass); no conclusion rests on completeness |
| D-05 (Major) | per sample, minutes at under 1 kW against tens of hours in a furnace; hedged "relatively" | partly | severity to Minor, confidence to Medium | p. 16 (time and power), p. 19 ("rapid route"); the case for the route stands on speed and furnace avoidance |
| E-02 (Major) | the comparison is with materials "before lithiation"; the lithiated counter-example does not apply; every area beats the best cited TNO | no | lithiated comparison removed; verdict to Supported, caveat kept | p. 16, Sec. 3.5.1, and Table SM1: the usual as-prepared values are exceeded; reduced shear phases are not usual values |
| F-05 (Contradicted, Minor) | the table's circuit labels may be swapped | yes, in the block | none: no R3 is given at 310 or 510 cycles either way | — |
| F-06 (Major) | the paper says capacity is below optimised TNOs and needs optimisation | no | severity to Minor | p. 18 (lower than optimised), p. 19 (optimisation needed); the conclusions claim only reversibility and activity |
| G-01 (Major) | 1 and 4 µJ differ in phases at identical settings; the 6 µJ change of settings is disclosed | no | verdict to Supported | Tables 1, 2; p. 13 and Table 4; p. 19 ("laser energy and thermal accumulation") |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-08 said the adjusted films behave like the 0.10 m/s film with TT-Nb2O5 Raman; pp. 13-14 compare them with Fig. 11, which is TNO-like | statement and basis corrected; blocked-by C-07 removed | group_C, 06 | C-08 | no |
| 2 | E-02 counted a lithiated compound against a claim limited to unlithiated materials | removed | group_E, 06, ref_33 | E-02 | Partially Supported to Supported |
| 3 | G-01 objection did not bear on the claim as written | re-judged | group_G, 06 | G-01 | Partially Supported to Supported |
| 4 | D-02 rated Contradicted though the data agree with full incorporation of Ti in the film | re-judged | group_D, 06 | D-02 | Contradicted to Partially Supported |
| 5 | C-07 rated Unsupported on noise-level features whose heights do not fit TT-Nb2O5 | re-judged | group_C, 06 | C-07 | Unsupported to Partially Supported |
| 6 | Severity too high for C-05, D-05, F-06 | lowered to Minor | group_C, D, F, 06 | C-05, D-05, F-06 | no |
| 7 | Smits, Toby and Escobar-Alarcón missing from the citations table or wrongly described | added; Toby mention deleted | citations.json, 01, group_E, ref_27, 06 | E-01, B-07 | no |
| 8 | B-04 wording on unlabelled peaks; F-06 wording on the C-rate basis | corrected | group_B, F | B-04, F-06 | no |
| 9 | Checklist close-out P-9 said "departs" although the paper discusses both comparisons | "complies" | 05 | — | no |

Final sweep: no source is marked as an error, and no removed source is still cited.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (the sol-gel conductivities quoted by the paper, E-02, which does not depend on them), C-009 (that Ti2Nb10O29 is an early intermediate), C-010 (fused-silica bands), C-012 (the LIBT reference, D-01), C-013 (the phase-diagram temperatures, D-03, judged from the paper's own composition), C-016 (the 236 cm-1 rutile mode, B-07, judged from the figure and C-003). No Contradicted verdict or Major finding rests on an unverified source.
