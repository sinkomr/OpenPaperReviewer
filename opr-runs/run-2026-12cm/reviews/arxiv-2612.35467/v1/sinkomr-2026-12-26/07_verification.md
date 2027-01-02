# Verification log

Done in a fresh context: yes
Web access: yes (some hosts blocked by network policy)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-015 | Nguyen, Choisnet and Raveau 1980 ([61] of the paper) | metadata | could not open | none | kept as unverified; no finding rests on it |

Valid: C-001 to C-014 (14 sources). The record lookup matched all 15 records after authors were added to C-006, which had been given without them. C-014 ([34]) was added in this phase; its abstract was read. The passages behind C-001, C-004, C-006, C-008 and C-003 were reread in the downloaded copies; for the others the recorded quotation was compared with the statement it supports.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-07, I-1: λfast from Fig. 4(b) | 14.7 and 13.8 µs^-1; 7% | 14.7, 13.7-13.8 | pixel reading of an enlarged crop; 14.7/13.75 = 1.07 | yes |
| E-07: factor required | 4.2 | 4.24 | 125^0.299 | yes |
| E-07: exponent of the data | 0.013, at most about 0.03 | 0.013, 0.028 | ln(14.7/13.8)/ln 125; with 15.2 and 13.3 | yes |
| E-07: offset model | λ0 13.5, a 0.62 | 13.45, 0.58 | line at 0.08 and 10 K; reproduces the line at 1 K | yes |
| E-07: λslow exponent | 0.016 | 0.016 | ln(0.87/0.82)/ln(3/0.08) | yes |
| E-08: z | 2.85; 2.03 | 2.85; 2.03 | 2/(1 − α) | yes |
| E-03, E-04: backgrounds and data, Fig. 4(a),(d) | 0.095, 0.065; 0.104/0.08 at 2 µs | same within 0.005 | enlarged crops | yes |
| E-03: tail size | 0.05 | 0.052 | (0.25 − 0.095)/3 | yes |
| C-02: χ' fall with frequency, Fig. 2(c) | about 30% | 27% | 0.14 decade on the log axis, calibrated from its minor ticks | yes |
| C-02: glassy shift | 1-14 mK | 1-14 (decimal), 2-33 (natural log) | δ × 0.1 K × 1.60 or 3.69; [C-006] writes ln ω | no: range widened |
| B-04: expected moment | 4.4-4.8 µB; Δ near 2000 cm^-1 | 4.43-4.78; 2050 | 3.89 + 1.559 × 172/|Dq|, Dq = Δ/10 | yes |
| B-05: dipolar energy | 0.12 K | 0.117 K | µ0 µ²/(4π r³ kB), 5 µB, 5.1 Å | yes |
| B-02: local exponent | about 1.3 | about 1.2 | ln(1.06/0.69)/ln(3.69/2.56) | corrected |
| B-03: 1/χ check | 5.15 µB from 400 K | 5.1 µB from 392 K | sqrt(8 × 405.5/125) | adjusted |
| F-02 | 0.25; 8.0 + 9.0 | 0.246; 7.97 + 9.01 | 16.2/66.1; 2 × 16.2²/66.1 | yes |
| D-04 | 27% | 26.9% | 3.1/11.53 | yes |

## 3. Quotations

All 34 claim texts were compared with the text extraction: 28 matched exactly. B-03, B-05, E-05, E-06, F-02 and F-03 did not, because of line breaks, symbols or a page break; all six were then checked by hand or against a second extraction and are verbatim (B-05 runs across pp. 2-3).

## 4. Consistency

No verdict or severity differed between blocks, synthesis table and `claims.json`. C-02's confidence was changed in all three.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-07 (Critical) | The fit has a constant term, and only the weak remainder follows the power law | yes, I-1 | none | — |
| E-08 (Critical) | A near-constant rate means z ≈ 2, still allowed at the edge of the random-singlet phase | partly | answered with evidence (G-03 block, I-1) | — |
| G-03 (Critical) | The susceptibility also shows a sub-Curie law (p. 2, p. 6) | yes, B-02 and I-1 | none | — |
| B-01 (Major) | No anomaly and no splitting is seen in dc data | yes, I-2 | none | — |
| C-02 (Major) | No shift of the maximum is visible at eight frequencies | yes; the size of an expected shift depends on the logarithm used | confidence High to Medium; severity unchanged | — |
| G-01 (Major) | The abstract only says "argue against", and LF µSR shows dynamics | yes, I-2 | none | — |
| E-03, E-04 (Major) | The background affects levels, not the relaxation at 3000 Oe | yes, I-3; the one-third-tail argument still needs the background | none | — |
| A-02 (Major) | The refinement in the supplement settles occupancy | yes: not supplied, so Cannot Evaluate | none | — |
| B-04 (Major) | Large moments are common for tetrahedral Co2+ | no | answered with evidence: C-004 supports an orbital contribution but the value remains above the estimate | — |
| B-05 (Major) | The frustration parameter is the conventional one, with TN as an upper bound | yes, I-5 | none | — |
| G-04 (Major) | The paper itself says µSR reaches 80 mK (pp. 2, 6) | partly | answered: abstract and conclusion still say 50 mK; block wording corrected | — |

No verdict or severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Shift range assumed a decimal logarithm; the cited source writes a natural one | Both ranges given; confidence Medium | group_C, synthesis | C-02 | no (confidence only) |
| 2 | Local susceptibility exponent read slightly high | 1.3 to 1.2 | group_B, synthesis | B-02 | no |
| 3 | Curie-Weiss check used 400 K for a point near 392 K | Recomputed | group_B | B-03 | no |
| 4 | C-002 (a model study) was cited as deriving the λ(T) relation | Relation attributed to C-001 only | synthesis | E-08 | no |
| 5 | "The one ac point at 50 mK" (it is one temperature at eight frequencies) | Reworded | group_G, synthesis | G-04 | no |
| 6 | [41] rated "Does not support" although it reports the sub-Curie law | "Supports in part" | ref_41, synthesis | B-02 | no |
| 7 | H-02 rested on one of three cited works | Abstract of [34] added (C-014) | group_H, citations, synthesis | H-02 | no |
| 8 | C-006 reference had no authors; [61] had no table entry | Added | citations, synthesis | C-02, A-02 | no |
| 9 | Δ not defined against Dq; defence on B-04 and G-03 missing | Added | group_B, group_G, synthesis | B-04, G-03 | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-015 ([61]), mentioned as the structural precedent for Co on the 4c site (A-02, synthesis section 6); no finding rests on it. Also not read and not relied on: [35], [53]-[56], [59], [60], [68]-[72] of the paper, the supplement and the µSR data DOI. The assumed values of λ and Δ in B-04 are not taken from an opened source. Values read from figures are by eye from raster panels.
