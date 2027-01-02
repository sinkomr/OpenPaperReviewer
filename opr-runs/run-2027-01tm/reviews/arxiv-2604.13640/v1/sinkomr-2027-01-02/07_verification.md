# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | - | - | - | - | - |

Valid: C-001 to C-017 (17 sources). Records: `verify_citations.py` matched the 16 entries present at the start. Quotations of C-001 to C-006, C-008 to C-010, C-012 to C-014 and C-016 were matched against the source texts; those of C-007, C-011 and C-015 against the OpenAlex abstracts. C-017 ([36], relied on by F-01 but previously not listed) was added from its OpenAlex abstract. Preprint and accepted versions stand in for several published ones, as each note says.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04 | ratios 1.54, 1.43, 1.62, 2.38, 1.62 | same | Table 1 / 65 K | yes |
| B-05 | bulk signal to 145 K, FL to 180 K | same | Fig. 4a at 600 dpi | yes |
| B-05 | 2L value is an extrapolation | bracketed | Fig. 4b shows a 2L zero at 95 K | no, corrected |
| B-07 | 2.3-17 | 2.3, 6.75, 8.5, 16.75 | Hc / 20 mT | yes |
| B-09 | T0 about 23±3 K | 23.9, 24.7, 21.6, 27.3 K | dT / ln(ratio), Fig. 4c | yes |
| C-02 | about 0.7 mT, slope 0.4 ohm/mT | about 1 mT, slope 0.25-0.36 | Fig. S12 | order yes, corrected |
| C-08 | MAE about +60 µeV at 2e13 | same | Fig. 5c | yes |
| D-03 | +1.8%, +5.6%; mean 3.4 vs 3.7% | 1.82, 5.65; 3.37 vs 3.73 | 2×3.477/6.83; 2×6.249/11.83 | yes |
| D-04 | STEM about a quarter of DFT | 0.24 | 0.8/3.37 | yes |
| F-01 | 15-60 times | 16-64 | 0.00715/0.00045; 0.0129/0.0002 | yes |
| I-5, D-03 | devices twisted 12-15 deg | not stated | SI pp. 8-9: 12-15 deg is the zone-axis difference | no, corrected |

## 3. Quotations

All 44 claim texts were matched by `build_claims.py` against the paper text: 42 exact, B-09 and B-13 as words only (symbols), none missing. C-08 was lengthened to include the clause its verdict concerns and still matches.

## 4. Consistency

No verdict, severity or confidence differed between the blocks, the synthesis table and `claims.json` before the corrections. `claims.json` was rebuilt afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 | STEM, DFT and published strain sensitivity together support the mechanism | yes | none: no strain is varied and neither leg fixes the cause in the devices | — |
| E-02 | the strategy follows from E-01 | yes | none | — |
| B-04 | p. 8 says the doubling is in the FL device; the Fig. 4a tails reach higher than Table 1 | partly | reply added; confidence High to Medium; severity stays, the abstract needs narrowing | — |
| B-05 | tails are noise; values are conservative | partly | answered: the plotted tail is non-zero above 105 K; 2L statement corrected | — |
| C-04 | annealed and micromagnetometry controls were made | yes | none | — |
| C-06 | the sentence says only "arguing against" | yes | none: bonding at the interface is not addressed | — |
| C-08 | the sentence says "soften or reorient"; robust PMA with large Hc is hard with halved anisotropy | no | text completed and reply added; verdict kept on the incompatibility clause; confidence High to Medium | — |
| D-02 | charge transfer is computed and the AHE is consistent with it | yes | none | — |
| D-03 | the sentence reports what the relaxation found | no | verdict Unsupported to Partially Supported (true of the model cell) | SI p. 17 gives the model's expansions; the device-level inference stays open |
| D-04 | SI discloses incomplete relaxation | partly | caveat added; verdict kept | — |
| D-05 | "TC >150 K" matches the FL maximum | partly | verdict Contradicted to Partially Supported; confidence High to Medium | Table 1, FL 155 K: the model agrees with the highest device, so the narrower statement holds |
| D-06 | either sign convention leaves distortion dominant | no | reply added; verdict and severity kept (cell dependence) | — |
| D-07 | heterostructure MAE 304 exceeds pristine 131 µeV | yes | none | — |
| D-08 | distorted CGT alone already matches the heterostructure | no | severity Major to Minor | Fig. 5a, b: 178 vs 175 K and J1 10.79 vs 10.13 meV, so dominance of distortion does not depend on the missing run |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | 2L TC called an extrapolation | bracketed by Fig. 4b; tail direction stated | group B, synthesis | B-05 | no |
| 2 | Doubling statement ignored the paper's own FL wording and tails | reply added, "in Table 1" | group B, synthesis | B-04 | confidence only |
| 3 | C-08 omitted the incompatibility clause; synthesis said the paper claims doping "would remove PMA" | text completed, argument restated | registry, group C, synthesis | C-08 | confidence only |
| 4 | D-03 and D-05 verdicts stronger than evidence | narrower statements given | group D, synthesis | D-03, D-05 | yes |
| 5 | D-08 severity too high | Minor, moved to minor points | group D, synthesis | D-08 | severity |
| 6 | F-01 Contradicted although [35] reports that CGT/Bi2Te3 angles are far lower than its own | Partially Supported | group F, synthesis, ref_35, ref_36, ref_37, citations | F-01 | yes |
| 7 | F-02 relies on two of three cited works | confidence Medium; wording | group F, synthesis | F-02 | confidence only |
| 8 | 12-15 deg given as twist angle | zone-axis difference | extraction, groups A and D, synthesis | A-04, D-03 | no |
| 9 | "Rxx follows WTe2 thickness" (the SI says not monotonic) | reworded | group D, synthesis | D-02 | no |
| 10 | Supercell inference stated as fact or "artefact" | marked as inference | groups D and E, methods, synthesis | D-03, E-01 | no |
| 11 | CGT/WTe2 null results and the [C-008] (CGT/W) result stated loosely | "no anneal described", system named | synthesis, group E | E-01, C-04 | no |
| 12 | Micromagnetometer estimate | about 1 mT | group C | C-02 | no |
| 13 | Reading list details (CGT thickness in [29]; preprint list) | corrected | ref_29, synthesis | - | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. [34], [36], [38] and [41] were read as abstracts only.
