# Verification log

Done in a fresh context: yes
Web access: yes

Phase 7 had the review's files and the paper, not the writer's reasoning. Sources read in preprint full text were read from the copies saved in the run's work folder; abstracts for abstract-level entries were retrieved again through OpenAlex (C-010 from its arXiv preprint).

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Farhang et al. 2023 | full_text | error | unsupported | cited for trapped flux without saying the authors found their Kerr remanence not dominated by it; E-05 and methods reworded |
| C-020 | Wiesendanger 2009 | abstract | error | unsupported | abstract states no calibration requirement; cited as a review of the method only; removed from the basis of A-05, A-06 |

Valid: C-001 to C-008, C-010 to C-012, C-014 to C-019, C-021 (18 sources). There is no C-013. The record lookup matched all 20 identifiers (C-005 and C-009 titles compared by hand); notices: corrections on C-015 and C-016.

Refs. 43, 44, 45 and 48 of the paper are mentioned in the review as not opened; no statement of the review rests on them and they have no entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, C-04 | 36% | 36.2% | (55.5 − 26)/81.5 | yes |
| C-02, C-04 | 31% | 31.0% | (57 − 30)/87 | yes |
| C-02, C-04 | 26%, 16% | 25.7%, 15.6% | (43 − 25.4)/68.4; (37.5 − 27.4)/64.9 | yes |
| C-04, F-01 (Cr tip) | about 9-12% | 9.4%, 11.5% | (55.5 − 46)/101.5; (60.5 − 48)/108.5 | yes |
| D-08 | half-widths 0.24, 0.23 T | 0.24, 0.225 T | (0.33 + 0.15)/2; (0.12 + 0.33)/2 | yes |
| E-07 | 1.29 T; 5.2 T | 1.29 T; 5.17 T | 0.374/(2 × 2.5 × 0.05788); 2 × 0.374/(2.5 × 0.05788) | yes |
| D-02 | minimum about −0.45 near +15 mT | −0.45 | tanh(1.5) × tanh(−45/82.5) | yes |

Figures 2g, 2i, 3b, 3c, 4c, 4d, 4g and 4h were rendered at 300 dpi. The readings behind I-2, F-04 and C-04 (25.4 and 27.4 nS minima; 35.7/39.7 and 45/38 nS at zero field) agree within reading error.

## 3. Quotations

All 44 claim texts were matched mechanically against the pdftotext output: 44 exact. Source quotations are in `citations.json`. One registry line was wrong: E-01's sentence carries no citation to refs. 34 and 36.

## 4. Consistency

The 44 rows of the synthesis table agree with `claims.json`, built from the registry and the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 (Major) | Ref. 34 shows that a zero-energy Shiba state has no contrast after setpoint compensation, also with particle-hole asymmetry, and the compensation is tested | no: the review's counter-argument from unequal weights was wrong for the cited model | severity lowered to Minor; verdict kept | p. 3, Fig. 2f, with ref. 34 (p. 3 and Fig. 2k): the premise stands in that model with the setpoint condition tested; what is missing is a stated caveat (spin-conserving impurity) |
| F-02 (Major) | The sentence claims evidence, not proof; the spin contrast passes a test a zero-energy Shiba state fails | no: the review itself said the data "add a line of support" | verdict raised to Supported | p. 3 (Fig. 2f) and Figs. 2g-j; p. 6, "spin-polarization evidence": the data give the evidence the sentence claims |
| F-01 (Major) | The body calls the state a 'candidate MZM' (p. 2) | yes, after rewriting | none; reasoning corrected | the abstract states the identity without the hedge |
| F-03 (Major) | The spin test excludes YSR states, the usual trivial candidate | yes | none; wording corrected | — (no trivial zero-energy state measured; priority claim is for trivial states generally) |
| E-05 (Major) | The offset follows the tip, and the gap protects the moment against relaxation (p. 5-6) | yes for the offset; the loop width stays untested | none | — |
| F-04 (Major) | Zero-field spectra after ±1.5 T differ with both Cr tip states (Fig. 4c,g) | yes: two states shown; retention, cycling and a flux control are not | none | — |
| C-04 (Major) | Against the 46% limit the paper quotes, 38% is near the maximum; no conclusion of the abstract or summary uses "near-maximal" | the limit objection yes; the severity no | severity lowered to Minor; verdict kept | Abstract and p. 6 claim only "pronounced" spin polarization, which Figs. 2g-j support without any tip limit; no registry claim depends on C-04 |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-01 said the premise fails when electron and hole weights differ; in the cited model it does not | argument replaced by the model's real assumptions (no spin-orbit coupling, single impurity, setpoint window) | group_E, group_F, ref_34, 05_methods, 06_synthesis | E-01, F-01, F-02, F-03 | E-01 severity Major to Minor |
| 2 | F-02 judged narrower than written although the review's strongest reading restated it | block rewritten; headline table, section 1 and section 2 updated | group_F, 06_synthesis, 05_methods | F-02 | Partially Supported (Major) to Supported |
| 3 | C-04 rated Major although no conclusion depends on it | moved from main problems (former third item) to minor points | group_C, 06_synthesis | C-04 | severity Major to Minor |
| 4 | C-009 described without its own finding on trapped vortices | reworded | group_E, 05_methods, 06_synthesis | E-05 | no |
| 5 | C-003 cited for pinned-vortex hysteresis without the authors' distinction | distinction added | group_E | E-05 | no |
| 6 | E-09 omitted that ref. 36's finite-energy adatom states did respond to ±20 mT | added | group_E | E-09 | no |
| 7 | C-020 cited for a requirement its abstract does not state | reworded; removed from two bases | group_A, 05_methods | A-05, A-06 | no |
| 8 | registry gave refs. 34 and 36 as cited at E-01's sentence | corrected | 02_claims_registry | E-01 | no |
| 9 | figure crop cut off the legends | re-cropped with legends | figures/fig2g_2i.png | C-04 | no |

Final sweep: after corrections, a search of the phase files found no remaining use of a source in the way marked as an error. The open question Q-5 in `00_extraction.md` is left as asked at intake; the answer is correction 1.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Abstract-level access only for C-008, C-010 to C-012 and C-014 to C-021; preprint versions were read for C-001 to C-007 and C-009.
