# Verification log

Done in a fresh context: yes
Web access: yes (some hosts refused by the network policy; not circumvented)

## 1. Sources

Record lookup (verify_citations.py): 9 match, 1 mismatch (C-006: the registry record lists a different first author and title wording from the paper's reference list; reported in the synthesis). Supporting passages were re-read in the downloaded texts for C-001, C-003, C-004, C-005, C-007, C-008 and C-010; C-009 against the OpenAlex abstract.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Liu et al., PRL 127, 037402 (preprint) | full_text | could not open the published version; preprint gives no binding energy | none | stays unverified; D-02 says the value could not be confirmed |
| C-006 | Cha et al., Research Square | abstract (Crossref record) | could not open the full text | none | access raised from metadata to abstract; stays unverified, the abstract gives neither 69 meV nor the hole probability |

Valid: C-001, C-003, C-004, C-005, C-007, C-008, C-009, C-010 (8 sources). For C-007 the journal volume and page are as the paper gives them and were not checked.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Summary, I-1, C-10, C-11 | binding against intralayer channel 0.4 and -11.6 meV | -4.2 and -16.2 meV | the quoted values are measured from the corrected parent, 4.6 meV above the measured one at F = 0: 69 + 4.6 = 73.6; 73.6 - 69.4 = 4.2; 73.6 - 57.4 = 16.2 | no, corrected |
| I-1, C-10 | tenfold 11.6 and 9.6; 7-8 with 8-9 meV | 11.6, 9.6; 6.8-8.2 at 8.5 meV | 69.4/6, 57.4/6; 69.4/8.5, 57.4/8.5 | yes |
| I-2, C-09 | 69.4 ± 3.4, 57.5 ± 1.9 meV; 95% ±5.4, ±3.0 | 69.5 ± 3.5, 57.5 ± 1.9; ±5.6, ±3.0 | linear fit of the ten points of Fig. 4c (81.3, 86.1, 93, 100.4, 103.8; 68.2, 73, 78.8, 85, 89.2), 2 SE and 3.18 SE; differences are reading error | yes |
| I-2, C-05, C-09 | a + bF² 81 meV; straight line 98 meV | 81.4; 97.9 | least squares on 17 points read from Fig. 4a | yes |
| C-09 | zero field about 13% above lowest-field points | 6-17% | 81/72, 68/64, 104/92, 89/76 | no, corrected |
| C-09 | 115.5 meV near linear trend, about 118 | 118 | 69.5 + 15.2 × 3.2 | yes |
| C-04 | 1.5-1.65 times; about 2 for the curves; 61 to 30 meV uncorrected | 1.51, 1.64; 1.8-2.0; 61.5 to 30 | 92/61, 72/44; 81/44, 104/52; 72 - 10.5, 44 - 14 | yes |
| I-3, C-06 | trion slope about 0.53 eV per V/nm at 0.10-0.19 V/nm | 0.43-0.50 at 0.12-0.21 V/nm | line tracking on the Fig. 2d raster; the lines are not traceable at 0.10 | yes, within reading error; rounded to about 0.5 |
| I-1 figure | lines follow 1.920 eV + 0.52 \|F\| within about 8 meV | within about 8 meV | tracked minima at 0.125, 0.17 and 0.21 V/nm | yes |
| A-03 | 8-9 meV | 7.8-8.8 meV | minima separation in Fig. 2d, 1445 px per eV | yes |
| I-1 | Fig. 2c separation about 68 meV | 68 meV | 1.9854 - 1.9175 eV | yes |
| C-02 | correction 15-40% of Fig. 4a values | 11-42% | 10.5/92, 16.9/40 | no, changed to about 10-40% |

## 3. Quotations

All 28 claim texts were matched against paper_raw.txt: 24 exact. A-03, A-04, B-02 and C-03 were not matched (symbols and line breaks) and were checked by hand against the layout text: verbatim. Page locations of A-07 (p. 5), B-01 (p. 5) and B-03 (p. 6) were wrong and were corrected.

## 4. Consistency

No verdict, severity or confidence differed between blocks, synthesis table and claims.json. claims.json was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 (Major) | The correction and its size are stated (p. 6, Fig. 4a caption), and the straight trion lines of Fig. 2d suggest the trion needs none | yes, in the block; the size is bounded by no passage | none; values at F = 0 can move by more than the quoted errors, so the headline numbers must be weakened | — |
| C-06 (Major) | The parent curve without B mixing bends through hole transfer (Fig. 2d), so hole redistribution does shrink the separation | no | reply added and answered; narrower statement reworded. Severity stays: the quantitative proportionality and the trion-side account remain unshown | — |
| C-09 (Major) | Fig. 4c caption says what the ± covers; correction is disclosed; a + bF² agrees with the model curve | partly | reply added; severity stays, the abstract quotes the values without that limit | — |
| C-10 (Major) | Optical binding is defined against the parent exciton (p. 4) and attributed mainly to the intralayer pair (p. 6) | partly | reply added and answered; severity stays, title, abstract and Conclusion do not name the reference level | — |
| C-11 (Major) | "Small" allows zero, and the main statement is right | no | reply added; on one reference level the contribution is negative | — |
| D-04 (Major) | Layer and spin configuration do change the energies by tens of meV | yes, in the block | none | — |

No severity or verdict was lowered.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Threshold comparison subtracted the measured 69 meV from values referred to the corrected parent | -4.2 and -16.2 meV on one level; dependence on extrapolation stated | 06, group_C | C-10, C-11 | no |
| 2 | Ref. [19] recorded as not readable; its abstract is in the Crossref record | access set to abstract; wording updated | citations.json, ref_19, 05, 06, group_C | C-01, C-05, C-11 | no |
| 3 | Authors' replies on definition and hole transfer not set out | added with answers | 06, group_C | C-06, C-09, C-10, C-11 | no |
| 4 | Trion-line slope rounded; extrapolation percentage and correction fraction | corrected (section 2) | 06, group_C | C-02, C-06, C-09 | no |
| 5 | Three page locations | corrected | 02, group_B | A-07, B-01, B-03 | no |
| 6 | C-007 reference gave a journal year against an arXiv identifier | arXiv year added, journal data marked unchecked | citations.json | C-06 | no |

Final sweep: no source is marked as an error, so none remains in use as one.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-002 (ref. [11], the ~6 meV in D-02); C-006 (ref. [19]: the hole probability, the hybridization correction and the 69 meV, so C-01, C-05 and the numbers in I-1, which take the paper's values as stated).
