# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Do et al. 2017 | full_text | error | unsupported | The review said the source does not report a broad maximum below 50 K; its Fig. 2B caption does (page rendered and read). F-06 re-judged, I-9 and Section 6 rewritten |
| C-006 | Nasu et al. 2015 | full_text | error | unsupported | F-07 attributed the factor 0.375 to it; not found in its text. Now given as the paper's own |
| C-013 to C-019 | refs 22, 54-56, 57, 58, 63 | metadata | could not open | none | Kept unverified; no verdict rests on their content. A search for ref. 63 found no open copy |

Valid: C-001, C-003, C-004, C-005, C-007, C-008, C-009, C-010, C-011, C-012 (10 sources). Records were matched with `verify_citations.py` (C-010 on a second try after a rate limit). Quotations were matched against the downloaded texts.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05 line fit | χ² 12.7, 9 dof | 12.68 | weighted line through 11 labels of Fig. S4 | yes |
| C-03 frequencies | 2.60, 2.09 GHz; ratio 1.245; bound 1.55 | 2.601, 2.089; 1.245; 1.550 | 2.87 − 28.025 GHz/T × B | yes |
| C-03 rate ratios | 3.6 (40 K), 1.9 (4.3 K), about 10 excess | 3.56, 1.92, 9.9 | 5.84/1.64; 3.29/1.71; (1/1.64 − 1/8.2)/(1/5.84 − 1/8.2) | yes |
| F-02 | 92.8 K | 92.84 K | 8 meV / k_B | yes |
| F-03 | 0.0108 meV, about 200 times below cutoff | 0.01075 meV, 233 | h × 2.6 GHz; 2.5/0.01075 | yes |
| D-02 dipolar ratio | 0.92 | 0.921 | 1 − (6/14)³ | yes |
| D-07 power density | about 9 kW/cm² | 9.15 | 38 mW / (π × (11.5 µm)²) | yes |
| F-07 | 35 K | 34.9 K | 0.375 × 93 | yes |
| F-01, B-03 excess rate | 0.013 (132-160 K), growing on cooling | 0.012 (132 K), 0.028 (152 K), 0.013 (160 K); 0.03 (70-100 K) | 1/T1(on) − 1/T1(off), labels of Figs. S4, S6 | partly: range corrected to 0.01-0.03; growth is mainly below 50 K |

Plot checks: Figs. 2a, 3c, 4a, S4, S6, S7, S9, S10, S11 were rendered and read.

## 3. Quotations

All 33 claim texts were matched by `build_claims.py`: 28 exact, 3 as words only (B-04, E-01, G-02), 2 not found (D-03, D-08). The five were checked by hand: they differ only by line breaks, hyphenation and subscripts. Source quotations in `citations.json` were matched against the downloaded texts (C-002 checked on the rendered page because of symbols).

## 4. Consistency

`claims.json` is built from the registry and the blocks; the synthesis table was updated to the same values. A blocked-by line on F-07 and G-02 was removed: each fails also for its own reasons, which the rubric's blocked-by rule does not cover.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | The off-flake control rises on cooling while flake-1 falls, so background cannot make the decrease | no | severity lowered Major to Minor | p. 4 and Fig. 2a (S6): the comparison is made; only the premise sentence needs a caveat |
| B-04 | All three flakes show T1 falling below 100 K; the thick-flake split adds faster relaxation and is stated in the abstract | no | verdict lowered to Supported (finding withdrawn) | Abstract, sentence on bi-exponential decay below 50 K; Figs. S7, S9 (single fits 100 to 50 K); the conclusion survives because the new component is faster, not slower |
| B-05 | The inset marks T_N lines and has low points there | partly | verdict changed Contradicted to Unsupported; severity kept Major (detection of order is a results conclusion with its own inset) | Fig. 2a inset: low points exist, so the data are not inconsistent with dips, but do not establish them |
| C-03 | The text only "suggests" it | yes (frequency bound) | none | — |
| D-02 | The thick and thin data do differ above 100 K | yes | severity lowered Major to Minor | pp. 6-7 ("not yet clear", systematic thickness study needed) and Abstract, p. 9: no conclusion rests on thickness adding noise |
| D-05 | η does fall on cooling below 100 K, and two time scales are visible without η | partly | severity lowered Major to Minor | p. 6 and Figs. 3a, S7: the two-step decays carry the conclusion; η is secondary |
| D-06 | Off-flake and 8 nm data show no second component | yes (does not exclude flake-induced charge effects) | none | — |
| D-07 | Thick flakes only show it, so it comes from the flake | yes | none | — |
| E-02 | Susceptibility is an independent probe | yes; 9.59 mT counter-evidence added | answered with evidence | — |
| F-01 | On and off curves move in opposite directions; magnetism is the natural source | yes | none | — |
| F-02 | The claim says only "consistent with" | partly | answered with evidence (no step in flake-1 excess rate near 93 K) | — |
| F-03 | The same spins produce both signals | yes | none | — |
| F-07 | Ref. 23 reports a bump below 50 K, so there is a thermodynamic feature | no | answered in F-07; verdict kept: still only a temperature match | — |
| F-08 | The wording is "consistent with" and the abstract defers tests of predictions | yes (title and summary go further) | none | — |
| G-02 | NV relaxometry is a standard local probe | yes (heating untested) | none | — |
| G-03 | The title says "signatures" and the abstract leaves tests open | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ref. 23 misdescribed; F-06 judged Contradicted, Major | Supported, Medium | group_F, ref_23, ref_14, synthesis | F-06, F-07 | yes |
| 2 | B-04 narrowing not required by the data | Supported | group_B, synthesis | B-04 | yes (headline) |
| 3 | B-05 called Contradicted for non-significant features | Unsupported | group_B, synthesis | B-05 | yes |
| 4 | F-04 judged Contradicted though the sentence is general | Partially Supported, Medium | group_F, synthesis | F-04 | yes |
| 5 | A-03, D-02, D-05 severities | Minor | groups A, D, synthesis | A-03, D-02, D-05 | severity only |
| 6 | Factor 0.375 attributed to Nasu et al. | Given as the paper's formula | group_F, ref_65 | F-07 | no |
| 7 | Excess-rate range and growth overstated at high temperature | Corrected numbers | group_B, group_F, synthesis | B-03, F-01, F-02 | no |
| 8 | Fig. S6 label at 175.7 K taken as data; S7 4.3 K label not noted | Flagged as apparent label errors | extraction, group_B, group_D, synthesis | B-01, D-04 | no |
| 9 | F-08 referred to proposals that were not opened | Reference removed | group_F | F-08 | no |
| 10 | Group G literature paragraph garbled | Rewritten | group_G | G-03 | no |
| 11 | Evidence against E-02 omitted (no turnover at 9.59 mT) | Added | group_E, synthesis | E-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: refs 22, 57, 58 (listed in Section 6 and Appendix C only); refs 54-56 (F-04 describes their subject from titles only); ref. 63 (the optical crossover the paper cites in F-07; the F-07 verdict rests on the absence of a model for two relaxation times, not on this source). Most background references of the paper were checked at record level in Phase 1 only and no statement of the review rests on their content.
