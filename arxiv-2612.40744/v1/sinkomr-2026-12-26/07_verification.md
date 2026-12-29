# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources). All eight records match (identifier lookup). C-001, C-002, C-004, C-006, C-007: quotations or statements matched against the downloaded copies; C-003: quotation confirmed on the PubMed Central page. C-005 (arXiv:1803.00815) and C-008 (arXiv:1112.3371) were opened in this phase, which raised their access and, for C-008, its status from unverified to confirmed.

One statement *about* a confirmed source was wrong: that the companion [62] gave no model waiting-time law or clearance test (see correction 1).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, I-1 | model exponent 1.96 ± 0.03 (1.95 ± 0.06 for t_W ≥ 1) | 1.97 ± 0.03 (1.96 ± 0.06) | log-log fit of the ten listed points, t_W 0.5-2.75 | yes, within error |
| C-02, I-1 | Δt_P/t_W 0.14 to 0.75 | 0.14 to 0.75 | 0.07/0.5; 2.06/2.75 | yes |
| C-02 | linear slope about 0.9 above t_W = 1.25 | 1.07, intercept −0.99 | linear fit, seven points | no; corrected |
| B-01 | polymer 0.87 (0.98 from 1 to 200 s); knit 1.17 | 0.87; 0.97 | log-log fit of listed polymer points (knit points not refitted) | yes for polymer |
| B-02 | 20-fold for 3-fold step; exponent 2.7 | 20.3; 2.74 | 750/37; ln 20.3 / ln 3 | yes |
| B-02 | 29-fold for 10-fold; 1.5; about 21 s at 0.01 | 29.2; 1.45; 20.95 s | 76/2.6; end-point line | yes |
| B-05, I-3 | more than tenfold at comparable steps | about 2 to 3 at matched relative step | Δλ/(λ1−1): polymer t/t_W 1.85, 4.3, 7.5, 10.2 and knit about 0.89, 1.8, 3.1, 3.6 at 0.14, 0.21, 0.29, 0.31 (log interpolation) | no; corrected |
| D-08, I-4 | 0.17, 0.11; measured 1.8, 0.5 | 0.167, 0.111; 1.85, 0.49 | 0.005/0.030; 0.01/0.09; 37/20; 10.5/21.3 | yes; prefactor 2.6 of C-001 had been omitted (0.43, 0.29 with it) |
| C-04 | Δt_lab/t_W,lab = exp(cΔn) − 1 | same | t = exp(cn) | yes, given one global mapping |
| D-02 | +0.085, −0.275, difference 0.36 | same | 0.74−0.655; 0.38−0.655; 0.74−0.38 | yes |

Fig. 3 was looked at again: the plotted points agree with the listed readings.

## 3. Quotations

All 24 claim texts were matched mechanically against the paper: 23 exact, D-02 as words only (checked by hand, symbols correct), none missing. Quoted fragments in the scrutiny blocks, methods topics and synthesis were matched after stripping symbols; none failed. Page locations were checked for the quotations behind E-01, D-06 and B-02: "the hypothesis" is on p. 1, not p. 2 (corrected).

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks, and the synthesis table updated to match. No earlier mismatch was reported. Final counts: 10 Supported, 9 Partially Supported, 3 Unsupported, 2 Contradicted; 8 Major, 6 Minor.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | To first order both are linear; p. 3 gives 1.0 and 1.17 | yes (exponents differ, no uncertainty, knit curves do not collapse) | none | — |
| B-02 | "Linear" describes the semi-log panel; only the growth matters | partly | severity Major → Minor; verdict unchanged | p. 2 "We also observe a growing trend of ∆tP with the strain step amplitude": that statement survives, and no conclusion in the Abstract or Discussion uses a linear step law |
| B-05 | Loading strains differ (0.035, 0.10), so compare relative steps | no | verdict Contradicted → Partially Supported; severity stays Major | Materials and Methods, p. 9-10 (λ1 = 1.035 and 1.10): the tenfold gap shrinks to 2-3; quantitative similarity still has to be narrowed |
| C-01 | p. 5 says no quantitative agreement can be expected | yes (abstract and p. 5 still claim remarkable agreement) | none | — |
| C-02 | Linear past the onset of isophragmic aging; p. 5 allows "slightly faster than linear" | partly | answered with evidence | — |
| C-04 | p. 5 frames the time mapping as an assumption | partly | answered; derivation's assumption and companion Sec. VII.C noted | — |
| C-05 | The model does give non-monotonic relaxation without temperature | yes (holds qualitatively, in the model) | none | — |
| D-07 | "Direction of loading" means the direction of the unloading step | no | answered with evidence | — |
| D-08 | The sentence is about the model ("The analysis of our model reveals"), where only reverse triggers can raise the stress | no (the objections concerned the materials) | verdict Partially Supported → Supported; severity Major → none | Abstract, the preceding sentence; p. 5 and p. 7 (reverse events raise, avalanches reduce the stress), Figs. 4-5. The material question stays under C-05 and E-01; a no-directionality run is an optional control |
| E-01 | It is a stated hypothesis (p. 1) and assumption (p. 8) | partly | none: the abstract states it as fact and C-05 builds on it, so the caveat is not carried through | — |
| D-06 (Contradicted) | "Unstable" means below the current gap, not mechanically unstable | no | verdict Contradicted → Supported; severity Minor → none | p. 8, "an interval of low forward plastic strengths that was previously unstable has become stable" (the forward gap was positive then); Eq. (2) and p. 6 give the shift of reverse strengths below the pre-step gap |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Said no waiting-time law or clearance test was found in [62]; Sec. VII has both, for the mean-field model under other protocols | Reported Figs. 24, 25, 27 and Sec. VII.C; removed the limit | group_C, group_D, group_E, synthesis, ref_62, citations | C-02, C-04, D-04, E-02 | no |
| 2 | "Order of magnitude" difference at comparable steps compared unequal relative steps | 2 to 3 at matched relative step | group_B, synthesis | B-05 | yes |
| 3 | B-02 rated Major | Minor, moved to section 4 | group_B, synthesis | B-02 | no |
| 4 | D-08 judged as a claim about materials | Judged as a claim about the model | group_D, methods, synthesis | D-08 | yes |
| 5 | D-06 read "destabilized" against the paper's own usage | Supported, with a wording note | group_D, synthesis | D-06 | yes |
| 6 | Offset-line slope 0.9 | 1.1 | group_C | C-02 | no |
| 7 | Superposition estimate omitted the empirical prefactor | Added | group_D, synthesis | D-08, E-01 | no |
| 8 | "Hypothesis" located on p. 2 | p. 1 and p. 8 | group_E | E-01 | no |
| 9 | [35] read as abstract; [33] unverified | Both opened and confirmed | ref_33, ref_35, citations, synthesis | E-01 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Journal versions read as arXiv copies are noted in `citations.json`. Refs. [30, 31], which the paper cites for monomer rearrangements, are not used by the review as sources and were not opened.
