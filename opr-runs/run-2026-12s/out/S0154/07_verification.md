# Verification log

Done in a fresh context: yes
Web access: yes (limited by the session's network settings)

The paper PDF was downloaded again from arXiv (v1), as the work folder was not present.

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Fang et al., Nat. Photonics 2019 | metadata | could not open | — | stays unverified; no verdict rests on it alone (F-03 rests on recomputation) |
| C-005 | Park et al., Matter 2024 | metadata | could not open | — | stays unverified; D-05 stays Cannot Evaluate. Accepted manuscript at par.nsf.gov is blocked |

Valid: C-001, C-002, C-003 (3 sources; PMC pages reopened and quotations compared). Record lookup: 5 of 5 match.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05, I-1 powder Cs/Pb | 0.87 | 0.866 | 17.04/19.67 | yes |
| B-05 pellet Cs/Pb | 0.70 | 0.704 | 13.92/19.78 | yes |
| B-05 bulk share if all excess were CsPbBr3 | about 60% | 60% | 0.667+0.333x = 0.866 | yes |
| B-05 Chen Cs/Pb | 0.72 | 0.722 | 2/2.77 (matches source) | yes |
| E-04 contrast | 24%, 8% | 24.2%, 8.8%, 8.2% | 2.2/9.1; 0.7/8.0; 0.8/9.7 | yes |
| A-09 T(0) | 139.5 °C | 139.5 | 1.91+75.54+62.05 | yes |
| C-05 n = 1 lifetime | 1.16 / 1.61 ns | 1.16 / 1.61 | 1.159/1.000; 1.861/1.159 | yes |
| C-04 n = 2, 3 | 6.40, 22.89; 20, 48 ns | 6.40, 22.87; 20.4, 48.4 | Table S1 sums | yes |
| F-03 dark currents | 0.09, 0.50, 8 nA | 0.094, 0.50, 8.1 nA | (R√A/D*)²/2e | yes |
| D-01 resistance | 47 GΩ | 46.5 | 10 V/0.215 nA | yes |

Figure values behind Major findings (Figs 4c,d, 5c,d, S5, S7, S12-S14) were re-read from page images and agree.

## 3. Quotations

All 42 claim texts were matched mechanically: 33 exact, 4 as words only, 5 not found (A-01, A-06, A-10, D-02, D-06). The five were compared by eye with the layout text: they differ only by line breaks, hyphenation or a garbled "c" in "Figure 3c". The F-03 block quoted a condensed sentence; replaced with the registry wording.

## 4. Consistency

No verdict, severity or confidence differed between blocks, synthesis table and `claims.json` after the changes below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | Same colour at 10x | yes | none (Major) | — |
| A-03 | Cooling is much faster than growth | no | answered in block and I-2 (Major) | — |
| A-05 | "Approximately 20 °C" covers 15 °C for n = 3 | no | severity lowered to Minor | p8 and Figs S13-S14: the window and the 20 °C protocol stand once n = 3 reads 15-20 °C |
| A-10 | True at 3 °C and for n = 2 at 15 °C | partly | verdict Contradicted to Partially Supported; severity to Minor | Figs S11-S14: hindrance at low temperature holds, with n = 3 at 15 °C excepted |
| B-01 | Optics, XRD, EDS agree; bulk would emit | partly; reasoning on funnelling and bulk was wrong | corrected; Major kept (no limit for lower-n; n = 3 EDS) | — |
| B-03 | The sentence only says peaks match and none extra is seen | no | verdict raised to Supported (severity removed) | Fig S5 (p26) shows exactly that; Fig 1c (p5) shows no bulk emission; the limits of XRD stay under B-01 |
| B-05 | Pellet EDS of n = 3 agrees | yes | none (Major: the powder value is 30% off and undiscussed) | — |
| D-09, E-07 | Onsets follow composition | yes | none (Major) | — |
| D-10 | Minus signs dropped on the axis | partly | severity lowered to Minor | p11 ("overall decrease" of a downward-plotted drift) with Figs 4c,d: slow, strong response stands after relabelling |
| E-04 | Mix2 and Mix3 steps are visibly sharper | yes | none (Major: unquantified, Mix1 slow) | — |
| E-06 | Both constituents shape the spectra | yes | none (Major) | — |
| F-01 | Powders by a long-dwell route are new | yes | none (Major); ref [39] reread | — |
| F-02 | "Stable" means persisting in solution | no | severity lowered to Minor | p8, Figs 2 and S12: single peak persists; abstract claims no stability and no result rests on it |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Said funnelled PL cannot reveal bulk admixture; bulk has the lowest gap and would be favoured | Reasoning restated; funnelling applies to lower-n inclusions | group_B, synthesis | B-01, B-03 | B-03 to Supported |
| 2 | n = 3 sub-edge responsivity used as evidence against purity, which it does not specifically show | Removed | group_B | B-01 | no |
| 3 | Universal verdict where part of the claim holds | A-10 to Partially Supported | group_A, synthesis | A-10 | yes |
| 4 | Severity above the rubric's test | A-05, A-10, D-10, F-02 to Minor | groups A, D, F, synthesis | as listed | — |
| 5 | Issues renumbered and next steps reordered | I-1 to I-6 | synthesis | — | no |
| 6 | F-03 quotation not verbatim | Replaced | group_F | F-03 | no |

Final sweep: no source is marked as an error, so none is still in use in that state.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-004 (the remark that measured noise is the usual practice, F-03 and checklist P-21); C-005 (what ref [40] reports, D-05).
