# Verification log

Done in a fresh context: yes
Web access: yes (record lookups run; source texts read from the copies downloaded earlier in this run)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Crassee et al. 2018 | full_text | error | unsupported | The review said it reports a consensus on centrosymmetry; it favours I41/acd and calls inversion symmetry unresolved. Text and quote fixed; A-01 confidence lowered; status corrected |
| C-010 | Goyal et al. 2018 | abstract | could not open | — | The abstract does not give the mobility it is cited for; status changed from confirmed to unverified |
| C-011 | Hou et al. 2023 | metadata | could not open | — | stays unverified |
| C-012 | Dai et al. 2021 | metadata | could not open | — | stays unverified |
| C-013 | Tom et al. 1983 | metadata | could not open | — | stays unverified |
| C-014 | Takahashi et al. 2014 | metadata | could not open | — | stays unverified |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008, C-009 (8 sources). Record lookup: 13 DOIs match; the Zenodo DOI (C-009) is not in the registry queried, and the deposit itself was read. Where the script could not match a title, the entry's title agrees by hand. Quotations of C-001, C-003, C-004, C-006, C-007 and C-008 were matched mechanically; C-002 and C-005 by hand (two-column text).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-04, I-3 | offsets 0.455, −0.070; 71% at 0 T | 0.455/0.638 = 0.713 | deposited script and parameters | yes |
| E-04, I-3 | χ² 16 → 101 | 16.1 → 100.7 | deposited points (36) and parameters | yes |
| E-05 | χ² 53/30, p ≈ 0.006; 11/28 | 53.0, p = 0.0059; 10.6 | refit, 400 starts | yes |
| E-05 | J² 1.55 and 0.31 at ±4 T, 2.5σ | 1.53, 0.31, 2.6σ | exact deposited values, first +4 T point | yes, to rounding |
| F-03, I-1 | χ² 10.6 with N free and N = 0; 59 against 53 | 10.6, 10.6; 59.3, 53.0 | refit | yes |
| F-03, I-1 (added) | without anomalous term: 20 (offsets), 64 (none); no Nernst term, no offsets: 96; other odd term 9.4; two Hall channels 16 | 19.99, 64.3, 96.3, 9.36, 16.2 | refits of the same points; other odd term s·b₂B/(1+b₂²B²); two Drude channels sharing one gradient, with offsets | new |
| F-03 algebra | N absorbed by offsets | (1+µnB²)/(1+µ²B²) = n/µ + (1−n/µ)/(1+µ²B²); odd part (µ−n)B/(1+µ²B²). The factor (1−n/µ) rescales S∇T, and the anomalous amplitude rescales inversely | Eqs. 8a, 8b; exact for n ≠ µ | yes, including the anomalous term |
| E-04 (added) | net constant −0.04, −0.41 | 0.455 − 0.492 = −0.037; −0.070 − 0.339 = −0.409 | c − J0·(p, q)·N/µ | new |
| B-05 | bars = 3 × stored spread; ±0.33 | 3 × 0.11 = 0.33 | script line `error = 3 * ...`; panel Fig. 2d | yes |
| F-05 (added) | gradient within about 10° of x | 5° to 12° from the −x direction, 1.8 to 2.1% per mm | plane fit to deposited thickness map, radius 0.8 to 1.9 mm | new |
| B-04 | k = 2.3 ± 0.3; χ² 112 linear, 21 best | 2.32 ± 0.32; 111.8; 20.9 | refit | yes |
| E-05 | power drift about 10% in amplitude | (95/122)^(1/2.3) = 0.897 | deposit powers | yes |
| F-02 | (1−ε²)/(1+ε²) = 0.26 | 0.256 | ε = 0.77 | yes |
| C-05 | electron temperature ≤ about 1100 K | 1101 K | script rerun with the deposit's pump parameters | yes |
| F-01, B-09 | angular power 44% dipole, 24% constant | 0.44, 0.245 | Fourier transform of deposited angular data | yes |
| Methods, limits | run temperature 130 K | 130 to 140 K | temperature column of deposit table | no, corrected |

The C-01/C-02 identity was checked: for uniform σ, S, d the area integral of ∇T is a boundary term and vanishes; with d(x,y) the sheet-weighted integral is −∫(T−T_i)∇d dA. It governs the net (on-axis far-field) current, not the local current. The paper does not describe the collection optics.

## 3. Quotations

All 35 claim texts were matched by `build_claims.py`: 29 exact, 4 as words only (C-04, C-06, C-07, F-01; symbols), 2 not found (B-09: hyphenated "built-in"; E-05: split across a page and figure). All six were compared by hand with the text and agree. The quotations used in the Critical and Major findings are in the text.

## 4. Consistency

No differences between scrutiny blocks, synthesis table and `claims.json` after rebuilding (validator).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-03 | The anomalous Nernst term of Eqs. 8 is needed: without it the fit is worse | no | answered with evidence (refits); verdict and severity kept. This is the closest judgement in the review | — |
| D-02 | Yield per unit gradient: 1/0.05 = 20 | no | answered: no emitted signals are compared; under this reading Unsupported, still Critical | — |
| E-04 | Constants are background, and the x constant cancels a model constant | partly | nuance added; verdict kept (caption names Eqs. 8 only) | — |
| E-05 | Eqs. 8 alone follow the trend | yes | none | — |
| C-01 | The sentence is a correct split of Eq. 5; a gradient still radiates | no | verdict raised to Supported, severity removed | p.4, Eqs. 1, 2 and 5: the two terms are as stated, and the sheet-weighted integral of the same model is proportional to ∇d |
| F-05 | Fig. 1b gradient is along x, as is the zero-field signal | no | verdict raised to Partially Supported; Major kept | p.2 Fig. 1b with p.5 Fig. 3a: rough agreement; determination still untested |
| B-09 | Offered only as a possibility | no | severity lowered to Minor | p.3, "may indicate", "could"; not used in the Conclusion (p.6) |
| F-01 | Rotation phase step and Fig. 1b gradient tie the signal to the film | yes | wording on the gradient comparison updated | — |
| F-02 | Sublinearity and polarization independence resemble photo-Seebeck emission | yes | none | — |
| F-04 | Model is called simple and qualitative | yes | none | — |
| C-05 | Fermi level of 120 meV supports C ∝ T | yes (a degenerate S ∝ T then gives linear scaling) | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | I-1/F-03 did not say that the anomalous Nernst term improves the fit; "Nernst coefficient cancels out of the fit entirely" overstated | Refits added; finding restated as N undetermined and anomalous term not uniquely identified | group_F, 06, 05 | F-03 | no |
| 2 | C-01 judged a different statement (radiated field) than the one written; area integral applied without regard to collection optics | Rewritten; I-4 and limits updated | group_C, 06, 00 | C-01, C-02, C-03 | C-01 Partially Supported/Major → Supported |
| 3 | C-02 Contradicted, though the paper speaks of a current and local currents do arise | Narrower verdict | group_C, 06 | C-02 | Contradicted → Partially Supported (Minor) |
| 4 | F-05 said no comparison with the gradient is possible; Fig. 1b gives one | Rewritten; I-4 updated | group_F, 06 | F-05 | Unsupported → Partially Supported |
| 5 | B-09 rated Major for a speculative aside | Severity lowered; moved from main problems (I-5 removed) to minor points | group_B, 06 | B-09 | no (Major → Minor) |
| 6 | D-02 said the body discusses why THz is "so much weaker"; alternative reading not addressed | Reworded and answered | group_D, 06 | D-02 | no |
| 7 | Offsets presented without their partial cancellation against the Nernst constant | Nuance added to block, I-3 and figure caption | group_E, 06 | E-04 | no |
| 8 | C-005 overstated | See Sources | group_A, ref_other, citations.json, 06 | A-01 | no (confidence High → Medium) |
| 9 | C-010 marked confirmed without support | unverified | citations.json, ref_other, 06 | E-06 | no |
| 10 | Field-run temperature given as 130 K | 130 to 140 K | 05, ref_57, 06 | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (mobility comparison in E-06), C-011 and C-012 (value of α in A-02), C-013 (threefold Si pattern, mentioned in B-10; verdict rests on the deposit), C-014 (edge-induced emission in C-02). No Critical or Major finding and no Contradicted verdict rests on them.
