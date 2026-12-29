# Verification log

Done in a fresh context: yes
Web access: yes

A separate agent ran this phase from the phase files, the paper and the sources, with its own renders and code. An earlier verifier was stopped shortly after starting; none of its scratch files were used.

## 1. Sources

List of errors and sources that could not be opened; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Mallet-Ladeira et al. 2014 ([34]) | metadata | could not open | none | kept as unverified; F-05 does not rest on it |
| C-009 | Oliveira et al. 2018 ([27]) | metadata | could not open | none | kept as unverified; C-01 rests on C-004 |
| C-011 | Habibi Jetani and Rahmani 2020 ([36]) | metadata | could not open | none | kept as unverified; G-02 rests on Fig. 8 |
| C-012 | Albertin et al. 2023 ([1]) | metadata | could not open (record only) | none | entry added; nothing rests on its content |
| C-013 | Emiru and Ayele 2017 ([38]) | metadata | could not open (record only) | none | entry added; nothing rests on its content |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-010 (8 sources). All 13 records match in the record lookup (the lookup also reports the correction notice on C-007, already noted).

C-001 (arXiv:1105.0175v2) and C-003 (arXiv:2508.16219v1) were downloaded again and read at the passages used: the point-defect relation and its LD ≥ 10 nm limit, the 1 mW laser power, and the (αhν)ⁿ convention with n = 2 direct and 0.5 indirect. C-007's recorded quotation did not show the CO2 capture it was cited for; it was replaced by a sentence of the abstract (read through WebFetch, PMC10475065). For C-002, C-004, C-005, C-006 and C-010 the recorded quotation was compared with the statement attached to it; they were not reopened, as no Major finding or Contradicted verdict depends on them beyond that.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| G-03, I-1 | 98.7 % of pixel columns within 1 px (raster) | traces identical to 0.003 pt | vector paths of p. 13, offset 64.14 pt; both halves of each trace; interpolated at 4000 points per half. Other pairs differ by at least 5 pt (maximum) | yes; replaced by the stronger test |
| D-04 height ratios | 1.40, 1.10, 0.44, 0.50, 0.47 | 1.40, 1.09, 0.44, 0.50, 0.46 | fitted D and G vector paths, p. 10 | yes, within ±0.03 |
| D-04 height × FWHM | 2.2, 2.3, 1.1, 0.8, 1.05 | 2.29, 2.31, 1.12, 0.83, 1.05 | same paths | yes |
| D-04 other definitions | not stated | integrated components 3.0, 3.0, 1.5, 0.9, 1.1; envelope heights 0.88, 0.92, 0.37, 0.48, 0.47 | trapezoidal integration; envelope maxima 1300–1400 and 1550–1640 cm-1 | added to D-04; none gives the printed set |
| D-02 G FWHM | 69, 61, 31, 37, 34 | 68, 60, 31, 36, 33 | half height of fitted G path, 700 cm-1 over 161.3 pt | yes, within ±3 |
| D-07 G apex, ST and 400 °C | 1594, 1586 | 1596, 1588 | apex of fitted G path | within ±3; ST now agrees with Table 1 |
| F-05 LD × ID/IG | 4.77 to 4.82 nm | 4.81, 4.81, 4.80, 4.81, 4.80 | Fig. 7b LD 3.63, 3.82, 9.42, 6.62, 5.82 × Fig. 7a ratios | yes |
| F-05 point-defect LD | 10.5, 10.7, 16.8, 14.1, 13.2 nm | same | LD² = 1.8×10⁻⁹×532⁴/R = 144.2/R | yes |
| H-04 intercepts | 1.755 (ST, 400, 420, 450), 1.74 (500) eV | 1.756, 1.756, 1.756, 1.758, 1.740 | dashed fit lines at y = 0, 770 px per 0.1 eV (600 dpi) | yes |
| H-03 wavelength range | 660 to 750 nm | 660 to 751 nm | 1239.8/1.88 and 1239.8/1.65 | yes |
| B-04 pore means | 55.0, 45.2, 52.24, 63.8 nm; SD 7.7 to 11.1 | same | histogram labels, Fig. 4 | yes |

## 3. Quotations

All 43 claim texts were matched mechanically: 42 exactly, C-01 as words only (superscripts); C-01 was compared by eye with p. 9 and is correct. The paper quotations in the synthesis ("corresponding reduction in band gap energy", "promising for potential applications", "(Table 1)") are verbatim.

## 4. Consistency

After the corrections, verdict, severity, confidence and tier agree between the blocks, Appendix A and `claims.json` for all 43 claims.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 | Histograms of many pores show the change | yes | none | — |
| D-02 | The G width still falls from untreated to 420 °C, so the reduction conclusion holds | partly | severity lowered to Minor | Fig. 5b fitted G components (68, 60, 31 cm-1) and Sec. 4, p. 9: correcting the 400 °C step leaves the conclusion of better order standing |
| D-03 | Printed and fitted ratios both fall to 420 °C | yes | none; headline claim holding in narrower form is Major by the rubric | — |
| D-04 | Ratios may be areas | yes: heights, areas and envelope tested | none | — |
| F-01 | Ordering of LD is the same under any relation | yes | none; margin still rests on unverified ratios | — |
| F-05 | The formula is cited, and the conclusion uses only the ordering | no | severity lowered to Minor | Abstract ("few defects (increased LD)"): a point-defect relation preserves the ordering, so the conclusion survives the correction |
| F-02 | Raman and FTIR together suggest the sequence | yes | none | — |
| F-03 | 420 °C has the narrowest G and lowest D/G | yes | none | — |
| F-04 | Reduction of GO is known to raise conductivity | yes | none | — |
| G-03 | A plotting slip that changes no text conclusion | yes: no FTIR evidence then separates 400 from the optimum | none | — |
| G-04 | Untreated and 500 °C differ plainly | yes | none | — |
| H-01 | The optimum does not depend on UV-Vis | no | severity lowered to Minor | Abstract and Conclusion rest the optimum and reduction on Raman and FTIR |
| H-03 | Data exist beyond 550 nm (instrument range 200–800 nm) | yes: not shown, and absorbance near 0.001 | none | — |
| H-04 | "Reduction" is relative to TiO2 at 3.2 eV | no | answered with evidence (no bare-tube UV-Vis; untreated intercept identical) | — |
| I-01 | Sheets on the array are the composite | yes | none | — |
| I-02 | Less D intensity means fewer defects | yes | none | — |
| I-04 | The abstract only says "promising for potential applications" | no | severity lowered to Minor | Abstract, last sentence, and Sec. 1, p. 3 ("material with potential application"): a hedged outlook; a caveat leaves every conclusion standing |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | FTIR identity rested on a raster test that skipped shaded regions | replaced by the vector-path test; lower panel of the figure redrawn over the full range | group_G, 00, 06, figures | G-03 | no |
| 2 | Severities above what the rubric's tests support | D-02, F-05, H-01, I-04 lowered to Minor | group_D, F, H, I, 06, claims.json | those four | no (severity only) |
| 3 | Fit readings refined | vector-path values; other ratio definitions added | 00, group_D, group_F, 06 | D-02, D-03, D-04, D-07, F-03 | no |
| 4 | C-007 quotation did not show what it was cited for; "humid room conditions" not in the abstract | new quotation; statement narrowed | citations.json, group_I, ref_35 | I-04 | no |
| 5 | [1] and [38] cited without table entries | C-012 and C-013 added | citations.json, 06 | I-01, H-01 | no |
| 6 | Doubled "et al." in Appendix B | removed | 06 | none | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them:

- C-008, [34]: only its title is reported (F-05).
- C-009, [27]: cited by the paper for anatase modes; not judged (C-01).
- C-011, [36]: cited by the paper for Ti-OH; not judged (G-02).
- C-012, [1]: earlier work on the preparation; not judged (I-01).
- C-013, [38]: cited by the paper for the absorbance change; not judged (H-01).

No Major finding and no Contradicted verdict rests on them. Also unverified, from recollection and carrying no verdict alone: atmospheric CO2 absorption near 2350 cm-1.
