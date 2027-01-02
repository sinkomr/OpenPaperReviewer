# Verification log

Done in a fresh context: yes (a separate agent with the phase files, the review folder and the paper, without the reasoning behind the review)
Web access: yes (used for the record lookup; cited preprints were checked against the copies read in Phase 4)

## 1. Sources

Record lookup (`verify_citations.py`): 9 of 9 match. No source is in error and none could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001 to C-009 (9 sources). Quotations of C-001 to C-006 and C-008 were matched against the local preprint texts. C-007 and C-009 are abstract quotations kept from Phase 4: their records were looked up here, their abstracts were not reopened, and no Critical or Major finding rests on them.

## 2. Numbers

Values read from Fig. 5c and 5f were re-read from a 600 dpi render of page 9.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, Fig. 5f line | slope -0.108 eV nm, R^2 0.22, SE 0.059 | -0.1076, 0.216, 0.0591 | least squares on 14 re-read points | yes |
| D-02 (earlier), pairing rule on Fig. 5c | 35 pairs, R^2 0.18, 2.0x10^5 m/s | 36, 0.22, 2.2x10^5; 30-40, 0.07-0.32 under ±0.01 eV | all pairs with difference up to 50 meV | reading-sensitive; removed |
| D-02, global fit (added) | none | rms 0.060 eV (p = d0 = 0, slope 0.44 eV nm); 0.043 eV (free, 0.52) | E = a k + b, k = π(n+p)/(N+d0), 32 states | new |
| D-03 | L about 83° from c | 83.1° | atan(2π/(√3·0.426) / (π/3.04)) | yes |
| D-04 | 1.6x10^5 m/s | 1.63x10^5 | 0.108 eV nm / ħ | yes, as arithmetic |
| D-07 | rms 0.17, max 0.39, 14 above 0.1; 0.27/0.15/0.05 | 0.170, 0.392, 14; 0.270/0.150/0.049 | 32 same-index differences | yes |
| C-01 | factor 0.060; bound 0.12; 0.11 at 10 mV | 0.0595; 0.119; 0.107 | x/sinh x; 2J1(z)/z | yes |
| C-01, Fig. 7c colour map | period 0.099 V, amplitude/mean 0.29 | 0.0985 V, 0.27; map minimum 0.00, maximum 1.00 | nearest colour-bar value, sinusoid fit -0.75 to -0.1 V | yes; zero level unknown |
| D-01 | A/n^2 4.8, 1.7, 1.4, 1.6, 1.8; m* 0.08-0.28; global rms 0.08, max 0.19 | same; 0.077, 0.188 | least squares | yes |
| B-05 | slope -0.062, R^2 0.93 | -0.0624, 0.926 | Table I | yes |
| D-06 | δk 0.22 nm^-1 at Δd = 1 nm | 0.22 | π·0.07 | yes |

## 3. Quotations

All 40 claim texts were matched mechanically: 39 exact. F-04 was not matched because the PDF breaks "one-dimensional" across lines; checked by hand at Sec. 4, p. 8, and it is verbatim. Short quotations in the Critical and Major blocks were checked against the text. Two page references were corrected (p. 9 to p. 8 for the room-temperature statement in C-01; the fit-parameter passage in D-01 is on p. 9).

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks after the corrections; the synthesis appendix was edited to match. Counts: 10 Supported, 15 Partially Supported, 8 Unsupported, 3 Contradicted, 4 Cannot Evaluate; 1 Critical, 8 Major, 21 Minor.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-03 | Fig. 5f is only qualitative; Γ-L is a slip; the data agree with DFT if fitted properly | partly | answered with evidence; Critical kept | p. 11 caveat is overridden by p. 12 and the abstract; Fig. 6f has no Γ-Z line |
| D-02 | The 32 energies follow one phase-accumulation dispersion; Fig. 5f only uses a noisy estimator | no | Contradicted to Partially Supported; Critical to Major | Fig. 5c (top) with Eq. 2, Sec. 4, p. 9-10: the energies collapse to about 0.05 eV, so the model survives in narrower form |
| D-04 | The value is called approximate and qualitative | partly | verdict raised to Contradicted; Major kept | none |
| D-05 | A proper fit comes near the calculated slope | no | answered with evidence; kept | none: the calculated band is along another direction |
| D-07 | The top calculated state is unobserved, so indices are shifted in thin flakes | no | answered with evidence; Major kept | none: Fig. 5c pairs equal indices |
| C-01 | Peak spacing follows thickness as quantization predicts; the colour zero is arbitrary | no | Partially Supported, Major to Supported, no severity | Fig. 5a,c,d and Sec. 4, p. 8: systematic thickness dependence establishes QWS; the contrast conflict rests on a zero level Fig. 7c does not give |
| D-01 | E0 and A are stated to be empirical and no conclusion uses them | no | Unsupported to Partially Supported; Major to Minor | Sec. 4, p. 9 (fit parameters absorb non-parabolicity); abstract and conclusion rest on the phase model, not this fit |
| C-02 | The introduction says the states are bulk-derived | yes, I-3 | none: title, abstract and conclusion still say Dirac electrons | — |
| F-02 | The text mainly argues confinement rather than defect origin | yes | none: abstract and p. 12-13 still infer Dirac states | — |
| A-01 | A 3 QL atomic image is in the supplement; glovebox transfer and anneal are described | yes, block; added to I-5 | none: supplement unavailable | — |
| B-01 | Ten thicknesses show a monotonic ratio under consistent conditions | yes | none: no repeats or uncertainties | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-02 said the energies do not collapse onto a dispersion; a global fit shows they do | rewritten | group_D, synthesis, methods | D-02 | yes: Contradicted/Critical/High to Partially Supported/Major/Medium |
| 2 | D-03 rested partly on the same statement and was marked blocked by D-02 | basis now geometry and the published slope against the paper's own energies | group_D, synthesis | D-03 | no |
| 3 | D-04 uncertainty understated the problem | global-fit velocity added | group_D, synthesis | D-04 | yes: Unsupported to Contradicted |
| 4 | D-05 did not address the refit | added; blocked by D-03 and D-04 | group_D | D-05 | no |
| 5 | D-07 missed that renumbering states closes much of the gap | added | group_D, synthesis | D-07 | no |
| 6 | C-01 contrast conflict rested on an unlikely zero level and was headlined in the summary | downgraded to a caveat | group_C, synthesis, methods | C-01 | yes: Partially Supported/Major to Supported |
| 7 | D-01 rated above what any conclusion depends on | re-rated | group_D, synthesis | D-01 | yes: Unsupported/Major to Partially Supported/Minor |
| 8 | Two page references | corrected | group_C, group_D | C-01, D-01 | no |

Final sweep: no source is marked as an error; the phase files were searched for statements of the old D-02 and C-01 findings, and the synthesis, blocks and methods were updated.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none.

Not verified: the supplementary material; the published versions of sources read as preprints; the abstracts of C-007 and C-009 were not reopened. Minor findings were not re-examined beyond the numbers above.
