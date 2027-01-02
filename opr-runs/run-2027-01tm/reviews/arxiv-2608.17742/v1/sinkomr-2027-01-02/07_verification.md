# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Zheng et al. 2025 | full_text | error | unsupported | patched: the review said "PVD, not MBE" without noting that the source uses an effusion cell in ultra-high vacuum; now "non-epitaxial deposition on glass, called PVD by its authors" |
| C-010 | Hutter et al. 2011 | metadata | could not open | — | kept as unverified; used only in the reference list |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008, C-009, C-011, C-012, C-013 (11 sources). The record lookup matched all 13 records. Quotations of C-001, C-003 to C-007, C-011 and C-012 were matched mechanically against the preprint text; C-008's was read in the preprint text; the abstracts for C-002, C-009 and C-013 were fetched again from OpenAlex.

## 2. Numbers

Values were re-read from `fig4.png` by marker colour and pixel position (two overlapping pairs split by eye). The Fig. 3(b), (c) values were checked by eye against the figure.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01, I-1: residuals of Runs 18–21 | +21.1, −13.2, −13.7, +10.0 | +21.0, −13.3, −13.9, +9.9 | predicted − actual: 69.0−48.0; 62.5−75.75; 59.6−73.5; 72.5−62.6 | yes, within 0.2 |
| E-01: Fig. 4(b) | 21.2, 13.3, 13.9, 10.1 | 21.2, 13.3, 13.9, 10.1 | pixel position on the y axis | yes |
| C-05, I-2: RF MAE | 10.19 | 10.16 | mean of 21 absolute residuals | yes |
| C-02, C-05: mean predictor | 9.92 | 9.91 (21 samples); 10.03 (first 17) | leave-one-out mean | yes |
| C-05: R², r | −0.16, 0.12 | −0.16, 0.12 | 1 − Σ(P−A)²/Σ(A−mean)²; Pearson | yes |
| C-05: bootstrap interval of MAE difference | −2.1 to +2.9 | −2.2 to +2.9 | 100,000 paired resamples | yes, within reading |
| E-01: first 17 mean residual | 9.2 | 9.1 | mean of the 17 blue residuals | corrected to "about 9.1" |
| C-06: points within ±10 | not stated | 10 of 21 | count of residuals ≤ 10 | added |
| B-04, I-6: Eq. (1) on Fig. 2(a) | 84.2 | 84.2 | 0.5·71.45 + 0.25·100·e^(−0.0036/0.5) + 0.25·100·e^(−0.2401/4.5) = 35.73 + 24.82 + 23.70 | yes |
| B-04: other XRD form | 83.0 | 83.0 | S_XRD = 100·e^(−0.2401/2.25) = 89.9 | yes |
| B-04: Fig. 3(b) at 4.22 W | 71.5 | 71.5 | single point at that power | yes |
| D-05: importances sum | 1.00 | 1.00 | 0.41 + 0.37 + 0.22 | yes |
| A-05: score at ratio 2.5 or 3.5 | 61 | 60.7 | 100·e^(−0.25/0.5) | yes |
| D-01: top of the EI colour bar | 0.37 | about 0.38 | tick spacing on Fig. 3(c) | corrected |

## 3. Quotations

All 39 claim texts were matched against the `pdftotext` output. 31 matched exactly and 2 as words only. The 6 not found (B-01, B-03, C-02, D-07, F-03, F-07), and A-02 and C-06, were rechecked with line breaks and hyphens removed: B-01, B-03, C-06, D-07 and F-03 match in full; A-02, C-02 and F-07 are split by a page break and both parts match.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks after the changes; `build_claims.py` reports no problems. The synthesis appendix and headline table were updated to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 (Critical) | Sec. III D tracks the "absolute prediction error" of each new run, which did fall from 21 to 10; Fig. 4(b) could be forward errors, not leave-one-out residuals (for Run 21 the two are the same) | no | verdict lowered from Contradicted to Unsupported; severity stays Critical | Sec. III D, p. 7: the text's quantity is a per-run error, which the data do not contradict; it still does not show that the model improved, since each is a different sample |
| E-03 | same | partly | verdict lowered from Contradicted to Unsupported | Sec. III D, p. 7, Fig. 4(b): single-sample errors neither show nor refute premature convergence, so the conclusion does not survive but is not contradicted |
| E-04 (Critical) | the random-forest curve steps near 3.3 W and the best films lie at 3.4–3.5 W | partly | answered with evidence: no sharp edge in the measured films above or below | — |
| D-01 (Critical) | the best film (84.8, 3.50 W) lies inside the dashed box, and Fig. 3 caption calls the star a proposal, not a growth | no (the best film was not mentioned) | answered with evidence; confidence lowered to Medium; severity stays | — |
| D-05 (Critical) | the statement only reports the fitted importances, and a temperature effect is physically expected | yes, D-05 and I-2 | none | — |
| F-05 (Critical) | 4 guided runs after 17 is far fewer than 24–44 | yes | none | — |
| D-02 | the low scores at 3.40 W may be at flux ratios outside the box | no | verdict lowered from Contradicted to Unsupported | Fig. 3(c), p. 7: circles at 3.40 W sit at flux ratios of about 0.69 to 1.11, partly outside the box, so no score can be placed inside it |
| D-04 | Runs 18–21 at 3.40–3.46 W are within the box's power range | partly | wording corrected | — |
| F-03 | the sentence is about closed-loop, human-free demonstrations; Sec. IV says "pseudo-elemental" | no | verdict lowered to Partially Supported; severity lowered to Minor; confidence Medium | Sec. I, p. 1–2 ("completely remove human intuition from the loop") and Sec. IV, p. 8; the paper's conclusions rest on its own Fe3Sn data, and correcting "single-element" for TiN leaves them as they are |
| F-04 | "active learning framework" means a loop without a human | no | answered: the paper's own growth and characterisation are manual too (Sec. IV); confidence lowered to Medium | — |
| C-01 | the paper says GPR's lower error is a kernel-collapse artefact | partly | verdict lowered to Partially Supported; severity lowered to Minor | Sec. III A, p. 6: the departure is disclosed and the choice of RF stands among non-collapsed fits |
| C-02 | the count of 17 is a slip; Fig. 4(a) says N = 21 | no | severity lowered from Major to Minor | Fig. 4(a) label, p. 8: the values are for 21 growths; with that correction the comparison and conclusions read the same (their lack of skill is judged under C-05) |
| C-04 | sharp boundaries are physically expected | yes | none | — |
| C-05, C-06, C-07 | many points lie near the diagonal; the ±10 band | yes (count added) | none | — |
| C-08, F-01 | the paper states that hardware automation is future work | yes | none (headline claim holds in a narrower form, so Major) | — |
| B-04 | Fig. 2(a) is schematic and "RHEED Quality" may be a label slip | yes | none | — |
| D-07, D-08, E-02 | offered as interpretation of the importances and of Run 18 | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 4(b) values stated to be leave-one-out errors and "contradicted" | matched to Fig. 4(a), method for Runs 18–20 noted as not stated | group_E, synthesis | E-01, E-03 | yes |
| 2 | Robustness called contradicted by scores whose flux is unknown | reworded | group_D, synthesis | D-02 | yes |
| 3 | Best film inside the box not mentioned | added | group_D, synthesis | D-01 | no |
| 4 | Prior-work finding ignored the closed-loop context and Sec. IV wording | reworded | group_F, synthesis, ref_17 to ref_20 | F-03, F-04 | F-03 yes |
| 5 | "Ag work is not MBE" overstated | reworded; C-005 marked corrected | group_F, synthesis, ref_24, citations | F-03 | with 4 |
| 6 | Severity of disclosed or count-only points too high | lowered | group_C, synthesis | C-01, C-02 | C-01 yes |
| 7 | Small numbers (9.2, 0.37) | 9.1, 0.38 | group_E, group_D, extraction | E-01, D-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the corrected statement about C-005; no source is used that was marked nonexistent.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (Hutter et al.), listed only as the paper's reference [26] for sequential model-based optimisation; no finding rests on it. The authors' code and data repository was not opened (access refused in this run).
