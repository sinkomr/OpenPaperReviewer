# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had a result of error or could not open.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001 to C-015 (15 sources). The arXiv texts of 13 were downloaded again in this phase and each recorded quotation was found in them by a text match. C-005 and C-006 were read as abstracts (OpenAlex record). Records were checked with `verify_citations.py`: 15 of 15 match on the journal DOI. A first pass on arXiv identifiers flagged six year differences (preprint year against journal year), and one DOI supplied in this phase for C-007 was not found and was replaced before the final pass; neither was an error in the review.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, I-1: PNR visibility from the veto | 52.4–52.5 % | 52.5 % | 1 − 0.537 × 0.769/0.869 | yes |
| D-02: dip with no interference | 11.5 % | 11.5 % | 1 − 0.769/0.869 | yes |
| D-01, topic 2: predicted f_HIGH at zero delay, five μ and 0.56 | within 0.01 of measured | 0.053, 0.083, 0.133, 0.203, 0.319, 0.234 | counting model re-implemented; x fixed from the far value | yes |
| Topic 2: same estimate with interference, x = 0.26 | 0.234 | 0.235 | phase average | no, corrected |
| Topic 2: distinguishable PNR "visibility" | 11.8 % | 11.9 % | same model | no, corrected |
| Topic 2: far-normalized visibilities, x = 0.26 | 50 %, 56 % | 49.9 %, 55.9 % | same model | yes |
| B-02: far HIGH fraction with 10 dB loss | about 0.03 | 0.028 | x = 0.056 | yes |
| B-02: η needed for Y11 = 0.448 | 0.95 | 0.947 | sqrt(0.448/0.5) | yes |
| E-02: bounds | 77.7 %, 90.9 % | 77.7 %, 90.9 % | 1 − 0.10020/0.44841; 1 − 0.04081/0.44943 | yes |
| E-03 | 6 %, 25 % | 6 %, 25 % | 0.106/0.100; 0.051/0.041 | yes |
| F-05 | 19 % | 19.2 % | 20.9/17.53 | yes |
| C-02 | 461.0 ± 19.9 ps, 52.4 ± 1.0 % | same | mean and sample standard deviation | yes |
| C-08 | 3.9, 2.5, 32, 16.5 % | 3.8, 2.4, 32, 16.5 % | ratios of rounded plot values | yes, within rounding |

Figure readings checked on 300–600 dpi renderings: Fig. 2b and 2d (values at ±550 and ±3000 ps), Fig. 3, and the Fig. 5 key-length end values (about 20.9 and 17.5 Mbit).

## 3. Quotations

All 33 claim texts match the paper's text exactly (`build_claims.py --paper`). No mislocated quotation was found among those behind the Major findings.

## 4. Consistency

`claims.json` was built from the registry and the blocks. The D-02 row of the synthesis table and headline table were updated with its block. `build_claims.py` reports no problem.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 (was Critical) | "These observations" follow the decoy result, whose dip also improves and does not use a mismatched reference; a single-pair coincidence is never vetoed | partly: E-02 accepted the tightening, the D-02 block did not address Fig. 4 | verdict lowered to Partially Supported; severity lowered to Major | Conclusion p. 13 (sentence before the claim) and §3 pp. 8–9, Fig. 4a,b. A narrower form survives: rejection gives a deeper processed curve and a tighter decoy bound. Better interference is still not shown |
| D-01 | The model includes overlapping electrical pulses, and the veto is meant to act near zero delay | yes | none | — |
| D-03 | The text says only "apparent" coherence | yes: the hedge does not say the width comes from the veto rate | none | — |
| D-04 | The Section 4 model also shows a wider delay window | yes | none | — |
| B-01 | Two modulated arms, 50 km each, and a near-50 % threshold dip | yes | none | — |
| B-02 | "Effective photon-number statistics" may include the losses | yes: that would not explain the HIGH fraction | none | — |
| E-02 | Vetoing multi-photon events legitimately tightens the bound | yes | none | — |
| E-05 | Model curves are close to the data and the model is in S4 | yes: S4 was not available | none | — |
| F-01 | The gain is physically plausible and the model is in S5 | yes | none | — |

The lowering of D-02 is a judgement that experts could weigh differently: a reader who takes "HOM interference profile" to mean only the measured curve of Figs. 2 and 3 could keep it Critical. After the change the review has no Critical finding. The evidence against the curve-based improvement (issue I-1) is unchanged.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-02 did not answer the decoy-bound reply, and a narrower form stands | block rewritten; I-1 moved to Major; headline table updated | 03_scrutiny/group_D.md, 06_synthesis.md, 05_methods.md | D-02 | yes: Unsupported/Critical to Partially Supported/Major |
| 2 | The D-02 literature step argued the 50 % bound from the fixed sum of port intensities alone, which is not sufficient | reason restated through the average over relative phase | 03_scrutiny/group_D.md | D-02 | no |
| 3 | Two rounded model values | 0.234 to 0.235; 11.8 % to 11.9 % | 05_methods.md, 03_scrutiny/group_D.md | D-01 | no |
| 4 | A matched-reference comparison was missing from the counting estimate | added: threshold and PNR both 50 % within 0.2 points | 05_methods.md, 03_scrutiny/group_D.md | D-02 | no |
| 5 | Citations table and status lines not yet written | `citations.json` written with journal DOIs; statuses and verification line set | citations.json, 06_synthesis.md, run.json | — | no |
| 6 | Limits said "several" sources were abstract-only | two, named | 06_synthesis.md | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none.
