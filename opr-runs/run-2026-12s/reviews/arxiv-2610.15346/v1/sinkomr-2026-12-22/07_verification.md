# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Lanza et al. 2019 | abstract | error | unsupported | The abstract does not state that switching statistics and stability data are required. Attribution removed from A-01, methods Topic 1 and checklist P-19; the expectation is now marked as this review's judgement. An accepted manuscript on a repository could not be reached (host not allowed by the session's network settings). |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-009 (8 sources). C-009, the correction to ref. 28, was mentioned in the review without an entry and without having been read; it was opened in this phase and added. The record lookup matched all nine entries. For C-001 to C-007 the recorded quotation was found in the downloaded text.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01, I-1: Γ splitting, AFM and AM against FM | 0.40 and 0.42 mS | 0.40 and 0.42 mS | Fig. 4d,h,l re-read at 500 dpi: 0.47-0.05; 0.52-0.12 | yes |
| E-01 (added): FM nearest-neighbour part | 0.40 mS | 0.402 mS | sqrt(0.42^2 - 0.12^2) | yes |
| D-04, I-2: rotation plus reversal restores the FM circuit | invariant | invariant | 6×6 arrays of Q and P built from -m0, rotated 90° with diagonals exchanged, equal those from m0; the rotation exchanges sublattices | yes |
| F-03 note, I-6 and section 4: column 18 blank; digit 1 frequency | 98.6%; 11.35% | 98.59%; 11.35% | rerun on the MNIST test set, both bilinear variants: 1.41% of images have a nonzero pixel | yes |
| B-06: depinning boundary | 0.78, 1.18, 1.76 | 0.784, 1.176, 1.765 | (1 - 1/r_pin)/(17/40) | yes |
| C-03: linear rates at 1365 Ω | 0.48 and 0.21 mS | 0.480 and 0.212 mS | 4/8000 - 1/(36×1365); 35/(36×1365) - 4/8000 | yes |
| C-05: overlap at k = 18; success range | Q = 0; k = 0 to 10 | same | 1 - 2×18/36; Fig. 3e re-read | yes |
| F-01: simulated and measured currents | 2.5-4.5 mA; 4.5×10^-2 | same | Figs. 6e and 2c re-read | yes |

## 3. Quotations

All 42 claim texts were matched against the plain-text extraction: 34 exact, 3 as words only (C-03, E-04, G-02), 5 not found (A-02, B-05, C-01, D-04, G-04). Those eight were compared by hand with the layout text and are verbatim; the failures come from page breaks, figures and line-end hyphens. B-01's claim text joined two parts of an abstract sentence with an ellipsis; it was replaced by the contiguous part. Quotations inside the blocks were checked for Critical and Major findings against the text.

## 4. Consistency

The synthesis table as read at the start of this phase showed no difference from the blocks. After the corrections `claims.json` was rebuilt from the registry and blocks, and a mechanical comparison of all 42 rows of the synthesis table (verdict, severity, confidence) with it found none.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | The two branches are shown, and Eq. 2 retains the state below threshold | partly: Eq. 2 is a design rule, not a retention measurement | confidence to Medium | — |
| A-04, B-02 | The data are in the supplement | yes: it is not available | none | — |
| B-01 | The wiring is described and the numerics show the ordering | yes: no measured ordering is displayed | none | — |
| C-05 | One setting returns both targets to themselves; unequal basins do not undo that | no | verdict lowered from Partially Supported (Major) to Supported; issue removed, caveat kept as a note | Sec. III, Fig. 3d,e: at 1410 Ω both targets are recovered exactly for k = 0 to 10, so the input decides which is reached; the claim says no more, and the paper states the range (eight flips) |
| D-04 | A reversed uniform pattern stays reversed under any spatial operation | no | answered: the paper's test is invariance of the encoded conductances (Sec. IV B), which the FM circuit passes; confidence to Medium | — |
| D-05 | The three networks differ and follow the rules | yes, strongest reading | none | — |
| E-01 | "Sector" refers to symmetry, with other parameter values | no | answered: one nearest-neighbour network (Sec. VII D) cannot give both the full and the second-order coupling with weak t⊥; supported by the Γ-splitting recomputation; confidence to Medium | — |
| E-02 | The boundary degeneracy, boundary splitting and X/Y anisotropy are the characteristic relations | yes, partly conceded: the weak AFM splitting is also one of them and is not seen | confidence to Medium | — |
| E-03 | The FM sector is polarised by construction | yes | none | — |
| E-05 | Fig. 5c shows rotation-related sublattices, and in the low sector sublattice stands for pseudospin | no | answered: sublattice relation conceded, pseudospin splitting still not measured; verdict and severity kept; confidence to Medium | — |
| E-09 | Momentum space separates all three; amplitude separates FM in real space | yes: amplitude cannot be read from max/min colour bars | confidence to Medium | — |
| F-01 | The OFF control shows history dependence | yes: the finding concerns "device-calibrated" | none | — |
| F-03 | The sentence says only that state evolution makes the column sequence readable, which ON against OFF shows | no | verdict lowered from Partially Supported (Major) to Supported; caveat kept as a note | Sec. V (93.11% against 11.43%) and Sec. VII F (paired runs differing only in state evolution): the claim asserts nothing about nonlinearity, so a control at chance by construction still bears it out |
| G-03 | The offline transfer is stated | partly | answered: the measured ordering the link starts from is not shown; blocked by B-01, D-05; confidence to Medium | — |
| G-04 | A "modular route" does not claim an end-to-end run, and simulations are labelled | partly | reasoning changed to rest on the unestablished links; blocked by B-01, D-05, F-01; verdict and severity kept; confidence to Medium | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-008 cited for a requirement its abstract does not state | Attribution removed; status corrected | group_A, 05_methods, 01_checklist, citations, synthesis | A-01 | no |
| 2 | Correction to ref. 28 mentioned without entry or reading | Read, added as C-009, described | citations, 01_checklist, synthesis | — | no |
| 3 | B-01 claim text joined with an ellipsis | Contiguous quotation | registry, group_B | B-01 | no |
| 4 | C-05 narrowed although the claim as written is shown | Supported; former issue I-6 removed, I-7 renumbered I-6 | group_C, synthesis | C-05 | Partially Supported, Major → Supported |
| 5 | F-03 narrowed for something the sentence does not claim | Supported | group_F, synthesis | F-03 | Partially Supported, Major → Supported |
| 6 | Replies to D-04, E-01, E-05, G-03, G-04 not addressed | Added to the blocks and, for D-04 and E-05, to the synthesis | group_D, group_E, group_G, synthesis | D-04, E-01, E-05, G-03, G-04 | no |
| 7 | High confidence on findings that rest on a judgement experts might weigh differently | Medium | blocks, synthesis | A-01, D-04, E-01, E-02, E-05, E-09, G-03, G-04 | no (confidence only) |
| 8 | Plain-language paragraph referred to the authors | Reworded to refer to the paper | synthesis | — | no |

Severity changes: C-05 Major → none and F-03 Major → none, for the reasons and passages in section 5. No other severity changed.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-008 was read at abstract level only and no requirement is taken from it.
