# Verification log

Done in a fresh context: yes
Web access: yes (OpenAlex and the record lookups; several publisher, repository and NRAO hosts were refused by the session network policy and were not worked around)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Hesper et al. 2017 | abstract | error | unsupported | patched: no longer cited as the source of a general method requirement (methods, Topic 4); its use for reflections dominating IRR holds |
| C-008 | Carpenter et al. 2022 | full_text | error | other | patched: the 12 and 16 GHz per sideband figures are now stated as Band 6 upgrade figures (E-02, ref_10) |
| C-009 | Cristal and Young 1965 | abstract | error | unsupported | patched: removed from the general reproducibility requirement (methods, Topic 2), now marked unverified judgement |
| C-010 | Kerr et al., ALMA Memo 357 | none | could not open | | kept as unverified; D-04 rests on algebra from the paper's own definitions |
| C-011 | Hesper et al. 2022 | none | could not open | | kept as unverified; E-04 stays Cannot Evaluate |
| C-012 | ALMA System Technical Requirements | none | could not open | | kept as unverified; no claim rests on it |

Valid: C-001, C-002, C-003, C-005, C-006, C-007 (6 sources).

Records: 9 of 9 identifiers match; three works have no identifier. No correction or retraction was reported. Abstracts of the eight DOI works were reopened through OpenAlex in this phase. For [19], on which the Major finding D-08 partly rests, the published version was not reached: the listed copies at pure.rug.nl and repositorio.uchile.cl were each tried once and refused; the arXiv title search found no candidate. The quotation for C-001 was extended so that it also supports the hybrid layout (E-01, C-04).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, I-1 | phase up to 97.1°, above 96° near 16–19 GHz | 97.1° at 16.3 GHz; 1 GHz running mean peaks at 96.3° | digitised Fig. 6b | yes |
| C-02 | error bars about ±4° | half-widths about 3° to 5.5° | bar ends in Fig. 6b (the 16.4 GHz bar is clipped at 100°) | wording changed to ±3–5° |
| C-01, D-08 | 0.62 dB | 0.62 dB at 13.1 GHz | digitised Fig. 6b | yes |
| C-03, I-2 | 79 %, −1.0 dB, about 0.8 dB unaccounted | 0.792, −1.01 dB; −0.82 dB with −17 and −18 dB added | 10^(−0.378) + 10^(−0.428) + 10^(−1.7) + 10^(−1.8) | yes |
| C-03 | simulation "much closer to −3 dB per port" | simulated sum about −0.3 dB at 18.5 GHz | 10^(−0.316) + 10^(−0.345) = 0.935 | imprecise; reworded |
| D-01, I-3 | USB 9.8 ± 0.3 dB at 18.1 GHz | 9.84 dB | marker lower edge 8.8 dB plus marker radius 1.04 dB, Fig. 8b | yes |
| D-08, I-4 | about 23 dB; about 19.5 dB | 23.0 dB; 19.5 dB | Eq. 1 at (0.62 dB, 7.1°) and (0.75 dB, 11°) | yes |
| D-04 | printed Eqs. 16–17 give −100 and −0.01 for true 100 and 80 | same | algebra from M_U, M_L, M_DSB; equations checked on the page image | yes |
| D-05 | mean offset 18 K | 18.1 K (median 17.8 K) | digitised Fig. 8a | yes |
| A-02 | 25.6 and 20.0 dB | 25.6, 19.98 dB | Eq. 1 | yes |
| A-03 | 205.5 and 31.4 Ω; 1.2×10⁵ m/s | 205.5, 31.4 Ω; 1.24×10⁵ m/s | √(L′/C′); 1/√(L′C′) | yes |
| A-01 | 0.31 dB ripple, 90° | 0.306 dB, 90.000° | ideal five-section cascade | yes |
| D-06 | 0.77 to 1.58; 57 % and 34 % | same | digitised Fig. 8c | yes |

## 3. Quotations

All 30 claim texts were matched mechanically against the paper's text: 27 exact, 1 as words only (C-05, the symbol in −15 dB), 2 not found (D-04, printed equations; E-03, sentence interrupted by Table III). D-04 and E-03 were checked by hand on the page 7 image and C-05 against the text: all verbatim and correctly located. The quotations of the Major claims (C-02, C-03, D-01, D-08) are verbatim.

## 4. Consistency

No claim differed between its scrutiny block, the synthesis table and `claims.json` after `claims.json` was built from the registry and blocks. The two confidence changes below were applied to block and table.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 (Major) | The peaks are standing-wave ripple from residual mismatch (§IV-A); the smoothed curve is about 6°, and 6° is a one-figure bound | partly | answered with the smoothed value (96.3°) and the lack of an uncertainty; confidence High to Medium; verdict and severity kept, since the stated bound must be widened or given an uncertainty | — |
| C-03 (Major) | "Low loss" refers to the Nb conductor (§II-A), and §IV-A already reports increased insertion loss above 15 GHz | partly | answered: abstract and §V still say low loss without a figure, so the disclosure is not carried into the conclusions; kept | — |
| D-01 (Major) | 9.8 ± 0.3 dB is 10 dB within reading error, and "nearly the entire band" is used in §IV-B | partly | answered: the range 19.5–20 GHz is not shown while §V says full band; wording added; kept | — |
| D-08 (Major) | Imbalance alone gives at least 23 dB, above the minima and the averages, so the hybrid does not dominate | yes, in I-4 | kept: §IV-A itself says mismatch matters for receiver IRR and nothing separates it; confidence High to Medium (rests partly on abstracts and on judgement) | — |

No severity was changed. Re-rated on the rubric's tests, each of the four needs a headline statement narrowed or given evidence it lacks.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | [C-009] and [C-004] cited for general standard-practice requirements their abstracts do not state | marked as unverified judgement; status corrected | 05_methods.md, citations.json, 06_synthesis.md | none | no |
| 2 | Roadmap per-sideband figures not limited to Band 6 | reworded; status corrected | group_E.md, ref_10.md, citations.json, 06_synthesis.md | E-02 | no |
| 3 | Khaira et al. called a "bridge-free-style route", which the abstract does not say; garbled loss sentence | reworded | group_E.md, group_C.md | E-05, C-03 | no |
| 4 | Simulation loss described as much closer to −3 dB per port | replaced by the simulated sum, about −0.3 dB | group_C.md | C-03 | no |
| 5 | Phase error bars given as about ±4° | ±3–5° | group_C.md, group_B.md | C-02, B-02 | no |
| 6 | Large LSB error bar at 5.1 GHz not mentioned | added | group_D.md, 06_synthesis.md | D-01 | no |
| 7 | Replies to the authors' likely defence missing | added | group_C.md, 06_synthesis.md | C-02, C-03, D-01 | no |
| 8 | Confidence too high | High to Medium | group_C.md, group_D.md, 06_synthesis.md | C-02, D-08 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement in error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (the Kerr three-ratio method as the paper's cited basis; no finding rests on it), C-011 (the 4–20 GHz comparison receiver; E-04, Cannot Evaluate), C-012 (the 13 and 15 dB ALMA requirement figures; no claim rests on them).
