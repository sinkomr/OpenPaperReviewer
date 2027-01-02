# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had the result error or could not open.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none | — | — | — | — |

Valid: C-001 to C-007 (7 sources). The record lookup matched all seven (for C-001 it could not compare the title; the returned record title is the one given). Supporting statements were found in the copies held for this run: C-001 (P21/m, response forbidden), C-002 (P21/m; 15×1 cell), C-003 (15 unit cells, about 5.6 nm), C-004 (Introduction, centrosymmetric monolayer), C-005 (inversion asymmetry required), C-006 (quadratic and current-reversal statement), C-007 (abstract). Preprint versions were read for C-001, C-003, C-005 and C-006, as their notes say.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, I-1 | 62 nm² = 4/ne | 61.5 nm² | 4 / 6.5×10^12 cm^-2 = 6.15×10^-13 cm² | yes |
| D-02, I-1 | 15×1 cell ≈ 7 nm² | 7.05 nm² | 15 × 0.47 nm² | yes |
| D-02, I-1 | roughly nine times smaller | 8.8 | 62 / 7.05 | yes |
| D-02 | about 0.46 carriers per 15×1 cell at ne | 0.46 | 0.065 nm^-2 × 7.05 nm² | yes; ref. [66] states two electrons per supercell, which would need 2.8×10^13 cm^-2 (now noted) |
| D-02 | ratio about 130 | 132 | 62 / 0.47 | yes |
| B-02, I-3 | intercept about −3500 | −3460 | slope (−50 + 1040)/(286 − 203) = 11.9; −1040 − 203 × 11.9. The plotted fit line gives about −3300 | yes, within reading error |
| B-02 | magnitude falls about 20-fold as σaa rises 40% | 21-fold; 41% | 1040/50; 286/203 | yes |
| C-03, section 2 | about five days at 50 K | 5.0 days | Fig. 3h, last points near 7200 min; 7200/1440 | yes |

ED Fig. 1g (page 24) and Fig. 6 were rendered again; the ne/2 ridge of Fig. 6c changes only weakly with temperature, as F-05 says.

## 3. Quotations

All 38 claim texts were matched against the paper's text: 29 exact, 3 as words only, 6 not found. B-04, C-03 and C-06 (words only) and B-01, B-05 and C-07 (not found) are verbatim on checking the page; superscripts, page breaks and equation layout defeat the match. A-04, B-06 and D-09 had dropped the subscript "baa" from V2ω; corrected. Those three still do not match mechanically, for the same layout reason. Quotations inside the blocks were not all compared.

## 4. Consistency

No differences were found between blocks, synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt from the registry and blocks afterwards. Synthesis section 9 called D-02 "not established" although its verdict is Cannot Evaluate; corrected.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 (Major, Contradicted) | The device, or an ordered state (ref. [7] suggests this), breaks inversion, and the signal follows the mirror | partly | answered with evidence: the claim is about lattice symmetry, and an ordered state at ne does not explain the signal at charge neutrality (ED Fig. 1b) | — |
| B-01 (Major) | SI Sections 2–5 hold further tests; two probe pairs and angle dependence are shown | yes (SI unobtained; Medium confidence) | none | — |
| B-02 (Major) | The relation at ne is linear, as captioned; an offset can arise if the gap or order changes along the sweep | no | verdict lowered from Contradicted to Unsupported; severity kept | ED Fig. 1 caption and panel g (linear relation), panel d (proportional near charge neutrality): the data fail to test the criterion, but are not inconsistent with a dipole origin |
| D-01 (Major) | STM in SI Sections 10–11; memory, Raman and Device 2 gap at nh | yes | none (I-1 now says the SI may answer it) | — |
| D-02 (Major, Cannot Evaluate) | Area comes from preliminary STM; the refs' 15×1 cell is a theoretical proposal | yes | none; note on ref. [66] added | — |
| D-06 (Major) | Rxx peak at ne persists while V2ω switches; separate transition temperatures (Fig. 6a); claim is hedged with "likely" | yes; the abstract drops the hedge | none | — |
| F-05 (Major) | The data are called preliminary and the nature of the state is left open | partly | answered: the abstract still asserts "new insulating states" with no temperature-dependence evidence | — |
| F-06 (was Major) | Flat bands are presented elsewhere as a prospect; one Discussion sentence overstates | partly | severity lowered to Minor | Abstract ("offers a promising route to … topological flat bands"), p. 3 ("opens a new pathway") and p. 9 ("a promising route"): rewording one sentence leaves every conclusion standing |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-02 called Contradicted; the offset does not contradict a dipole origin | Unsupported; I-3 retitled and qualified | group_B, synthesis, methods, claims.json | B-02 | yes |
| 2 | F-06 rated Major | Minor; moved out of I-5 to section 4 | group_F, synthesis, claims.json | F-06 | severity only |
| 3 | Three claim texts not verbatim | "baa" restored | registry, groups A, B, D, claims.json | A-04, B-06, D-09 | no |
| 4 | Possible reply from ref. [7] on inversion not addressed | added | group_A, synthesis, citations.json | A-02 | no |
| 5 | Ref. [66]'s two electrons per 15×1 supercell not mentioned | added | group_D, ref_66 | D-02 | no |
| 6 | Section 9 wording for D-02 | "cannot be evaluated" | synthesis | D-02 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the cited sources. Not verified, and not sources in the table: the Supplementary Information and source data (not obtained), and the checklist benchmarks marked as unverified judgement.
