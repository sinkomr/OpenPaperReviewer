# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Bermudez et al. 2010 | full_text (arXiv) | error | other (quotation not verbatim: "Nd = 4" dropped) | quotation patched; statement unchanged |

Valid: C-001 to C-005 and C-007 (6 sources). C-001, C-002, C-004 and C-005, which Major findings rest on, were opened again. C-007 was unverified before this phase; its abstract was read from the OpenAlex record and it is now confirmed at abstract level. Record lookup: 6 matches; C-002 differs only in year (preprint 2025, journal citation 2026). The words "free of symmetry constraints", quoted in the synthesis as from C-001, were not the source's wording; patched.

## 2. Numbers

The model was rebuilt from Eq. (1) (page read as an image) with a separate real-space construction; scripts are outside the review folder. The review's printed code was also run where the two needed comparing.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02: band edges at θ = 0 and next levels | ±0.119, ±0.603 | ±0.1193, ±0.6025 | own bulk Hamiltonian, grid plus local maximization | yes |
| B-02: bulk gap at θ = 0, π/2 | 0.24, 0.40 | 0.239, 0.400 | same | yes |
| B-02: staggered s_x variant gap at π/2 | 0.36 | 0.360 | same | yes |
| B-05, C-05: projected spin Chern numbers at θ = 0, π/2 | ∓1 | magnitude 1, opposite signs, at both | Fukui lattice method, 60 x 60 | yes |
| B-08: widest zigzag edge interval at θ = 0, π/4, π/2 | 0.17, 0.14, 0.0005 | 0.171, 0.141, 0.0016 (801 momenta) | own ribbon | yes, within momentum spacing |
| B-09, I-1: two-layer V = 1, 1.5, 2, 4 | 0.012, 0.091, 0.154, 0.180 | same, both zigzag edges | own ribbon | yes |
| B-09: one-layer V = 1.5, 2 | 0.074, 0.131 | 0.074, 0.131 on one layer; 0.004, 0.019 on the other | own ribbon and the review's code | only for one layer; patched |
| B-09 (new): bearded edge | not computed | interval 0.14 at θ = π/2, V = 0; N = 30, 48 | own ribbon; repeated by deleting the outer site in the review's code | added |
| E-01, I-2: plug frequency shift | 0.03 to 0.05 kHz | 0.030 to 0.046 (lower), 0.043 to 0.061 (upper) at kx = 0.3 to 0.7 π/a and mirror points | white lines digitized again from Figs. 4(a),(c), 5(b),(c) | range understated; patched |
| E-01: shift as on-site potential | V about 0.1 to 0.2 | V = 0.1 gives 0.027 to 0.037 kHz, V = 0.2 gives 0.054 to 0.075 kHz | 0.17 kHz = 0.40 abs(t0) | yes |
| E-05, I-2: one-layer transmission at 0.14, 7 and 40 cells | 0.82; 0.35 to 0.41 | 0.82 to 0.86; 0.38 to 0.46 (8 rows); 0.81 to 0.85; 0.40 to 0.51 (6 rows) | own recursive Green's function, 100 patterns, E = ±0.1, either layer | holds for one layer; ranges widened |
| D-05: one-layer, 0.28, 40 cells | 0.04 to 0.06 | 0.05 to 0.09 | same | range widened |
| E-06: same on both layers, 40 cells, 0.14 to 0.28 | 0.92 to 0.98 | 0.92 to 0.98 | same | yes |
| E-05: disordered length about 7 cells | 7 | 7 | box width over triangle spacing, Fig. 5(d) | yes |
| C-04: bulk gap edges | 4.32, 4.49 kHz | 4.319, 4.490 kHz | grey regions of Fig. 4(a) | yes |

## 3. Quotations

All 35 claim texts were matched mechanically: 30 exact; B-05, C-01, C-05, D-03 and D-05 were not matched (symbols and line-break hyphens) and were checked by hand against the text: verbatim. The C-03 caption quotation was checked. Location error: [34] is cited in the group [25-41] on p.2 as well as in [24-35]; patched in A-03, its reference file and the synthesis.

## 4. Consistency

No claim differed between block, synthesis table and `claims.json` before the changes below; `claims.json` was rebuilt from the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | "Such edge states" means the altermagnetic route; p.2 speaks of those platforms | yes, strongest reading of A-03 | none | — |
| A-04, B-10, F-02 | The lattice design and SU(2) flux are new | yes | none | — |
| B-02 | Fig. 1(a) is a schematic; the gapless result is computed at θ = π/2 | partly | severity lowered to Minor | Fig. 2(e), p.5: the gapless spectrum follows directly from Eq. (1) without degeneracy at θ = 0; correcting the description leaves the conclusions standing |
| B-09, C-05, D-05 | The claim concerns the zigzag and armchair edges shown, with translation kept | yes, and now with a bearded edge | evidence added | — |
| C-03 | Maps agree with simulated positions; edge pseudospin is measured (Fig. 4) | yes | none | — |
| E-01 | Both branches appear in simulation and the measured one stays in the gap | yes | none | — |
| E-02 | The control is reported and is in Supplemental S6 | partly | severity lowered to Minor | p.7: the control is reported with a pointer to S6, and the model's θ = 0 zigzag edge is gapped (B-08); what remains is to show and check it |
| E-05, E-06 | The claim concerns the perturbations tested | yes | none | — |
| F-01 | Main observations match simulation | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-02 rated Major | Minor; moved to minor points | group_B, 06, claims.json | B-02 | no (severity) |
| 2 | E-02 rated Major | Minor; removed from I-3 | group_E, 06, claims.json | E-02 | no (severity) |
| 3 | s_x term called a uniform Zeeman field | field t1 cos(k·a2) s_x, same on both sublattices | group_B, 06 | B-02 | no |
| 4 | One-layer potential result given without saying it holds for one layer only | both layers stated | group_B, 05 | B-09 | no |
| 5 | Termination not computed | bearded-edge result added | group_B, 05, 06 | B-08, B-09 | no |
| 6 | Plug shift range and lower-edge comparison | 0.03 to 0.06 kHz; "nearly as much" | group_E, 05, 06 | E-01 | no |
| 7 | Transmission values depend on layer and rows | ranges widened | group_D, group_E, 05, 06 | D-05, E-05, E-06 | no |
| 8 | [34] described as cited only in [24-35] | also in [25-41] | group_A, ref_34, 06 | A-03 | no |
| 9 | Wording in quotation marks not in C-001; C-006 quotation not verbatim | patched | 06, citations.json, ref_66 | A-03, B-03 | no |
| 10 | [75] unverified | abstract read; confirmed, supports in part | citations.json, ref_75, group_C, 01, 06, run.json | C-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. All sources but [75] were read as preprints; [75] only as an abstract.
