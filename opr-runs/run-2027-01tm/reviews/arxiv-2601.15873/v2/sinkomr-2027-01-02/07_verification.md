# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was in error or could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | — | — | — | — | — |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-011, C-013, C-014 (12 sources). All were read from the copies Phase 4 read (arXiv); published versions were not opened. Records: 12 of 12 match (`verify_citations.py`). Quotations for C-008, C-009, C-011, C-013 and C-014 were recorded in this phase. C-003 has an Author Correction (acknowledgements only) that Phase 4 had not noted.

The paper's own [46] (not reached) and [70] (not opened) are mentioned but no finding rests on them. The odd-number-of-zero-modes argument (05_methods.md, Topic 5) is textbook recall, not a checked source, and is marked as such there.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, D-03, D-06, Topic 4 | 48/60; 12, 19, 20 exceptions; 4 and 0; δE 0.81 / 1.03, p 0.015 | same | embedded script rerun; marker positions checked by overlay on the extracted Fig. 4 image | yes |
| D-03, D-06 (added) | per-point λ scatter: 12-24 exceptions (min 8); difference 0.15-0.27 meV, p<0.05 in 87% | — | new, 05_methods.md Topic 4 | new |
| E-02, E-03, Topic 5 | doubled: ±0.212, ±0.298, ±0.051/0.179/0.211; Wilson w=1: 0.0004 | same | embedded script rerun; compared with Fig. S14 rendered at 300 dpi | yes |
| I-1, B-01 | π/kF = 1.43 nm | 1.43 nm | 3.1416 / 0.22 Å⁻¹ = 14.3 Å | yes |
| B-01, I-1 | autocorrelation period 1.46-1.48 nm "differs" from 1.33 nm | 1.46 nm; FFT 0.45 ± 0.03 Å⁻¹ = 1.31-1.50 nm | Fig. S4d, e | no, corrected |
| B-02 | λ = 4.8 aFe; 5aFe within 1.4 s.d. | 4.8; 1.43 | 13.4/2.8; (1.40-1.30)/0.07 | yes |
| C-01, C-06 | 3.5kBT = 0.14 meV; kBT = 0.04 meV | 0.136; 0.039 | kB = 0.0862 meV/K, T = 0.45 K | yes |
| D-02 | 32% to 60% | 32%, 60% | 24/74, 24/40 | yes |
| D-03 | λ/8 = 1.6 Å | 1.63 Å | 13.0/8 | yes |

Fig. 1e (vortex #1), Fig. 2a widths, Figs. S4, S7-S14 were checked against page renders.

## 3. Quotations

All 31 claim texts were matched against plain.txt with `build_claims.py`: 22 exact, 5 as words only (B-02, B-03, C-07, D-01, F-02; numbers checked by eye), 4 not found (C-01, C-02, E-02, F-03). Those four were compared by hand and are verbatim; line-end hyphens and symbols defeat the match. The 12 source quotations were matched in the source text files. Some page numbers for supplementary figures in 00_extraction.md were one high; they were corrected after this phase from a page-by-page text extraction. Claim locations cite figure numbers or main-text pages.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` after the changes below; `claims.json` is built from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | Stripes of similar wavevector at -42 and -60 mV cannot come from bound states | partly | answered with evidence; kept Major | — |
| B-04 | Period stays fixed while δE varies fourfold, unlike 2π/kF (p. 7) | no | answered: holds only if the oscillating band sets δE; kept Major | — |
| B-05 | Stripes are strong in cores, weak above gap | partly | answered: different energies; kept Major | — |
| C-01 | Second-derivative analysis independently matches the fits (Fig. S8) | no | answered: same data, levels marked only to 3; kept Major | — |
| C-03, C-05, C-06 | Integer levels to 5 with a zero-bias peak and no splitting (pp. 5-6) | yes | none; kept Major | — |
| D-02 | Paper body says "preferentially"; spatial precision explains exceptions (SM Sec. 2) | yes | none; kept Major, the abstract says "distinguished" | — |
| D-03 | Per-vortex λ would give under 5% | partly | answered with the λ-scatter draws; kept Major | — |
| D-06 | δE does not separate the classes; no "strong" correlation | partly | severity lowered Major to Minor; verdict stays Contradicted | p. 6 ("δE does not distinguish Majorana from conventional vortices") and SM Sec. 4: the overlap leaves no threshold in δE and the mean difference runs against the mechanism, so the conclusion against a chemical-potential explanation stands after the wording is corrected |
| E-03 | Model is stated to be phenomenological and qualitative (p. 7, SM Sec. 6); authors' lattice may differ | partly | answered; kept Major, Contradicted | — |
| F-01 | LiFeAs stripes are strain-induced (p. 4); meaning is intrinsic order | partly | answered; verdict and severity kept, confidence High to Medium | — |
| F-03 | Fig. S11 shows switching; "pathway" is outlook | yes | none; kept Major | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Above-gap period given as 1.46-1.48 nm and said to differ from the core value | Label reads 1.46 nm; FFT 0.45 ± 0.03 Å⁻¹ agrees with cores within uncertainty | 00_extraction, group_B, synthesis | B-01 | no |
| 2 | Replies on above-gap stripes, fixed period, enhancement and Fig. S8 missing | Added with answers | group_B, group_C, synthesis | B-01, B-04, B-05, C-01 | no |
| 3 | "About 20% exceptions" stated as what the plot shows, resting on one common λ | Said to be not recoverable from the plot; λ-scatter draws added | group_D, synthesis, 05_methods | D-03, D-02 | no |
| 4 | D-06 rated Major | Minor; moved from main problems to minor points; later issues renumbered | group_D, synthesis | D-06 | severity Major to Minor |
| 5 | E-03 did not answer the paper's model caveat | Added | group_E | E-03 | no |
| 6 | F-01 confidence High on a judgement experts may weigh differently | Medium | group_F, synthesis | F-01 | confidence only |
| 7 | C-003 correction notice not recorded | Recorded | ref_34, citations.json, synthesis | none | no |
| 8 | Citation verification marked partial with every relied-on source confirmed | all | synthesis, run.json | — | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among outside sources the review relies on.
