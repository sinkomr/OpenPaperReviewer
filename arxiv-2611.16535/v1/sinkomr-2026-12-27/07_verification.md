# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error. Sources not opened, with access as in `citations.json`:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | [26] Bhure et al. 2024 | none | could not open | - | A-01 stays Cannot Evaluate |
| C-003 | [27] Bhure et al. 2025 | none | could not open | - | kept as unverified |
| C-004 | [31] Nalajala et al. 2026 | none | could not open | - | kept as unverified |
| C-010 | [40] Chen et al. 2019 | none | could not open | - | G-02 stays Cannot Evaluate |
| C-011 | [41] Nie et al. 2021 | none | could not open | - | G-02 stays Cannot Evaluate |
| C-013 | [50] Ramsperger and Koerner 2016 | metadata | could not open | - | kept as unverified; printed DOI is that of [46] |

Valid: C-002, C-005, C-006, C-007, C-008, C-009, C-012, C-014 (8 sources). Quotations of C-002, C-005, C-007 were matched against the full-text copies, and the C-007 composition values read in its Table I. The misorientation values behind "fractions of a degree" (C-005: 0.07 to 0.43 degrees) were found in its text. Abstracts of C-006, C-008, C-009, C-012 were fetched again from OpenAlex and contain the quoted words; C-014's was seen in the same way. No Critical or Contradicted finding rests on an outside source.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, I-6 | depth falls 43% | 43% | (2.48 - 1.42) / 2.48, Fig. 6d | yes |
| C-02 | velocity +17%, gradient +19% over 10-22 mm | about +18%, +20% | 2.34 to 2.76; 0.675 to 0.81, read from Fig. 6 | yes, within reading error |
| D-03, I-1 | 30-37% (8a), 14-27% (8b) off-matrix | 29-37%, 14-27% by band; 24-34%, 16-21% over the upper three fifths with other threshold and rim removed | colour count rerun on the 600 dpi page | restated as 24-34% and 16-21% |
| D-09 | G 2.4 / 1.9 / 1.5 (65-100 mm) | 2.40 / 1.92 / 1.52 | curve extraction rerun | yes, but window-dependent |
| D-09 | (new) 48-100 mm | 1.91 / 1.56 / 1.60 | same | added |
| D-09 | (new) 48-65 mm | 0.94 / 0.79 / 1.77 | same | added |
| D-09 | (new) 40-60 mm | 0.75 / 0.98 / 1.59 | same | added |
| D-08 | depth 1.24 / 1.51 / 1.63; T 1690 / 1770 / 1795 | 1.24 / 1.51 / 1.63; 1688 / 1768 / 1795 | same | yes |
| D-01 | cooled gradient 0.4 to 3 x 10^5 | peaks near 3.5 | Fig. 9c | no; corrected |
| F-05 | 47% | 47.4% | (19 - 10) / 19 | yes |
| G-03 | 4.8-8.6 | 4.8-8.6 | 300/62, 300/35 | yes |
| A-03 | two thirds of clean base at 800 W | 65% | (20 - 7) / 20 | yes |
| C-05 | measured about twice predicted | about 1.9 | 56-62 against 29-33 um | yes |
| E-03 | Ta ratio 0.65 | 0.646 | 3.01 / 4.66 | yes |

## 3. Quotations

All 47 claim texts were matched against the paper's text: 33 exact, 5 on words only, 9 not matched by the script. A second match ignoring page numbers, spaces and symbols found all but A-04, C-01, C-02, C-03 and E-05, which are split by figures or symbols; these were read on the page renders or in a second text extraction and are present where stated. Two phrases in the synthesis that stood in quotation marks but were not the paper's words (I-2 heading, one bullet of I-4) were removed.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks; `build_claims.py` reports 0 problems, and the synthesis appendix was updated to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | Fig. 7 shows a camera looking from the side, so depth can be read | no; the review said it saw only the free surface | wording corrected; verdict and severity kept (no geometry or algorithm is given) | - |
| B-03 | The trace is level over most of the mid-build | no | verdict Contradicted to Partially Supported; severity Major to Minor; confidence to Medium | Fig. 4c: level at 0.4-1.1 x 10^5 K/m from about 21 to 60 mm apart from one peak; §3.1, p.13 draws its conclusion from depth and the later rise, so no conclusion depends on constancy from the start |
| B-04 | A further step down near 55 mm is the decrease meant | no | verdict Contradicted to Unsupported (step is within scatter); severity kept | Fig. 4b |
| B-05 | Mechanism is shown in the authors' earlier work | yes (not opened) | none | - |
| C-02 | The fall is caused by the power ramp | yes (fall continues after 15 mm) | none | - |
| C-04 | A quasi-steady window is enough | yes | none | - |
| D-01 | Cooled traces drift much less | yes | none | - |
| D-03 | The text already admits edge grains; "very few" counts grains | yes, in part | confidence to Medium | - |
| D-04 | The text speaks of a clean centre | yes; abstract and §7 do not carry the limit | none | - |
| D-07 | Higher power is what cooling enables (Fig. 3); the uncooled ramp was optimized | no | answered in block and I-2; severity kept (one reported recipe, no repeats; headline rule) | - |
| D-09 | Cooled gradients are higher at 40-60 mm, where the uncooled build failed | no | answered with window averages; confidence to Medium; verdict kept because for the build the sentence describes this holds only over a short stretch | - |
| D-11 | The large fall is the deliberate initial ramp; means are nearly level after 40 mm | no | stated in block and I-6; severity kept (claim says across the build height) | - |

D-06 (Minor, but a Contradicted verdict) was also checked at 600 dpi: the macrograph does show a top cap and faint edge streaks. Verdict changed to Partially Supported.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Camera said to see only the free surface; camera mismatch overstated | reworded | group_B, 05, 06, 00 | B-01 | no |
| 2 | Gradient constancy judged over the whole range only | narrowed finding | group_B, 06 | B-03 | yes; severity Major to Minor |
| 3 | Step in depth near 55 mm not acknowledged | added | group_B, 06 | B-04 | yes |
| 4 | "Very few" colour shares depended on threshold | range restated | group_D, 06 | D-03 | no |
| 5 | Macrograph said to look uniform to the edges | corrected; blocked-by removed | group_D, 06 | D-06 | yes |
| 6 | Authors' reply on power not stated | added | group_D, 06 | D-07 | no |
| 7 | Gradient comparison omitted the 40-60 mm window | added window averages | group_D, 06 | D-09 | no |
| 8 | Fall in temperature and depth not attributed to the initial ramp | added | group_D, 06 | D-11 | no |
| 9 | Gradient range in D-01 | 0.4 to 3.5 x 10^5 | group_D | D-01 | no |
| 10 | Registry said the paper cites [43] for segregation; it cites it for the heat-treatment cycle | line removed | 02 | E-02 | no |
| 11 | Fig. 9c caption: uncooled "highest above about 90 mm" | "from about 90 to 99 mm"; Fig. 8 caption adjusted | 06 | D-09, D-04 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-001 ([26]: A-01, G-01), C-003 ([27]: the model's h and PDAS relation in C-04, G-01, B-05), C-004 ([31]: B-05), C-010 and C-011 ([40], [41]: G-02), C-013 ([50]: what [50] reports).
