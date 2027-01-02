# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-019 | Schobinger-Papamantellos et al., J. Alloys Compd. 306, 47 (2000) | metadata | could not open | none | stays unverified; F-03 stays Cannot Evaluate |

Valid: C-001 to C-018 (18 sources). All 19 DOI and arXiv records matched the record lookup. Quotations of full-text sources were matched mechanically against the copies read in Phase 4. The Crossref abstracts for C-005, C-010, C-015 and C-017 were fetched again. C-001 was kept, but its recorded quotation was replaced by one that states the point used (correction 4).

Extra check behind C-07 (Contradicted): in the preprint of ref. [29], Fig. 4a total Szy reaches about −1.6 µV/K and the extracted anomalous value 1.71 µV/K; no 2.1 µV/K was found. The published abstract gives 1.71. The published full text was not read.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, D-01 | 13 and 4.7 µΩ cm per µB | 12.8, 4.65 | 7.7/0.6; 10.7/2.3 | yes |
| I-2, E-02 | 190 K residual about 80 % of 180 K | 78 % | 1.27/1.62 | yes |
| I-3, C-05 | difference about 1 µV/K, over twice ST | 1.0; 2.3 times | 2.8 − 1.78; 1.0/0.44 | yes |
| C-05 | values at 220 K: 2.0 and 1.15 µV/K | 2.3 and 1.15 | Fig. 2b and Fig. 4a re-read at high resolution | no, corrected |
| I-4, B-07 | 5.5 T, 27 nm, 0.02 Å⁻¹ | 5.5 T, 27.4 nm, 0.023 Å⁻¹ | 1.6/0.29; √(4.14×10⁻¹⁵/5.5) m; 2π/274 Å | yes |
| D-08 | Sxx term 0.26 µV/K from Sxx 6.2 | 0.24 | 5.8 (Fig. 2a at 180 K) × 9.3/222 | no, corrected |
| D-03 | residual about a third of the anomalous term at 1 T | 0.33 | 1.6/4.8 | yes |
| D-05 note | 19.1 µΩ cm is about twelve times | 11.9 | 19.1/1.6 | yes |

Figure values re-read for the Major findings: Figs. 2b, 3b–d, 4a–d. Fig. 3c extrema and Fig. 4c amplitudes agree with the blocks.

## 3. Quotations

All 44 claim texts were matched against the paper's text: 38 exact, 5 as words only (A-02, B-04, C-03, E-05, F-06; none Critical or Major), 1 not found. The one not found, D-01 (Major), was checked by hand at p.8: the extraction splits its superscripts; the words and symbols agree. Quoted claims of the other Major findings and their page locations were checked against the text. The reference-list remarks on refs. [14] and [48] were checked on the rendered pages.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. Before the changes below, no verdict, severity or confidence mismatch was reported between blocks and `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 (I-1) | The fit is the usual one, ρT vanishes at high field, and Figs. S3 and S4 support it; no spiral is present | yes: the supplement was unavailable, the alternative still scales with M, compensation data concern this series | none | — |
| D-03 | A residual is there whatever its name | yes: kept as the narrower form | none | — |
| D-09 | ST is fitted within one field sweep, so a calibration factor cannot create it | yes, in part: the residual is accepted as the narrower form | none | — |
| D-10 | Matching Hall and Nernst residuals are independent probes | yes: both use the same subtraction | none | — |
| D-06 (I-2) | The stated window marks where the signal is strong | yes: extrema at 0.25 and 0.9 T lie below 1.0 T, and the window is used as a premise on pp.14–15 | none | — |
| E-01 | The wording on p.14 is "reasonable to speculate" | yes: p.15 and the title assert an essential role | none | — |
| E-02 | Offered as speculation, mechanism "remains elusive" | no | severity lowered, Major to Minor | p.14 "it is reasonable to speculate"; p.15 "remains elusive"; p.16 "may be ascribable". The conclusion claims only a possibility, which stands; the untested chirality attribution is carried by E-04 |
| E-03 | An alternative that "may involve" domains | no | severity lowered, Major to Minor | p.15 "may involve"; p.16 "may be ascribable". Same reason as E-02; the confinement it assumes is carried by D-06 |
| E-04 | Hedged with "presumably" and "may" | yes: the hedge does not cover the untested non-chiral route | none | — |
| B-07 (I-4) | Stated only "within the instrumental Q resolution" (p.12) | yes: the p.13 conclusion drops that limit and excludes skyrmion lattices and spirals | none | — |
| C-05 (I-3) | Runs differ in calibration; the comparison with other compounds holds with 2.3 or 2.8 | yes, in part: the ratio of the runs varies from about 1.2 to 2 with temperature, and the paper nowhere reconciles them, so the Nernst magnitudes lack support | answered with evidence | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-04 was marked down for omitting an earlier, smaller splitting, although the sentence as written is true | Verdict Supported; the omission kept as a note; synthesis bullet removed | group_A, synthesis, claims.json | A-04 | yes: Partially Supported (Minor) to Supported |
| 2 | E-02 and E-03 rated Major despite the paper's stated speculation | Severity Minor; moved from I-2 to the minor points | group_E, synthesis, claims.json | E-02, E-03 | no (severity only) |
| 3 | 220 K Syx value misread; Sxx term computed with a high Sxx | Values corrected; ratio between runs added | group_C, group_D, synthesis | C-05, D-08 | no |
| 4 | C-001 quotation was the general motivation sentence of the abstract | Replaced with the sentence on a large anomalous Hall signal as M approaches zero | citations.json, ref_39 | D-01, D-03, E-04 | no |
| 5 | Nernst calibration said not to be given; Methods calls the thermocouples calibrated | Reworded | 05_methods, synthesis | C-05 | no |
| 6 | Several first authors in the sources table lacked "et al." | Added | synthesis | none | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-019 (ref. [40]), on which only F-03 (Cannot Evaluate) and the remark that ref. [40] could not be read rest.
