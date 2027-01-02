# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error or unreachable.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001 to C-016 (16 sources). The record lookup matched all 16. Quotations were found in the saved texts (C-004 by reading the passage; a line break defeats the match) or, for C-007, C-011 and C-016, in the OpenAlex abstract fetched again. Published versions behind preprints were not opened, as the citation notes say. One use was incomplete: D-04 cited C-005 for "about 2" and left out that the same paper mentions g as large as 76; fixed (correction 3).

## 2. Numbers

Phase 7 digitized the 60 K curves again from the embedded Fig. 2 image with its own script (0 to 4.9 T).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-06, I-1: paper 4-parameter, 0.4-5 T | 109; 51 | 110; 51 | Eq. (1) with Fig. 3 values | yes |
| paper 5-parameter, 0.4-5 T | 69; 14 | 69; 13 | Eqs. (3), (4), plus sign, Fig. 4 values | yes |
| 3-carrier set 1; set 2, 0.4-5 T | 14; 17 and 24; 10 | 14; 18 and 23; 10 | Eq. (1) | yes |
| the same two sets, 0-5 T | not given | 41; 57 and 48; 56 | Eq. (1) | the sets miss rho_xx(0) (1.70 against 1.57 kOhm) and rho_xy/B(0) (0.55 against 0.75-0.8) |
| D-03, D-06: five-parameter refits | alpha 390 to 5200, mu1 5e3 to 2e4 | alpha 2200 to 7700, mu1 4900 to 9800 | the old spread mixed in solutions with the field dependence on the low-mobility carrier (alpha 350-560) | no |
| B-05: Fig. 3 high-field set against Fig. 2 green curve | 1.57 kOhm, 0.44 kOhm/T against 2.00, 0.24 | 1.57, 0.44 against 2.00, 0.24 | Eq. (1) and pixel reading | yes |
| B-05: (3.9e11, 2800), (5.8e12, 350) matches the green curve; ratio 7 | 2800; 7 | 2.00 to 2.34 kOhm, matches to about 30 Ohm; 19500/2800 = 7.0 | Eq. (1) | yes |
| D-03: g at 60 K | 200 (20 meV), 1200 (120 meV) | 200, 1200 | 0.58 x E_F / 5.79e-5 eV/T | yes, for gap = g muB B |
| C-01: Dirac energy of 4e12 cm^-2 | 280 meV | 284 meV; 190 meV for the five-parameter n2 | 4 eV A x sqrt(4 pi n) | yes, but only for the four-parameter fit |
| C-04: 4e10 cm^-2 | 30 meV | 28 meV | same | yes |
| B-06, E-01: peak mu1 (Figs. 3b, S6b) | 19.5e3 at 60 K; 17.8e3 at 50 K | same | read from the images | yes |
| B-08: 3.2 um against flake at 2 K | factors of 2 to 10 | 2.3 to about 7 | Figs. 3, S6 | no (upper end) |
| D-05, D-07, D-08 | 1600-5800; 6400 and 4800; factors 4.3 and 10 | same | Figs. 3a, 4c,d, S7 | yes |
| B-01 | 340 Ohm/T at 1 T | 338 | pixel reading | yes |

figures/refit_60K.png was compared with the old caption: it matched for 0.4-5 T. It has been redrawn over 0-4.9 T with the full-range three-carrier set, and the caption rewritten.

## 3. Quotations

Claim texts were matched mechanically by build_claims.py against the plain text of the paper: 39 exact, 1 as words only (E-07, superscripts), 1 not found (B-07, split by the page break and the Fig. 3 caption; checked by hand on pp.3-4). Both are verbatim. Passages quoted in the new defence notes ("could promote", "One could explain...", "firmly established") were read in the text of p.5.

## 4. Consistency

claims.json is rebuilt from the registry and the blocks; the synthesis table was edited to match. validate_review.py checks the three against each other.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | A three-liquid fit fails over the whole range; the drop is "firmly established" | partly; the refit left out 0-0.4 T | answered with evidence (full-range fit) | — |
| D-03 | Offered only as a suggestion (p.5 "One could explain...") | no | answered; stays Critical: p.4 asserts the attribution and no narrower form is established | — |
| E-01 | Called "effective"; a component of order 1e4 recurs in all fits | partly | answered with evidence; stays Critical | — (p.5 calls the values record-setting, dropping the p.3 caveat) |
| E-02 | Only "suggests", "could promote"; low-field cut below 35 K | no | answered; stays Critical: without a bulk-conducting sample no narrower form of the causal claim is established, and the fall in mobility is already present at 40 K | — |
| B-05 | Fig. 2 curves do show a factor of 7 | yes | none | — |
| B-06 | About 20,000 is reached near 60 K | yes | none; the stated trend is wrong below 50 K | — |
| B-08 | Peak mu1 agrees to 10% | no | answered; the sentence concerns the second group | — |
| B-09, C-01, C-04 | Features persist over thickness; quantum wells are surface-related | yes, estimate for C-01 qualified | numbers qualified | — |
| C-06 | Three carriers still misfit | partly | answered with evidence; Contradicted kept at Medium | — |
| D-02 | "Much better" than the 4-parameter fit is true | yes | evidence added; Partially Supported kept | — |
| D-04 | Large g values have been reported | no | verdict Contradicted to Unsupported | p.5 asserts without a number; reported values up to 76 (C-005) mean it is not contradicted |
| D-06 | Flattening is visible | partly | severity lowered, Major to Minor | Fig. S7c,d; only uncertainties are missing |
| D-09 | Conditional; fixed chemical potential differs | no | verdict Contradicted to Unsupported; Major to Minor | p.5 "Even within the model of Ref.49..." and "transport observation... is hindered"; no conclusion rests on it |
| E-03 | Says "probably" | no | severity lowered, Major to Minor | p.4 "probably"; not repeated in abstract or conclusion |
| E-04 | Called "an indirect conclusion" | yes | none | — |
| E-05 | 20,000 still exceeds 16,000 | no | severity lowered, Major to Minor | abstract "(∼ 20000 cm2/Vs)"; correcting the benchmark leaves the conclusion |
| E-08 | Asks only for re-examination | yes | none | — |
| A-03 (Minor, Contradicted) | Transport gap of 330 meV is near 320 | no | verdict to Partially Supported, High to Medium | p.1; source gives 330-350 meV |

E-11 rests on an abstract only, so its confidence went from High to Medium.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Three-carrier sets fitted over 0.4-5 T only; they fail at low field, although the claim is about the whole range | Full-range fit added, table and figure redone | group_C, group_D, synthesis, figures | C-06, D-01, D-02 | no |
| 2 | Five-parameter refit spread inflated by swapping which carrier is field-dependent | Replaced with constrained refits | group_D, synthesis | D-03, D-06 | D-06 severity |
| 3 | g values up to 76 in C-005 omitted | Added | group_D, synthesis, citations | D-03, D-04 | D-04 yes |
| 4 | D-09 marked Contradicted although conditional | Unsupported | group_D, ref_49, synthesis | D-09 | yes |
| 5 | Dirac-energy estimate did not say it holds only for the four-parameter n2 | Qualified | group_C, synthesis | C-01 | no |
| 6 | "2 to 10" between crystal and flake | "about 2 to 7" | group_B, synthesis | B-08, B-09 | no |
| 7 | Severity changes from the defence pass | See section 5; main problems regrouped (4 Critical, 4 Major); the unshown-precision issue moved to minor points | group_E, synthesis | E-03, E-05 | severity only |
| 8 | A-03 too strong | Partially Supported | group_A, ref_25, synthesis | A-03 | yes |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none of the cited sources. Not checked: published versions behind preprints; the journal version of the reviewed paper; anything below the precision of plot digitization (no raw data); refits at temperatures other than 60 K.
