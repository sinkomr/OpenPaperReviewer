# Verification log

Done in a fresh context: yes
Web access: yes (some publisher and repository hosts refused by network settings)

## 1. Sources

No source was found in error. All DOI records were looked up with verify_citations.py (14 of 14 match). Abstracts were re-fetched from OpenAlex and recorded quotations matched; C-007 (arXiv full text) and C-010 (arXiv full text) were matched in the local copies; C-001 was checked in the published full text.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-015 | Ueno et al., Interactions 245, 71 (2024) | metadata | could not open | none | stays unverified; no verdict rests on it |

Valid: C-001 to C-011, C-013, C-016 (13 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, Fig. 7b half points, 0/1/3/5/7/11 T | 7.7, 6.9, 5.5, 4.65, 3.7, 2.1 K | 7.6-7.9, 6.75-6.9, 5.4-5.5, 4.4-4.7, 3.3-3.65, about 2.0-2.15 K | colour-separated pixel digitization of the embedded image; half of rho at the printed onset and at onset + 1 K | yes, except 11 T is marginal (reached only by the lowest points; not reached at 40%) |
| D-02, "40% or 60% moves them by under 0.3 K" | all fields | not true at 11 T | as above | no; removed |
| D-02, parabola through six points | 10 T | 9.8 T (least squares in H) | H0(1 - (T/Tc)^2) | yes; no longer used |
| D-02, Fig. 7a against Fig. 8a | agree | agree within about 0.5 K | same method on panel a | yes |
| E-05, Fig. 10 zero resistance, x = 0 / 0.22 / 0.13 GPa | 4.85, 4.9, 5.6 K | 4.8, 4.9, 5.6 K; 0.42: 6.5 K | log axis, T = 10^((820 - y)/261.5) on the displayed image | yes, but the 0.42 value had been left out |
| E-05, magnetic onset | 6.3, 5.6, 5.3 K | 6.3, 5.6, 5.3 K | as above | yes |
| E-05, resistive onset | 5.65, 7.5, 5.6-6 K | 5.7, 7.5, 5.8-6.5 K (0.13 GPa symbol partly hidden) | pixel box of the symbol | partly; corrected |
| B-04, N along b / c | 0.24, 0.32, 0.34, 0.28 / 0.74, 0.65, 0.57, 0.69 | same; Na + Nb + Nc = 1 | Aharoni expression, independently coded | yes |
| B-04, 2 K fractions | 0.90, 0.85, 1.12, 0.33 (b); 0.62, 0.66, 0.89, 0.29 (c) | same | m = f0/(1 - N0 f0); f = m/(1 + N m) | yes |
| B-04, prolate formula for 0.42 | 0.453 | 0.46 with the paper's approximate formula | Na = (ln 2q - 1)/q^2, q = 3.375 | corrected; 0.46 is within 0.48(2) |
| C-02, curve zeros and fixed-Tc refit | 4.8, 4.5, 4.1, 5.2 K; Hc1(0) 2.6, 25, 2.8, 4.4 Oe | 4.8, 4.5, 4.1, 5.2 K; 2.5, 25.3, 2.8, 4.4 Oe | unweighted least squares on read points | yes |
| C-03, field at sqrt(dM) = 1, 2 K | 39; 12, 12, 24 Oe; ratio about 3 | 39; 12, 13, 23 Oe; ratios 1.7-3 | read from Fig. 5 | ratio corrected |
| E-02, plotted positions | 0.15, 0.27, 0.47, 0.58 | same | Fig. 9 pixel positions; they sit at the volume-axis values | yes |
| A-01, halogen per Ga | 0.36, 1.44, 1.94, 0.46 | same | sums of Tables 2-5 | yes |

## 3. Quotations

All 32 claim texts were compared mechanically with paper_clean.txt: 30 exact, 1 as words only (D-05), 1 not found (D-03). D-03 and D-05 were checked by hand: both are verbatim in Sec. 3.2; an equation fragment and symbols defeat the match.

## 4. Consistency

claims.json was rebuilt from the registry and the blocks with build_claims.py after all edits. Synthesis Appendix A, Section 9 and the group summaries were updated to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 (Critical) | Midpoints use the normal-state value just above each transition (Sec. 3.2); the 11 T point is at the edge of the data; near Tc the 0.42 curve falls faster than the 0.22 curve | partly | answered with evidence (7 T midpoint; 90% criterion at 11 T; comparison with Fig. 7a); wording of the 11 T bound qualified; verdict and severity kept | — |
| E-05 | Both resistive criteria are lowest at or next to x = 0 with higher values on both sides; [18] zero-resistance values agree | no | verdict lowered (Unsupported to Partially Supported), severity lowered (Critical to Major), confidence Medium | Fig. 10 (zero-resistance and onset symbols): a narrower, resistive-Tc form of the claim is shown |
| D-05 | Caveat "phenomenological" (Sec. 3.2) | yes | none; reasoning adjusted for the marginal 11 T point | — |
| A-04 | Sec. 3.1 mentions a further SCXRD refinement in [20], so Table 6 xc may be a re-analysis and the method statement is true | no | verdict lowered (Contradicted to Partially Supported), confidence Medium; severity kept | Sec. 3.1, paragraph on [18] and [20] |
| B-04, B-06 | The correction is named as uncertain; conclusions do not depend on it | partly | severity lowered (Major to Minor) | Sec. 3.2 ("uncertainty in the demagnetization correction because its sensitivity to the actual crystal geometry"); bulk superconductivity and the low 0.63 fraction survive every N considered |
| C-02 | The curves match at low temperature and the dome does not depend on the fit | no | severity lowered (Major to Minor) | Figs. 5, 6 and Sec. 4: the maximum at 0.24 survives a refit with measured Tc (25 Oe against at most 4.4 Oe) |
| C-04 | The paper says the microscopic origin is unclear, and the conclusion does not say "intrinsic" | no | severity lowered (Major to Minor) | Sec. 4 states only "strongest resistance to initial magnetic-flux penetration" |
| E-10 | The unified diagram rests on the 1.22 GPa correspondence, not on this one | no | severity lowered (Major to Minor) | Sec. 4, last paragraph: the correspondence used is P = 1.22 GPa with x = 0.63 |
| E-09 | Sec. 3.3 states the mapping rests on similarity alone and the claim says "suggesting" | partly | none: the compared curves are not shown, which the caveat does not cover | — |
| E-07 | Sec. 1 itself credits [18] with the upturn | yes | none: the abstract's "previously identified only ... under physical pressure" is a headline statement that must be narrowed | — |
| A-01 | Sec. 2.1 explains that WDS resolves the earlier overlap | yes | none: EPMA totals still do not close | — |
| D-01 | The paper states that the 0.63 value is from [30] | yes | none: headline wording must be narrowed | — |
| A-03, C-01, C-03, E-02, E-03, E-04, E-06, E-08 | Hedged wording in Secs. 3.2-3.3 and data promised in [20] | yes | none: each still lacks evidence a conclusion uses | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "Hc2 at least 11 T" rested on a marginal point stated without caveat; the 40-60% robustness statement was false at 11 T | Qualified; 7 T and 90% arguments added | group_D, synthesis | D-02, D-05 | no |
| 2 | E-05 finding omitted the 6.5 K zero-resistance point at 0.42 and said no criterion shows a minimum | Rewritten | group_E, synthesis, ref_18 | E-05 | yes: Partially Supported, Major, Medium |
| 3 | A-04 judged the method statement contradicted | Narrowed to the unexplained Table 6 values | group_A, synthesis, ref_18 | A-04 | yes: Partially Supported, Medium |
| 4 | Severities higher than the rubric's tests | B-04, B-06, C-02, C-04, E-10 to Minor | group blocks, synthesis | as listed | severity only |
| 5 | Prolate-formula value for 0.42; Hc1 raw-data ratio | 0.46; 1.7-3 | group_B, group_C, synthesis | B-04, C-03 | no |
| 6 | Volume fraction in [14] described only in part | Rise at 0.13 GPa then fall at 0.32 GPa, opposite to Fig. 10 between those points | group_E, synthesis, ref_14 | E-06 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-015 (Ueno et al. [13], metadata only): no verdict rests on it; the review only says it was not reached. Refs. [28] (x = 0 Hc2, about 13 T), [19] and [20] were not opened and are listed as limits.
