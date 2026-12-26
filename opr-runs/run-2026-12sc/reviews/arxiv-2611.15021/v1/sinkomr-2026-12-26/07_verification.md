# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Rempel and Worster (1999) | metadata | could not open | none | stays unverified; no verdict rests on it (F-03) |
| C-009 | Rabani et al. (2003) | metadata | could not open | none | stays unverified; no verdict rests on it (F-03) |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). The record lookup gave 6 matches and 3 year differences (C-003, C-006, C-007: the reference gives the journal year, the arXiv record the preprint year; noted in `citations.json`). The supporting statements behind the findings were rechecked in the downloaded texts.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01, I-1 | after removal mean 1.16 / 1.60 | 1.16 / 1.60 | Eq. (5) with Tables II-IV, 6 GHz, 20 mK, n=1 and 1e5 | yes |
| B-09, I-1 | with neon mean 1.36 / 3.68, max 2.23 / 10.7 | same | same script | yes |
| B-05 | device B mean 2.41 | 2.41 | 1 + (112.3+200.6+140+37.1+191+481.6−31−4.9)/800 | yes |
| B-05 | device A mean 4.3, median about 1.8 | 4.3, 1.8 | Fig. 2b diamond 3.3 and median line 0.85, plus 1 | yes |
| B-06 | 2.18 (118%) | 2.18 | 1.370e6/6.28e5 | yes |
| D-02 | 5 of 8 below 1 at n=1 | 5 | ratios 0.74, 0.72, 1.33, 0.81, 1.10, 1.07, 0.78, 0.71 | yes |
| D-03, D-04 | ranges, 5.66, 15.38 | same | same script | yes |
| D-06 | tanh factor 1.000, 0.45, 0.14, 0.072 | same | tanh(0.144 K/T) | yes |
| E-01 | about 2% | 1.9% | (11.7+1.244)/(11.7+1) | yes |
| E-02 | about 1% | 1% | 1e-6 / 1e-4 | yes |
| E-04 | means 1.73, 0.99, 5.8, 1.5 | same | resonators 1-4 and 5-8 | yes |
| C-04 | Tc at 10 K in 8 of 12 | 8 of 12 | count over Tables II-IV | yes |
| A-01 | 0.09e6, 0.32e6, 4.4e6, 5.2e6 | same | Table I of C-002 | yes |

## 3. Quotations

All 37 claim texts were matched against `plain.txt`: 34 exact. B-04 and B-05 match apart from symbols and were checked by hand. D-03 is split by a page break with a figure and is verbatim. Source quotations for C-001 to C-007 were located in the downloaded texts.

## 4. Consistency

No claim differed between scrutiny block, synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt from the registry and blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | The claim says "can"; some resonators improve after removal, and a neon-free re-cooldown changed little | yes (no matched control; scatter) | none | — |
| B-05 | The text says initial against final, and Fig. 2b shows every point and the median | yes: final means neon present, not said in the sentence | none | — |
| B-06 | A single example; the conclusion says "almost a factor of 2" | no | severity lowered to Minor | Sec. VI, p.5 and Fig. 5a give about 2, which the corrected value (2.2) matches, so no conclusion changes |
| B-09 | Measured points in Fig. 2b exceed 10 times in two resonators | partly | measured values added; verdict and severity kept (order of magnitude only with neon) | — |
| B-10 | The second dose raised Qi again | yes | none | — |
| D-01 | Where Qi improved, other losses are too small to carry the change, so it is in the TLS term | no | verdict raised to Supported | Tables II-IV (Qother ≥ 3.9e6 after removal in resonators 1, 2, 4, 6), Fig. 5c at n=1 and Fig. 3a: the fitted TLS loss falls in every improved resonator |
| D-03 | All eight fitted ratios exceed 1, and Sec. V says Qother fell | yes | none | — |
| D-04 | Resonators 1 and 4 exceed 10 times at high power | yes (strongest reading); single-photon 6 times is resonator 5 only | none | — |
| D-06 | Offered only as "could be explained" | no | severity lowered to Minor | Sec. V, p.5 hedges it; Sec. VI and the abstract do not use it, so only that sentence needs correcting |
| E-02 | Shielding is also excluded by persistence after removal and by power dependence | no | severity lowered to Minor | Sec. III, p.4 (gain with no film) and Fig. 3a (gain grows with photon number); the exclusion survives without the 4 K test |
| E-03 | The gain persists with no film present | partly (strongest reading) | verdict changed to Partially Supported; severity Major kept (with-neon gain untested) | Sec. III, p.4 and Sec. V, p.5 |
| E-04 | The widths are a typing slip and the trend is not systematic (resonator 3 flat, 6 improves) | no | verdict changed to Unsupported; severity lowered to Minor | Fig. 5a,b per resonator; Sec. VI and the abstract do not use the surface-against-substrate inference |
| F-01 | The text calls it a plausible explanation and a hypothesis | yes; the abstract states it as attribution | none | — |
| F-04 | Line cuts (Fig. 6c,e) show the small particles gone | yes | none | — |
| G-03 | No chemicals are used and devices still work | yes: losses in 7 and 8, no property checks, no other material | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-01 penalised the claim for resonators it does not concern | Supported, severity none | group_D, synthesis, claims.json | D-01 | yes |
| 2 | Film cooling is excluded for the persisting gain, yet judged Unsupported | Partially Supported, Major | group_E, synthesis, claims.json | E-03 | yes |
| 3 | "Contradicted" was stronger than four resonators per group allow | Unsupported, Minor | group_E, synthesis, claims.json | E-04 | yes |
| 4 | Severity higher than the rubric's test | Minor | groups B, D, E, synthesis, claims.json | B-06, D-06, E-02 | no |
| 5 | B-09 omitted the measured high-power points and that "almost 2" holds after removal | added | group_B, synthesis | B-09 | no |
| 6 | Issue headings followed the old severities | Major issues renumbered I-1 to I-5; former B-06, D-06, E-02 and E-04 issues moved to Minor | synthesis | B-06, D-06, E-02, E-04 | no |
| 7 | Year differences in three records not noted | note added | citations.json | — | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 and C-009 (refs [31], [33]), cited by the paper for F-03; the review says they could not be read, and no verdict rests on them.
