# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error and none could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). All seven records match (C-004, C-006 and C-007 on a second lookup). All seven recorded quotations are in the downloaded texts. The statements attached to C-001, C-002 and C-003, which bear on Major findings, were re-read in the sources (C-001 Fig. 3b and C-002 Fig. 4 also by eye). C-007 stays at access "abstract". The paper's ref. [41] was not read and no statement rests on it. Versions read are the arXiv ones.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01, B-03 | Mc 0.102, 0.112, 0.117, 0.119 µB/Cu at 14, 16, 18, 19 T | 0.1025, 0.112, 0.1175, 0.120 | pixels of the red and cyan curve in a 300 dpi render | yes |
| B-03 | rise of about 15% (14–18 T), 5% (16–18 T) | 14.6%, 5.0% | 0.1175/0.1025; 0.1175/0.1119 | yes |
| C-03 | κ(14)/κ(0) at 0.81 K: 0.954 (Fig. 1b), 0.900 (Fig. 2) | 0.954; 0.900 | vector points; Fig. 2 value minus 0.05 offset, by eye and script | yes |
| C-05, A-05 | Fig. 2 κ(18)/κ(14) 1.000, 1.031, 1.019, 0.984 | same | vector points minus offsets | yes |
| C-06, C-07 | Fig. 3a 18 T values; Fig. 3b crossings 0.58 and 1.9 K, peak 1.043 near 0.86 K | same | vector points; Fig. 3b temperature axis re-read from the figure (about 21.9 pt/K). The work script f3.py uses 23.47 pt/K; the review's temperatures carry the correct scale | yes |
| C-06 | ΔT error √2 × 0.25% / 3% ≈ 10% | 11.8% | 1.414 × 0.25 / 3 | changed to ≈ 12% |
| D-01 | κd/K0 ≈ 34; tan θH 6e-4 gives 0.02 | 33.6; 0.020 | 0.053 × 6.0e-10 / 9.46e-13 | yes |
| D-02 | 33 of 38 positive, mean +0.017 (18 T, below 4 K) | same | vector points | yes |
| A-06 | 0.19%; κ(manganin) ≈ 0.08 W/K/m | 0.19%; 0.080 | 14/7200; 14e-9 / 1.75e-7 | yes |
| E-03 | about 8 K for half of 11 T | 7.8 K | 2.1 × 0.672 K/T × 5.5 T | yes |
| E-05 | exp(−Δ/T) about 0.002 at 1 K | 0.0025 (6 K) to 0.0037 (5.6 K) | gap at 18 T = 4 T × 1.41 K/T | changed to 0.002–0.004 |

## 3. Quotations

All 34 claim texts were matched against the paper's text: 33 exactly. C-03 is not matched because a figure and a page break split the sentence; checked by hand, verbatim (pp. 3–4). The short quotations in B-03, C-04 and E-06 ("remains essentially fixed", "nearly linearly", "additional") are in the paper. Page numbers of the Major claims were checked page by page.

## 4. Consistency

No difference between the scrutiny blocks and the synthesis table before correction. After correction, `claims.json` was rebuilt from the registry and the blocks, and the synthesis table was updated to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 (Major) | Sweep types agree on κ(18)/κ(14); the near-1 K rise is in all data sets | partly | severity lowered to Minor | p. 4 and Fig. 3b; Fig. 2 against Fig. 3 at 1 K. The rise (3–4%) exceeds the 1–1.5% spread, so no conclusion changes on this sentence; size uncertainty stays under C-06 |
| B-01 | "Approximately"; finite slope is stated; dM/dH minimum near 19 T | yes | none: the conclusions go on to treat M as fixed | — |
| B-03 | M(H) is the same at 0.6 and 1.6 K, so the temperature evolution cannot come from M; finite slope stated on p. 3 | no | answered with evidence in B-03 | — |
| C-03 (Major) | Fig. 2 gives 10% and agrees with ref. [36]; Fig. 1b agrees with Fig. 3b on κ(18)/κ(14) and also shows suppression | no | severity lowered to Minor | Fig. 2 and pp. 3–4; Fig. 3b. The mismatch is in the size relative to zero field only; the suppression (C-04) and the 14–18 T ratio stand |
| C-06 | Field and temperature sweeps agree; the field sweeps are smooth; the Appendix states the unquantified term | yes | none: both sweep types share calibrations, and abstract and summary ignore the caveat | — |
| C-07 | p. 4: ratio below 1 under about 0.6 K, slope change about 0.7 K (Fig. 2); "∼" | no | answered with evidence; confidence High → Medium. Major kept under the headline rule | — |
| E-02 | A simple reduction of scattering against a gapless 14 T reference cannot give κ(18) < κ(14) | no: the review's own strongest reading restated the claim | verdict Partially Supported → Supported, severity removed | p. 4, the gap-opening paragraph. The objections raised (resonant scattering, moving crossover) are not "simple gap-induced reduction"; they bear on E-05 and E-06 |
| E-05 | The conclusion also rests on the sign reversal, which defines the scale together with the peak | no | verdict Unsupported → Partially Supported; Major kept (the scale comparison, also in the abstract, must be weakened) | p. 4, reversal argument and Fig. 3b: simple activation with a gapless reference does not give a ratio below 1 |
| E-06 | Worded as "suggests"; the reversal excludes a simple gap reduction | yes | none: crossover physics and the non-fixed M are not excluded | — |
| F-05 | p. 2 states other crystals are untested; "measured portion" | yes | none: abstract and summary say "establish" without that limit | — |
| F-06 | The Hall bound and the near-1 K rise are real constraints | partly: the block's own strongest reading gave a narrower form | verdict Unsupported → Partially Supported (rubric: a narrower form holds); Major kept | Fig. 4 and p. 5 (D-01, D-03); Fig. 2 (C-05) |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-02 rated above what the finding does | Major → Minor | group_A, synthesis, claims.json | A-02 | no |
| 2 | C-03 rated above what the finding does | Major → Minor; synthesis I-2 retitled and qualified | group_C, synthesis, claims.json | C-03 | no |
| 3 | E-02 objections did not address the claim as written | Supported, no severity | group_E, synthesis, methods, claims.json | E-02 | yes |
| 4 | E-05 ignored the reversal argument | Partially Supported | group_E, synthesis, claims.json | E-05 | yes |
| 5 | F-06 verdict contradicted its own narrower reading | Partially Supported | group_F, synthesis, claims.json | F-06 | yes |
| 6 | C-07 confidence too high; paper's reply not addressed | Medium; reply added | group_C, synthesis, claims.json | C-07 | no |
| 7 | B-03 did not answer the temperature-independence reply | Sentences added | group_B | B-03 | no |
| 8 | F-03 summary named torque studies, which no opened source supports | "torque" removed | group_F, claims.json | F-03 | no |
| 9 | C-02 summary said "about 13%"; the block gives 15% | "about 15%" | group_C, claims.json | C-02 | no |
| 10 | Two rounded estimates (C-06, E-05) | See section 2 | group_C, group_E | C-06, E-05 | no |
| 11 | F-05 cited C-03 as a qualification | Replaced by A-02 | group_F | F-05 | no |
| 12 | C-001 `used_for` missed C-02 and C-05 | Added | citations.json | C-02, C-05 | no |
| 13 | Verification line said partial although every relied-on source is confirmed | all | synthesis, run.json | — | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. The resonant-scattering reasoning in E-02 and E-05 is recalled physics, not a cited source, and is listed as such in the synthesis.
