# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List of results that are error or could not open:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Sekhar et al. 2019 | metadata | could not open | | stays unverified; A-06 stays Cannot Evaluate |
| C-005 | Khadyko et al. 2019 | metadata | could not open | | stays unverified; E-04 stays Cannot Evaluate |
| C-006 | Muñoz et al. 2020 | metadata | could not open | | stays unverified; E-04 stays Cannot Evaluate |

Valid: C-001, C-002, C-003 (3 sources). C-001 and C-002: the recorded quotations and the preprocessing statements were found in the copies read in Phase 4. C-003: the OSTI record was re-opened and holds the quoted words. The record lookup matched five entries; C-006 differs only in the form of the first author's surname (Alberto Muñoz). No new searches for C-004 to C-006: Phase 4 logged them and no Major finding rests on them.

## 2. Numbers

Figs. 4 and 6 were decoded again from the embedded images with separate scripts (colour matched to each panel's own colour bar, axes calibrated from the tick marks).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, I-1: 100 °C failure, PC1 max, PC1 min | 16.0, 16.7, 19.3 mm | 17.6, 19.0, 21.2 mm | tick 70 mm at pixel 1224.5, 0 at 739: 6.94 px/mm | no, corrected |
| Other Fig. 6 positions | see table | within 0.5 mm, except 200 °C failure 20.2 (was 19.6) and 100 °C PC2 13.4 (was 12.1) | same method | yes after correction |
| Raw Eyy maximum at peak, reference | 10.6 mm | 10.7 mm (0.96), but 66.2 mm is 0.95 | colour-bar decoding | incomplete, corrected |
| Flipped-sign misses | 4, 3, 13, 16 mm | 4.2, 3.6, 13.7, 15.9 mm; two of four outside 5 mm | minimum minus failure position | yes |
| Fig. 4 mean Eyy at "1%" | 0.010, 0.011, 0.011, 0.021 | 0.012, 0.014, 0.014, 0.017 | whole-map mean | no for 300 °C ("twice the others" removed) |
| Fig. 4 mean Eyy at "2%", "3%" | 0.034-0.044, 0.058-0.069 | 0.035-0.040, 0.059-0.065 | e = sqrt(1+2E) - 1: 3.4-3.9 %, 5.7-6.3 %; ratio to axis 1.7-2.1 | yes within stated uncertainty, updated |
| B-03 Exy row-mean standard deviation | reference and 300 °C series | reproduced; 200 °C grows 0.0027 to 0.0060; periods 4, 6, 9 mm | row means, Fourier peak | partly, corrected |
| C-04 offsets | 15 %; 0.644 % within 0.018 % | same | 0.094/0.626 = 0.150; mean 0.6435, largest departure 0.0175 | yes |
| A-02 reference length | about 150 mm | about 150 mm | 0.067 mm / 0.00044 | yes |
| D-04 strain per frame | under 4 microstrain | 3.7 | 0.00044 / 120 | yes |
| A-04 failure strain | 7 % earlier | 7.0 % | (3.87 - 3.60)/3.87 | yes |
| C-02 noise share | 2/π = 0.64 | 0.637 | (E abs z)² / E z² for Gaussian z | yes |
| C-01 map medians | -0.12 to +0.05 | -0.12 to +0.05 | colour-bar decoding | yes |

**The PCA argument.** The Perron-Frobenius step is right under its conditions: Eq. 2 carries absolute-value bars (checked on the page image), and an uncentred SVD of that non-negative matrix has a leading vector that can be taken one-signed. It does not follow that the figures cannot come from the pipeline. All projection curves and component maps span -1 to 1, which shows a rescaling that Eq. 4 does not contain; [C-001] states such a normalization. The review's counter-argument (rescaled loadings would be skewed) holds only if the frames repeat one pattern. A simulation (300 points, 120 frames, one-signed PC1, min-max to [-1, 1]) gave median -0.11 for independent noise and -0.75 and -0.65 for half and nearly fixed patterns. The observed medians fit the noise case, which the review itself argues for in D-04.

## 3. Quotations

All registry claim texts were matched against the pdftotext output with `build_claims.py --paper`; 20 of 25 matched exactly. The other five (A-01, A-02, C-06, D-01, D-03) were checked by hand: they are verbatim, broken in the extraction by columns, a page break or a hyphen. The C-01 and C-07 quotations and the Sec. 5 word "generally" were checked in the text.

## 4. Consistency

claims.json was rebuilt from the registry and the blocks. The synthesis table was edited to the same values.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | the outputs were rescaled for plotting | no | verdict lowered (Contradicted to Partially Supported), severity lowered (Major to Minor) | Figs. 5c-d and 6 all span -1 to 1; Eqs. 2-4 with a rescaling can give them. The conclusions stand once the step is stated; sign and meaning are judged under D-01 and C-07 |
| A-02 | only force and travel are claimed to be recorded | no | answered with evidence (Fig. 5e uses the axis as engineering strain) | — |
| C-04 | the 300 °C deviation is reported; no stress data are used | yes | none | — |
| C-05 | localization differs at 300 °C | no | answered with evidence | — |
| C-07 | the pattern change at the knee is measured | no | verdict lowered (Unsupported to Partially Supported); severity stays Major | Fig. 5c-d and Sec. 4 p. 10: a change in the measured maps is shown, its material origin is not |
| D-01 | software fixes the sign; retrospective use is stated | partly | answered with evidence | — |
| D-02 | 300 °C is conceded and the conclusions say "generally" | no: the review said two of four | answered with evidence: three of four as displayed; confidence High to Medium; blocked by D-01 | Sec. 3.3 and Sec. 5 answer the 300 °C exception; Major stays by the headline rule because of the sign dependence |
| D-04 | components are leading modes by construction; conclusions claim only association | no | severity lowered (Major to Minor) | Sec. 5: the conclusions state that the maps' features are associated with failure regions, not what drives their variance, so they stand |
| E-01 | only potential is claimed and validation is requested | partly | answered; Major stays | Sec. 5 caveats reproducibility, not physical interpretation |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Figures were said to be impossible under the written PCA | they need at least an unstated rescaling; block, synthesis and methods rewritten | group_C, group_E, 05, 06 | C-01, C-02, E-01 | yes: C-01 |
| 2 | 100 °C positions in Fig. 6 mis-calibrated; some others off by up to 0.6 mm | new table; "1.3 mm" to "1.5 mm" | 00, group_D, 06 | D-01, D-02, D-03 | no |
| 3 | Raw map said to locate failure clearly in the reference; advantage said to hold in two of four | near-tie at 66 mm reported; three of four | 00, group_D, 06 | D-02 | no |
| 4 | 300 °C DIC strain at "1%" said to be twice the others | removed; strain ratios updated | 00, group_A, 05, 06 | A-02 | no |
| 5 | Exy stripes said not to grow | grow at 200 °C; periods given | group_B, 06 | B-03 | no |
| 6 | C-07 verdict did not match its own narrower statement | Partially Supported | group_C, 06 | C-07 | yes |
| 7 | D-04 severity | Minor | group_D, 06 | D-04 | no |

Final sweep: no source was marked as an error. A search of the phase files found none of the superseded values or the "cannot come from" statement in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-004 (what Sekhar et al. showed, A-06; background to A-05), C-005 and C-006 (earlier AA6063 DIC results, E-04). No Critical or Major finding rests on them.
