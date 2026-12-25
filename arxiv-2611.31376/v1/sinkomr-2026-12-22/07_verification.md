# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none | — | — | — | — |

Valid: C-001 to C-011 (11 sources). The quotations of C-001 to C-010 were matched mechanically against the downloaded texts (preprint or open copies); the statements attached to C-001, C-002, C-003, C-005, C-007, C-009 and C-010 were also searched and read there. Records matched by identifier lookup for C-001 to C-010 (C-008 on a second attempt after a rate limit). C-011 (the correction to the paper's reference [10], stated in the review without an entry) was added, looked up and opened: it concerns author affiliations only.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03, I-1, Topic 5: D/eps0 in SET device at the four 5.5 T transitions | -17 to -65 mV/nm | +8, -17, -31, -65 mV/nm | -e n/(2 eps0) = -90.5 mV/nm per 10^12 cm^-2; n = -0.09, 0.19, 0.34, 0.72 (Fig. 2g) | no; corrected |
| C-06: filling factors of the transitions | -0.7, 1.4, 2.6, 5.4 | same | nu = n h/(e B); h/eB inverse = 0.133 x 10^12 cm^-2 at 5.5 T | yes |
| D-03: nu of the largest Fig. 3a steps | about 0.7-1.1 | 0.73 at n = 0.13, 7.35 T | nu = n h/(e B) | yes |
| B-04: mu span from Fig. 1b | about 90-100 meV; Fig. 1f about 225 meV | 96 meV | 6 x 10^12 cm^-2 x 1.6 x 10^-11 mV cm^2 | yes (rough, extrapolated) |
| A-07: gamma4 against [19] | factor of two | 2.0 | 0.08 / 0.04 | yes |
| C-05: G_U at J = 0 | U nu^2 | same | sum over all i,j of nu_i nu_j = (sum nu_i)^2; symbol checked on the rendered p. 8 | yes |

## 3. Quotations

All 45 claim texts were matched against the paper's text by `build_claims.py`: 40 matched exactly. A-01, A-05, B-01, C-05 and C-11 were not matched (hyphenation and symbols); each was found by hand in the layout text. No mislocation was found among those checked.

## 4. Consistency

No claim differed between its scrutiny block, the synthesis table and `claims.json` before the changes below; `claims.json` was built from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 | The parameter set is listed and the bands are plotted | no | severity lowered Major to Minor: a missing uncertainty | p. 7 Methods (parameters), Figs. 1a, S1c; the sub-band identification used later rests on the three-block decomposition (p. 1) and level slopes, so conclusions stand with a caveat. Verdict unchanged |
| B-05 | Slopes in Fig. 1f separate B from b levels | yes, partly | none | — |
| C-03 | Fig. 2b,d reproduce redistribution | yes, I-3 | none (headline claim, narrowed) | — |
| C-04 | Only "salient features" of a phenomenological model are claimed, and the ridges are visible | partly | severity lowered Major to Minor | p. 4 and Fig. 2b: the staircase geometry is shown; a replot settles sign and depth; the mechanism concern is carried by C-03 |
| C-05 | A typographical error: the figures were evidently not computed with that sum | yes, in the block | severity lowered Major to Minor | p. 4 ("on-site Coulomb interaction U", following [26-28]) and Fig. 2d, which shows redistribution the printed sum cannot give; a correction leaves the conclusions as written. Verdict unchanged |
| D-03 | Both maps show diagonal features in the same window | yes, I-1 | none | — |
| D-04 | Sharp steps cannot come from sweep lag | yes | none | — |
| D-07 | Converting the ridges to (n, B) shows the agreement | yes, after a rough conversion was added | answered with evidence | — |
| D-08 | The assignment is offered as an interpretation of Fig. 3c | no | severity lowered Major to Minor | p. 4 ("we interpret the ∆Rxy pattern"); the abstract and discussion (p. 5) claim D tunability, read from Figs. 3b, 3e, not the flavour labels |
| E-04 | The two maps differ visibly in sign and extent | yes | none (headline claim, narrowed) | — |
| E-05 | The D = 0 order from compressibility is the starting point | yes | none | — |
| F-01 | One clear demonstration suffices to show a resource | yes | none | — |
| F-02 | The SET level scheme guides the transport reading | yes | none | — |
| F-04 | The "single band" clause is about graphene (and moire), not GaAs: "In the latter two ... that single band" | no | verdict Contradicted to Partially Supported; severity Major to Minor | p. 1, sentence following the claim; the omission of [2] as precedent is a correction to background, and its effect on priority is kept under F-01 |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D/eps0 range at the four transitions omitted the first (positive) one | +8 to -65 mV/nm | group_D, 05_methods, 06_synthesis | D-03, D-07, F-02 | no |
| 2 | F-04 rested on one reading of the sentence | verdict and severity changed; ref_2 and framing text revised | group_F, ref_2, 06_synthesis, citations | F-04, F-01 | yes |
| 3 | Severities above the rubric's test | A-05, C-04, C-05, D-08 to Minor; issues list renumbered (old I-4 and I-5 moved to minor points) | group_A, group_C, group_D, 06_synthesis | A-05, C-04, C-05, D-08 | no |
| 4 | "No Dirac-point energy is stated anywhere" and "negativity is not shown" were too strong | reworded (band plots show offsets; negative values would be clipped) | group_A, group_C | A-05, C-04 | no |
| 5 | dmu/dn prefactor remark was unconditional | made conditional on G being per flux quantum | group_C, 06_synthesis | C-05 | no |
| 6 | Reference [10] correction stated without being opened | opened; added as C-011 | 01, 06_synthesis, citations | references | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. The paper's background references that the review neither cites as support nor relies on were not read.
