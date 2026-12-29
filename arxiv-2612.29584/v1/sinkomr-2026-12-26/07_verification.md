# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open among those a Critical or Major finding rests on. C-001 (Crossref abstract), C-002 and C-003 (PMC pages) were reopened and their recorded quotations found. Records of C-001 to C-007 match by DOI lookup (7 of 7).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Aleksanyan et al. 2010 | metadata | could not open (Phase 4 search logged) | — | stays unverified |
| C-005 | Dolukhanyan et al. 2008 | metadata | could not open (Phase 4 search logged) | — | stays unverified |
| C-006 | Uporov et al. 2020 | metadata | could not open (Phase 4 search logged) | — | stays unverified |
| C-007 | Huang et al. 2019 | metadata | could not open (Phase 4 search logged) | — | stays unverified |

Valid: C-001, C-002, C-003 (3 sources).

## 2. Numbers

Peak positions were also re-read from the embedded images by tracing the curve, with the axis ends taken as 20° and 90°.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01, I-3: Sc2O3 lines | 22.1, 31.45, 43.1, 47.0, 52.5, 62.5° | 22.10, 31.45, 43.05, 47.02, 52.53, 62.52° | d = a/√(h²+k²+l²), a = 9.846 Å, λ = 1.54056 Å | yes |
| B-01, I-3: positions in Figs. 1, 6 | 21.9, 31.4, 43.0, 47.0, 52.5, 62.5° | 21.9, 31.3-31.4, 43.0, 46.9, 52.3-52.6, 62.4-62.6° | image trace; 43-47° lines are weak and clearest in Fig. 6 | yes |
| B-01: FCC a = 0.462 nm | 33.5, 56.2, 67.0° vs 33.6, 56.3, 67.2° | 33.57, 56.27, 67.14°; Fig. 1b peaks 33.6, 56.3, 67.1° | same formula | yes |
| E-03: BCT and FCC lines | as listed in the block | BCT (200) 54.0/53.7 added; others agree | Table 3 cells | yes |
| E-03: conflicting FCC markers | included 56.3° (b); "(200), (220) miss by 1-2°" | 56.3° fits FCC (220) 56.19 as well as BCT (112) 56.14; misses at the others are 1.2-2.4°, some to (311) | Table 3 cells | no, corrected |
| D-02: matrix means | Ti 36, Zr 32, Hf 31 | 36.3, 32.3, 31.0 | (27+48+34)/3, (34+25+38)/3, (38+27+28)/3, Fig. 2c | yes |
| B-05 | 1.366, 1.241 R | agrees | −Σx ln x | yes |
| C-07 | full 5 at.% Sc range 0.46% in a | 0.46% | (0.31719−0.315734)/0.315734 | yes |
| E-05 | BCT a −0.50% | −0.50% | (0.33927−0.34097)/0.34097 | yes |
| E-07 | low events 63-83 °C below | 63, 83 | 450−387, 450−367 | yes |
| C-03 | 4.3 and 1.2 points | agrees | 97.1−92.8, 94.0−92.8 | yes |

## 3. Quotations

All 34 claim texts were matched against the paper text: 33 exact. C-02 quotes the arXiv listing abstract, not the PDF; it was checked by hand against the listing page and is verbatim. The quotations from C-001 to C-003 match the sources.

## 4. Consistency

`claims.json` was rebuilt from the blocks. The synthesis table was updated for B-02 and D-02 (confidence). No other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 (Critical) | Fig. 5 draws point 15 as α+ω; with 5 at.% Sc no ω is seen. The EDS values are qualitative by the paper's own statement. | no | answered with evidence; confidence High to Medium; verdict and severity kept (no narrower form of the causal claim stands: cross-study comparison, point on the boundary, Sc clustered in Fig. 2a) | — |
| E-08 (Critical) | The HC route itself recovers HCP by dehydrogenating hydrides; Fig. 8 shows decomposition; Sect. 3.5 reports repeated cycling. | partly | answered in block; kept | — |
| B-01 (Major) | The text says "predominantly HCP" and weak peaks are unassigned. | yes | none; the abstract still says single-phase | — |
| B-02 (Major) | The peaks are weak and a position match is not an identification. | partly | confidence High to Medium; severity kept, since the abstract's single-phase wording ignores the peaks | — |
| D-01 (Major) | No ω (001) near 30°; the wording is only "without detectable". | partly | answered in block; kept (no detection limit or ω fit; stronger ω lines overlapped) | — |
| E-03 (Major) | Marker errors are labelling slips; FCC (111) is plain in Fig. 6a. | partly | answered in block and I-4; kept, because FCC stays weakly shown in Fig. 6b | — |
| F-01 (Major) | Compacts were made and hydrogenated; segregation is disclosed. | yes | none; "Ti-Zr-Hf-Sc alloys" needs Sc alloyed, which Fig. 2a does not show for 5 at.% Sc | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The 56.3° marker in Fig. 6b was called inconsistent with FCC; it fits FCC (220). The misses were attributed to (200)/(220) only. FCC evidence in 6b was understated. | E-03 block and I-4 rewritten | group_E.md, 06_synthesis.md, claims.json | E-03 | no |
| 2 | The review did not say that Fig. 5 draws point 15 with the α+ω symbol, and listed "a point already in the α region" as an alternative. | Stated and answered; alternative replaced; summary reworded | group_D.md, 06_synthesis.md, ref_19.md, 00_extraction.md, claims.json | D-02 | no (confidence High to Medium) |
| 3 | D-02 listed as blocked by D-01, and D-03 by D-02, though each fails on its own grounds. | Blocked-by lines removed | group_D.md, claims.json | D-02, D-03 | no |
| 4 | B-02 confidence High for a position-only phase match. | Medium; unassigned 53.5-54.4° lines noted | group_B.md, 06_synthesis.md, claims.json | B-02 | no |
| 5 | Authors' replies missing from D-01 and E-08. | Added | group_D.md, group_E.md | D-01, E-08 | no |
| 6 | F-02 registry entry said refs [23], [25] are cited for a sentence that carries no citation; ref_25.md listed D-02. | Corrected | 02_claims_registry.md, ref_25.md | F-02 | no |

Also made in 06_synthesis.md: "Fig. 1 also has lines" narrowed to Fig. 1b.

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-004 and C-005 (F-02, Cannot Evaluate; A-04 literature note); C-006 (B-07 literature note; context for A-01); C-007 (introduction context only). No Critical or Major finding rests on them.

Claims: 13 Supported, 11 Partially Supported, 8 Unsupported, 1 Contradicted, 1 Cannot Evaluate. Severities: 2 Critical, 5 Major, 13 Minor, 1 Cosmetic.
