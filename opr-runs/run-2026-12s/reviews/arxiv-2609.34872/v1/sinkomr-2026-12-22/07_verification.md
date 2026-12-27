# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error. C-004 and C-005 could not be read; both were already marked unverified and are kept so.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Joshi et al. 2023 | metadata | could not open | — | stays unverified; A-05 stays Cannot Evaluate |
| C-005 | Misiewicz et al. 2003 | none | could not open | — | stays unverified; no verdict rests on it |

Valid: C-001, C-002, C-003 (3 sources). C-001 and C-002: Crossref record matches and the abstract, re-read in this phase, holds the recorded quotation. C-003: the quotation is in the downloaded arXiv PDF; the arXiv record lookup failed twice (HTTP 429, timeout), so authors and title were matched by hand against the PDF. The record lookup also matched C-001, C-002 and C-004.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03, Topic 1: fit of the printed curve | 0.937, 1.055, 1.116 eV | 0.937, 1.055, 1.116 eV | own digitization of Fig 9 and own least-squares fit | yes |
| D-03, I-3: fit of the data, n = 3, 0.80-1.254 eV | 0.954, 1.093, 1.096 eV | 0.954, 1.095, 1.095 eV | same | yes |
| D-03: n = 2 | 0.97, 1.09, 1.12 eV | 0.974, 1.086, 1.118 eV | same | yes |
| D-03, I-3: middle energy against fit range | 1.01 to 1.09 eV | 1.02 to 1.095 eV | upper end 1.23-1.256 eV | yes, within 10 meV |
| D-05: PLE maxima in Fig 8 | 1.097, 1.123 eV | 1.096, 1.123 eV | red pixels, 980 px/eV; no maximum at 1.06 eV, slight shoulder near 1.07 eV | yes |
| D-07, D-08 | 1393 K, 696 K; 4.6 kT | 1393 K, 696 K; 4.64 | 120 and 60 meV / 0.08617 meV/K; 120 / 25.85 | yes |
| B-07 | 162 and 167 meV | 162 and 167 meV | 1.145 - 0.983; 1.214 - 1.047. The paper's own text values give 170 and 160 meV | yes |
| B-10 | 23/36, 19/25, 15/12 meV | same within 1 meV | Fig 5a | yes |
| E-02 | 1228-1256 nm; about 1290-1370 nm | 1228-1256 nm; 1291-1367 nm | 1239.84 / E | yes |

A further result of the refit: with the middle energy held at 1.055 eV the rms is within 1 % of the best, and at 1.02 eV within 3 %. The data are compatible with the published energies but do not fix them. This is recorded in Topic 1.

## 3. Quotations

All 33 claim texts were matched against the paper's text: 32 exact. C-02 was not matched because "barrier-related" is split over a line break; checked by hand, verbatim on p6.

## 4. Consistency

No difference found between scrutiny blocks and the Appendix A table before this phase. After the two severity changes, the blocks, Appendix A and `claims.json` (rebuilt) agree.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-07 (Critical) | The Conclusion only says the spacing "should allow to minimize carrier losses" | no | answered with evidence; Critical kept: the Abstract states suppression as a result and the spacing itself is tentative | — |
| E-01 (Critical) | The wording is an aim ("for better carrier capture efficiency"), and what is shown is improved confinement | no | answered with evidence; Critical kept: the design aim and the deeper confinement of C (p4-5, Figs 4, 5a) show no better capture in any form, and the rubric makes an Unsupported headline claim Critical | — |
| D-06 (Major) | The body hedges ("suggest ... at least one QD excited state", p7-8) | yes, in D-06 | none; the Abstract and Conclusion do not carry the hedge | — |
| D-03 (Major) | The published fit follows the data | yes, in D-03 and Topic 1 | answered with evidence (middle energy held fixed); kept | — |
| D-05 (Major) | A shift error could move the 1.097 eV maximum onto 1.06 eV | no | answered with evidence: maxima 26 meV apart, fitted energies 60 meV; kept | — |
| B-07 (was Major) | The barrier is wider-gap, and C shows what it gives | partly (E-03) | severity lowered to Minor | p4-5, Figs 4, 5a: C, with B's barrier, has about 240 meV spacing against 160 meV in A, so the design conclusion stands |
| B-10 (was Major) | The inference is hedged and nothing is built on it | no | severity lowered to Minor | p6 ("may indicate"), p7-9: the level separation in the conclusions comes from PR and PLE, not from the power shift |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-01 did not answer the reply that the wording is only an aim | added; severity unchanged | group_E.md, 06_synthesis.md | E-01 | no |
| 2 | B-07 rated Major although no conclusion depends on it | Minor; moved to section 4 | group_B.md, 06_synthesis.md, claims.json | B-07 | no |
| 3 | B-10 rated Major although no conclusion depends on it | Minor; moved to section 4 | group_B.md, 06_synthesis.md, claims.json | B-10 | no |
| 4 | D-05 did not answer the shift-error reply; D-07 did not address the Conclusion's cautious wording | added | group_D.md, 06_synthesis.md | D-05, D-07 | no |
| 5 | Refit robustness not stated for the published values | independent check added | 05_methods.md | D-03 | no |
| 6 | C-003 record lookup not noted | note added | citations.json | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-004 (A-05, Cannot Evaluate); C-005 (the PR exponent n = 3 and its benchmark in P-10; no verdict rests on it).
