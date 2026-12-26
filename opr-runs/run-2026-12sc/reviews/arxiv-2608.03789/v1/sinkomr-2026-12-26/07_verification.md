# Verification log

Done in a fresh context: yes (a separate agent with the phase files and not the reasoning behind them)
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Tapia et al., JATIS 10, 045003 (2024) | metadata | could not open | — | kept as unverified; only the record is used |
| C-010 | Redford et al. 2022 | metadata | could not open | — | kept as unverified; no verdict rests on its content |
| (none before Phase 7) | Endo et al. 2019 (DESHIMA on ASTE), stated in F-03 with no citation; 10 m size of the South Pole Telescope, attributed to C-009, which does not give it | full text / abstract | error | unsupported | patched: added C-011 and C-012 |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-009, C-011, C-012 (10 sources). Records of all 12 entries matched by identifier lookup (the C-009 title was corrected to the record's).

Refs 6, 8 and 9 of the paper were not found in Phase 4. They have no identifier and no statement of the review relies on their content, so they have no table entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02 channel width | 1500 km/s | 1499 | 299792/200 | yes |
| E-02 required intensity | 1.9e4 K km/s | 19,187 | 12.8 × 1499 | yes |
| E-02 shortfall at 6.5e3 | 3 (2 at R = 300) | 2.95 (1.97) | 19,187/6500; 12,791/6500 | yes |
| E-02 with flux recovery (added) | 2.3 (1.6 at R = 300) | 2.33 (1.55) | 6500/0.79 = 8228 | — |
| E-02 channel means | 0.7-4 K | 0.67-4.3 | 1.0e3/1499; 6.5e3/1499 | yes |
| E-02 Sakamoto values | 1.0e3 at 20″; 5.0-6.5e3 at five peaks, about 1.1″; 79% recovery | same | Fig. 1, Table 4, Table 2 of arXiv:1104.2388v1 | yes; missed flux was not in the block and is now |
| D-01 dilution factor | 8-18 | 7.6-18.0 | 1/[1-exp(-ln2 (d/8)²)], d = 3.6, 2.3 | yes (sizes and beam are assumptions) |
| B-03 NETs | 6.8/26; 8.2/23 | 6.8/26.3; 8.2/22.9 | local over secant slope, p = 0.5, 0.75 | yes, as a conditional |
| C-03 exponents | -0.34±0.07, -0.32±0.10; widths × 0.88; λ/D × 0.67 | same | script rerun on the right panel of the embedded Fig. 9 (medians 8.6, 6.6); (296/198)^-0.33; 198/296 | yes |
| C-02 map widths | 9.0-9.8″ at 280 GHz | 9.0-10.65″ at 220.9-280.4 GHz | read from Fig. 9 image | no; corrected |
| D-05 gap | 15 | 15.0 | 106/(10/√2) | yes |
| D-04 atmosphere factor | 1.45 | 1.45 | (1/0.55)/(1/0.8) | yes |
| C-04 ratios | 1.2, 1.55 | 1.19, 1.55 | 6.6/5.54, 8.6/5.54 | yes |
| A-04 | at most about 25% | 24% | 1 − 2.6/3.4 | yes |
| E-01 other channels | about 30 | 25 | points counted in Fig. 11 | no; corrected |

## 3. Quotations

All 36 claim texts were matched mechanically against a plain text extraction: 35 exact. A-04 did not match because of the superscript reference and a page break; it was checked by hand on pp. 12-13 and is verbatim. Paper passages behind the Major findings (title, Sec. 2 central-pixel sentence, footnote on dilution, Fig. 11 caption) were read on the page images.

## 4. Consistency

After the repairs, verdict, severity, confidence and tier of all 36 claims agree between the scrutiny blocks, the synthesis appendix and `claims.json` (built by script from the blocks).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-01 (Major) | Three pixels were installed and lab-tested, beam maps illuminate all three, and Sec. 2 says results focus on the central pixel | yes | none: the stated limitation is ignored by the title, so the Minor cap does not apply; headline rule gives Major | — |
| E-02 (Major) | The spectrum is labelled preliminary; the SMA misses flux; T_b may be a line peak; R may differ from 200 | partly | answered with evidence: single-dish 1.06e3 K km/s [C-002]; flux recovery leaves 2.3; a line peak is not what is plotted or stated; R would need to be about 600 even to reach the 1″ peak. Stays Contradicted, Major, Medium | — |
| B-03 (Major) | The responsivity definition is stated openly, so "typical values" are understood as secant values | yes | none: the text calls them the NET for each load and states no linearity limitation; headline rule gives Major | — |
| D-01 (Major) | Footnote notes the dilution correction; the companion's disc-times-Gaussian fit may apply it; two estimators agree | yes | none: reference plane and uncertainty remain unstated, estimators share gains; headline rule gives Major | — |
| C-03 (Major) | Error bars are large and the widths do fall with frequency | partly | severity lowered to Minor; verdict unchanged | Sec. 4.1 (p.10) and Fig. 9 caption give the widths and the broadening; Sec. 5 and the abstract draw nothing from the scaling |
| A-04 (Major) | Lower generation-recombination noise is expected physics, TLS caveat given, no net gain claimed | partly | severity lowered to Minor; verdict unchanged | Sec. 5 (p.13) "counteracted the sensitivity gains"; no reported number rests on the sentence, so wording it as an expectation suffices |
| D-05 (Major) | An open list of plausible causes in a preliminary proceedings, not a budget | partly | severity lowered to Minor; verdict unchanged | Sec. 4.2 (p.11) "several factors", Sec. 5 (p.13) "factors such as"; the measured 10 and 106 do not depend on the split |
| E-05 (Contradicted, Cosmetic) | Typing slip for arcminutes | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-02 ignored the interferometer's missing flux; summary said "at least 3 times … anywhere in the nucleus" | added 79% recovery and single-dish check; summary bounded to the measured positions; said what quantity is judged | group_E, synthesis, ref_17 | E-02 | no |
| 2 | Synthesis gave alternative laboratory NETs as "the true values" | made conditional; noted that published curves do not fix the shape | group_B, synthesis | B-03 | no |
| 3 | Fig. 9 map widths and frequencies misreported | corrected | group_C, extraction | C-02 | no |
| 4 | "about 30" spectrum channels | about 25 others (26 in all) | group_E, extraction, methods | E-01 | no |
| 5 | Unsourced ASTE statement; dish size not in C-009 | added C-011, C-012 | group_F, citations | F-03 | no |
| 6 | Missed that Sec. 4.2 says sky loading is "much higher than the cold load", against Secs. 3.1 and 5 | added | group_B, group_D, synthesis | B-07, D-05 | no |
| 7 | Three Major ratings did not survive the severity tests | Major to Minor; synthesis I-4 and I-5 moved to Sec. 4 | group_A, group_C, group_D, synthesis | A-04, C-03, D-05 | no |
| 8 | E-03 outflow search | noted a fetch-tool search of the whole article page | group_E | E-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:

- C-008 (JATIS record of paper ref 11): only that the printed pages and year differ from the record.
- C-010 (paper ref 10): only that it could not be read and, being from 2022, is not the "Redford et al. (2026)" the text names.
