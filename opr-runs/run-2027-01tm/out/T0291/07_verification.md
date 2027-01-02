# Verification log

Done in a fresh context: yes
Web access: yes (PubMed was not reachable at verification; the C-011 abstract was re-read through OpenAlex)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none | — | — | — | — |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011 (11 sources). The record lookup matched 10; C-010 differs only in year (2021 online, 2022 volume), noted in the table. C-011 was read as an abstract only. Passages behind Major and Critical findings (C-001 step width, C-002 decay length and hybridization, C-004 Fig. 1d and 1e, C-006 lattice constants, C-007 supplement Sections 3, 4, 7 and 11) were re-opened in the downloaded copies.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01, I-2 terrace width | 2.1 and 1.8 nm | 2.06 and 1.78 nm | 0.96/tan 25.0°; 0.96/tan 28.4° | yes |
| B-02, I-2 (102) inclination | 30.8° | 30.8° | direction c/2 − a = (−16.06, 9.58) Å; atan(9.58/16.06) | yes; but it can be the facet on one side only (wording corrected) |
| C-05, E-08 crystal resistivity (Chen Fig. 1d) | 5e-4 to 2e-3 Ω·m | about 4e-4 to 2e-3 Ω·m | 0.04-0.2 Ω·cm at 77-300 K | lower end corrected |
| E-08 factor | ≥370 | 367 | 0.735/2e-3 | yes |
| C-05 top-face ρ at Fig. 3f markers | 0.36-1.4 Ω·m | 0.35-1.44 Ω·m | marker pixel positions, 239 px per decade | yes |
| C-05, I-4 "3.8-fold against 8%" | 3.8-fold | 3.7-fold, only if curve zero = substrate level; 1.1-fold in data | 0.67/0.18; (0.257−0.07)/(0.237−0.07). With free gain and offset the fit residual is ≤0.006 V | no: comparison was conditional on an unstated zero; restated |
| C-05 channel shape | not reproducible | residual 0.024 V in best linear fit, with offset −2.9 V | 0.59, 0.555, 0.53, 0.52 V against 1.00, 1.00, 0.995, 0.985 | yes |
| D-03 Fig. 4f top face | 34% fall against 5% | 33% against about 4% (zero at substrate); free gain and offset fits | 0.63/0.94 | conditional; restated |
| D-03 marker spacing | equal | equal | 31-32 px and 96 px steps | yes |
| D-03 implied resistivity change | 3.4-fold | 3.3-fold | 0.39/0.117 | corrected |
| E-04 ratios | 0.35, 0.49, 0.40 | same | 28/80; 0.21/0.43; 0.16/0.40 | yes |
| E-06 step spacing | about 190 nm | 191 nm | 10.3 µm / (52/0.96) | yes |
| C-03 fall | about 12% | 12-13% | 0.52/0.59; 0.41/0.47 | yes |
| B-08 Fig. S7c readings | 0.9, 1.5, 1.2 V | same | read from the supplement figure | yes |

## 3. Quotations

All 44 claim texts were matched against `paper_raw.txt`: 41 exact, 1 as words only (C-06), 2 not found (B-02, E-03). The three were checked by hand and are verbatim; the differences come from line breaks and hyphenation.

## 4. Consistency

No difference found between scrutiny blocks, the synthesis table and `claims.json` after the corrections; `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-07 | Weak temperature and field dependence fits a field-gapped helical state | yes | none; "compatible with" excludes no alternative, so no narrower form of "confirm" stands | — |
| E-01 | Theory [25] gives decoupling at stair-step edges and the facets are shallow | yes (5 nm against about 2 nm) | none | — |
| E-05 | The test is stair steps against hinge states, and it rules out a lone hinge pair | partly | verdict Unsupported → Partially Supported; Critical → Major | Fig. 1b-c, Fig. 5c, p. 7: the narrower conclusion (not a lone hinge pair) survives |
| A-06 | Spatially separated edges are decoupled | yes | none | — |
| A-08 | An introductory statement of what MIM does | yes | none | — |
| B-01, B-03, F-01, F-02 | Images show continuous sidewall channels to 300 K | yes: conduction type not measured | none | — |
| B-08 | One facet is about 460 nm high with a strong signal; the broad facet's profile peaks at its foot | no | Contradicted → Partially Supported; Major → Minor | p. 4 (nanosheet; compatibility with large structures), supplement Fig. S7 region I: the conclusion survives |
| C-05 | The shaded bands are possible ranges and offsets are arbitrary | no | Contradicted → Unsupported; Major kept | — |
| D-03 | The markers show a trend | no | Contradicted → Unsupported; Major kept | — |
| D-01 | Every trace ends lower at 10 T | no | Major → Minor | Fig. 4d: the net decrease, and so D-02's direction, survives |
| D-02 | All Im traces fall at 10 T | yes (no reference, sweep differences) | none | — |
| D-05 | STM shows a field-induced edge gap | yes | none | — |
| D-06 | The curve's zero need not be the substrate | yes: it is the floor for any resistivity on Fig. 2b | none | — |
| E-03 | Fewer steps give less signal | yes | none | — |
| E-04 | The bulk rise is reported and explained | yes | none (headline claim needing narrower wording stays Major) | — |
| E-06 | Offered as additional support; single steps are too weak to see | partly | Major → Minor | p. 7, "Additional support for the SS-QSH picture": E-05's narrower form rests on the peak traces |
| E-07 | The fit reproduces the profile | yes (no competing model) | none | — |
| E-08 | Both later values are still far below the bulk | no | Major → Minor; verdict kept | p. 7 and Figs 3f, 4f: corrected values stay in the highly conductive band |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Response-curve comparison assumed no offset and said no gain and offset could work | Restated as conditional; top-face data can be fitted with free gain and offset | group_C, group_D, synthesis, 05_methods | C-05, D-03 | yes, both Unsupported |
| 2 | B-08 read as contradicted; the smooth rise above substrate was understated | Restated | group_B, synthesis (I-6 removed) | B-08 | yes |
| 3 | E-05 rated Critical although a narrower form stands | Lowered | group_E, synthesis | E-05 | yes |
| 4 | Severities of D-01, E-06, E-08 above the rubric's test | Lowered to Minor | group_D, group_E, synthesis | D-01, E-06, E-08 | no |
| 5 | (102) presented as possibly matching both facets | One side at most | group_B, group_E, synthesis | B-02, E-01 | no |
| 6 | Crystal resistivity lower bound | 4e-4 Ω·m | group_C, group_E, synthesis, ref_31 | C-05, E-08 | no |
| 7 | Summary stated step spacing without its assumption | Added "if the facets are monolayer steps" | synthesis | E-01 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-011 rests on the abstract only.
