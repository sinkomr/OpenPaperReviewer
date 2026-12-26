# Verification log

Done in a fresh context: no (this session had no tool for spawning sub-agents, so the whole method, Phase 7 included, ran in one agent; the checks below were made against the opened sources and the paper, not from memory, but the checker is not independent of the reasoning)
Web access: yes

Run history: fresh run, not resumed (the output folder did not exist at the start).

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Li et al., PRB 113, 104505 (2026) [9] | abstract | could not open full text | — | kept as unverified; B-07 does not rest on it for a negative finding (the mismatch is with C-004) |
| C-008 | Li et al., Sci. China PMA 68, 247414 (2025) [8] | metadata | could not open | — | kept as unverified; A-04 rests on C-004, C-005, C-007 |
| C-011 | Sherpa et al., PRL 136, 186001 (2026) [12] | none | could not open (no record found) | — | kept as unverified; F-06 is Cannot Evaluate |

Valid: C-001, C-002, C-003, C-004, C-005, C-007, C-009, C-010, C-012 (9 sources). `scripts/verify_citations.py` on `citations.json`: 11 matches, 1 without identifier (C-011); no correction or retraction reported. Each confirmed quotation was compared with the opened text (C-004, C-002, C-003, C-010 in full text; C-001, C-005, C-007, C-009, C-012 in abstracts). In C-010 the "≈" signs of the source are rendered as "=" in the quotation, noted in the entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03 | b = 17.46 Å from (060) | 17.46 Å | d = 1.5406 / (2 sin 15.35°) = 2.910 Å; × 6 | yes |
| B-03 | b = 17.43 Å from (080) | 17.43 Å | d = 1.5406 / (2 sin 20.7°) = 2.179 Å; × 8 | yes |
| B-08 | t ≈ 53.5 nm from fringe period 0.165° | 53.5 nm | 1.5406 Å / (0.165 × π/180) = 535 Å | yes |
| B-07 | a − c = 0.024 Å, 0.55 % ([5]) | 0.0236 Å, 0.55 % | 4.2818 − 4.2582; / 4.27 | yes (corrected from 0.56 %) |
| B-07 | quoted a − c = 0.005 Å | 0.005 Å | 4.273 − 4.268 | yes |
| C-01 | midpoint ≈ 0.95 K | ≈ 0.95 K | half of ≈ 69 µΩ cm read from Fig. 1f | yes (figure reading) |
| C-04 | onset-to-zero ≈ 0.22 K | 1.05 − 0.83 = 0.22 K | figure reading | yes |
| C-05 | [11] width ≈ 0.04 K | 0.04 K | 2.0 − 1.96 K | yes |
| E-01 | Cmmm-like box ≈ 2.6 nm | 2.64 nm | 124 px / 235 px × 5 nm | yes (figure reading) |
| E-01 | arrow spacing ≈ 0.43 nm ≈ b/4 | 0.434 nm; b/4 = 4.37 Å | 20.4 / 235 × 5 nm | yes |
| D-04 | mismatch with MgO ~1.4 % (implicit in "≈ 4.27 vs 4.21 Å") | 1.38 % | (4.27 − 4.212)/4.212 | yes |

## 3. Quotations

All 39 claim texts were compared programmatically with the paper's text (whitespace, line-break hyphens and the degree glyph normalized): 37 matched directly; B-07 differs only in the Å glyph encoding of the extraction and D-03 only by a page number inserted by the page break. All are verbatim. Locations were checked against the printed page numbers.

## 4. Consistency

Verdict, severity and confidence of every claim were compared between the Phase 3 blocks, the synthesis Appendix A and `claims.json` (generated from the same working table and re-read against the Phase 3 files): no differences. Verdict counts: 23 Supported, 13 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| E-01, E-02 (M1) | Fig. 3(a) shows that Cmcm [001] (green/blue motifs) differs from Cmmm [001] (pink/red), and the arrows in the upper region are pink/red, so the Cmcm [001] alternative was considered. | yes, in E-01 and E-02: the distinction is drawn in the models and arrows, but no image of the region is compared with a Cmcm [001] model or simulation, the transition region mixes motifs of both viewing directions, and the region is ≈ 1.5 unit cells in one image. The claim is worded "consistent with", which is why the verdict is Partially Supported rather than Unsupported. | none |
| E-04 | "Examination of the TEM images" implies more images were examined than shown. | yes, in E-04: the number is not stated, so predominance cannot be assessed beyond the images shown. | none |
| C-03 (M2) | XRD shows no secondary crystalline phase and TEM shows LaNiGa2 throughout, so the superconductor must be LaNiGa2; reduced Tc is common in films. | yes, in C-03: XRD cannot detect amorphous or minor phases and its detection limit is not stated; TEM samples small regions; no Hc2 or composition is given. The verdict already credits the plausibility (Partially Supported, not Unsupported). | none |
| F-07 | The paper is a first report; a platform claim is forward-looking. | yes, in F-07: the narrower statement (films can be grown with a ~1 K transition) is credited. | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | a − c percentage stated as 0.56 % | 0.55 % | 03_scrutiny/group_B.md | B-07 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was found in error; the three unverified sources are marked as such wherever used).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-006 ([9]): the Cmcm lattice parameters attributed to [5, 9, 10] (B-07); the review's finding is that [5] gives different values, which rests on C-004.
- C-008 ([8]): dHvA support for nodal structures (A-04), which is also supported by C-004, C-005, C-007.
- C-011 ([12]): NQR Hebel–Slichter result (F-06, Cannot Evaluate).
- Also unchecked within confirmed sources: the 12.7 meV/atom value of [6] (F-03, Cannot Evaluate) and the Cmmm lattice parameters of [10] (B-07).
