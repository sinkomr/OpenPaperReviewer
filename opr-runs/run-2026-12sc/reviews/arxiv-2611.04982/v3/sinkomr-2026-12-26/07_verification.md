# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had the result error or could not open. Record lookup (`verify_citations.py`): 11 of 11 match.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011 (11 sources).

Behind Critical or Major findings or the Contradicted verdict: C-004, C-005, C-008, C-009, C-010, C-011 were reopened (abstracts through OpenAlex; C-009 also as arXiv:1909.09165v2). C-002, C-006, C-007 abstracts were also compared with the recorded quotations. C-001 was checked against the local copy of arXiv:2305.11395v2 (2.24 to 2.61 nm supports "2 to 3 nm"). C-003 was spot-checked in the local copy. Quotation changes: C-002's recorded quotation did not carry the 1.40 value and was replaced by the abstract sentence that does. C-009's "aluminium" and "150 mm" were not both in the abstract as recorded; the open copy confirms them.

## 2. Numbers

Figures were re-digitized with a separate parser from the vector drawings of pp. 9, 11 and 12.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, I-1: zero-voltage current, Nb 18 / 20 s | 0.33–0.37 / 0.08–0.10 μA | 0.33–0.37 / 0.085–0.11 μA | horizontal jumps and V = 0 markers, Fig. 5a; 20 s branch slopes up to 0.11 at higher voltage | yes |
| D-02, I-1: TaNx 18 / 20 s | 0.11 / 0.10 μA | 0.107–0.112 / 0.099–0.103 μA | Fig. 5d | yes |
| D-02: ratio to estimate | 7–17% | 7–18% | 0.33/2.055 = 16%, 0.37/2.055 = 18%, 0.09/1.212 = 7%, 0.11/1.626 = 7%, 0.10/1.317 = 8% | yes |
| I-1: Josephson energy at 0.1 μA | 2.4 K | 2.38 K | Φ0 I/(2π kB) | yes |
| D-09: 40 nA | 10 A/cm² × 0.4 μm² | 40 nA | 10 × 0.4e-8 cm² | yes |
| D-01, I-2: RN at low T from Fig. 6 | within about 10% | 1–12% | πx1.42 mV/4Ic (1.07 mV TaNx) = 543, 920, 517, 638 Ω against 505, 911, 546, 712 Ω | corrected |
| D-03: smallest over largest, per area | 14–28% | 14–28% | Ic/A at 0.349 and 3.138 μm², nine series | yes |
| D-03: intercepts | 0.03–0.15 μA, up to 30% | 0.027–0.148 μA, up to 31% | least squares | yes |
| D-03: diameter excess | 0.07–0.13 μm | 0.07–0.14 μm | (1+e/d1)/(1+e/d2) = √ratio | corrected in synthesis and block |
| D-05: slopes and shortfall | 12–14% (Nb), 18–19% (TaNx) | 12–14%, 18–19% | slopes 86.1 to 23.6 and 106.5, 49.8, 40.3 against Fig. 7 74.1 to 20.7 and 86.0, 40.7, 33.1 | yes |
| D-06: Fig. 7 end points | 6.7e4 and 9.2 A/cm² | 6.7e4 and 9.2 | log axis | yes |
| E-02: junctions per chip | 68; 11 of 0.4 μm² | 68.5; 11.4 | 28,500/(26 × 16); /6 | yes |
| E-02: MAD standard error | 37% (n = 11), 14% (n = 68) | 36.8%, 14.2% | 1/√(2 × 0.37 × (n−1)) | yes |
| C-07 (random) | 3.63 ± 0.13 | 3.63 ± 0.13 | 1.40/(0.08617 × 4.48) | yes |
| C-05 (random) | 3.54 | 3.54 | 1.42/(0.08617 × 4.66) | yes |
| A-06 (random) | 1.0% and 0.8% | 1.0%, 0.8% | sin 41.25°/sin θ − 1 | yes |
| B-05 (random) | 12–28 Å | 12–28 Å | Supp. Table 1, 3.4 and 24.7 s | yes |

Reading Fig. 5 as switching currents: the sweeps supply current, and each branch leaves V = 0 by a jump at constant current, so the values are the largest zero-voltage currents reached. A switching current can lie below Ic, which the review says.

The 2.0% statement was reread on pp. 11–13 and 19: the statistic is per 5 × 5 mm chip, and each 20 × 20 mm reticle holds sixteen chips. The review's reading holds.

## 3. Quotations

All 48 claim texts were matched against the plain text: 45 exact. A-05, C-07 and F-01 were not matched because of line breaks and hyphenation; all three were checked by hand and are verbatim (pp. 3, 10, 1).

## 4. Consistency

`build_claims.py` found no difference between blocks and `claims.json` before the changes. `claims.json` was rebuilt from the registry and blocks after them. No Critical; each Major claim is in one issue heading (I-1 to I-4).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | The ratio was measured on select devices and Fig. 5 is consistent with it | yes, in I-2 | none | — |
| D-02 | These are declared estimates, with a strong-coupling caveat (p. 10) | partly | answered with evidence (Fig. 7 caption, p. 12 wording, size of caveat) | — |
| D-03 | No conclusion states proportionality; linear rise in all series is what the homogeneity inference uses | no | severity lowered Major to Minor; headline flag to no | Fig. 6 and its caption, p. 11; Conclusions, p. 13, state only that variable areas were probed. The inference of similar barriers survives near-linear scaling |
| D-05 | A 12–19% difference is small against the range discussed | no | severity lowered Major to Minor | p. 12 range and order-of-magnitude statements; the slopes fall by the same factor over Nb 17–22 s, and Conclusions, p. 13, quote no Jc |
| D-06 | p. 12 calls these calculated values | yes | none: neither end of the range has cryogenic data | — |
| D-08 | Nb 17–22 s follow a smooth line | no | answered with evidence (Nb 16.2 s is off that line by about two) | — |
| D-09 | "Measuring" refers to the resistance measurement | yes: the sentence says an Ic was measured | none | — |
| E-01 | p. 11 says the estimate is for yielding junctions | yes, in substance: no count means yield is unknown | none | — |
| E-02 | p. 12 states central chip and robust estimator | yes: counts, yield and distribution are still missing | none | — |
| E-04 | "As low as" means the best chip in a reticle | yes, in I-3 | none | — |
| E-05 | Area scaling and central chips support uniformity | yes | none | — |
| F-02 | The resistance range is wide whatever the calibration | yes: estimated range stands, ends untested | none | — |
| F-08 | Many 150 mm wafers were made and scale with area | yes | none | — |
| F-09 | Thickness and Jc follow oxidation time smoothly | partly | answered with evidence in the block and I-4 | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-03 rated as a headline, Major finding | Not headline, Minor; moved to section 4 | registry, group D, synthesis, claims.json | D-03 | no |
| 2 | D-05 rated Major though no conclusion changes | Minor; moved to section 4 with its figure; issues renumbered | group D, synthesis, claims.json | D-05 | no |
| 3 | Replies not addressed | Added | groups D and F, synthesis | D-02, D-08, F-09 | no |
| 4 | "within about 10%" | "within 1–12%" | synthesis | D-01 | no |
| 5 | Diameter excess 0.07–0.13 μm | 0.07–0.14 μm | synthesis, group D | D-03 | no |
| 6 | C-002 quotation did not show the value; C-009 details beyond the abstract; open-copy searches not logged | Quotation replaced, open copy read, searches logged | citations.json | C-02, C-07, E-02, E-04, E-05 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Most sources were checked at abstract level only.
