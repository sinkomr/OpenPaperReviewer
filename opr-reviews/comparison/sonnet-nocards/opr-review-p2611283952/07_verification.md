# Verification log

Done in a fresh context: no (this run used a single agent and no sub-agents; Phase 7 was done by the same agent that wrote Phases 1-6, so the check is weaker than the method intends)
Web access: yes

## 1. Sources

Every source in `citations.json` was opened at abstract level only (publisher abstract through a public record, or the arXiv abstract), and each was run through `verify_citations.py`. In the final run 13 of 15 records matched on first author, year and title; two lookups (C-003 and C-012, plus C-009 in an earlier run) failed with HTTP 429 rate limiting, and the same DOIs had matched in the Phase 1 run of the script (reference list run, 21 matches). No record mismatch was found. No source was marked as an error. None of the 15 sources was read in full text; where an abstract did not settle a point the review says so (C-003, C-004, C-010).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001 to C-015 (15 sources). The status `confirmed` means the abstract supports the statement the review attaches to the source; for C-003, C-004 and C-010 the statement is that the abstract does not contain the point, which the abstract confirms, and the review does not assert more.

Also unresolved, but not a source the review relies on: reference [63] of the paper could not be found (see 04_references/ref_63.md).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04 | beta1 is 1.6 sigma below 3D XY | 1.58 | (0.345 - 0.25) / 0.06 | yes |
| B-04 | 1.9 sigma below 3D Heisenberg | 1.92 | (0.365 - 0.25) / 0.06 | yes |
| B-04 | 0.17 sigma from 0.26 | 0.17 | 0.01 / 0.06 | yes |
| B-05 | beta2 0.2 sigma from 3D XY; 1.75 sigma from 0.5 | 0.19; 1.75 | 0.015 / 0.08; 0.14 / 0.08 | yes |
| B-06 | 1.6 sigma from 3D XY, 4 sigma from 3D Heisenberg | 1.57; 4.4 | 0.011 / 0.007; 0.031 / 0.007 | yes |
| C-06, C-09 | 0.186 is 0.4 sigma from 0.195 and 3.4 sigma from 0.26 | 0.41; 3.36 | 0.009 / 0.022; 0.074 / 0.022 | yes |
| C-07 | intensity exponent 2 beta1 = 0.50 +/- 0.12; rotation 2 beta = 0.372 +/- 0.044; difference 1.0 sigma | 0.50; 0.372; 1.00 | 2 x 0.25, 2 x 0.06; 2 x 0.186, 2 x 0.022; 0.128 / sqrt(0.12^2 + 0.044^2) = 0.128 / 0.128 | yes |
| C-08 | exponent uncertainty 43 percent; 2 beta = 0.516 | 42.6; 0.516 | 0.11 / 0.258; 2 x 0.258 | yes |
| C-02 | Ir-O-Ir of 162-164 degrees corresponds to 8-9 degrees; 11.8 gives 156.4 | 8.3 -> 163.4; 9.2 -> 161.6; 11.8 -> 156.4 | 180 - 2 theta | yes (the geometric relation assumes a planar rotation) |
| C-02 | gap of about 25 percent to 11.8 degrees | 22-30 percent (8.3-9.2 degrees) | (11.8 - 9.2) / 11.8 = 22; (11.8 - 8.3) / 11.8 = 30 | yes |
| C-02 | O1 x reverses by 0.0011 (300 to 375 K) vs 0.00087 (100 to 200 K) | 0.00109; 0.00087 | 0.292405 - 0.291316; 0.297509 - 0.296639 | yes |
| C-02, Topic 3 | O1 Uiso falls by a factor of four, 100 K to 200 K | 4.4 | 0.01014 / 0.00228 | yes |
| C-08 | c changes by about 0.006 A between 200 and 375 K | 0.0059 | 25.80951 - 25.8036 (SM Table I) | yes |
| B-03 | reduced temperature up to about 0.55 | 0.55 (110 K); 0.59 (100 K) | (244 - 110) / 244; (244 - 100) / 244 | yes |
| Topic 5 | speckle size about 3 micrometres | 3.3 micrometres | lambda = 12.398 / 11.215 = 1.1055 A; 1.1055e-10 x 1.5 / 50e-6 | yes; pixel is 75 micrometres, ratio 23 |
| D-01, D-07 | 0.1 K drift at 220 K changes intensity by about 1 percent | 0.95 percent | 2 x 0.334 x 0.1 / (227 - 220) | yes (assumes the scaling form holds right up to 7 K below T3D; an estimate, not a measurement) |
| D-01 | d-spacing change of 0.1 percent shifts (3 2 -4) by about 0.02 degrees | 0.023 | tan(21.9 degrees) x 0.001 in degrees | yes |
| D-03, D-11 | ratio 100 in both pairs; 12 to 13 orders of magnitude apart | 100; 12-13 | a few ps vs a few hundred ps; 10 s vs 1000 s; 10 s / 3 ps ~ 3 x 10^12 | yes |
| A-04, D-01 | acquisition 1800 s | 1800 | 30 x 60 | yes |
| Group D | contrast 0.2-1.2 percent | 0.26-1.18 | SM Fig. 9 Beta values 0.002628, 0.00538, 0.008862, 0.011768 | yes |

## 3. Quotations

All 47 claim texts in `claims.json` and `02_claims_registry.md` were compared with `paper.txt` by a script that removes whitespace, hyphens and combining accents. 45 matched as written. E-02 and E-08 are split across a column or figure break in the extracted text; each part of them matched separately, and E-08's break (the word "equilibrium" is divided by Fig. 1) was confirmed by viewing page 2. No quotation was mislocated. Flattened subscripts in the text layer (TN for T_N) are as extracted. Supporting quotations in `citations.json` were compared by eye with the abstracts as read; two use plain-text forms of symbols (for example beta for the Greek letter) because the sources give symbols in markup.

## 4. Consistency

Verdict, severity and confidence for every claim are generated from one data set into `03_scrutiny/`, `claims.json` and Appendix A of `06_synthesis.md`; no claim differs between them. Counts (7 Supported, 23 Partially Supported, 16 Unsupported, 0 Contradicted, 1 Cannot Evaluate) agree between the group summaries and the synthesis.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| D-03 (Critical) | The text itself calls the assignment suggestive and uses "likely"; the Q-dependent weight change is visible in Fig. 4e-g. | yes: the review rests on the single 100 K temperature, absence of any temperature dependence of the fast channel, and the unexcluded alternatives; hedged wording does not change that the abstract and introduction present it as a finding | none |
| D-07 (Critical) | The text says "consistent with" and "signatures"; tau rises 3-fold over 20 K with small fit errors. | yes: four points, no law, prior static region, contrast 0.3-1.2 percent, drift estimate | none |
| D-08 (Critical) | Many XPCS papers read gamma > 1 as collective dynamics. | yes: those sources have no spin-lattice coupling [C-007, C-008, C-009, C-014]; no lattice dynamics measured here | none |
| E-05 (Critical) | The wording is "suggest ... possible mechanism". | yes: Unsupported because it is untestable as stated and nothing discriminates the mechanism; the rubric treats such statements as Unsupported | none |
| E-06 (Critical) | XPCS on a magnetic peak under a locked spin-lattice structure measures lattice-coupled fluctuations. | yes: the locking is a static, low-temperature relation [C-005]; nothing shows dynamic imprinting | none |
| B-03, B-04, B-08 (Major) | The two-component fit describes the data well and agrees with the literature on 2D behaviour above TN [25]. | yes: partially supported; the review credits the fit and the compatibility and objects only to uniqueness and discrimination | none |
| C-02, C-03 (Major) | SM Table I is provided; the trends are smooth; no claim of significance is made for the derivative. | yes: GOF, Uiso and missing uncertainties are quoted from SM Table I; the Ehrenfest claim is stated as 'directly matches' | none |
| C-07, C-09 (Major) | The exponent is consistent within errors with the magnetic one, and Landau theory gives epsilon proportional to M^2. | yes: the review says compatible and Partially Supported; points that the relation is built into the fit | none |
| C-08 (Major) | Fig. 3c shows the strain derivative; the text describes the same anomaly. | yes: the unit mismatch and exponent uncertainty are quoted; the review judges what is shown | none |
| A-03, A-04, D-01, D-02, D-04 (Major) | g_inf = 1 is disclosed and the SM shows raw g2; for (3 2 -4) a plateau is reached. | yes: the review credits (3 2 -4) in D-04, D-05, D-06 and limits its objections to the 100 K slow channel and the contrast | none |
| E-02, E-03, E-07 (Major) | The framework is standard; the SM gives derivations. | yes: the review supports Eq. 4 (E-01) and objects only to the stated link to decay shape and to XPCS | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A draft of ref_47 described the studied material with detail not taken from the abstract | Removed the detail | 04_references/ref_47.md | none | no |
| 2 | D-03 and D-11 said "about 12 orders of magnitude" between ps and 10 s | Changed to "12 to 13" after recomputation | claim blocks, 07 | D-03 | no |
| 3 | B-02 severity first set to Minor | Set to Cosmetic: a plotting inconsistency affecting no conclusion | claims, scrutiny, synthesis | B-02 | no |
| 4 | Phase 1 text stated "24 of which carry no DOI" without a count | Replaced by the statement that no reference in the list has a DOI or title | 01 | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (there were none), and no remaining reference to citation id C-016.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the 15 listed sources, with the limit that each was read at abstract level only (Appendix C of the synthesis). Reference [63] of the paper could not be found and no statement of this review rests on it.
