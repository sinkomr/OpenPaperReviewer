# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Khandelwal et al. 2025 [46] | abstract | error | misattributed | title lacked "at 650 °C"; corrected from the Crossref record; the statements resting on the abstract stand |
| C-003 | Ramjan et al. 2024 [45] | metadata | could not open | none | stays unverified; 450 °C values are taken as the paper plots them |
| C-004 | Dew-Hughes 1974 [51] | metadata | could not open | none | stays unverified; D-03 rests on Fig. 6, C-001 and C-005 |

Valid: C-001, C-005 (2 sources). Record lookup: 5 of 5 match after adding the year to C-005. The quotations and Bean expression attributed to C-001 and C-005 were matched against the downloaded preprint texts; the C-002 statements against the Crossref abstract, retrieved again in this phase. The paper's other references were only record-checked in Phase 1 and support no finding.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, F-02: as-cast Jc in Fig. 5 at 1, 2, 5 T | 6.1e7, 2.8e7, 3.6e6 | 5.2e7, 2.5e7, 3.2e6 | marker colour and axis pixels | No, 11–18 % high; corrected |
| I-1, F-02: implied by Fig. 8 | 1.4e7, 7e6, 8e5 | 1.45e7, 7.5e6, 8.6e5 | Fig. 5 Ann3 (6.3e8, 3.8e8, 1.12e8) / Fig. 8 ratio (44, 51, 131) | Within reading; updated |
| I-1: factor | 4.4, 3.8, 4.3 | 3.6, 3.4, 3.8 | ratio of the two rows above | No; corrected. "3–4 times" stands |
| I-1: factors with Fig. 7 Ann3 | 3.3–3.8 | 3.0–3.4 | 2.5e7/(4.36e8/51); 3.2e6/(1.25e8/131) | No; corrected |
| F-02: 550 °C enhancement, Fig. 5 reference, 2 T | 16 and 14 | 13–17 | Ann3, CW3 from Fig. 5 or 7 over 2.5e7; rivals 18, 22 | Updated; conclusion unchanged |
| F-02: same, 5 T | 35 and 43 | 35–52 | same over 3.2e6; rival 65 | Updated; conclusion unchanged |
| F-02: zero field | 5.3 against 11 | 5.3, 11 | 23/4.35; 49/4.4 | Yes |
| D-05, I-2 | 68 %, 66 % | 67 %, 65 % | (4.33+1.0)/7.96; (1.35+2.7)/6.3 | Yes |
| I-2: Ann1 5 K over 4 K | 1.1–1.4 | 1.15, 1.37 | 3.6/3.13; 1.55/1.13 | Yes |
| D-03 | h = 0.21 | 0.20–0.21 | 1.25–1.3 T / 6.24 T | Yes |
| C-05 | factors 2, 2.7 | 1.9, 2.7 | 1.75/0.9; 0.92/0.34 | Yes |
| F-01 | retention ratios | same | 0.52/8.5, 0.34/16, 0.13/31; 1.7/15.8, 0.92/19.4, 0.10/22.5 | Yes |
| E-08 | 765, 506, 65 | same | Jc × temperature | Yes |

Tc midpoints behind B-01 were re-read from Fig. 3 and agree within 0.01 K.

## 3. Quotations

All 41 claim texts were matched against the raw text extraction. Four were not verbatim: B-02 (wording), E-07 ("within each series" for "within each SCA series"), A-05 and D-03 (cut before a subscript or noun); A-01, A-02 and F-03 were truncated and have been completed. All were corrected in the registry and blocks. Final state: 31 exact, 7 matching in words (symbols differ; numbers checked by eye), 3 not found by machine and checked by hand (A-02, E-04: line-break hyphens; E-09: page break). One quotation-marked paraphrase in I-6 of the synthesis was rewritten as a paraphrase.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. Verdicts, severities and confidences agree with Appendix A after the F-04 change.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-02 (Critical) | Figs. 7 and 8 agree; only the Fig. 5 as-cast curve is wrong, so the ranking holds | partly | answered with evidence: the text's 4.35e8 and the other two series' as-cast points agree with Fig. 5. Fig. 4 cannot decide without dimensions. Verdict and Critical kept, confidence stays Medium | — |
| F-05 (Critical) | The abstract claims only an "effective balance" with enhanced pinning, which the gains support | partly | kept: the registered Sec. 4 claim asserts an optimum and overall superiority, which no narrower reading keeps. The abstract's weaker sentence would stand as a statement of gain | — |
| B-01 | The net trend is upward; reversals of 0.01–0.03 K are within thermometry error | yes | kept: the headline rule makes a narrowed headline claim Major. This is the lightest of the Major findings | — |
| C-05 | "Marginal" is relative to the first tenfold gain, and Sec. 3 discusses the cold-worked high-field advantage | yes | kept: Sec. 3.1 says "across the entire field range" and the abstract calls the later changes marginal without limit | — |
| C-08, E-09 | Recovery and cold work changing dislocation density is textbook | yes | kept: density is not measured, and the conclusions rest on it | — |
| D-05 | The curves are only "illustrated", not a fit | partly | kept: the text says the data were analysed with two mechanisms, and the pair falls a third short | — |
| D-06 | Peak positions match standard forms | yes | none | — |
| D-07 | The caption calls the two curves representative; processed samples show two humps | yes | none | — |
| E-02 | [46] supports it at 650 °C | yes | none: no location of α is shown here | — |
| E-06 | "Higher" holds for the first cycle | yes | none: 650 °C Ann2 is far below CW2 | — |
| E-10 | As-cast melts can differ | yes | none | — |
| F-01 | 550 °C is the compromise between the other two | yes | none | — |
| F-03 | A "cycle" ends in annealing, so Ann3 is meant | partly | answered: even against Ann3, comparable only at 7 T | — |
| F-04 (Major) | Only the wording is wrong; the 550 °C route does carry Jc above 7 T | no | severity lowered to Minor | Sec. 3.1, p. 3, and Fig. 5: CW3 and Ann3 measured to 8.5 and about 8 T; Ann1 3.38e7 at 7 T. The conclusion that the route retains Jc above 7 T survives (C-07) |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 5 as-cast readings high; derived factors and enhancements off | re-read and recomputed | 00, group_C, group_F, 06 | F-02, C-06 | No |
| 2 | C-05 and I-4 said the Jc cutoff moves from 7 to 8.5 T; Ann1, CW2 and Ann2 were simply not measured above 7 T | restated | group_C, 06, claims.json | C-05 | No |
| 3 | F-04 rated Major | Minor; moved to section 4 | group_F, 06, claims.json | F-04 | Severity only |
| 4 | Seven claim texts wrong or truncated | verbatim text | 02, blocks, claims.json | A-01, A-02, A-05, B-02, D-03, E-07, F-03 | No |
| 5 | Title of [46] incomplete | corrected | citations.json, 06 | none | No |
| 6 | Reply about Fig. 5 being the wrong figure not fully addressed | evidence and limit of Fig. 4 added | group_F, 06 | F-02, F-03 | No |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error other than in its corrected form.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [45] (C-003), origin of the 450 °C values used in E-01, E-04, F-02 and F-03, which are taken as this paper plots them; [51] (C-004), the Dew-Hughes forms, checked instead through C-001 and C-005.

Open doubt, not turned into a finding: Ann1, CW2 and Ann2 were swept only to 7 T, where a loop closes at the turning field, so their 7 T values (C-04, E-07, F-03) may be underestimates.
