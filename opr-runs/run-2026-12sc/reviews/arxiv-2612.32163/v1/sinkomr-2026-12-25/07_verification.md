# Verification log

Done in a fresh context: yes
Web access: yes (some publisher and repository hosts were refused by the session's network settings)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Yamae et al., J. Appl. Phys. 126, 173903 (2019) | full_text | error | unsupported | 1.48e-20 J is the interaction energy for input (1,1,1), not the gate's dissipation, and is not a 5 GHz value. Replaced by Fig. 4(d) values; B-05 re-judged |
| C-008 | Noguchi et al., IEICE E95.C, 320 (2012) | abstract | could not open (full text); the abstract does not give the cited values | - | kept unverified; access raised from metadata to abstract |
| C-011 to C-016 | paper refs 29, 30, 31, 37, 44, 45 | none | not opened | - | entries added as unverified; no verdict rests on them |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-009, C-010 (8 sources). The record lookup matched all 10 entries that have an identifier; 6 have none. C-006 (paper ref 23) confirms the earlier demonstration it is used for, not the ">100 kBT" figure the paper also cites it for.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-06 | 12% | 12.4% | 4.41e-20 / (9.21e-20 / 0.26 = 3.54e-19) | yes |
| C-06, like for like | about 15% | 14.5% | irreversible at beta_c ~890, 1 GHz, about 3.04e-19 J from an enlarged Fig. 3b; 4.41e-20 / 3.04e-19 | yes |
| C-05 | four times the baseline | 4.2 | 1.5e-18 / 3.54e-19 | yes |
| C-01 | 1 of 90 output bits | 90; row VS1, tenth cycle, label 1 with flat trace | 9 outputs x 10 vectors; panel cropped from a 600 dpi render | yes |
| D-02 | VB 23, VA 11, VNIA[0] 14 | 23, 11, 14; 88 rows consistent | re-parsed and re-executed Extended Data Table 1 | yes (table side; pulse positions in Fig. 4c not re-read) |
| A-03 | 8.3e-23 J, 1.4 kBT | 8.27e-23 J, 1.43 | 2 x 1.034e-19 x 4e-4; / 5.80e-23 | yes |
| A-05 | 0.7% | 0.70% | 16 x 5.80e-23 x ln2 = 6.43e-22; / 9.21e-20 | yes |
| B-02 | 33 kBT | 33.3 | 1.93e-21 / 5.80e-23 | yes |
| B-04 | 1.7 and 1.39 kBT | 1.72, 1.39 | 1e-22 / 5.80e-23; 2 ln2 | yes |
| D-04 | 3.6e-21 J | 3.62e-21 J | 90 x 5.80e-23 x ln2 | yes |
| B-05 (source value) | about 250 kBT at 5 GHz | about 170 kBT at 1 GHz for (1,0,1); about 8 kBT for (1,1,1) | 9.8e-21 and 4.8e-22 J from Fig. 4(d) of C-005, / 5.80e-23 | no; corrected |

## 3. Quotations

All 36 claim texts were matched against the paper text by script: 35 exact. C-12 was not matched because the sentence is split by a page break and the Fig. 4 caption; checked by hand, verbatim at pp. 6-7. Short paper quotations in the synthesis ("operated correctly for the ten input vectors", "predetermined order") were checked by eye.

## 4. Consistency

Before this phase the synthesis table agreed with the blocks that were compared. After the changes below, `claims.json` was built from the registry and the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 (Major) | The label is a drawing slip: the expected bit is 0, and the text states correct operation | yes, block and I-1 (the two cannot be told apart) | none; severity stays Major | - |
| C-06 (Major) | p. 6 states the two junction settings; both designs are 8-bit ripple-carry adders (p. 5); like for like is still about 15% | partly; the review said the architecture was not given | answered with evidence; architecture statement corrected; confidence High to Medium; stays Partially Supported, Major | - |
| D-01 (Major) | The Results and Fig. 4 caption say memory and next-address buffers were emulated to simplify measurement | yes; the abstract and Conclusions drop the limitation | reason for the emulation added to I-2; stays Major | - |
| A-06 (Major) | The claim is a compromise: less energy than irreversible logic, less hardware than restoring garbage; it asserts no hardware figure | no | verdict raised to Supported, severity removed (was Major); gap kept as a note | p. 2, Results, "Quasi-reversible circuit design" (restoring garbage nearly doubles hardware and energy, or nearly halves throughput) and Fig. 3b (energy against irreversible). The conclusion survives because both sides of the stated compromise are shown, one by construction and one by simulation; the review already accepted the same construction argument in A-02 and E-01 |
| E-02 (Major) | "towards" is aspirational; p. 7 uses "scalable" for combinational plus sequential logic | partly | p. 7 sense added to I-4; stays Major, since nothing studies larger size or speed | - |
| E-03 (Major) | The wording is hedged ("indicate the feasibility") and the energy is said to be simulated | partly | answered in the block; confidence High to Medium; stays Major | - |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-005 value misread (interaction energy given as gate dissipation, wrong frequency) | Fig. 4(d) values; status corrected | group_B, ref_other, citations.json, 06 | B-05 | no; Supported still holds (33 kBT against about 170 kBT for the nonadiabatic input at the same frequency; only two inputs shown) |
| 2 | Irreversible adder said to have no stated architecture; p. 5 says it is an 8-bit ripple-carry adder | wording narrowed to gate set, junction count, netlist | group_C, 00, 05, 06 | C-05, C-06 | no |
| 3 | A-06 judged Partially Supported, Major, for a gap that the claim does not assert | Supported, no severity; I-5 removed, note added; headline table updated | group_A, 06 | A-06 | yes: Partially Supported to Supported (Major to none) |
| 4 | Ref 43 described as not opened or metadata only | abstract read; still unverified for the values used | group_C, ref_43, 06, citations.json | C-06, C-09 | no |
| 5 | Ref 23 described as supporting its use | supports only in part | 06 | B-05 | no |
| 6 | Confidence of C-06 and E-03 High although the verdicts are judgements experts might weigh differently | Medium | group_C, group_E, 06 | C-06, E-03 | no |
| 7 | Sources named in the review without a table entry; stale note in Phase 1; incomplete use list in ref_32 | entries added; wording fixed | citations.json, 01, ref_32, 06 | - | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the wrong C-005 value.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (the junction values behind the beta_c ~890 case: C-09, part of C-06, I-3); C-011 to C-013 (only that the paper cites them for quasi-reversible design, A-06); C-014 (B-03, general dependence only); C-015 and C-016 (the contrast with single-flux-quantum logic in C-12, which is taken as textbook knowledge).
