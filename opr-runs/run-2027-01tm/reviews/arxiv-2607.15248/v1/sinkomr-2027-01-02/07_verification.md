# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

`verify_citations.py` on the citations table: 21 of 21 records with an identifier match. C-019 has no identifier and was added here.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-019 | Shoenberg 1984 | none | could not open | — | added to the table as unverified; no verdict rests on it |

Valid: C-001 to C-018 and C-020 to C-022 (21 sources). Quotations were matched against the downloaded text or, for abstract-only sources, the OpenAlex abstract; the C-008 quotation matches apart from math markup. The sources behind Critical and Major findings (C-002, C-003, C-006, C-007) were opened again for the statements attached to them. C-007 says what the review reported, but does not say how the 20 and 200 T branches behave, so the review's use of it against an ellipsoidal shape was weakened (correction 3).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Fig. 8 indexing, α | maxima n + 1/4 | same | read at 600 dpi: circle at 1/B ≈ 0.083 carries 1.25, square at 0.105 carries 1.75 | yes |
| Fig. 8 indexing, β | first point a minimum, n = 14.25 | same | read at 1200 dpi: square at 0.0722, circle at 0.0745; 203 × 0.0722 − 0.37 = 14.29 | yes |
| M_osc extrema | maxima at n − 1/4 | same | −∂/∂B cos[2π(F/B + ϕ)] = −(2πF/B²) sin[2π(F/B + ϕ)] | yes |
| Re-indexed α Berry phase | 1.85π, 1.35π (±0.2π) | same | 2π(0.3 + 0.5 ∓ 0.125), lower sign for δ = +1/8 | yes |
| Text's rule for both, β | 1.0π or 1.5π | same | ϕ = +0.13 | yes |
| "Neither consistent choice gives the pair" | — | wrong | formula rule, δ = +1/8 for both: α 1.35π, β 0 | no (correction 1) |
| Spin-orbit gap at K, Fig. 9(c) | about 40 meV | 33–40 meV | read at 1200 dpi, about 3370 px per eV; gap midway along M–K about 100 meV | yes |
| Fig. 4(b), 30° and 150° | 30° 25 T low, 150° on the curve | 30° 14 T low, 150° 15 T high | read at 600 dpi: data 289.1 and 317.2 T, curve 303 T | no (correction 2) |
| α ellipsoid, printed parameters | 20.5 T at 90°; plotted 19.0 T | 20.48 T; plotted 19.0 T | 10.14 × √4.08; F(0°) of curve 10.55 T | yes |
| β masses against areas | 1.27 ± 0.12 against 0.57 | same | 0.28/0.22; 204.20/360.36 | yes |
| Orbit share of basal zone | 19 T, 0.07 % | 11 T orbit 0.08 % (19.75 T would give 0.14 %, and is not a basal-plane orbit) | π(0.0183 Å⁻¹)²/1.39 Å⁻², a ≈ 5.7 Å recalled | no (correction 4) |
| Mobility ratio | 3.45 | 3.45 | 10200/2960 | yes |
| vF uncertainty, S3 α | ±0.15 | ±0.15 | 3.22 × 0.004/0.088 | yes |
| N₂ pressure at 74 K | about 500 torr | 510 torr | Clausius–Clapeyron, 5.6 kJ/mol (recalled) | yes |
| Table I, Fα spread | 12 % | 12 % | (20.98 − 18.60)/19.75 | yes, but Fig. 5(b) disagrees (correction 6) |

## 3. Quotations

All 45 claim texts were matched with `build_claims.py --paper`: 40 exact, 4 as words only (B-01, D-05, E-07, E-09) and 1 not found (A-03). A-03, B-01, D-05, E-07 and E-09 were checked by hand against the layout text and are verbatim. One location was wrong (B-04, p. 10, not p. 9).

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks; the synthesis table was edited to match. No other difference in verdict, severity or confidence was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | The slip changes numbers, not the qualitative result | no | answered with evidence; severity raised Major → Critical, because D-04 does not stand if this is right | — |
| D-02 | Re-indexed values are still nontrivial for one δ | no | answered with evidence; severity raised Major → Critical, same reason | — |
| D-04 | With δ = +1/8 for both pockets, α is nontrivial and β trivial after re-indexing | no, the review denied it | answered with evidence: δ is not determined, and p. 8 calls β inconclusive on the same ground; verdict and severity kept, confidence High → Medium | — |
| D-05 | The claim says only "possible" | no | answered with evidence: it rests on D-04, and Sec. IV says "provide evidence"; kept, confidence High → Medium | — |
| D-06 | "Can remain present" is hedged | yes, Dirac character rests on D-04 | none | — |
| B-06 | "Consistent with" is modest; both curves are followed to about 15 T; p. 7 reports the β mass anisotropy | in part | answered with evidence: one ellipsoidal pocket cannot give the mass and area ratios together | — |
| C-06 | "Out-of-plane direction" names the field direction | no | verdict Contradicted → Partially Supported; severity Major → Minor | Table I caption ("magnetic fields applied along the in-plane and out-of-plane directions") and Sec. III, p. 7 (mobility larger for H∥c): the numbers and C-05 stand once the wording is fixed |
| E-09 | The paper says "suggesting" and states that CDW calculations are beyond scope | in part | answered with evidence: abstract and summary say "plays a crucial role", the body "may reconstruct" (p. 9); kept | — |
| F-07 | "Low-energy" means what is seen below 14 T | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | I-1 and D-04 said neither consistent indexing gives "α nontrivial, β trivial"; with the formula's rule and δ = +1/8 both do | Rewritten: the result depends on an undetermined δ; re-indexing alone does not settle it | 06_synthesis.md, group_D.md | D-04, D-05 | no; confidence lowered |
| 2 | Fig. 4(b) reading at 30° and 150° | 289 and 317 T, 14–15 T either side of the curve; range where a cylinder fits restated | 06_synthesis.md, group_B.md | B-06 | no |
| 3 | C-007's azimuth independence was counted against an ellipsoid | Removed as counter-evidence; noted as compatible with a surface of revolution | 06_synthesis.md, group_B.md | B-06 | no |
| 4 | Basal-zone share quoted for the 19 T orbit | 11 T orbit, about 0.08 % | 06_synthesis.md, group_E.md | E-09 | no |
| 5 | Mobility direction treated as a reversal | See defence pass; Major issue I-4 moved to the minor list | 06_synthesis.md, group_C.md | C-06 | yes: Partially Supported, Minor |
| 6 | Fig. 5(b), which shows about 19 T for S2, was not set against Table I's 20.98 T | Added; the sentence is supported by the figure and contradicted by the table | 06_synthesis.md, group_B.md | B-03 | no |
| 7 | "Torque in three samples" rated Contradicted although no disagreeing torque data exist | Narrower statement is established | 06_synthesis.md, group_B.md | B-04 | yes: Partially Supported |
| 8 | D-01 and D-02 severity | Raised to Critical | 06_synthesis.md, group_D.md | D-01, D-02 | severity only |
| 9 | B-04 page | p. 10 | 02_claims_registry.md, group_B.md | B-04 | no |
| 10 | Shoenberg missing from the citations table; "GUM" named without being opened | Entry C-019 added; name removed | citations.json, 06_synthesis.md, group_C.md | — | no |
| 11 | Published abstract's added resistivity data and softer wording not all noted | Added to limits and to the C-008 note | 06_synthesis.md, citations.json | — | no |

Final sweep: no source was marked as an error. A search of the phase files found no remaining use of the corrected readings.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-019 (Shoenberg 1984), basis of the Lifshitz–Kosevich formula and δ = ±1/8 as the paper uses them; no verdict rests on it. Recalled values, also unchecked: the nitrogen vaporization enthalpy and PPMS chamber pressure (A-05, Minor) and the lattice parameter used for the zone-area estimate (E-09).
