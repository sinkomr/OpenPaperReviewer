# Verification log

Done in a fresh context: yes (a separate agent with the phase files, not the reasoning that produced them; claude-sonnet-5-6)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | van Ostaay et al. 2011 | full_text | error | other | quotation replaced; the statement in D-01 stands |
| C-006 | Fisher 1994 | full_text | error | unsupported | statement "no spin–orbit coupling" corrected in D-01, ref_26, synthesis §6 |

Valid: C-001 to C-004, C-007 to C-013 (11 sources).

Records: `verify_citations.py` matched 11 entries. It does not cover the two Zenodo DOIs (C-010, C-011); both were checked through the Zenodo API (records 21436565 and 21440266, concept DOI 10.5281/zenodo.21440265; title and creator agree).

Quotations: the recorded quotations of the arXiv sources were matched against the downloaded text. C-012's did not match mechanically and was read by hand (verbatim). The contexts of C-001, C-002, C-005, C-006 and C-007 were read; the others rest on the match and the Phase 4 record.

## 2. Numbers

Recomputed from the deposited arrays with new scripts, or with the review's own fit script for the exponents. Scripts shipped in the deposits were read, not run.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05, I-1: electron-side ratio ν=1/ν=2 | 0.70, 0.93, 0.66, 0.44, 0.25 | 0.697, 0.932, 0.664, 0.435, 0.248 | mean of positive Peh, windows of FigureS3plot.m, five field ranges | yes |
| D-05: hole side | 0.92, 0.83, 0.49, 0.45, 0.46 | 0.916, 0.826, 0.490, 0.452, 0.459 | mean magnitude of negative Peh | yes |
| D-05: 95% interval, 1.5–1.7 T | 0.63–0.80 | 0.63–0.79 | block resampling of field rows, block 4 | yes |
| D-06: factors | 1.1–4 | 1.08–4.0 | reciprocals of the electron-side ratios | yes |
| E-02, I-2 | 0.78 (0.71–0.87), 0.46 (0.39–0.54) | 0.783 (0.71–0.87), 0.459 (0.39–0.54) | stored Tee − Teh, 2000 configurations, resampled | yes |
| E-02: published panel uses the factor | yes | yes | Fig. 4d image compared with the with/without redraw | yes, by eye |
| E-05 | s = 20; ±2.5 t̃; 14 meV | same | t_SC = 0.14 eV = 2.8/20; code draws delta_interface × 2(u − 0.5) | yes |
| E-03 | r = 0.05 | 0.051 | ν=2 output | yes |
| C-02 | exponents 0.90–1.09 | 0.90–1.09 | Weibull fit beyond 0.003 | yes |
| C-08 | 0.44–0.49; 0.31–0.60 | 0.438–0.485; 0.306–0.598 | authors' fit and two other estimators | yes |
| C-09 | αe 0.020 → 0.012 | 0.0202 → 0.0117 | fitted scales | yes |
| D-03 | 22–43%; 0.0077 → 0.0023 | 21.6–43.1%; same | negative fraction and mean | yes |
| D-11 | r = 0.12 (0.08–0.15), Spearman 0.09 | 0.121 (0.09–0.15), 0.089 | Fig. 3b range, block resampling | yes |
| B-06 | "std and mean magnitude 1.20×" | std 1.20; magnitude of mean 1.20; mean \|Peh\| 1.09 | Fig. 2 range | wording corrected |
| D-07 | 258 µV vs 232 µeV | same | 10 nA × h/e²; g µB × 2 T | yes |

## 3. Quotations

`build_claims.py` found 41 of 47 claim texts exactly. The other six (A-02, A-05, C-04, C-10, D-10, F-04) were checked by hand: all are verbatim, and differ from the extracted text only by hyphenation, column breaks or symbols.

## 4. Consistency

Verdict, severity, confidence and tier agree for all 47 claims between the blocks, the synthesis table and `claims.json`. The `used_for` lists did not agree with the blocks for C-003 (C-10 missing), C-004 (B-03 missing), C-010 (F-04 missing, A-08 listed without use) and C-013 (methods missing); corrected.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-05 (Major) | "Nearly identical" refers to shape and asymmetry in the plotted 1.5–1.7 T range, where the hole sides nearly agree | yes: shape is granted; the electron-side scale differs by 30% in that range and more at higher field | none; Major re-rated and kept, since the statement must be narrowed | — |
| D-06 (Major) | Loss explains why both fillings are bipolar; without it they would differ qualitatively (p. 6) | yes, in "Strongest reading" | none; kept, since the sentence claims the extra channel is insignificant | — |
| E-02 (Major) | The factor is a normalization between one and two injected channels, and the shapes then agree | yes: outputs are already per incoming electron, no factor is stated (the caption names only the spin-down flip), and the simulation's own plotting script uses none | evidence added from the simulation deposit | — |
| C-05 (Contradicted, Minor) | A real Gaussian element is right for a class D ensemble in a Majorana basis | no | answered in the block; the sentence names CUE, whose elements are complex | — |
| A-06, C-09, E-05 (Contradicted) | Labelling or wording only | yes: rated Cosmetic or Minor | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fisher [26] said not to treat spin–orbit coupling; it includes spin flips it expects to be spin–orbit mediated | statement corrected; reference verdict Supports in part → Supports | group_D.md, ref_26.md, 06_synthesis.md, citations.json | D-01 | no |
| 2 | Quotation recorded for [28] came from the spin-singlet section and read as the opposite | replaced by the spin-triplet statement | ref_28.md, group_D.md, citations.json | D-01 | no |
| 3 | B-06 gave the mean magnitude ratio as 1.20 | 1.20 is the std and magnitude-of-mean ratio; mean \|Peh\| is 1.09 | group_B.md, 06_synthesis.md | B-06 | no |
| 4 | Disorder range in E-05 given without the code convention | stated how ±2.5 t̃ follows | group_E.md | E-05 | no |
| 5 | Missing replies on E-02 and C-05 | added | group_E.md, group_C.md, 06_synthesis.md | E-02, C-05 | no |
| 6 | `used_for` lists disagreed with the blocks | aligned | citations.json | C-10, B-03, F-04, A-08 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the two corrected statements or of the old quotation.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Published versions were not opened; preprints were read.
