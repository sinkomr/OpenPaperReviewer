# Verification log

Done in a fresh context: no (no sub-agent tool was used; the whole method, phases 0-7, was run in one agent, as SKILL.md allows, so the checker remembers the reasoning behind the review).
Web access: yes

## 1. Sources

Only sources whose result is error or could not open are listed.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Drozdov et al., Nat. Commun. 9, 5210 (2018) [44] | abstract | could not open (the abstract does not show that the bilayer tight-binding parameters are tabulated) | none (record matches) | kept as unverified; C-01 is Cannot Evaluate and says so |
| C-015 | Ivanchenko and Zil'berman (1969) [43] | none | could not open (no identifier, not found) | none | kept as unverified; A-07 rests on C-002 (opened) |
| C-016 | Joo et al., Nano Lett. 19, 1112 (2019) [35] | none | could not open | none | kept as unverified; D-03 is Low confidence and rests on C-009 and C-010 records |
| C-009 to C-014 | [33], [34], [16], [6], [14], [15] | metadata | records matched by `verify_citations.py` or OpenAlex; works not opened | none | kept as unverified; D-01, D-02, D-03 are Low confidence |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-008, C-017 (8 sources, opened at full text or abstract; record matches by `verify_citations.py`). C-014 gave HTTP 429 on the first batch run and matched on a repeat lookup. Titles for C-005, C-009, C-011 were reported "not found in the reference text" by the script because of subscripts or markup; compared by hand and they agree.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03 | R_J 0.20 and 3.00 MOhm | 0.20, 3.00 | 30 mV / 150 nA = 0.2 MOhm; 30 mV / 10 nA = 3.0 MOhm | yes |
| A-03 | 1/R_J 0.33 to 5.0 uS | 0.33, 5.0 | 1/3.0 MOhm = 0.333 uS; 1/0.2 MOhm = 5.0 uS | yes |
| A-06 | exponent about 1.8 | 1.83 | log-log fit to 14 points read from Fig. 1(d): slope 0.917 in 1/R_J^2, times 2 | yes |
| A-06 | through-origin slope about 1.5 | 1.55 | sum(xy)/sum(x^2) for the same points | yes |
| A-06 | residual about 15-20 percent at mid-range | 2.7/13.5 = 20 percent | residual 2.7 at 1/R_J^2 = 7.2 uS^2 | yes |
| A-08 | EJ/kB about 0.1 K at 0.2 MOhm | 0.12 K | Ic = 1 mV / 0.2 MOhm = 5 nA; EJ = hbar Ic /2e = 1.65e-24 J; /kB = 0.12 K; kB T at 1.6 K = 138 ueV (illustrative Ic R_N of 1 mV, an upper estimate) | yes |
| A-05 | 38 uS would exceed 1/R_J = 5 uS by about 8 | 7.6 | 38 / 5 | yes |
| A-05 | Fig. 2(b) max 12.5 nS fits Fig. 1(d) at 85 nA (1/R_J^2 about 8) | 1/R_J = 2.83 uS, 1/R_J^2 = 8.0 uS^2, axis value about 14 | 30 mV / 85 nA = 0.353 MOhm | yes (order of magnitude) |
| B-01 | contrast about 3 to 5 | 10/2.3 = 4.3; 7/2.3 = 3.0 | maxima 7-10 nS, Cu minima about 2.3 nS (Fig. 2c) | yes |
| B-01 | O-site peak heights differ by about 40 percent | 43 percent | (10-7)/7 | yes |
| B-01, Topic 3 | Cu-Cu spacing about 3.2 Å from scale bar | 3.15 Å | 123 px / 78 px x 2 Å (rendered page, 400 dpi crop) | yes (my reading of the figure) |
| B-01, Topic 3 | about 3.6 Å from Fig. 2(c) axis | 0.36 nm | (1.34 - 0.26) nm / 3 intervals | yes |
| C-02 | floor of 2-3 nS is about 20-25 percent of the maximum | 2.5/12.5 = 20 percent | Fig. 2(b) colour-scale maximum 12.51 nS | yes |

Items corrected during this phase: the contrast was first written "about 4-5" and is now "about 3-5" everywhere (see 6).

## 3. Quotations

All 29 claim texts were compared with `paper.txt` after removing whitespace, hyphenation and line breaks. 27 match exactly; B-01 differs only by a page break that falls inside the sentence ("intra-" / "unit-cell" across pages 3-4), and D-05 matched after Unicode normalisation of the "Š". Locations were checked against the page images. The quotations in the reference files were compared with the downloaded texts (C-001, C-002, C-003) or the abstract records (others) and agree.

## 4. Consistency

`claims.json`, the scrutiny blocks and the synthesis tables were generated from one data file, so verdict, severity and confidence agree in all three (checked by the validator for the table; checked by hand for 10 non-Supported claims). One change was made late: D-03 confidence was lowered from Medium to Low because only record-level access to [33] and [34] was reached; it is consistent in all files.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| B-01 (Major): registry not described | The Bi lattice of the BiO surface sits above Cu, as is standard, and maxima fall at bond centres whichever way the lattice points are labelled, so the O assignment is robust | partly: the review cites [46] for the Bi-above-Cu statement and says the type of assignment is plausible; it keeps the point that the paper does not say how the overlay was fixed and that a half-lattice shift would swap the assignment, and that the scale bars disagree | none; stays Major, Partially Supported, Medium |
| B-08 (Major): Josephson origin only tested at one position | The peak is narrow, grows only at O sites and no peak appears at Cu sites; Josephson origin follows | yes, in B-08 (strongest reading credits it) | none |
| C-02 (Major): qualitative agreement only | The paper says the pattern follows from symmetry; qualitative agreement is all a symmetry fingerprint needs | yes: the review states that this is the case and says the same of [38]; the verdict is Partially Supported, not lower | none |
| C-05 (Major): "reveal how" outruns the data | The abstract and conclusion say "complementary" and "consistent with" | yes: C-06 is Supported as worded | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Contrast quoted as "about 4-5", while the profile values give 3.0 to 4.3 | now "about 3-5" | gen data, 02, 03_scrutiny, 05_methods, 06 | B-01, B-04 | no |
| 2 | D-04 note said "not peer reviewed at time of reading", which I had not checked | removed; now "arXiv record only" | 03_scrutiny group_D | D-04 | no |
| 3 | B-04 said [46] "extracts the Josephson part by subtracting a background"; [46] shows spectra with a small background plus the peak (Fig. S11D-F) | reworded | 03_scrutiny group_B | B-04 | no |
| 4 | D-03 confidence was Medium on record-level access | lowered to Low | claims.json, group_D, 06 | D-03 | no (confidence only) |
| 5 | 05_methods cited an outside source (JCGM 100) that was not opened | the bracketed citation removed | 05_methods | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. No source was found to be misattributed, unsupported or nonexistent.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [44] (C-007; the source of the tight-binding parameters, C-01), [43] (C-015; original Ivanchenko-Zil'berman form, A-07, which rests on C-002), [35] (C-016) and the record-only [33], [34], [16], [6], [14], [15] (D-01, D-02, D-03, C-07; all Low confidence or backed by C-003).
