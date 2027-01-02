# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Kochetkova et al., Chem. Mater. (2025) | metadata | could not open | — | stays unverified; B-07 remains Cannot Evaluate; B-06 severity does not rest on it |
| C-009 | Jiang et al., PRL (2012) | metadata | could not open (not opened) | — | entry added; no verdict rests on it |
| C-010 | Larson and Lambrecht, PRB (2008) | metadata | could not open | — | entry added; no verdict rests on it |
| C-011 | Zhang et al., PRB (2013) | metadata | could not open (not opened) | — | entry added; no verdict rests on it |
| C-012 | Jiang et al., Appl. Phys. Rev. (2021) | metadata | could not open (not opened) | — | entry added; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-007, C-008 (7 sources). Records of all 12 match (title of C-005, C-006, C-009 to C-011 compared by hand; registry titles carry markup). Each recorded quotation was found in the downloaded copy. C-003 Fig. 4 was looked at again: the Mn curves read as used. Published versions of C-001 (hal.science, pubs.aip.org) and C-004 (publisher) were refused; only preprints were read.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, QL Mn, slow films | 0.79, 0.96, 1.07 | 0.787, 0.957, 1.069 | y_b + 3(y_a − y_b)/(3+x) | yes |
| B-03, shortfall if Te-site Mn counts | 65–125 K | 66–125 K | Fig. 4 of C-003 interpolated, minus 80, 100, 95 K | yes |
| B-06, column contrast | 0.23 | 0.230 | 0.8 × (25/52)^1.7 | yes |
| B-06, Eq. 4 | i = 0.78 | 0.78 | 3.8/0.515 − 6.6 | yes |
| C-01, µeff | 4.6, 5.3, 5.9 µB | 4.64, 5.30, 5.89 | √(3k_B C/n)/µB, n = 3.89×10^21 | yes |
| C-01, drawn fit | C = 1.74×10^-2, θ = 20 K | 1.742, 20.0 K | refit of the digitized line | yes |
| C-03 (added here) | 5.43 µB | 5.43 | √((35+24)/2) | yes |
| D-03, CW check | 0.31 µB | 0.31 | (C1/(120−19.2) + C2/23) × 40000 / n | yes |
| D-06, other assignments | 0.28, 0.38, 0.60, 1.21 µB | same | all 16 sign sets | yes |

Figures: Fig. 4a was viewed again (the digitized line is consistent with the axis). The redrawn plot in `figures/` matches the values in B-03; no Critical finding rests on it.

## 3. Quotations

All 36 claim texts were matched against the plain-text extraction: 34 exactly, E-04 and B-07 checked by hand (a page number and italic symbols interrupt them); both are verbatim. Source quotations: all seven non-empty ones found.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks; synthesis appendix edited to match. Group A and B verdict counts updated. No other difference found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | The theory has Mn on Sb sites only, so Sb-site y is the right abscissa; 2c is not meant to differ from 2b | partly | verdict lowered (Contradicted → Partially Supported) and severity lowered (Critical → Major) | p.9 formula separating Sb- and Te-site Mn; p.18 names MnSb in QLs as main contributor; Table I takes QL MnTe antiparallel. The shortfall holds only if Te-site Mn raises TC, which is not established, so a narrower form stands |
| B-04 | The remark is an aside; Te-site Mn rests on EDS | no | severity lowered (Major → Minor); verdict Contradicted → Unsupported because only the preprint was read | p.8 and p.18 ("consistent with the reduction of Te fraction"): the conclusion does not use ref 5 |
| B-05 | Scenario 3 has all Mn on Sb, so its overshoot is a like-for-like test | no | answered with evidence (C-003 calls its agreement qualitative); wording and confidence corrected | — |
| B-06 | 80% interstitials would be visible | yes | none | — |
| B-08 | SLs cannot reach TC2, so QLs must | no | answered: elimination leaves other regions open | — |
| B-09 | Stated as a suggestion, with 10% errors | yes | none | — |
| C-01 | With the paper's averaging µeff is 5.3, inside the quoted error; sample 2 carries the conclusion | no | severity lowered (Major → Minor) | p.12 (5.55 ± 0.35) and p.13, Fig. 4b (5.59 ± 0.22): the spin-state conclusion does not depend on sample 1 |
| C-03 | Two samples near 5.92; Mn2+ expected | partly | answered with evidence (a 50% Mn3+ mixture gives 5.43) | — |
| D-05 | Hysteresis and super-exchange support both couplings | yes | none | — |
| D-07 | Worded "ferrimagnetic-like" and "can explain" | yes | none | — |
| E-01 | Refs 1, 2 and this comparison support formation | yes | none | — |
| E-02 | The equal split is stated | no | answered: the Conclusions drop the caveat | — |
| E-03 | Rough agreement with QL-alloy theory | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-03 contradiction assumed Te-site Mn acts like Sb-site Mn | re-judged | group_B, synthesis, ref_4, methods | B-03, B-08 wording | yes, B-03 |
| 2 | B-05 said the contrast came from plotting different quantities | reasoning rewritten | group_B, synthesis | B-05 | no |
| 3 | B-04 marked Contradicted on a preprint's open question | Unsupported, Minor; ref 5 verdict "Does not support" | group_B, ref_5, synthesis | B-04 | yes |
| 4 | A-03 judged from a preprint's lack of 110 K | Cannot Evaluate, Low | group_A, synthesis | A-03 | yes |
| 5 | E-02 called the value inconsistent with the scenario total, but y is the Sb-site fraction | wording removed | group_E | E-02 | no |
| 6 | C-01 severity | Minor, Medium confidence | group_C, synthesis | C-01 | no |
| 7 | Refs 6, 8, 9, 12 cited without table entries | C-009 to C-012 added | citations.json, group_C, group_E, synthesis | B-05, C-03, E-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (the 30% interstitial benchmark, B-07; mentioned in B-06); C-009 (Sb on Te is a common defect, B-05); C-010 and C-011 (refs cited by the paper for other spin states, C-03); C-012 (background, E-04).
