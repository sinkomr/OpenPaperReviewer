# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Records of all nine entries were looked up by identifier with `verify_citations.py`: 9 match (first author, year; titles that the script could not compare because of markup were compared by hand). Supporting quotations and the statements attached to them were checked in the copies downloaded in this run.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Cuono et al., PRB 2023 | full_text (arXiv v2) | error | other: EuSn2As2 calculation is ferromagnetic (FMc, U = 7 eV), not stated by the review | patched in C-03, D-08, synthesis, reference file; verdicts unchanged |
| C-006 | Pervakov et al., arXiv 2024 | full_text | error | unsupported: ARPES does not show the exchange splitting; it is from DFT | narrowed to AFM-state broadening in D-03, E-01, synthesis, checklist; verdicts unchanged |

Valid: C-001, C-002, C-003, C-005, C-007, C-008, C-009 (7 sources). C-005 is valid as quoted; the review's gloss "band splitting" was corrected to "bulk bands changing across T_N".

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02 dip positions | −15, −18, −6 meV | −15, −18, −6 | colour digitization of Fig. 3a | yes |
| B-02 dip depths | 0.75, 0.35, 0.1 | 0.76, 0.36, 0.09 | same | yes |
| B-04 minima | 423, 360 meV | 423, 360 | same | yes |
| B-05, B-04 band edge | 301, 298, 302 meV (half height) | steepest fall 287 meV at all three; half height 290–302 meV by choice of floor | same | no, definition-dependent; replaced |
| D-03 separations | 438 and about 240 meV | 438; about 240 | 423 − (−15); 100 − (−140) | yes |
| C-02, D-03 alignment | shift "not stated" | paper quotes about 180 meV (p. 3), requires a shift (p. 7) | −140 + 180 = +40; 100 + 180 = 280; −70 + 180 = +110 meV | no; corrected |
| D-01 shifted inverted gap | 0.15–0.3 eV | 0.2–0.3 eV | bulk gap about 0–0.1 eV (Fig. 1c) + 0.18 | no; corrected |
| D-08 WKB | 0.09, 0.05, 0.015 | 0.090, 0.049, 0.015 | κ0 = 1.087, k_M = 0.864 Å⁻¹ | yes |
| A-05 site count | about 650 sites, about 14 vacancies | 655, 14.4 per 100 nm² | area (√3/2)(4.2 Å)² = 15.3 Å² | yes |
| D-06 scale | more than 50 times below 50 meV | > 50 | 50 / (< 1) | yes |
| Topic 2 thermal width | 7.5 meV at 25 K | 7.5 (3.5 kT), 8.6 (4 kT) | k = 0.08617 meV/K | yes |

## 3. Quotations

All 33 claim texts were matched against `paper_raw.txt`: 28 exact, 1 as words only (B-05) and 4 not found (A-03, C-01, C-03, D-01). The five were compared by hand and are verbatim as printed. The mismatches come from a line-break hyphen (A-03 "out-of-plane", C-01 "spin-orbit-coupling", D-01 "spin-orbit-induced") and from a page number or figure caption inside the sentence (B-05, C-03). No quotation was changed.

## 4. Consistency

Before the corrections no difference was found between blocks, synthesis table and claim texts. `claims.json` was built from the blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | One field of view, an intermediate 17 K spectrum and line cuts show the collapse | in part | reply added to the block; kept Major, since reversibility, tip and the single point above T_N are not answered | — |
| B-04 | The 9 K minimum runs along the whole line and is gone at 25 K; positions vary between regions | no | reply added and answered: shows a change, not a gap; kept Critical | — |
| B-06 | Dips fade along 10 nm lines | yes, B-02 and B-04 | none | — |
| B-10 | Doping is long ranged, so maps need not follow vacancies; regional shifts in Fig. S5 | in part | reply added; kept Major | — |
| C-02 | The claim is about a gap at Γ, and the paper quotes the shift that brings it near E_F | no | verdict lowered from Partially Supported, Major, to Supported | p. 7 (rigid shift required) and p. 3 (about 180 meV): −140 meV lands at +40 meV. The objection that a Γ gap is not a DOS gap concerns the attribution and stays with D-03 |
| D-03 | Γ gap appears only with AFM order and lies near E_F after the shift | in part | text corrected: one quoted shift roughly places the E_F gap; kept Major because no integrated DOS shows it | pp. 3, 7 answer the alignment part only |
| D-06 | Worded as "point toward", with hybridization not excluded | yes | none; kept Critical, since the summary calls the evidence strong and the gap itself is not established | — |
| D-07 | Surface states cannot fold along c (p. 10) | no | answered in the block and synthesis; kept Major | — |
| E-04 | Temperature dependence shows coupling | yes | none; a narrower statement about itinerant states survives, so Major | — |

Severity change: C-02, Major to none (with its verdict).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Review said no shift was stated and no shift could align DFT and data | Paper's 180 meV shift applied and reported | group_C, group_D, synthesis, methods | C-02, C-04, D-01, D-03 | C-02 yes |
| 2 | C-04 was marked blocked by C-02 | Block removed with C-02 now Supported | group_C | C-04 | no |
| 3 | Pervakov ARPES said to support exchange splitting | Narrowed | group_D, group_E, synthesis, checklist, citations | D-03, E-01 | no |
| 4 | Cuono configuration omitted | Added | group_C, group_D, synthesis, ref_42, citations | C-03, D-08 | no |
| 5 | Band-edge energies depended on an unstated half-height definition | Replaced by steepest-fall position | extraction, group_B, synthesis | B-04, B-05 | no |
| 6 | Circle count called independent; the circles are the paper's own marks | Reworded | group_A, synthesis | A-05 | no |
| 7 | Paper's symmetry argument against folding not addressed | Added and answered | group_D, synthesis | D-07 | no |
| 8 | Smaller wording: bulk gap size, Sn vacancy charge, "same group", "exchange splitting" in E-04, offsets in Fig. 3 | Reworded | group_B, group_C, group_E, synthesis | B-02, B-10, C-01, E-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in its erroneous form.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Published versions of C-001, C-003, C-004, C-007 and C-008 were not opened; they were read as arXiv versions.
