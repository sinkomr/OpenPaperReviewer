# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Lu et al. 2014 | full_text | error | other | Source reported as giving only the bulk value (about 1.3 eV); it also gives 1.2 ± 0.1 eV for a 6-layer film. Statement completed; A-03 unchanged |
| C-010 | Riener et al. 2003 | metadata | could not open | — | Kept as unverified; no verdict rests on it |

Valid: C-002, C-003, C-004 (abstract), C-005, C-006, C-007, C-008, C-009, C-011, C-012, C-013, C-014, C-015, C-016 (14 sources). Records: `verify_citations.py` matched all 16 entries. C-002 and C-003 are the same work, cited for different passages. C-004 is behind two Major findings and was read as an abstract (re-read through OpenAlex); the abstract states both points the review uses (monolayers split off by gold; negligible yield after 15 minutes in air).

Ref. 34 of the paper was named in the D-01 block without having been opened; the statement was dropped.

The paper's own 37 references were looked up again: 36 matched by the script and the one failed lookup (ref. 24) matched on OpenAlex. Refs 6 and 16 carry correction notices, which the draft had said were not found.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03 gap | -0.76 V, +0.43 V; 1.20 ± 0.03 eV | -0.74 V, +0.43 V; 1.17 eV; arrow 1.20 eV | Fig. 1g at 900 dpi: baseline departure; 0.43 + 0.74 | onset corrected; conclusion unchanged |
| B-05 yield | 15/16 = 94%; 7/16 = 44% | same | 15/16 = 0.9375; 7/16 = 0.4375 | yes |
| B-05 interval | 72-99% | 71.7-98.9% | Wilson, k = 15, n = 16, z = 1.96 | yes |
| B-06 trial total | 37 | 37 | 9 + 12 + 16 | yes |
| B-07 success | 1/9, 1/12, 15/16; p about 7e-5 and 6e-6 | 7.1e-5; 6.3e-6 | Fisher exact, two-sided | yes |
| C-04 peaks | 1360 and 1366 cm⁻¹ | 1360 and about 1367 | Fig. 2g crop | yes |
| D-07 mask length | several hundred µm | about 200 µm | Fig. 3b against its 100 µm bar | corrected |

D-02 rests on Fig. 3f against Fig. 2d: the two panels were cropped at 600 dpi and compared side by side. The particle chain along the MLG1 edge is present after and absent before.

## 3. Quotations

All 39 claim texts were matched by `build_claims.py`: 35 exact, 3 as words only (C-01, C-05, D-06), 1 not found (A-01). The four were checked by hand: they differ only by page numbers inside the sentence, symbol spacing or a line-break hyphen ("Mica-mediated"). Quotations in the D-02 block match p. 10.

## 4. Consistency

No difference between scrutiny blocks, synthesis table and `claims.json` after rebuilding.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | The MoS2 transfer is a proof of concept (p. 6) | partly | kept Major: the abstract and p. 4 go on to claim compatibility for device architectures | — |
| A-05 | Flakes in Fig. 1d and 1e match; gap is semiconducting; gold had seen ambient | partly | answered with evidence in the block; kept Major | — |
| D-02 | MLG1 is "locally flat"; particles are ambient adsorbates (p. 4-5) | yes, in the block's alternatives | kept Major: the paper does not discuss the chain in Fig. 3f | — |
| D-05 | Mica keeps resist and etchants off the channel | yes | kept Major | — |
| E-01 | Data are in Figs. S10-S11; p. 10 describes the curve | yes | kept Major: the data are not available with this version | — |
| E-04 | The device was made to validate the contact patterning (p. 10) | no | statement in the block and synthesis corrected; kept Cannot Evaluate, Major | — |
| F-01 | Each step is demonstrated; the wording is "a route" | yes | kept Major | — |
| B-05 | Yield is defined to include minor folds, and Fig. 2h shows the classes | partly | severity lowered Major to Minor: only an uncertainty and flake areas are missing | p. 7 definition and Fig. 2h; the ">90%" point estimate holds under it (15/16 at 150 °C) and no conclusion uses the area limit |
| B-06 | The window is a processing remark; the temperature trend is what is claimed | no | severity lowered Major to Minor: no headline or substantial conclusion uses the window | Abstract (p. 1-2) and Fig. 2h: the quantified temperature dependence (B-07) stands without the window. The window itself stays Unsupported |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Left onset in Fig. 1g misread | -0.74 V, 1.17 eV (arrow 1.20) | 00, group_A, 06 | A-03 | no |
| 2 | Lu et al. reported incompletely | 6-layer value 1.2 ± 0.1 eV added | group_A, ref_29, 06, citations.json | A-03 | no |
| 3 | "A logarithmic scale could not widen the gap" left out broadening | Broadening stated | group_A | A-03 | no |
| 4 | A-05 did not address Fig. 1d-e or ambient release | Added | group_A | A-05 | no |
| 5 | B-05 and B-06 rated above the rubric's test | Major to Minor; B-05 confidence High to Medium (areas may be in the supplement); Major finding I-5 moved to minor points | group_B, 06, claims.json | B-05, B-06 | no (severity only) |
| 6 | Review said the text does not link the transistor to the contact patterning | p. 10 sentence acknowledged | group_E, 06 | E-04 | no |
| 7 | "No correction found" for the paper's references | Refs 6 and 16 have notices | 01, 06 | none | no |
| 8 | Unopened ref. 34 described | Statement dropped | group_D | D-01 | no |
| 9 | Mask length overstated | About 200 µm | group_D | D-07 | no |
| 10 | Limits said B-03 rests partly on an unverified source; its basis does not include it | Reworded | 06 | B-03 | no |
| 11 | Added content over ref. 25 omitted the counted pickup; a garbled sentence in I-1 | Fixed | group_F, 06 | A-01, F-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in its earlier, incomplete form.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (ref. 33), only the remark in B-03 and section 6 of the synthesis that it was not read. No verdict or severity rests on it.
