# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Brüning et al. (ref. 54) | full_text | error | other (read only in part: Fig. 1 shows 0 and 9 T curves nearly coinciding above a few kelvin) | redo B-12; status corrected |

Valid: C-001, C-002, C-003, C-004, C-005, C-007, C-008, C-009, C-010, C-011, C-012 (11 sources). Records of all 12 entries matched on identifier lookup (`verify_citations.py`). C-001, C-002, C-003, C-005 to C-010 were re-downloaded and their quotations matched; C-004, C-011 and C-012 were checked against OpenAlex abstracts (C-012 differs only in LaTeX markup).

## 2. Numbers

Figure values were re-read from the vector graphics of the PDF with a separate script.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-10, mu at 2 K from rho and n | 24 (plotted 56) | 24.5 (plotted 55.8) | 1/(1.30e26 x 1.602e-19 x 1.96e-5) m^2/Vs | yes |
| A-10, plotted/computed | 2.3–4.5 | 2.3 (2 K), 2.9 (20 K), 3.3 (50 K), 3.6 (100 K), 4.4 (150 K), 4.1 (200 K) | same at each plotted temperature | range narrowed to 2.3–4.4 |
| D-04, rescaled S_sc | 0.7, 1.8, 2.4, 2.5, 2.0, 1.4 uV/K | 0.68, 1.84, 2.42, 2.51, 2.00, 1.40 | plotted S_sc / ratio above | yes |
| D-04, plotted S_sc / data | 4.9 (50 K), 23 (70 K) | 4.9, 23 | Fig. 3(b) markers | yes |
| B-06, S_N0 exponent | matches r = -1/2 | S_N0(100 K) - S_N0(2 K) = 2.6 uV/K; r = -1/2 gives 2.6, r = 0 gives 3.9 | (pi^2/3)(kB/e)(r+3/2)/eta, eta = 551 and 92 | yes |
| C-03, kappa_el at 80 K | 1.40 plotted, 0.39 from the law | about 1.4; 0.39 | 2.44e-8 x 80 / 4.99e-6 | yes |
| A-04, Hamann fit at 20 K | 0.98 mOhm cm | 0.978 | Eq. (1) with stated parameters | yes |
| A-09, gamma0 and m* | 1.5, 60; 0.64, about 120 with Ref. 26's n | 1.50, 60; 0.64, 117 | free-electron formula; n^(1/3) | yes |
| B-11, energies | 1.04 and 1.29 meV | 1.04, 1.29 | 2 mu_B x 9 T; kB x 15 K | yes |

## 3. Quotations

All 39 claim texts were matched by `build_claims.py` against the paper text: 23 exact, 12 as words only, 4 not found (A-02, B-05, B-07, D-04). The four were compared by hand and are verbatim; the match fails on symbols, superscripts and a page break. The short quotations "most likely" and "very likely" are on p.3 and p.5.

## 4. Consistency

No differences between blocks, synthesis table and `claims.json` after the rebuild (39 claims).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-08/A-10 | A lower density and higher mobility than CsV6Sb6 holds even at 24 cm^2/Vs; only the number is off | partly | split: A-08 (density) Supported; A-10 (mobility) Contradicted, Major kept: the paper does not say which of two resistivity data sets is right | — |
| D-02 | 30–80 K is mostly above the 18–37 K drag window, and the signal rises steeply while phonon quantities change slowly | no | verdict Unsupported to Partially Supported; severity Major to Minor | p.4 (window 18–37 K), p.6 ("Since phonon drag may be appreciable within approximately 18–37 K"), Figs. 2(d), 3(b). The headline statements are worded as consistency or possibility and stand |
| D-04 | The order of magnitude and low-temperature maximum hold even with corrected mobility; the overestimate above 20 K is stated | partly | severity Major to Minor (verdict kept) | p.5 ("above ∼ 20 K, the simple semiclassical estimation overestimates"); Fig. 1(c,e) values give 0.7–2.5 uV/K against 0.8–4.3 below 50 K, so the conclusion survives; Fig. 3(b) needs correction |
| D-05 | The sentence gives no number; corrected mobility still rises on cooling and gives the magnitude within a factor of two | partly | verdict Partially Supported (Major) to Supported | Summary, p.7 ("consistent with"); p.5 (order of magnitude agreement); Fig. 1(c,e) give mu from about 1 (200 K) to 24 cm^2/Vs (2 K) |
| E-01 | Cp anomaly near 70 K in these specimens, large gamma, heavy-fermion Nernst form, hedged wording in the body | partly | answered in I-2 and the block; Major kept, since title and abstract drop the hedge and no control isolates hybridization | — |
| E-02 | A platform for probing needs no settled mechanism | no | answered in the block; Major kept (blocked by E-01) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-12 judged Contradicted, but Ref. 54's Fig. 1 shows little 9 T effect above a few kelvin | Partially Supported; C-006 corrected | group_B, ref_54, ref_55, synthesis, citations | B-12 | yes |
| 2 | One claim held a part that stands and a part that does not, against the one-verdict rule | A-08 split into A-08 and A-10; dependencies and ids updated | registry, groups A and C, methods, refs 42 and 43, synthesis, citations | A-08, A-10, D-03, D-04, D-05 | yes (A-08) |
| 3 | D-02 did not answer the paper's drag-window and onset argument | Verdict and severity lowered; main problem I-3 moved to minor points | group_D, synthesis | D-02 | yes |
| 4 | D-04 rated Major although its claim holds with corrected inputs | Minor | group_D, synthesis | D-04 | no |
| 5 | D-05 penalised for numbers it does not state | Supported | group_D, synthesis | D-05 | yes |
| 6 | E-01 listed the density fall as an alternative without noting it may itself come from hybridization; authors' reply not addressed | Reworded and answered | group_E, synthesis | E-01, E-02 | no |
| 7 | Upper bound of the mobility ratio stated as 4.5 | 4.4 | synthesis, methods, blocks | A-10, D-05 | no |
| 8 | Source table in the synthesis had garbled author names | Rebuilt | synthesis | none | no |

Final sweep: after corrections, a search of the phase files found no remaining use of the earlier reading of Ref. 54 as contradicting B-12.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Ref. 27 (C-004) was read as an abstract only, so the Fano statement it is cited for by the paper remains unjudged; no verdict rests on it.
