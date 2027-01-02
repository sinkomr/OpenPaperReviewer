# Verification log

Done in a fresh context: yes
Web access: yes (publisher and preprint records looked up; sources re-read from the copies saved in this run)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Dad et al. 2024 | full_text | error | unsupported | B-02 block said the source found PbTe axial dislocations rare; it does not. Replaced with the spacing it reports (202 ± 23 Å). Verdict unaffected |
| C-008 | Liu et al. 2021 | metadata | could not open | none | Stays unverified |

Valid: C-002, C-003, C-004, C-005, C-006, C-007 (6 sources). C-005: the record check flagged a missing year, now added.

Background references whose records were only checked in Phase 1, and which support no statement of the review, have no entry in `citations.json`.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, D-02, C-08: Tab. 2 moiré | 5.22 Å | 5.22 Å | 1.995×3.23/1.235; 1.995×3.20/1.205 = 5.30; 1.995×3.19/1.195 = 5.33 | yes |
| C-08: Tab. 2 dislocation | 8.45 Å | 8.45 Å | 3.23²/1.235 | yes |
| D-02: corrected transverse moiré | 4.6, 4.2, 5.1 nm | 4.6, 4.2, 5.0 nm | 3.451×d/(3.451−d), d = 3.21, 3.19, 3.23 | third value no, corrected |
| C-07: PbTe axial | 6.2% against 1.7%; 19.4 nm | 1.7%; 19.3 nm | (3.285−3.23)/3.23; 3.23²/0.055 = 190 Å with these rounded values, 193.8 Å in ref. 12 | yes |
| C-03: rounding range | 13.2–17.5 nm | 12.8–17.2 nm | 3.205²/0.08 to 3.215²/0.06 | no, corrected |
| C-03: D from rounded inputs | 14.7 nm | 14.7 nm | 3.21²/0.07 | yes |
| E-04: strain at 20.8 nm | 0.6% | 0.64% | 0.0218 − 0.321/20.8 | yes |
| C-06: Fig. 4a with clusters merged | 12–14 nm (four merged) | about 10 nm; 13 nm with the right pair also merged | circle positions over 41 nm, 10 nm bar | no, corrected |
| C-01: mean interval | about 17 nm | 16.9 nm | Fig. 2a, 3a, 3b intervals, ten in all | yes |
| B-02: Fig. 4b against 1.7% mismatch | 4 times denser | 3.5 times | 19.4/5.6 | wording corrected |
| D-03: Fig. 5 axial bars | 13.9 nm | about 14 nm | bar length against scale bar | yes |

New review calculation: relaxed x = 0.53 shell, d(200) ≈ 3.193 Å (Vegard, 6.462 and 6.318 Å), gives 3.193²/(3.285−3.193) = 11.1 nm.

## 3. Quotations

All 32 claim texts were matched against a plain-text extraction: 26 exact. B-01, B-03, C-03, C-04, C-05 and C-07 were not matched because of line wraps, captions or text flowing around figures; each was read against the page text and is verbatim. Locations were checked against page breaks: A-06, C-06 to C-09, D-01, D-04 and E-01 to E-04 carried wrong page numbers and were corrected. Fig. 3a has six circles and one unmarked spot, not seven marked dislocations; the extraction and C-01 now say so.

## 4. Consistency

No claim differed between its block, the synthesis table and `claims.json` before this phase. `claims.json` was rebuilt from the registry and blocks after the changes. C-07 joins two comparisons in one sentence; it was kept as one claim because the sentence asserts both together, and its block states which part holds.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-06 | Fig. 3a shows uneven spacing and ref. 12 reports inhomogeneous strain | yes | none | — |
| B-02 | GPA markers are isolated and regular for x = 0.53 | yes | none; Fig. 4 doubts remain | — |
| C-01 | 15.19 nm may average more images; the paper states a 15–20 nm spread | partly | severity lowered, Major to Minor | Sec. 3, p. 5 states the spread; Sec. 4 concludes residual axial strain, which a longer mean does not weaken |
| C-06 | Clustered features are one defect | yes, recomputed | reasoning corrected | — |
| C-07 | PbTe wire has a different facet or orientation | yes: Fig. 4b is labelled [0001] axial | none | — |
| C-08 | Units are a labelling slip | yes: the agreement with 4.6 nm then fails, and the plane pair is also wrong. On an m-plane facet 1.992 Å would apply, but with shell (220), not 3.23 Å, and Fig. 2a shows the a-plane | none | — |
| D-02 | Correct planes give the observed period | yes | none | — |
| D-03 | Markers are approximate ("~") | yes | none | — |
| D-04, D-07 | Only a possibility and a coarse estimate are claimed | yes | none | — |
| E-01, E-02 | "Tangential" and "axial" are swapped | yes | none | — |
| E-03 | The observed transverse period fits relaxation | yes | none | — |
| E-04 | Against bulk spacings, x = 0.53 spacings also indicate residual strain | no | answered in E-04 and I-2; verdict and severity kept, as the paper does not make that comparison and "proves" still needs narrowing | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Unsupported attribution to ref. 12 (PbTe dislocations "rare") | Reported spacing given | group_B.md, citations.json | B-02 | no |
| 2 | Merged-cluster estimate of 12–14 nm | About 10 nm; 13 nm with a further merge | group_C.md, 06_synthesis.md | C-06 | no |
| 3 | Rounding range 13.2–17.5 nm | 12.8–17.2 nm | group_C.md, 05_methods.md, 06_synthesis.md | C-03 | no |
| 4 | Residual strain at x = 0.53 judged against the strained shell spacing (0.3% at 17 nm) | Relaxed-shell comparison added; summary wording narrowed from "approximate relaxation" | group_C.md, group_E.md, 06_synthesis.md | C-03, E-04 | no |
| 5 | PbTe corrected moiré 5.1 nm | 5.0 nm | group_D.md, 06_synthesis.md | D-02 | no |
| 6 | E-03 relaxed-shell range stated loosely | 4.3 nm relaxed, 4.6 nm with 3.21 Å | group_E.md | E-03 | no |
| 7 | A-02 block pointed to C-05 instead of C-07; A-04 used lattice constants without a citation | Fixed | group_A.md, citations.json | A-02, A-04 | no |
| 8 | Wrong page numbers | Corrected | 02_claims_registry.md, scrutiny blocks | A-06, C-06–C-09, D-01, D-04, E-01–E-04 | no |
| 9 | C-01 severity | Major to Minor (see defence pass); moved from I-3 to the minor points | group_C.md, 06_synthesis.md, claims.json | C-01 | verdict no, severity yes |
| 10 | Year missing in C-005 reference | Added | citations.json | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. C-001 was corrected, not removed.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (Liu et al. 2021), one of the three references cited for the comparison in A-09; the A-09 verdict says only that the record, not the text, was seen.
