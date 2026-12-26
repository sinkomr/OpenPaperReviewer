# Verification log

Done in a fresh context: yes
Web access: yes

Scope note: records were looked up again in this phase; source quotations were matched against the copies downloaded in Phase 4 (same run). No source was downloaded again.

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Berwanger et al. 2020 (ref. 21) | metadata | could not open | — | stays unverified; C-07 (Minor) does not rest a verdict on it |
| C-009 | Sader and Jarvis 2004 | metadata | could not open | — | stays unverified; D-07 now cites the paper's own statement beside it |
| C-011 | Gotsmann et al. 1999 (ref. 17), missing from the table until this phase | metadata | could not open | — | entry added as unverified |

Valid: C-001, C-002, C-004, C-005, C-006, C-007, C-008, C-010 (8 sources). Each recorded quotation was found in the downloaded text. C-008 supports the statement only in part (note updated). The 10 records in the table before this phase and the paper's 24 references all matched their records.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, C-03, C-04 | direct 3.64σ, iterated 0.84σ; 51 / 22 / 11 above 1 / 1.5 / 3σ; max 25.8σ | same | parsed captions of R5-R149 (145 curves, R5 entered by hand) | yes |
| C-03, C-04 | spread 8.68 → 0.38 pN; 21 above 5 pN; 3 above 50 pN; max 240; fell in 137, not in 8 | same | same parse | yes |
| E-05 | spread ratio "23 times" | 22.8 from rounded medians; paper gives 22.5 | 8.68/0.38 | replaced by the paper's 22.5 |
| E-05 | 4.3, 1.5, 2.5, 1.1 times | same | 3.64/0.84; 1.15/0.77; 9.15/3.64; 3.94/3.55 | yes |
| B-04 | three techniques within 0.03 pN in all six cases | DMT benchmark differs by 0.16 pN | 1.06 − 0.905 (SI Table 5) | no; corrected |
| B-05, B-06 | SI Table 5 errors; 3.39 against 1.31-1.94 pN | same | read from Table 5 and Note 5.6 | yes |
| D-07 | A ≈ 280-300 pm at d ≈ 0.1 nm; 12-18% | ≈ 295 pm at 0.09 nm, ≈ 310 pm at 0.18 nm; 9-14% | inset rendered at 1200 dpi; (341 − 310)/341 = 9%, (341 − 295)/341 = 13.5% | no; corrected |
| D-07 | 6-18%, 0.3-1 nN, 40-60 pm | 4-14%, 0.25-0.8 nN, 30-45 pm | s·ΔA/A with s = 0.5-1 gives 4.5-14%; × 5.48-5.95 nN; ΔA = 31-46 pm | no; corrected |
| D-02 | 5-6 times scatter | 5.3 and 6 | 111/21; 60/10 | yes |
| C-07 | 7.03, 30.4, 21.8, 0.44 pN; matrix 0.58 | same | repository Figs. R225-R228 | yes |
| E-02 | coverage 78-93%, pointwise 85-87% | same | repository R2.6 | yes |

## 3. Quotations

All 41 claim texts were matched by `build_claims.py --paper` against the plain-text extraction: 39 exact. A-03 and E-01 were not matched because of line-break hyphens ("noise-free", "open-source"); both were checked by hand on pp. 6 and 7 and are verbatim and correctly located. The other paper quotations behind Major findings and the D-07 and cosmetic items were matched.

## 4. Consistency

`claims.json` is built from the registry and blocks. Before the corrections below, synthesis and blocks agreed. `blocked_by: C-03` on E-03, E-05 and E-06 was removed: each also fails on grounds of its own, and the rubric lists a blocker only when the claim fails only because of it. `depends_on` keeps the link.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 | The step limit is set by the 4 pm grid, and iteration improves the matrix method on the kink and benchmark | partly | answered with evidence; Major kept (the sentence still needs narrowing by method) | — |
| B-06 | The Hertz-offset floor comes from the data's own precision; the noisy spread stays at the piconewton level | partly | answered with evidence (note added); Major kept | — |
| C-03 | SI Note 5.2 labels the values as medians; closure is "close to the noise" in every class; a good fit scatters around 1σ | partly | wording now leads with 1.5σ and 3σ counts; Major kept: the main text says neither "median" nor how many curves fail | — |
| C-04 | "within their calibration" already conditions the statement | yes | none; Major kept: 21 curves keep a formula spread above 5 pN | — |
| C-06 | Per-curve results are in the repository document | yes | none; no published values are compared there | — |
| E-01 | A preprint; the software is documented in R5 and code follows on publication | yes | none; no code or ancillary file can be obtained from this version | — |
| E-03 | "Whatever" refers to the choice of formula, and the stability limit is stated on p. 7 | partly | block now answers it and drops A-04 and A-05 as counterexamples (they are rejected variants, not the loop); Major kept because of the measured curves far above noise | — |
| E-05 | Closure does improve by orders on synthetic tests, some with noise | no | wording corrected ("noise-free only" was too narrow); Major kept: the sentence includes experiments | — |
| E-06 | Median agreement is 0.38 pN and the limits are stated later | yes | none; Major kept: the abstract states no qualification | — |
| E-07 | The sentence claims only an advance; known-truth emulations with noise show error removed; limits are stated | no | verdict raised to Supported (severity none) | SI Note 5.3 (noisy emulations, 9.15 → 3.64 pN, 103 of 136) and p. 7 (calibration, background, tip relaxation left unchanged): the sentence gives no size and claims no calibrated accuracy |
| D-07 | The paper says all reconstructions take the amplitude as constant and that the error is invisible to closure; the Fig. 26 caption gives the fall | partly | severity lowered Major → Minor | p. 5 ("All reconstructions take the amplitude as constant"), p. 7, SI Note 14.7, SI Fig. 26 caption. The correction, agreement and closure statements are comparisons within that stated model and no headline claim rests on the absolute nN values, so a stated uncertainty leaves the conclusions standing |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-07 amplitude at the minimum misread; summary said the fall of a third was at the minimum | 9-14% at the minimum, a third at the closest point; estimate recomputed | group_D, 00, 05, 06 | D-07 | no; severity Major → Minor, confidence High → Medium |
| 2 | B-04 agreement overstated as 0.03 pN in all cases | 0.16 pN for the benchmark | group_B | B-04 | no |
| 3 | E-05 said large factors cannot occur with noise | soft-cantilever noisy case improves by two orders; summary reworded | group_E, 06 | E-05 | no |
| 4 | "About a third" of curves above noise counted residuals just above 1σ | lead with 22 above 1.5σ and 11 above 3σ | 05, 06 | C-03 | no |
| 5 | E-07 narrowed although the sentence claims only an advance | Supported | group_E, 06 | E-07 | yes, severity Major → none |
| 6 | E-03 cited rejected variants as failures of the loop | removed; reply answered | group_E | E-03 | no |
| 7 | blocked_by used where claims fail on their own grounds | removed | group_E | E-03, E-05, E-06 | no |
| 8 | Ref. 17 cited without a citations entry | C-011 added, unverified | citations.json, group_A, group_E, 06 | A-03, E-07, E-08 | no |
| 9 | B-05, B-06 omitted the paper's counter-evidence | added | group_B, 06 | B-05, B-06 | no |
| 10 | C-002 note did not give the preprint title; C-008 note did not say what "in part" means | notes updated | citations.json | A-01, C-04 | no |

Final sweep: no source was marked as an error. A search of the phase files found no remaining use of the superseded values.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-003 (Berwanger et al.): the −363 pN and −8 pN minima quoted in C-07.
- C-009 (Sader and Jarvis 2004): that the inversion formulas assume constant amplitude (also stated by the paper) and the checklist benchmark P-24.
- C-011 (Gotsmann et al.): that recursive model fitting of the force is older work (A-03, E-07, E-08), taken from C-001.

Verdicts after verification: 21 Supported, 16 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate. Severity: 0 Critical, 9 Major, 11 Minor, 0 Cosmetic.
