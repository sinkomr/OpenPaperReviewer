# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

All nine records were matched by DOI with `verify_citations.py` (titles of C-001 and C-007 compared by hand). The quotations of C-001, C-002 and C-004 to C-009 were matched mechanically against the saved full texts; the C-003 quotation is from the abstract record and was accepted as recorded in Phase 4. Four sources had a statement attached to them that needed correction:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Liao et al. (2015) | full_text | error | other | localization is shown at 3 QL and below, not at 6 nm; caveat added |
| C-004 | Huang, Skinner, Shklovskii (2022) | full_text | error | unsupported | no threshold-temperature correlation is reported; relabelled as the reviewer's inference |
| C-005 | Middleton, Wingreen (1993) | full_text | error | unsupported | same |
| C-007 | Teo, Fu, Kane (2008) | full_text | error | other | it does interpolate Bi-Sb tight-binding parameters; "does not support" changed to "supports in part" |

Valid: C-001, C-003, C-006, C-008, C-009 (5 sources). The four above are now `corrected`.

## 2. Numbers

Plot values were re-read from 300 dpi renderings (Figs. 1, 7a, S3, S4b, S4c).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05, F-01, I-1: model gap at 6 nm | about 85 meV | 84 meV | Fig. 1, x = 0.72 dashed curve at 6 nm | yes |
| D-05: energy at 3 K | 0.26 meV | 0.2585 meV | 8.617e-5 eV/K × 3 K | yes |
| D-05, I-1: ratio | about 330 (300) | 325 to 330 | 84 or 85 / 0.2585 | yes |
| D-05: threshold at 3 K | about 0.15 | 0.16 | Fig. S4b, 37.5 µm device | yes |
| E-03, I-3: range of V/L | about 100 | 97 | 2.49 / 0.0258 | yes |
| E-03, I-3: range of temperature | about 12 | 12.0 | 0.90 / 0.075 | yes |
| E-03, I-3: log-log slope | about 1.9 | 1.90 (least squares, five points); 1.84 (end points) | log V/L against log T | yes |
| E-03: slope without the 0.075 K point | (added) about 2.4 | 2.36 | log(2.3/0.066) / log(0.9/0.2) | — |
| B-02 | 3.8 and 2.5e12 cm⁻² | 3.8 and 2.5e12 | 8 T / (e × 1.3 or 2.0 kΩ) | yes |
| B-04 | 151 and 125 meV | 151 and 125 meV | 0.309 eV·nm × sqrt(2πn) | yes |
| C-01 | below 3e-4 e²/h | 2.9e-4 | 5e-5 × 148/25.6 | yes |
| C-05 | L/W = 4.9 | 4.9 | 6.125/1.25 | yes |
| E-01 | thresholds ratio 2.0, length 2.1 | 2.0, 2.13 | 0.18/0.09; 80/37.5 | yes |

Figure images: `fig2a_afm.png` and `figS4c.png` show what their captions say. `fig7a.png` had the exponents of its colour scale cut off; it was cropped again from the paper.

## 3. Quotations

All 33 claim texts were found exactly in the paper's text (`build_claims.py --paper`). Other quoted strings in the phase files were matched against the paper and saved sources; the unmatched ones are record titles, the abstract quotation of C-003, the abstract-page comments field and the reviewer's own phrases in quotation marks. D-04 misattributed the words "scale linearly" (they are in §VI, not ref. [24]); fixed.

## 4. Consistency

Before the corrections, `build_claims.py` reported no difference between blocks and `claims.json`. `claims.json` was rebuilt from the registry and blocks afterwards, and the synthesis table was edited to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-01 (Critical) | §V words it as "can be caused by surface hybridization"; Au devices exclude contacts; the model predicts an insulator at 6 nm; §VII asks for further work | yes: the title states an observation without the hedge, and no test separates hybridization from disorder | none | — |
| F-02 (Critical) | gate tuning, Au control and vanishing at 9 nm together point to hybridization | yes (C-06, A-04, F-01 alternatives) | removed the blocked-by on C-06, since F-02 also fails on its own | — |
| A-04 (Major) | "closed" means connected; §III and the Fig. 2a caption disclose the holes | partly | confidence High to Medium (wording is open to that reading); severity kept, because the conclusions do not consider the holes as a route to insulation | — |
| C-06 (Major) | the 9 nm device conducts at zero bias, which size alone does not explain | yes, in the block | none | — |
| C-07 (Major) | the Fig. 7a caption says its gap is superconducting; other devices stay insulating | yes: this is the exception the narrower statement names | none | — |
| D-05 (Major) | the paper says the IV gap is not the hybridization gap and makes the estimate conditional ("if ... is an indication") | partly | severity lowered to Minor | §VI, p.5: "the gap extracted from IV curves is not expected to correspond directly to the hybridization gap". The estimate serves only the Zeeman comparison there; that paragraph's call for further research, the abstract ("remains partially unresolved") and §VII do not use it |
| E-03 (Major) | proportionality holds at fixed disorder, which varies between films (SM §3) | no | answered with evidence in the block; verdict and severity kept | — |
| E-04 (Major) | the correlation spans two decades across films | yes: a correlation does not identify the mechanism | removed the blocked-by on E-03, since E-04 fails on its own; corrected the source attribution | — |
| F-05 (Major) | the abstract adds that the results "expose a knowledge gap" | yes: the "significant step" still rests on F-02 | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-05 rated Major though no headline or concluding claim uses the estimate | severity Minor; issue I-4 moved to Section 4; later issues renumbered | group_D, 06, claims.json | D-05 | no (severity) |
| 2 | A-04 confidence High on a judgement about the word "closed" | Medium | group_A, 06, claims.json | A-04 | no |
| 3 | blocked-by listed for claims that also fail on their own | removed | group_E, group_F, claims.json | E-04, F-02 | no |
| 4 | Liao et al. used without its thickness range | caveat added | group_C, group_F, ref_X2, 06 | C-06, F-01 | no |
| 5 | correlation expectation attributed to [C-004, C-005] | marked as inference | group_E, 06 | E-04 | no |
| 6 | [23] described as not supporting | supports the method only | group_A, ref_23, 06, claims.json | A-02 | no |
| 7 | "scale linearly" attributed to ref. [24] | §VI | group_D | D-04 | no |
| 8 | F-05 location implied the quoted words are in the abstract | "cf. Abstract" | 02, group_F, claims.json | F-05 | no |
| 9 | Fig. 7a image cut off the colour-scale exponents | cropped again | figures/fig7a.png | C-07 | no |
| 10 | citation verification "partial" with no source the review relies on left unverified | `all`, with the scope stated in Appendix C | 06, run.json | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source for a statement marked above as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none in the citations table. References of the paper that were not opened ([14], [16], [38], [52] and background) carry no finding. The remark in C-02 on titanium's gap scale is from recollection and is marked so; C-02's verdict also rests on the absence of a test in the paper.
