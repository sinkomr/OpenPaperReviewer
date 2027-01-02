# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Han et al. [12], arXiv:2604.00113v1 | full_text (abstract, introduction, Wigner-crystal passages) | error | unsupported | cited in E-06 for crystallization away from the transition, which it does not say; E-06 rewritten, source now cited for what it reports |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008, C-009, C-010, C-011, C-012 (11 sources). All recorded quotations were matched against the downloaded text. The quotation for C-010 was replaced by one that bears on the statement it is used for (imaging of orbital magnetism). The record lookup reported year differences only (C-001, C-002, C-003, C-006: preprint year against journal year).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02 | E_F 9.3 → 3.6 meV | 9.34, 3.65 meV | 2πħ²n/m*, n = 0.975e12, m* = 0.5, 1.28 me | yes |
| B-02, I-3 (as drafted) | change at n ≈ 1.2e12 at Δ ≈ 170 meV; K 4 meV above ring at "about 1e12"; domes and Fig. 1e data there | at 0.975e12: holes from Δ ≈ 145 meV (K < 1 meV above minimum), one annular hole by ≈ 162 meV (≈ 3 meV) | Eq. (1) diagonalized again; Fermi-sea holes counted. Filling up to E(K) is not the topology change | no |
| D-02, I-1 | Bc ratio 2.65; ξ 16, 26 nm; velocity factor 1.6 | 2.65; 16.1, 26.2 nm; 1.63 | ξ = (Φ0/2πB)^1/2; √2.65 | yes |
| D-02 | ξ = 1.3 and 2 times n^(-1/2) ≈ 12 nm | 1.3 and 2.4 (12.4, 10.7 nm) | n = 0.65, 0.87e12 | no (second ratio) |
| D-02, I-1 | calculated Tc about 0.8 K of 1.03 K at 0.48 T; circular Tc at 1.27 T above zero-field value | ≈ 0.77 K; ≈ 1.7 K against 1.5 K | ED Fig. 9c,f at 600 dpi, interpolation | yes |
| D-03, I-2 | Tc(Q=0) ≈ 0.98 K, maxima 1.02 K, about 4 % | 0.984, 1.022 K, 3.9 % | ED Fig. 9a at 600 dpi, dot colours matched to the colour bar | yes |
| D-05 | vortices near and around the inner contour | seen | ED Fig. 9b at 600 dpi | yes |
| C-04, D-01 | 0.1 kΩ at 0.96, 0.38 T; half maximum 1.64, 0.51 T | 0.88, 0.32 T; 1.65, 0.51 T | Fig. 3f at 600 dpi; 0.1 kΩ is about a line width | yes within reading error; ranges now given |
| B-03 | rises by 1.4–2.4 | 1.7–2.2 | ED Fig. 3d–i end points | no |
| E-06 | mass also peaks at CQM′ boundary (1.14, 2.1 me) | as stated | ED Fig. 3j,k | yes |

## 3. Quotations

All 29 claim texts were matched mechanically: 28 exactly. E-06 matched on words only and was checked by hand against the abstract: verbatim. Source quotations: all 12 found in the downloaded texts.

## 4. Consistency

No verdict, severity or confidence differed between blocks and synthesis before the changes below; `claims.json` was then built from the registry and blocks. The extraction listed D-05 among headline claims while the registry did not: the registry's "not headline" is kept (a conditional closing remark, not in the abstract) and the extraction now says so.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 (Major) | Tc is nearly equal while Bc differs; topology is the visible difference | yes (other quantities differ too, one point per dome) | none | — |
| D-02 (Major, Unsupported) | only a qualitative difference is claimed from the calculation; vortex effects are stated as omitted (p.6) | partly | answered in the block; kept, since later conclusions rely on the mechanism | — |
| D-03 (Major) | ED Fig. 9 points are representative of the two topologies | partly | answered in the block; kept (points lie outside the domes' densities) | — |
| B-02 (Major) | the paper's model shows the bottom flattening at the crossover | no: the model objection was overstated | verdict lowered to Supported, severity removed, confidence Medium | p.3, Fig. 1d and Fig. 2j,k: at the Fermi-sea change the model's band bottom varies by only about 1–3 meV, close to the 3.6 meV from the largest mass, so "nearly dispersionless" and reduced kinetic energy hold; that the masses alone do not show it is kept as a note |
| E-06 (Major) | reentrant states move with the boundary under field; "suggests" in the main text (p.3) | no (E-03 not weighed) | answered with evidence; kept, as the abstract states causation | — |
| D-05 (Major) | stated as an outlook, "would be", with a proposed probe | no | severity lowered to Minor; "nonzero even Chern number" criticism softened | p.7–8, "may leave an equally sharp imprint … would be … could be probed": the conclusion is already conditional and needs only the caveat on equal windings |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Topology change in the reviewer's model located by filling to E(K); wrong Δ, and densities of domes misstated | recomputed; B-02 rewritten; I-3 removed | group_B, 05, 06 | B-02 | yes: Partially Supported/Major to Supported |
| 2 | E-06 blocked by B-02 | block removed, reasoning updated | group_E, 06 | E-06 | no |
| 3 | C-005 cited for something it does not say | E-06 rewritten; C-005 "corrected" | group_E, citations.json, 06 | E-06 | no |
| 4 | D-05 severity; even-Chern remark | Minor; moved to minor points | group_D, 06 | D-05 | severity only |
| 5 | ξ/spacing ratio; mass factors | corrected | group_D, group_B | D-02, B-03 | no |
| 6 | "any uniform criterion"; 0.1 kΩ readings | limited to criteria tried; ranges | group_C, 06 | C-04 | no |
| 7 | 300 mK presented without saying it is a tetralayer value | stated | group_C | C-05 | no |
| 8 | tetralayer normal state "neither a disc nor an annulus" | annulus disfavoured, not excluded | group_C, 06 | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement that was wrong.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Published journal versions were not opened; preprints were read.
