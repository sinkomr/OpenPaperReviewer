# Verification log

Done in a fresh context: yes
Web access: yes (some publisher and repository hosts blocked by network policy)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Raman et al. 2019 | abstract | error | other: the review said the abstract gave no power density; it states 25 mW/m2 | corrected; G-01 now rests on C-003 and C-001 |
| C-009 | Wang et al. 2018 | metadata | could not open | none | stays unverified; named only as a hypothesis in B-11 |
| C-012 | Wu et al. 2025 | metadata | could not open | none | stays unverified; G-06 stays Cannot Evaluate |

Valid: C-001, C-002, C-004, C-005, C-006, C-007, C-008, C-010, C-011, C-013 (10 sources). Quotations of C-001, C-004, C-005, C-007 and C-013 were matched against the downloaded texts; C-002, C-006, C-008, C-010 and C-011 were read again as abstracts. `verify_citations.py`: 12 records match; C-013 reports a year mismatch (preprint 2019, journal 2020), noted in the table.

An unopened search summary mentioned in the G-06 block was removed.

## 2. Numbers

Figures are raster images in the PDF; values were re-read from the embedded images and from renderings of 300 dpi or more.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, D-03 (Fig. 4, night) | 23.0 and 13.4 mW/m2 | 23.0, 13.3 | pixel position of the curve maxima | yes |
| D-03 gain | about 72% | 72% | 23.0/13.4 | yes |
| D-02 cross-check | 23 mW/m2 | 23.4 | 20.4 mV x 1.4 mA / 12.25 cm2 | yes |
| C-08 (Fig. 5B) | black 0.40, coating 0.484 W/m2; 21% | 0.40; 21% | 0.484/0.40 | yes |
| C-08 | (35/22.4)^2 = 2.4 | 2.44 | | yes |
| A-06 (Fig. 2B vs 2D) | largest difference 0.004 | 0.009 | 23 wavelengths, 2.2 to 19.6 um | corrected to about 0.01; identity of the curves holds |
| D-07 (Fig. 5D) | vacuum 21.1, ambient 12.1; 74% | 20.3, 12.1; 68% | 20.3/12.1; the 21.1 was the legend text, not the curve | corrected |
| Topic 3, D-07 | night ambient Voc 43 mV | about 42 | left axis intercept | corrected |
| E-04 (Fig. 6B) | -35 to -45 mV before dawn | about -30 to -45 | trace position | corrected |
| D-08 | about 43 and 29 uW | 41, 28 | 20.3 x 20.3 cm2; 23.0 x 12.25 cm2 | corrected |
| Topic 3 table | Voc, temperature differences, ratios | agree within reading error | each ratio recomputed; night ambient 42/10 = 4.2 | yes |
| B-02 | 0.82 to 0.85 | 0.821 to 0.849 | weighted sum as shown | yes (band weights are recalled) |
| B-12 | 9.0 | 9.01 | 2027/225 | yes |
| C-04 | about 31% | 31-32% | 1.64 or 1.65 / 1.25 | yes |

## 3. Quotations

All 55 claim texts were matched against the paper's text: 50 exact, 3 as words only (B-09, C-08, D-05), 2 not found (B-11, B-12). The last two are line-break hyphenations ("2-inch-round", "sample-to-TEG") and are verbatim by hand check; B-09 runs across a page break.

## 4. Consistency

`claims.json` was built from the registry and the blocks. The synthesis table was updated for C-08 (confidence) and D-08 (verdict). No other difference found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | The text says 0.4 to 1.6 um, and Fig. 3B labels alpha(0.4-1.6) | yes: the abstract and Sec. 2 call it total or solar absorptance | none | — |
| C-08 | The coating's day was warmer, the film shields wind, and the plotted margin (21%) exceeds the stated 14% | partly | answered in the block and synthesis; verdict and severity kept (a headline claim in narrower form is Major); confidence High to Medium | — |
| D-02 | A higher value may have occurred at an hour not plotted | yes, in the block | none | — |
| D-03 | The coating still exceeds black, by more than stated | yes: single pair of nights, voltage and temperatures inconsistent | none | — |
| D-04 | Selective emission is expected to help in a dry-sky vacuum test | yes: no model, no extra cooling measured, broad emission outside 8-14 um | none | — |
| F-02 | Table S1 holds the comparison, and the values in Sec. 1 are all lower | yes, after adding the Sec. 1 values | none | — |
| F-03 | Coating beat black in every comparison actually made | yes, in the strongest reading | none | — |
| F-04 | The sentence may summarise all tests together | yes: it names night tests in ambient, and none with black exists | none | — |

Contradicted verdicts were also checked: B-11, B-12, D-07, G-01 and G-02 hold. D-08 does not (see below).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Abstract of [24] described as giving no value | Quotes 25 mW/m2 | citations.json, 04 ref_24, group G, synthesis | G-01 | no (basis now C-003, C-001) |
| 2 | D-08 judged Contradicted on temperature difference and voltage, which the larger area can also explain; warmer surroundings are not excluded by them | Unsupported: the attribution is untested | group D, synthesis | D-08 | Contradicted to Unsupported |
| 3 | Fig. 5D vacuum peak read from legend text (21.1) | 20.3; gain about 68% | extraction, group D, synthesis | D-07, D-08 | no |
| 4 | Figures said to be read "from the vector page" | Embedded raster, 236 ppi | group D | D-02 | no |
| 5 | Night ambient Voc, night voltage range in Fig. 6B, A-06 difference | 42 mV; -30 to -45 mV; about 0.01 | extraction, methods, groups A, D, E, synthesis | A-06, D-07, E-04 | no |
| 6 | Topic 4 listed three text-figure differences and omitted black night (16 against 13.4) and black day (1.28 against 1.25) | List completed | methods, synthesis | C-04, D-03 | no |
| 7 | C-08 did not state what speaks for the paper | Added; confidence Medium | group C, synthesis | C-08 | no |
| 8 | "et al. et al." in the source table; unopened search summary in G-06 | Removed | synthesis, group G | G-06 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (the hypothesis in B-11 that ref. [8] is the intended one); C-012 (G-06, Cannot Evaluate). No Critical or Major finding and no Contradicted verdict rests on an unverified source.
