# Verification log

Done in a fresh context: yes
Web access: yes (record lookups run again; source texts read from the copies downloaded in this run)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Bandyopadhyay et al., PRB 100, 064416 (arXiv:1908.05973v1) | full_text | error | other | E-03 reported only part of the source's explanation; statement rewritten, status corrected |
| C-005 | Zorko et al., arXiv:0912.4648v2 | full_text | error | other | year added; dropped from one Phase 5 statement it does not support; status corrected |

Valid: C-002, C-003, C-004, C-006, C-007, C-008 (6 sources). All eight recorded quotations were found in the source texts (C-004 to C-007 in a single-column extraction). Record lookup: first run 7 matches, 1 mismatch (C-005, no year); after the fix 8 matches. Title notes on DOI records were compared by eye and agree. The paper's references that Phase 1 only checked as records support no statement of the review and have no table entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04, I-1: 90 kOe, Fig. 2(b), 3.7 K | 0.60 J/mol K | 0.58-0.61 | log axis, 0.1 and 0.5 ticks; x axis is linear | yes |
| C-04, I-1: Fig. 2(a) inset near 4 K | 0.34-0.44 | 0.34-0.44 | panel enlarged | yes |
| C-08: zero-field Cm/T, 1 to 3.7 K | 0.085, 0.079, 0.077, 0.081, 0.087 | 0.084, 0.078, 0.077, 0.081, 0.087 | pixel read of fit line | yes |
| C-08: after removing δ/T³, δ ≈ 0.011 | 0.074, 0.074, 0.076, 0.080, 0.087 | 0.074, 0.076, 0.076, 0.081, 0.087 | 0.079 - 0.011/1.5³ = 0.076 | corrected |
| D-11, I-4: Fig. 4 spread | 12.2 to 14.8 (2.6) | 12.4 to 14.2 at 0.5; 10.9 to 13.0 at 0.9 (about 2) | pixel medians by colour | corrected |
| D-11: decades | 3.2 | 3.22 | log10(3/0.0018) | yes |
| D-11: required λ ratio | 2.45 | 2.45; read 0.30/0.31 | sqrt(150/25) | yes |
| D-03, I-5: A1 fraction | 0.82 to 0.34; 0.37 to 0.6 | 0.82 to 0.36; 0.37 to 0.57 | insets of Fig. 3(b,f) | yes |
| D-10: λ(0) for 36 Oe and 100 Oe | 0.55, 4.7 | 0.55, 4.68 | 2(2π·0.01355·H)²/ν | yes |
| D-10: fitted λ2 at low field; widths | 2.65; 60-75 Oe | 3.07; 67 Oe (factor 2), 95 Oe (factor 1) | Δ² = (3.07-0.98)·31/2 or ·31 | corrected |
| B-07: f | 900 | 900 | 45/0.05 | yes |
| B-03: Ir moment | 1.2 µB | 1.24 | sqrt(3.79² - 3.58²) | yes |
| B-06: ac and DC change 4 to 2 K | 1.7%, 14% | 1.7%, 13.7% | 0.2355/0.2315; 2^0.185 | yes |

## 3. Quotations

All 44 claim texts were compared with the paper. build_claims.py matched 31 (28 exact, 3 as words only). A second match on a single-column extraction, ignoring symbols and line breaks, found all but B-07, C-01, D-04, D-10 and E-06; those are interrupted by page breaks, a page number or a figure caption, and both halves agree with the paper. Source quotations: see section 1.

## 4. Consistency

build_claims.py reported no difference between blocks and claims.json after the changes; the synthesis table was updated for B-03, B-06, C-07, C-08, D-11 and E-03. No earlier mismatch in verdict, severity or confidence was reported.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | Site disorder means Mg/Ir antisites, and p.2 reports none | yes | none: the abstract says "any detectable site-disorder" | — |
| B-03 | Fit is above the 200 K deviation; no ferromagnetic part; sister compounds order antiferromagnetically | no | verdict and severity lowered | p.2 (ordering), pp.3-4 (negative ΘW, no ferromagnetism): an antiferromagnetic sign survives; "strong" does not |
| B-06 | µSR shows the fluctuations anyway | no | severity lowered | p.5, LF-µSR to 50 mK: the conclusion stands without the ac argument |
| B-07 | No order to 0.05 K with negative ΘW | yes | none | — |
| B-10 | Sub-Curie power laws are not an ideal impurity tail | yes | none | — |
| C-03 | A 25 K field-independent maximum is not a dilute impurity term | yes | none | — |
| C-04 | Panels may be offset for display or separately subtracted | partly | none: neither is stated | — |
| C-05 | T-linear terms are reported in many QSL candidates; the µSR plateau shows low-energy fluctuations; neutron work is proposed | yes | none: neither identifies spinons, and the paper asserts them | — |
| C-06 | Worded as "possible" | yes | none: the dimensional mismatch remains for any strength of wording | — |
| C-07 | As B-06 | no | severity lowered | p.5: persistent fluctuations rest on µSR |
| C-08 | The logarithm is one term of the four-term fit (p.4), which αT can hide | no | verdict lowered from Contradicted to Unsupported; Major kept | p.4 fit expression: the data do not exclude the term, though they do not show it |
| D-02 | Two rates are visible by eye | partly | answered with evidence (ν = 34 and 31 MHz) | — |
| D-03 | Larger Pr moment gives the larger field width | yes | none | — |
| D-05, E-02 | Persistent relaxation to 50 mK is the usual QSL signature | yes | none | — |
| D-08 | β and rates change on cooling | yes | none | — |
| D-11, D-12 | Only "reasonably good" scaling is claimed | partly | confidence of D-11 lowered to Medium; verdict kept | — |
| E-03 | Frustrated triangles; order lost on Sr doping; earlier study suggests frustration | no | answered with evidence; confidence to Medium; Critical kept. The triangles occur also in ordering x = 0, and the series changes Ir valence with dilution | — |
| E-04 | All probes show a dynamic state | yes | none | — |
| E-05 | Offered as a proposal, with neutron tests suggested | partly | none: the conclusion goes on to call it strongly recommended; the dynamic-state part is credited under E-04 | — |
| E-06 | The tests are in the supplement | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-03 overjudged | Partially Supported, Major | group_B, synthesis, claims.json | B-03 | yes |
| 2 | Severity of supporting arguments | Minor | group_B, group_C, synthesis, claims.json | B-06, C-07 | no |
| 3 | C-08 called Contradicted although a fitted term can be hidden; one number off | Unsupported; numbers fixed | group_C, synthesis, claims.json | C-08 | yes |
| 4 | Fig. 4 spread overstated | about 2 units, 15-20% | group_D, synthesis, claims.json | D-11 | no (confidence) |
| 5 | λ2 fit start misread; convention dependence not stated | widths given under both conventions | group_D, synthesis, claims.json | D-10 | no |
| 6 | Nearly equal fitted frequencies not noticed | added | group_D, synthesis, claims.json | D-02 | no |
| 7 | Source explanation for x = 1 incompletely reported | rewritten | group_E, ref_26, synthesis, citations.json, claims.json | E-03 | no (confidence) |
| 8 | C-005 year and one attribution | fixed | citations.json, ref_zorko, 05_methods, synthesis | — | no |

Final sweep: the two sources with errors were corrected, not removed, and their remaining uses match the corrected statements.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Preprint versions were read for published works.

Verdicts: 10 Supported, 15 Partially Supported, 14 Unsupported, 2 Contradicted, 3 Cannot Evaluate. Severities: 4 Critical, 16 Major, 14 Minor.
