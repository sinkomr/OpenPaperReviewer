# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Zhou et al. 2012 (the paper's ref. 27) | abstract | could not open (article) | — | kept unverified; used only for what the abstract says; A-03 stays Cannot Evaluate |

Valid: C-002, C-003, C-004, C-005, C-006, C-007, C-008 (7 sources). Records looked up with `verify_citations.py`. Recorded quotations of C-002 and C-006 match the downloaded text mechanically; C-003 and C-004 were checked by eye (the text is split by page numbers or columns); C-005, C-007, C-008 and C-001 against OpenAlex abstracts. The paper's refs. 30, 37, 38, 54 and 55 are mentioned as not opened and support no statement of the review.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04 antisite contrast | about 7% | 7.3% | (6.02 - 3.38)/(6 x 6.02); 2 nm / 0.308 nm = 6.5 atoms | yes |
| D-04 Fig. 3f peaks | one reversed dumbbell, 0.055/0.075 | three reversed: 0.054/0.075, 0.025/0.101, 0.032/0.079 | red trace located by pixel colour, scaled on the 0 and 0.1 ticks | no, corrected |
| E-07 stress | 0.7 GPa, 0.1%, 13 GPa | 0.68 GPa, 0.10%, 13.5 GPa | 4 x 68 x 0.0025; 0.68/(3 x 225); 225 x 0.06 | yes; 1.1% hoop case added (3.0 GPa, 0.44%) |
| E-06, E-07 re-measurement | -3.5 to +8%; -7 to +1% | about -1 to +3%; -4 to +2% | {111} length ratio SiC/Si x 0.3135/0.2517 - 1, centroids, 9 settings | not reproduced (settings of the first measurement not recorded); replaced |
| E-03 direction angles | 22-25 deg | 23-27 deg | spot vectors from centre; Si spots about 8-10 px from SiC rectangle edges | range corrected |
| E-04 Fig. 3b lines | 45 deg; 0.29/0.23 nm; 1.24; 5% | 45 deg; 0.27/0.23 nm; 1.17; 6% | line fits on pixels, scale bar 221 px; d/sin(56, 78 deg) = 0.302, 0.320 nm | spacings corrected |
| F-07, F-03 Fig. 5f values | -0.46, -0.31, +0.15% | same | marker positions | yes |
| F-07 off-centre slice | sphere does not explain +0.15% as to sign | sign can be positive; size about 0.01% | A(z^2 - 2 rho^2)/R^5, A fixed by -0.46% at rho = 2.17 nm, z = 3.5-4 nm | reason corrected |
| F-08 refit | 12 points; n = 2.30; 3.8/3.4/0.8; 1.8-3.0 | 11 points; 2.2; 3.7/3.3/0.8; 1.5-2.7 | least squares on A r^-n + c; 400 noise draws of 0.05% | corrected |
| F-04 radial range | ends near 5.9 nm, 3.7 nm from surface | 5.7 nm, 3.5 nm | axis ticks | corrected |
| B-01 depth of field | about 3 nm | 3.15 nm | 1.97 pm / 0.025^2 | yes |
| C-05 electrons per position | 1.25e5 | 1.25e5 | 20 pA x 1 ms / e | yes |
| C-01 volume | 3538 nm^3 | 3538 | 13.3^2 x 20 | yes |

## 3. Quotations

All 40 claim texts were compared mechanically: 36 exact, 2 as words only (B-02, C-04: symbols and figure references), 2 not found (C-03, F-08: broken by a figure page and a line-end hyphen). The four were checked by eye and are verbatim. Quotations inside blocks of Critical and Major findings were checked against the paper's text.

## 4. Consistency

No difference between scrutiny blocks, the synthesis table and `claims.json` before the changes below; after them `claims.json` was rebuilt from the registry and blocks. The synthesis headline table already said "not established" for D-04 while the block said Partially Supported.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-04 | Two arrows, a weak site and a disordered core make point defects likely | no: the neighbouring reversals were missed | verdict Partially Supported to Unsupported; severity Major to Critical (headline claim; observed irregularity is not a narrower identification) | — |
| D-01 | The control is in Fig. S5 and Note 2 | yes, in block (not supplied; would not test defects) | none | — |
| D-06 | "Varying sizes" can mean drawn size of the rings | no | wording answered; verdict and severity kept (polarity still not quantified) | — |
| E-01 | Single crystalline means one orientation | partly | answered with evidence (p. 11 calls fault-separated parts subdomains); kept, Contradicted, Medium | — |
| E-06 | Signs agree with the spots; conclusion quotes no value | partly | signs acknowledged; Major kept (conclusion's strain accommodation needs values with errors) | — |
| E-07 | Different particle in the stress balance; non-stoichiometry | partly | both stated in block; kept | — |
| E-08 | p. 11 says a single reconstruction cannot establish causality | no | answered: the conclusion, p. 15, drops the caveat; kept Major | — |
| F-03 | p. 13 says experiment is noisier and global trends are more robust | yes (no uncertainty; near noise floor) | none | — |
| F-07 | Off-centre slice may show positive strain | no | corrected reason (about 0.01%, not +0.15%); kept | — |
| G-01 | Depth separation and faults alone justify the sentence | yes: narrower form stated | none | — |

E-03 is Minor, but was rechecked: the claim says "collinear", not parallel, and Fig. 3d draws the two Si spots on the lines joining SiC spots (p. 9, Fig. 3d). Partially Supported to Supported.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 3f read as having one reversed dumbbell | three reversed; rewritten; I-1 moved to Critical; summary and sections 8, 9 updated | group_D, synthesis | D-04 | yes, and severity |
| 2 | "Collinear" judged as parallel or through the origin | Supported; figure fig3d_reflection_directions.png and its paragraph removed (no longer a finding) | group_E, synthesis, figures/ | E-03 | yes |
| 3 | Re-measured strain ranges not reproducible | replaced by logged values | group_E, synthesis | E-06, E-07 | no |
| 4 | Fig. 3b spacings and ratio | corrected | group_E, synthesis | E-04 | no |
| 5 | Refit point count and exponents; plot range | corrected | group_F, synthesis | F-08, F-04 | no |
| 6 | Reason about the 6 nm slice | corrected | group_F | F-07 | no |
| 7 | "Zone axis not stated" ignored Fig. 4a axes | qualified | methods, synthesis | — | no |
| 8 | Ring sizes wording; E-01 and E-08 replies; 1.1% stress case | added | group_D, group_E, synthesis | D-06, E-01, E-07, E-08 | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-001 (ref. 27): only whether it supports the paper's SiC Si L2,3 assignment (A-03, Cannot Evaluate). The elastic moduli and lattice constants in the E-04 and E-07 calculations are recalled textbook values, as the synthesis states.
