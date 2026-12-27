# Verification log

Done in a fresh context: yes (a sub-agent given the phase files and the review folder, not the reasoning behind them)
Web access: yes, restricted by the network policy

## 1. Sources

List of errors and sources that could not be opened; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | Lai et al. 2021, [22] | metadata | could not open | — | stays unverified; A-02 rests on C-001 |
| C-014 | Ye et al. 2025, [43] | metadata | could not open | — | E-10 stays Cannot Evaluate |
| C-015 | Yang et al. 2018, [36] | metadata | could not open | — | A-01 rests on C-001, C-002 |
| C-016 | Anderson and Blount 1965, [12] | metadata | could not open | — | no verdict rests on it |
| C-017 | Spaldin and Ramesh 2019, [3] | metadata | could not open | — | no verdict rests on it |
| C-018 | Manna and Mukhopadhyay 2026, [53] | none | could not open | — | no record found (record lookup repeated); no verdict rests on it |
| C-019 | Wang et al. 2025, [15] | metadata | could not open | — | A-03 stays at Low confidence |
| C-020 | Wang et al. 2015, [54] | metadata | could not open | — | no verdict rests on it |
| C-021 | Thirupathaiah et al. 2017, [55] | metadata | could not open | — | no verdict rests on it |

Refusals recorded earlier were not retried.

Valid: C-001 to C-011 (11 sources). Record lookup: 18 matches, C-018 not found, and one year mismatch on C-004 (arXiv record 2019, reference 2020); the published DOI given now matches. "Title not found" notes were record titles containing markup, compared by hand. Quotations of C-001, C-004 to C-011 were matched against the downloaded texts; C-002 by hand (two-column line breaks); C-003 by re-opening the PubMed Central page. For C-006 the source also confirms current along a and field rotated from c to b. C-005 contains no mention of sliding.

## 2. Numbers

Figure values were re-extracted from the vector drawing commands of pp. 2–4.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Topic 4, C-02 to C-04: branch ∆R difference at 12 T | D1 up to +74 Ω; D2 +17 to +90; D3 −2.3 to +4.2; D4 up to +198 | +74; +17 to +90; −2.2 to +4.4; +197 | β_BS·12^m_BS − β_FS·12^m_FS from Fig. 3 markers | yes; 198 changed to 197 |
| C-03: D2 at 2 V | 239, 310 Ω | 238.5, 310.1 | 7.105·12^1.414; 7.134·12^1.518 | yes |
| C-03: D2 at 6 V | 245, 316 Ω | 244.8, 316.0 | 12.85·12^1.186; 6.34·12^1.573 | yes |
| B-02, I-1: D3 in-plane MS | about 0.50 at 8 T (1.24 perpendicular); 0.12 at 12 T | 0.49 (1.24); 0.10 | marker heights, Fig. 2d, triangle offset removed | yes, within reading error |
| B-01: MS(12 T) D1–D4 | 4.68, 1.04, 1.81, 1.43 | 4.68, 1.04, 1.81, 1.43 | Fig. 2d markers | yes |
| B-07: D1 S, B ∥ I | 55–67 VΩ | 55.2–67.3 | Fig. 2c markers | yes |
| C-05: D1 at 2 V, loop against fit | +74, about +75 Ω | loop about (548−462)−(211−200) = 75 | Fig. 2a | yes |
| B-04 (random) | a 59.2±4.4, b 3.30±0.79, n 1.79±0.10 | 59.2±4.4, 3.31±0.79, 1.79±0.10 | least squares on Fig. 2c points | yes |
| B-05 (random) | 1.80, 2.66, 0.94, 1.46 | 1.80, 2.67, 0.94, 1.46 | least squares on Fig. 2d points | yes |
| Topic 3 (random): area ratio over resistance ratio | 2.3, 1.5, 0.73, 1.5 | 2.30, 1.51, 0.73, 1.51 | (1+MS)/(1+mean ∆R/R0) | yes |

## 3. Quotations

All 35 claim texts were run through `build_claims.py --paper`: 30 matched exactly. A-05, B-02, C-04, E-05 and E-10 did not; checked by hand, each is verbatim and correctly located, the misses being hyphenation at line or page breaks.

## 4. Consistency

Before corrections the scrutiny blocks, synthesis table and `claims.json` agreed. `claims.json` was rebuilt from the blocks after corrections.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | The Methods define the in-plane field as B ∥ I (p. 2), so the abstract refers to it | partly | none; wording answered with evidence (remains Major) | p. 2 states the orientation but not as a limitation; the abstract and Discussion p. 5 generalise to in-plane fields, so a headline claim stands only in the narrower form |
| C-02 | The abstract does not say every device; D3's loop is so narrow that few-ohm differences are all it needs | no | verdict raised to Supported (Major removed), confidence Medium | Fig. 3 and Fig. 2a (D1, D2, D4); Fig. 1d with Fig. 2d (D3): the area growth is itself a difference of the branch increments, on a scale of about 1 Ω that the fits cannot test |
| C-03 | "Suggesting": in Fig. 3 β differs between branches far more than m; in D1 (0–2 V) and D4 β carries most of the difference | partly | verdict Contradicted → Unsupported; severity Major → Minor | pp. 4–5: the Discussion and Conclusion rest on unequal increments, not on β against m, so every conclusion stands without the sentence. The data neither show nor refute it: β term larger in 9 of 18 cases, m term in 9 |
| C-04 | True wherever a loop can be resolved, apart from isolated points | partly | severity lowered to Minor | Fig. 3 with Figs. 1d and 2a: holds at most gate voltages of D1, D2, D4; the p. 4 statement and the p. 5 conclusion stand with that caveat |
| C-05 | "Direct" means the accounting of the area from separately measured field sweeps; the physical cause is offered separately and hedged | partly | severity lowered to Minor | p. 3 (field sweeps at fixed gate voltage) and p. 4 ("plausible physical picture", "may"): no conclusion claims the branch fits identify the cause |
| E-06 | The paper states that the coupling is not established and not needed | noted, not weighed | severity lowered to Minor | p. 4 ("does not require a direct magnetic-field-induced modification of the FE polarization states themselves") and p. 5 ("do not directly establish the microscopic magnetoelectric coupling"); removing the clause leaves every conclusion standing |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D3's few-ohm branch differences were set against ∆R (about 200 Ω), not against its loop, under 1 Ω wide | D3 stated as untestable rather than contrary; C-02 Supported | group_C, 05_methods, synthesis | C-02, C-04, C-05 | yes, C-02 |
| 2 | C-05 argued from D3's area exponent differing from its branch exponents; a difference of two close power laws need not share their exponent. It also treated the fixed-gate sweeps as the same data as the loops | argument removed; sweeps described as separate measurements | group_C, synthesis | C-05 | severity only |
| 3 | C-03 rated Contradicted and Major on examples that show only that the inference is undetermined | Unsupported, Minor | group_C, synthesis | C-03 | yes |
| 4 | Severity of C-04, C-05, E-06 above what the rubric's test gives | Minor | group_C, group_E, synthesis | C-04, C-05, E-06 | no |
| 5 | C-04 said "all resolved gate voltages" of D1 | D1 at −1 V noted | group_C, synthesis | C-04 | no |
| 6 | C-01 said D2's β agrees at 2–4 V | agrees at 2 V; smaller difference at 4 V | group_C, synthesis | C-01 | no |
| 7 | D4 difference given as 198 Ω | 197 Ω | 05_methods, group_C | C-02 | no |
| 8 | The D3 in-plane value of 0.5 was not said to be a single point | said so | group_B, synthesis | B-02 | no |
| 9 | A-05 did not say which part of the sentence was checked | noted that the current axis itself is not checkable | group_A | A-05 | no |
| 10 | C-004 carried an arXiv identifier against a journal reference | published DOI | citations.json, synthesis | A-05 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 ([22], whether it supports A-02's sentence); C-014 ([43], E-10 and the description of the related effect); C-015 ([36]); C-016, C-017 ([12], [3], named under E-05 as not read); C-018 ([53], not found); C-019 ([15], A-03); C-020, C-021 ([54], [55], D-02). No Major finding and no Contradicted verdict rests on any of them.
