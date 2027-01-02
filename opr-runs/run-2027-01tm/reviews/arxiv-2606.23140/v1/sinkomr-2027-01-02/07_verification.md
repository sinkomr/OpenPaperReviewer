# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source's result was error or could not open.

Valid: C-001 to C-010 (10 sources). Records were looked up with `verify_citations.py` (all match after adding the year to C-003). Supporting text was compared with downloaded copies for C-001 to C-009, and each quotation is verbatim apart from flattened superscripts (C-004, C-008). C-010 (abstract page) was added because the synthesis cites that record for the author list of the paper's ref. [44]. The quotation for C-008 was verbatim but covered only linear scaling; it was replaced by the side-jump sentence (quadratic), and the linear sentence is given in the note. The 0.605 prefactor in C-01 is standard theory, not taken from an opened source; the conclusion (a mismatch of more than tenfold) does not turn on it.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, D-03: rho(I ∥ c, B ∥ a), 2 K | 600, 785, 93 uOhm cm | 600, 785, 93 | digitized MR curves of Fig. 3c rerun, times 600 | yes |
| I-1, D-03: scaled AHE at 1.2 T | 0.5 / 2.7 / 15 | 0.45 / 2.4 / 13 | M/Ms reread from Fig. 6c as 0.6 (was 0.67); 0.75 x 0.6 x (499/93)^beta | roughly; replaced |
| D-03: two-resistivity scaling (added) | none | 3.7 | 0.45 x (499 x 33.9)/(93 x 22.3), rho_a from Fig. 3f as stand-in | added |
| C-01: 3D estimate at 0.4 T | about 90 S/m | 92 S/m | 0.605 x 1.233e-5 x 2.47e7 / 2 | yes |
| C-01: measured / estimate | about 20 | 14 to 29 | 1300 to 2700 S/m over 92 | replaced by 15 to 30 |
| C-02: 50 K and 100 K Delta-sigma from Fig. 3c | -1.3e-3, -2.7e-3 | -1.3e-3, -2.8e-3 | -MR/rho at 0.4 T | yes |
| C-03: alpha | 2e8 m^-1 | 2.0e8 m^-1; 7.4e4 with d | 8e3/(1.233e-5 x 3.30); x 3.7e-4 | value yes; the conclusion that 1e5 is not reproduced was wrong (correction 1) |
| C-04: argument of logarithm at 0.2 T; ratio | 4200; 0.83 | 4213; 0.834 | (1/3)(562 x 0.2)^2; ln 1054 / ln 4214 | yes |
| C-04: d l_e implied by fits | about 2e-14 m^2 | 2.1e-14 | ratio 0.55 gives argument - 1 about 13 | yes |
| A-04: M at 2 K, 7 T | 6.55, 6.80 | 6.53, 6.78 | Fig. 2c,d reread | yes |
| B-04, B-05 | 30.9 % at 0.47 T; 3.5 % at 1.5 T | same | script rerun | yes |
| D-07 | 87 % | 87 % | (11.9 - 1.5)/11.9 | yes |
| D-02 | 23 and 247 cm^2/Vs | 23, 247 | R0/rho | yes |
| C-06 | 434, 158 nm | 434, 158 | Eq. 3 | yes |
| E-01, E-02 | 12.4; 5.8 | 12.4; 5.8 | 600/48.5; 430/74 | yes |

## 3. Quotations

All 42 claim texts were matched against the paper's text: 29 exact, 8 as words only, 5 not found by the script (A-03, D-06, D-07, D-10, E-06). Those five were checked by hand and are verbatim apart from symbol and line-break extraction. The passages quoted in the C-04 and D-05 reasoning were also checked.

## 4. Consistency

`claims.json` was built from the registry and blocks with `build_claims.py --write`. The synthesis table was updated for B-03, C-05 and D-09. Before this phase B-03 was rated Major although its block said no main conclusion depends on it, and it appeared under neither list of problems.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 (Critical) | Cusps are seen in all geometries at 2 K, and WAL is reported in many 3D semimetals | yes | none; temperature non-monotonicity added | — |
| C-03 (Critical) | alpha is a sheet-conductance value (d = 0.37 mm), so 1e5 counts channels; 2D fits of bulk crystals are common in the cited literature | partly | answered with evidence: conversion accepted, channel count still about 100 times too large | — |
| C-04 (Critical) | Fits follow the points; l_e is only an effective parameter | yes | none | — |
| D-03 (Critical) | rho_yx does not follow M (Sec. III D), and no M-proportional term of one sign gives the negative extremum | partly | answered: the argument assumes constant Rs; the extremum survives scaling but is not thereby topological; the hump does not survive all scalings | — |
| D-05 (Critical) | Multi-Q texture may arise in field (Sec. III D); a conical structure gave a large THE in EuCuAs | partly | answered in the block and I-2: no second wave vector; a transverse cone is also one-dimensional | — |
| F-01 (Critical) | DFT favours a helix and a neighbouring compound is helical; the DFT statement is a narrower form that stands | yes | none: a calculated ground state is not a determination that the material is helical; E-05 carries the calculation separately | — |
| B-03 (Major) | A detail of the MR signs on which nothing rests | yes | severity lowered to Minor | Sec. V draws no conclusion from the high-temperature signs, so all conclusions stand once the sentence is corrected |
| C-02 (Major) | Fig. 4a may be from a separate run | yes | none: the paper does not say so, and the fit parameters rest on it | — |
| C-05 (Major) | d is stated (p. 6) and alpha is defined as a number of channels (Sec. III C) | no | verdict raised to Partially Supported, severity lowered to Minor | p. 5 (Eq. 2 and text) with d ~ 0.37 mm on p. 6 give 7e4; the WAL conclusion is judged under C-01 and C-03, so nothing further changes |
| C-06 (Major) | The l_phi fit is self-consistent | yes | none: its inputs are in question and it is a reported result of Sec. III C | — |
| D-06 (Major) | Both features are visible in raw data | yes | none | — |
| D-08 (Major) | Worded as "can" and "could" | yes | none: Sec. V drops the hedge | — |
| D-09 (Major) | An aside alongside a hedged multi-Q suggestion | partly | severity lowered to Minor | Sec. V does not use the double-Q reading and Sec. III D offers multi-Q as a "strong possibility"; conclusions stand without the sentence |
| E-02 (Major) | Fig. 8d shows quasi-cylindrical sheets | yes | none | — |
| F-02 (Major) | The compound is still a candidate platform | yes | none | — |
| F-03 (Major) | Restates C-01 with an inference of spin-orbit coupling | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | alpha said to have no usable units and not to be reproduced; multiplying by the stated thickness gives it | Blocks and I-4 rewritten | group_C, 05_methods, 06_synthesis | C-03, C-05 | C-05: Unsupported to Partially Supported, Major to Minor; C-03 no |
| 2 | Scaled-AHE values used M/Ms = 0.67 and rho_c^2 only | Recomputed; two-resistivity case and the surviving negative extremum added | group_D, 06_synthesis | D-03 | no |
| 3 | D-05 did not answer the multi-Q passage or the one-dimensional character of a transverse cone | Added | group_D, 06_synthesis | D-05 | no |
| 4 | B-03 severity did not meet the rubric's Major test | Lowered; listed in Sec. 4 | group_B, 06_synthesis | B-03 | severity only |
| 5 | D-09 severity did not meet the Major test | Lowered; moved to Sec. 4 | group_D, 06_synthesis | D-09 | severity only |
| 6 | C-008 quotation covered only linear scaling; C-003 lacked a year; ref. [44] record not tabled | Fixed; C-010 added | citations.json, 06_synthesis | D-03 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Several sources were read as arXiv versions (see `citations.json`), and the correction listed for C-006 was not read.
