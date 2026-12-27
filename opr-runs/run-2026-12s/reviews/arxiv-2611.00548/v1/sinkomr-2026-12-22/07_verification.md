# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List of errors found in the review's use of sources; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-014 | Forrester et al. 2024 (ref. 28) | full_text (preprint) | error | unsupported | the statement "as high as 100 K, not above" came from the published abstract only; the preprint body says values above 100 K. E-01 and E-02 redone |
| C-009 | Chen et al. 2019 (ref. 31) | full_text | error | unsupported | the review said ref. 31 does not support its use; its calculation does report MnSb2Te4 as trivial (p.4 use). Report, quotation and section 6 corrected |
| C-016 | Tamanna et al. 2024 (ref. 27) | full_text | error | other | recorded quotation did not bear on Fermi arcs; replaced with one that does |

Valid: C-001 to C-008, C-010 to C-013, C-015 (13 sources). The record lookup matched 14 DOIs; C-006 returned HTTP 429 and was confirmed through OpenAlex (author, year, title, abstract); C-012 has no DOI and its values were re-read with xraydb. Quotations for C-001 to C-005 and C-009 to C-011 were matched mechanically against the full text; those for C-006 to C-008, C-013 and C-015 against the OpenAlex abstracts.

The published version of ref. 28 was not reached beyond its abstract (publisher refused the request; the repository copy is on a host this session does not allow).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-06, offset in Fig. 7 | about 50 meV | 50 meV | 57 px / 1135 px per eV (0.2 eV ticks 227 px apart) | yes |
| C-07, apex of dotted lines | about 70 meV above EF | about 75 meV | (330 − 243 px) / 1135 = 0.077 eV | adjusted |
| D-03, net EDC shift | 40 to 60 meV | 25 meV (highest points), 40 to 55 meV (parabola fits) | colour-separated curves of Fig. 9g, 1740 px per eV, windows ±0.08 to ±0.16 eV | adjusted |
| D-04, step 18 to 25 K | 0 to 5 meV fitted, 15 raw | 3 to 5 fitted, 10 raw | 18 K −0.544/−0.550, 25 K −0.547/−0.550; raw −0.545/−0.555 | adjusted |
| D-04, Fig. 9h values | 71, 47, 42, 23, 12, 0 meV | same | read from Fig. 9h | yes |
| C-04, x = 0.65 below trend | about threefold | about twofold | dashed line at x = 0.65 about 4.4×10²⁰ / 2.09×10²⁰ = 2.1 | corrected |
| A-04, A-05, core levels | Sb 4d 32–33, Te 4d 40–42, Mn 3p 47, Te 4p 103 eV | same | xraydb; observed 37/38.3 minus 32.1/33.3 gives a common offset near 5 eV | yes |

## 3. Quotations

All 42 claim texts were matched against the paper text: 35 exactly, 4 as words only (B-02, C-06, D-04, E-01: superscripts and symbols) and 3 not found (B-01, split by a figure caption; D-08 and E-09, hyphenated across lines). The three were read by hand and are verbatim.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks; the claim check reports no problem. The synthesis appendix was updated for E-01, E-02, E-03 and C-05.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-10 (Critical) | the wording is hedged and resembles ref. 16 | partly | answered with evidence in the block; kept | — |
| C-07 (Critical) | only an "onset" is claimed; ref. 16 also extrapolates | partly | answered (enlarged Fig. 7b: no branches fix the lines); kept | — |
| B-03 (Major) | a closed contour shows disorder is not washing out arcs | partly | answered; kept | — |
| B-08 (Major) | red-arrow features do not move with photon energy, as in ref. 16 | yes | kept | — |
| C-06 (Major) | lower Hall density implies higher EF, "as expected" | partly | answered; Fig. 7 features also do not appear deeper in b; kept | — |
| D-04 (Major) | values come from unrendered spectra | partly | answered; numbers adjusted; kept | — |
| D-05 (Major) | the film's own loops and Rxy arrows show two transitions | yes | kept | — |
| D-07 (Major) | the sentence says "possible" | yes (the data show no splitting at all) | kept | — |
| E-09 (Major) | surface-like and bulk-like features are seen | yes (the narrower form stands; the topology half is judged under E-10, so the claim was not split) | kept | — |
| E-01 (Major) | the sentence is about the material system, from earlier work; the paper says which film reaches what | no | verdict lowered to Supported | p.4 (window x = 0.7–0.85, refs. 28–30) and p.13 (this film to 70 K, "as high as 100K ... in other samples"), with ref. 28 preprint reporting above 100 K. No conclusion of the paper depends on the ARPES films reaching 100 K |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-01 rated Partially Supported, Major | Supported; issue I-5 removed; kept as a minor point | group_E, synthesis, ref_28, citations | E-01 | yes: Partially Supported/Major to Supported |
| 2 | E-02 said the source gives only "as high as 100 K" | Supported | same | E-02 | yes: Partially Supported/Minor to Supported |
| 3 | E-03 rated Contradicted, though ref. 23 itself records that a trivial state had been believed and ref. 31 reports one | only the attribution to ref. 23 and the wording fail | group_E, synthesis | E-03 | yes: Contradicted to Partially Supported |
| 4 | C-05 rated Contradicted for a shift that ref. 19 does report | misattribution and overstatement; narrower statement holds | group_C, synthesis | C-05 | yes: Contradicted to Partially Supported |
| 5 | ref. 31 reported as not supporting its use | supports in part | ref_31, synthesis, citations | E-04 | no |
| 6 | numbers in section 2 | adjusted | group_C, group_D, synthesis | C-04, C-07, D-03, D-04 | no |
| 7 | quotation for ref. 27 off the point | replaced | citations | E-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Refs. 13, 21, 23 and the mean-free-path compilation were confirmed from abstracts only; the published body of ref. 28 was not read.
