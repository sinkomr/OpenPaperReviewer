# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | [50] Benayad et al. | metadata | could not open | | stays unverified; no verdict rests on its content |
| C-006 | [10] Zhao et al. | metadata | could not open | | D-01, D-02 stay Cannot Evaluate |
| C-007 | [11] Zhao et al. | metadata | could not open | | stays unverified |
| C-008 | [13] Sun et al. | metadata | could not open | | stays unverified |
| C-009 | [26] Thommes et al. | metadata | could not open | | BET point stays unverified judgement |

C-005 ([12]) was reached as an abstract with no values and stays unverified.

Valid: C-001, C-002, C-004, C-010, C-011 (5 sources). The record lookup gave 11 matches after the year was added to the C-010 reference. C-002 and C-011 abstracts were re-read through OpenAlex; C-001 quotation and figures were checked in the preprint text. The repository copy of [51] was refused by the network settings.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-08 resin solids | about 27 g | 26.2 g | 19.97 + 11.11 + 1.75 - 0.370 mol x 18 g/mol | yes |
| C-08 rGO mass | 19.7 g, 31.2 g | 19.7, 31.2 | 0.60, 0.95 x 32.8 | yes |
| C-08 expected density ratio | 1.9-2.5 (60 %), 2.4-3.3 (95 %) | 1.88-2.46, 2.39-3.31 | (13.5 + y x rGO) / 13.5, y = 0.6-1.0 | yes |
| C-08 resin yield 0.7 | 2.0-2.6 | 1.99-2.65 | (18.9 + y x 31.2) / 18.9 | yes |
| C-08 measured ratio | 1.36, 1.41 | 1.36, 1.41 | 118/87, 123/87 | yes |
| C-08 added check | 27.7 g against 31.2 g | 27.7 g | 225 cm3 x 0.123 g/cm3 | new |
| Capacitance (Methods) | at least 1.6 nF | 1.59 nF | 1/(2 pi x 10 ohm x 1e7 Hz) | yes |
| Geometric capacitance | "below picofarads" times permittivity | 0.35 pF (2 x 2 x 1 cm), 20 pF (15 x 15 x 1 cm) | eps0 S/l | corrected |
| C-04 ZT | 2.4e-3 | 2.36e-3 | 44e-6^2 x 175 x 300 / 0.043 | yes |
| Tables 6 ZT consistency | within 6 % | 6.3 % at most (20 %, 850 °C) | 26 rows | about |
| D-04 | 3.1 W/m2 | 3.125 | 50e-6^2 x 1e3 x 100^2 / (4 x 0.002) | yes |
| B-03 | 4.8 | 4.83 | 1.4e-4 / 2.9e-5 | yes |
| D-01 | 30-55 % | 28-55 % | 1 - 43/60, 1 - 43/95 | yes |
| A-06 | 0.068 g/cm3 | 0.0677 | 1/(14.04 + 1/1.36) | yes |

## 3. Quotations

All 27 claim texts were matched mechanically: 25 exact. B-06 and D-01 were not matched and were checked by hand; both are verbatim, split by a hyphen at a line break (p.16; Abstract). Fig. 7 (panels 6, 12, 70, 80, 95 %) and the zones of Fig. 8A were looked at again and agree with the review's description.

## 4. Consistency

No verdict, severity or confidence differed between the scrutiny blocks, the synthesis table and `claims.json` before correction. `claims.json` was rebuilt from the registry and blocks after the changes below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 Major | The text says "attributed", and the joint rise is shown | yes: the Conclusions state the effect as obtained | none | — |
| C-03 Major | Large sheets at 95 wt% and microcracks at 80 and 95 wt% (p.18) | partly | answered with evidence; severity kept (headline claim that stands only in narrower form) | — |
| C-04 Major | Ohm's-law check "validates the contacts"; graphene interlayers (p.6-7); smooth trends | no | answered: an ohmic series resistance is also linear | — |
| C-06 Major | Worded as "suggest" and "resembling"; no conclusion states an rGO threshold | no | severity lowered to Minor | Abstract and Conclusions (p.23): optimum loading and mechanism are stated without an rGO threshold, so they stand; wording on p.18 and p.21 |
| C-07 Major | The graphite value follows from [51]; the difference is that used in [14] | no | answered: graphite value agrees with [51]'s abstract; rGO value still unsupported; [14] not readable. Severity kept: it is the only quantitative support for C-02 | — |
| C-08 Major | Filler added at gelation is there "by mass balance" (p.5); shrinkage may differ | partly | answered with a yield-free mass check | — |
| D-03 Major | PANOX gives a third of the ZT with a far cheaper filler; rGO is too costly (p.22-23) | no | verdict raised to Supported, finding removed from Major | Table 6 (850 °C, 60 wt%: 6.5e-4) against 8e-4 at 10 wt% PANOX (p.23) favours the conclusion; [8] states a cost below 20 $/kg. No price is given in the paper itself; kept as a caveat |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-03 rated Partially Supported, Major, though the review's own comparison favours the claim | Supported | group_D, synthesis, claims.json | D-03 | yes |
| 2 | C-06 rated Major although no stated conclusion depends on it | Minor; moved to minor points | group_C, synthesis, claims.json | C-06 | no (severity) |
| 3 | Synthesis said both work-function values lack support | Only the rGO value; graphite agrees with [51]'s abstract | group_C, ref_51, synthesis | C-07 | no |
| 4 | Geometric capacitance stated wrongly for a full plate; arc argument missing from synthesis | Corrected to about 20 pF; added, marked as hypothesis | 05_methods, group_C, synthesis | C-04 | no |
| 5 | Paper's linearity-check defence not answered | Answered | group_C, synthesis | C-04 | no |
| 6 | C-08 relied only on assumed yields | Added checks independent of yields | group_C, synthesis | C-08 | no |
| 7 | Unverified judgements not marked in two places (four-terminal benchmark; Cu(OH)2 chemistry) | Marked | group_C, synthesis | C-04, A-04 | no |
| 8 | C-011 quotation did not contain the value used; C-010 lacked a year; doubled "et al." | Fixed | citations.json, synthesis | C-09 | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: [50] (C-07: what the graphite value is cited to); [10], [12] (D-01, D-02: literature values, Cannot Evaluate); [11], [13] (Fig. 9 comparison, no verdict); [26] (BET range, marked as judgement).

Final counts (27 claims): 11 Supported, 8 Partially Supported, 4 Unsupported, 2 Contradicted, 2 Cannot Evaluate. Severity: 0 Critical, 5 Major (C-02, C-03, C-04, C-07, C-08), 11 Minor, 11 none.
