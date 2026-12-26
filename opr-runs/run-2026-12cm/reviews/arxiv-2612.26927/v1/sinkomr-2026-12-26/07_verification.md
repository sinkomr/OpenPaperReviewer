# Verification log

Done in a fresh context: yes
Web access: yes (publisher hosts blocked; not worked around)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Mateika & Laurien 1981 | metadata | could not open | — | stays unverified; A-02 rests on C-005 and C-006 |
| C-008 | Kimura et al. 1990 | metadata | could not open | — | stays unverified; A-03 rests on C-002 and C-003 |

Valid: C-001 to C-006, C-009 to C-012 (10 sources).

Record lookup (`verify_citations.py`): 11 matches, 1 mismatch (C-001, the reference text gave no year; year 2024 added). Abstracts of C-002 to C-005, C-009 and C-012 were fetched again from OpenAlex and contain the recorded quotations. The quotations of C-001, C-006, C-010 and C-011 were matched in the downloaded preprints.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-09, E-01, I-1 | even-l diffuse weight zero for antipolar states at h−k = 3n | 0.0 at (2,−1,14) | at even l the Ga2 and Ga4 structure factors are the same for every antipolar state (Eqs. 2, 3; Table A1); script | yes |
| D-09 | uniform even l needs polar Ga2 states | none of the subsets without them is nonzero at 3n | all subsets of the 16 Ga2/Ga4 states | yes |
| E-04 | 11 Å, not 13 Å | 11.2 Å | 1 r.l.u. along K = 2π/(a√3/2); 5.80×0.866/0.45 (a assumed; 13/2.2 = 5.9 Å gives 11.4 Å) | yes |
| E-03 | 3.6 Å, 0.6a | 3.55 Å, 0.61a | 5.02/(π×0.45) | yes |
| C-04 | 4.45 (12k Ga), 3.56 (6h O), 3.96 (12k O) | 4.45, 3.51, 4.04 | pattern search over ±1 c displacements | 6h and 12k O differed slightly; corrected |
| C-04, I-2 | 12k + Ga2 ratio 2.8 at Δz = 0.012; 1.6 at 0.004 | 1.24; 1.59 | same state set as described, l = 14 ratio in 0.8–1.25; maximum over all patterns at 0.012 is 2.27 | **no** for 2.8; corrected |
| D-03 | 2.56; 0.34–2.17; 2.48 | 2.56; 0.34–2.17; 2.48 | script and permutations of the coupling | yes |
| D-08 | 1.04 … 7.7; 0.41; 1.8–3.0 | same | script; z = 0.185, 0.19, 0.195 | yes |
| D-06 | 1.85, 3.36, 3.39, 3.51 Å | 1.85, 3.36, 3.39, 3.51 Å | minimum distances from C-001 coordinates, c = 23.07 Å, a = 5.80 Å | yes |
| E-05 | 0.34, 0.51, 0.68, 0.83, 0.94 | same | sin²(2πl×0.0141) | yes |
| B-05 | 0.099 % | 0.0986 % | (13.95761−13.94385)/13.95761 | yes |

Figures looked at again (pages 3, 10, 19, 20 rendered): Fig. 2c has a weak halo at K = −1 (L = 14); Fig. 4c has halos at K = −1 and 2; Fig. S1 at L = 14 shows Sr and Ga3 dipping at K = −4, −1, 2 where Ga4 and O2 have halos.

## 3. Quotations

All 39 claim texts match `paper_raw.txt` exactly (`build_claims.py --paper`). Quoted strings in the synthesis and scrutiny files were matched mechanically; the four not found are the review's own wording, not quotations of the paper.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks: 39 claims, no problems or warnings. Appendix A and the synthesis issue headings were updated to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-09 (Critical) | "Cancel the net polarity" refers to the 2d/4f displacements (p. 2, p. 8), and antipolar 4f changes do give the odd-l contrast | partly | answered in I-1; kept. The claim is about the unit cell; the model offered as agreeing must contain polar Ga2 cells, and no quantitative comparison exists. The 4f statement is credited separately (C-08, D-10) and is not a narrower form of a cell-level claim | — |
| E-01 (Critical) | Mg/Zr disorder or other modes supply the even-l halos, so cells may still be non-polar | yes (block, I-1) | verdict and severity kept; confidence High → Medium, since that route would make the claim unshown, not disproved. No narrower form about the cell's dipole follows | — |
| C-04 (Major) | The paper says only "unlikely"; with Ga2 present, 6h/12k may still fail | partly | answered with evidence (block now states the hedge and the 1.2–1.6 result); kept | — |
| C-05 (Major) | 6h/12k are implausible on chemical grounds | yes | none | — |
| C-06 (was Major) | The sentence is conditioned on the odd-l data, and Ga2 is always added | no | severity lowered to Minor | p. 7, "Because the data for odd l show…", and p. 9; with the caveat "at odd l" the conclusion stands |
| C-07 (Major) | The statement concerns the 2d orbit at odd l | yes | none; the Conclusions extend it to the whole cell | — |
| C-10 (Major) | Offered only as further corroboration | partly | none; it is one of two supports given for non-polar cells | — |
| D-05 (Major) | Fig. S1 shows Sr and Ga3 losing the h−k = 3n halos that the data have | no | verdict Unsupported → Partially Supported; severity kept (Ga4 over O2 not shown, and state-dependent) | p. 10 and Fig. S1: Ga4 and O2 are preferred over Sr and Ga3 as run |
| D-06 (was Major) | Closest among the candidate Ga sites in 2d/4f; Sr is set aside by the L = 14 comparison | no | verdict Unsupported → Partially Supported; severity lowered to Minor | p. 10, Fig. S1, Appendix B coordinates: the narrower form serves the paper's argument |
| D-07 (Major) | The claim is hedged and the paper says the atom is not unambiguous (p. 10); proximity and Fig. S1 favour Ga4 | partly | text revised to credit both reasons; verdict and severity kept (headline claim; ranking depends on unstated states, no measure) | — |
| D-08 (was Major) | It is a simulation parameter; identification is stated as ambiguous; no conclusion uses the number | no | severity lowered to Minor; confidence High → Medium | p. 10 ("In our simulations…"; "cannot unambiguously determine"); Conclusions quote no amplitude |
| E-02 (Major) | The centrosymmetric average and equal numbers of both polar states give no net bias | yes (narrower form stated) | none: the paper's stated ground (no dipole per cell) fails and local polar regions are not examined | — |
| E-03 (Major) | The definition is given (inverse width, p. 10) | partly | wording revised; kept, since the abstract omits it and conventions differ by about three | — |
| E-04 (was Major) | A 15 % metric slip with the recipe stated | no | severity lowered to Minor | p. 10 gives the recipe; short-range correlation over about two cells stands |
| E-05 (Major) | Displacive contrast rises with l, chemical falls (p. 12) | partly | answered with evidence (Ga2 outweighs Ga4 about 14–21 times in the paper's own model); kept | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | 12k + Ga2 ratio of 2.8 could not be reproduced | 1.2 (Δz = 0.012), 1.6 (0.004); code added | group_C, 05_methods, 06_synthesis | C-04 | no |
| 2 | 6h O 3.56 and 12k O 3.96 | 3.5 and 4.0 | group_C, 06_synthesis | C-04 | no |
| 3 | "Which is closest to Fig. 2c cannot be judged" overlooked the dips in Fig. S1 | block rewritten | group_D, 06_synthesis | D-05, D-07 | D-05 yes |
| 4 | Script comment said a = 5.80 Å came from the paper | marked as assumed | 05_methods | E-04 | no |
| 5 | Defence-pass changes (section 5) | verdicts, severities, confidences, issue list (old I-4 moved to Minor; old I-5 now I-4) | group_C, D, E, 06_synthesis, claims.json | C-06, D-06, D-08, E-01, E-04 | D-06 yes |
| 6 | C-001 lacked a year; `used_for` incomplete | added | citations.json | D-03, D-07 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 ([9]) and C-008 ([17]), record only. Only the statements that they could not be read, and the title-based remark on [9] (Czochralski growth), use them; no Critical or Major finding does.
