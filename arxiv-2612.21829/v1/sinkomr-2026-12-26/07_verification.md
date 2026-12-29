# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Record check (`verify_citations.py`): 11 of 11 records match. Outside sources cited in phases 1 to 6 all have an entry. References named only in the Phase 1 triage as background are the paper's own and support no statement of the review.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Seitz et al. (2019), arXiv v1 | full_text | error | unsupported | B-08 attributed transport "along the organic spacer planes"; the source says along the inorganic layers. Wording patched; verdict unchanged. Its other uses hold. |
| C-010 | Juarez-Perez et al. (2018) | abstract | could not open | — | stays unverified; no finding rests on it |
| C-011 | Khenkin et al. (2020) | abstract | error | unsupported | the quotation does not show that the statement asks for irradiance, atmosphere or humidity; those items are no longer attributed to it (publisher returned 503) |

Valid: C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009 (8 sources). Quotations of C-001, C-003, C-004, C-005, C-007, C-008 and C-009 were matched in the downloaded copies; the abstracts of C-002 and C-006 were fetched again from OpenAlex.

## 2. Numbers

Figures were re-read on pages rendered at 300 dpi.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-10, I-4: doses in Fig. S7 | 2.3, 8.5, 7 µJ/µm² | same | read from the figure | yes |
| C-10: dose from digitised profile | 3.7, 8.7, 7.4 | 3.7, 8.7, 7.3 | P·F(Rf)·tc / ∫2πrF dr to 3 µm (0.344 µm²) | yes (last value patched) |
| C-01: peak and halo irradiance, 6.3 µW | 1.8 kW/cm², 70 W/cm² | 1.83 kW/cm², 73 W/cm² | 6.3/0.344 = 18.3 µW/µm²; ×0.04. Cut at one camera count (0.244 µm²): 2.6 kW/cm² | yes; range added |
| C-02: pump FWHM | 0.36 µm | 0.36 µm | half maximum at r = 0.155 + 0.06×0.11/0.25 = 0.181 µm | yes |
| C-14: Gaussian estimate | good only at 6.3 µW | predicted R 0.33, 0.34, 0.36 µm; observed 0.59, 0.34, 0.73 | σ√(2 ln(I0·t/4)), σ = 0.106 µm | yes |
| C-09: fast speed range | 34–112 nm/s, ×3.3 | same | Fig. 3d; 112/34 | yes |
| C-12 | factor about 5 | 5.4 | 1.9/0.35 | yes |
| C-08 | 22, 47, 125 nm/s; ×15 with threshold | same | 210/14 = 15; 125/22 = 5.7 | yes |
| D-06 | ratio about 9 | 9.7 (mean), 8.9 (median) | 41/4.22; 41/4.6 | yes |
| B-04 | x(200 s) = 8.3 µm | 8.25 µm | (A/2)(√(1+4Bt/A²) − 1), A = 3.87 µm | yes |
| B-07 | 2500 | 2500 | 2.5×10⁻⁹ / 10⁻¹² | yes |
| C-06 | Fig. S2 ΔBIC sum about 310 | 306 | sum of 12 labels; Fig. S6 values sum to about 3000 | yes; S6 added |

## 3. Quotations

All 40 claim texts were matched against the paper's text: 35 exact, A-03 and D-04 as words only, and A-06, C-04 and D-03 not found because they cross a page break or hyphenation. All five were checked by hand and are verbatim (subscripts and symbols aside). The quotations in the synthesis and in the Critical and Major blocks are in the paper at the places given.

## 4. Consistency

No claim differed between its block and the synthesis table before this phase. `claims.json` was built from the registry and the blocks. The synthesis and Phase 5 said Figs. 3c, 3d and S2 show different fits; 3c and 3d agree with each other (at 120°, v_f = 35, v_s = 0.5 nm/s), and the difference is with Figs. S2, S3 and 4b.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-02 (Critical) | Two configurations with restricted access give similar few-nm/s fronts that do not rise with power | partly | answered with evidence; kept Unsupported, Critical | — |
| B-04 (Major) | Coating removes the deceleration, as outside supply predicts | no | answered in block and I-3; kept | — |
| C-01 (Major) | Slow speed does not rise over a 14-fold power range although the halo does; SI states the larger tails | no | severity lowered to Minor | p. 10 and Fig. S1 (mean v_s 1–2.6 nm/s, 1.3–18 µW); SI p. 23 (tails). The conclusion that the laser does not drive the slow front does not rest on darkness, degradation stays near the spot (Fig. 3e, S4), and environment-independence does not depend on it. Only the sentence on p. 8 and the phrase on p. 10 need correcting. |
| C-08 (Major) | A common threshold leaves the ordering with power intact; Fig. 4b agrees | no | answered in block; kept (one flake per power) | — |
| C-10 (Major) | "Approximately" means order of magnitude; far better than the Gaussian | no | answered in block; kept, since a spread of nearly 4 over 14-fold power does not show a common dose, the paper's quantitative support for its mechanism | — |
| D-01 (Major) | p. 8 says only that access is "restricted"; top-face loss is slower than lateral | yes | none | — |
| D-02 (Major) | Coating was done in N2; edges slow tenfold | partly | answered in block; kept | — |
| E-01 (Major) | Bare edges in air decelerate, coated ones are linear and tenfold slower | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Contradicted rested on two upper bounds on jitter, not on a signal-to-noise figure | Unsupported | group_A, synthesis | A-04 | yes: Contradicted → Unsupported |
| 2 | Severity failed the rubric test (see defence pass) | Major → Minor; I-4 narrowed to C-10, C-01 moved to Minor points | group_C, synthesis | C-01 | no (severity) |
| 3 | Comparison of fits with different sharing is a judgement | confidence High → Medium | group_C, synthesis | C-05 | no (confidence) |
| 4 | Source misdescribed | wording patched | group_B, ref_34, citations | B-08 | no |
| 5 | Specific reporting items attributed to a source read as an abstract | attribution narrowed | methods, checklist, citations, synthesis | B-01, E-01 (methods only) | no |
| 6 | Figs. 3c and 3d said to differ from each other | restated; level-12 % against level-15 % observation added | synthesis, methods, extraction, group_C | C-06, C-09 | no |
| 7 | Replies from the paper not addressed | added | group_B, group_C, group_D, group_E, synthesis | B-04, C-01, C-08, C-10, D-02, E-02 | no |
| 8 | Figure crops cut axis labels | re-cropped | figures | C-09, C-10 | no |
| 9 | Minor additions | Fig. S6 ΔBIC (C-06), Gaussian radius check (C-14), 7.4 → 7.3 (C-10), N2 synthesis against air runs (I-1), second quotation for [18] | group_C, synthesis, ref_18 | C-06, C-10, C-14, E-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement that was wrong.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 ([39]): only the statement that it could not be judged. No verdict rests on it. Also recalled and not verified, as marked in the blocks: the expression for the Deal-Grove B (B-06), the in-plane period in the volume estimate (B-08), and gas permeation through polymers (D-02).
