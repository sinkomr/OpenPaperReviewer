# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Checkelsky et al., Phys. Rev. B 86, 180502 (2012), read as arXiv:0811.4668v2 | full_text | error | unsupported | patched C-04, C-05, synthesis I-7 and a methods sentence; verdicts stand on the paper's data and arithmetic |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-011, C-012, C-013 (12 sources). All 13 records match the public record (`verify_citations.py`). C-007, C-009 and C-010 were checked against the full texts; the other ten against their abstracts, fetched again. The stored quotations of C-008 and C-011 were extended to cover the statements attached to them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03 bounds | −0.062, +0.022, 0.0165 T⁻¹ | same | µ values of Table I; (nh µh² − ne µe²)/(nh µh + ne µe) | yes |
| C-03 ratio | 11 × bound | 11.3 | 0.244 / 0.02165 | yes |
| D-02 fit | Δ2 = 0.22, rms 1.0 %; free exponent 3.05 | same | `fit.py` rerun; end points checked against Fig. 4b | yes |
| D-02 phonon-only series law | 2.4 % | 2.4 %, but with b = 7.8 W K⁻⁴ m⁻¹, a boundary path of about 1.1 mm | b / (8.6 × 2400 / 3); sheet is 83 µm thick | number yes, inference no |
| D-02 bounded series law | (new) | 13 %; 3.3 % with a linear term; 72 % at 10 µm | refit with b ≤ 8.6 × 2400 × ℓ / 3 | — |
| D-06 crossover | 2.85 K | 2.85 K | solve f(1.95)/f(0.22) = κne/κnh | yes |
| D-07 two-band sign change | 3.7 K | 3.72 K | f ratio = ne µe²/(nh µh²) | yes |
| B-02 phonon share at 0.7 K | 18 % | 18 % | 0.028 / 0.158 | yes |
| E-01 sign-change temperatures | 1–1.4 K | 0.8–1.4 K | Fig. 3b at 900 dpi | corrected |
| E-04 Sample 2 κxy | 1.5–3 mW/K m | 1.1–2.1 mW/K m | 0.75 ‰ × κ of 1.45–2.8 W/K m | corrected |
| D-04 entry field | 0.09–0.12 Hc1 | 0.091–0.123 | tanh √(0.36 or 0.67 × 0.083/3.6) | yes |
| D-03 H*/Hc2 | 0.16 | 0.159 | (0.22/1.95 × (6.77/0.154)^(1/3))² | yes |
| A-04 excess | 19 % | 19 % | 6.62 / 5.56 | yes |

## 3. Quotations

All 35 registry claim texts were matched by `build_claims.py`: 29 exact, 5 as words only (A-03, A-04, C-01, D-02, D-04, checked by hand, correct), and 1 not found (B-01, a hyphenated line break; correct by hand). Page locations of the scrutiny quotations were checked against page-by-page text. None was mislocated.

## 4. Consistency

No verdict, severity or confidence differed between blocks, synthesis table and `claims.json` before the corrections, or after rebuilding. Appendix B was updated for C-010.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 | The low-field kink is uncertainty | yes, in part | none: positive values persist from 0.1 to 0.4 kOe in Figs. 2h and 3a | — |
| C-01 | 0.3 kOe is the intrinsic regime | yes | none; wording corrected (the ratio stays positive there) | — |
| C-02 | κ(T) fit and Sample 2 also point to two gaps | yes (D-02, E-04) | none | — |
| C-03 | "Balance" means gap-weighted contributions | yes: no weighting exceeds the bound | none | — |
| C-04 | κxx falls, so paths do not grow | yes | none; source description corrected | — |
| C-05 | Two bands explain the shape | yes | none; source description corrected | — |
| D-02 | 10 µm grains limit phonons to about 15 % of κ at 0.7 K, so another channel is needed (Fig. S1; p.5) | no; the 2.4 % alternative needed an unphysical boundary path | answered with evidence; alternative corrected. Verdict and Major kept: the value still rests on an assumed law and model without uncertainties | — |
| D-08 | The temperatures are close | yes | none | — |
| E-01 | "Onset of the sign reversal" means the start of the decrease | partly | verdict lowered (Contradicted to Partially Supported), severity lowered (Critical to Major), confidence High to Medium | p.5 ("begins to decrease upon cooling at 0.3 kOe") and the arrow in Fig. 3b: a downturn near 3 K survives as a weaker form of the comparison; a sign reversal there does not |
| E-02 | The fit works only with the minority-band weight | no | answered: the weight does not fix carrier sign; Critical kept | — |
| E-04 | The coefficient is no larger in the phonon-rich crystal | no | answered: the fields compared differ; Major kept | — |
| F-02 | New data plus a fit settle the question | yes | none | — |
| F-03 | Niobium shows a hidden gap, so others may | yes: one material gives no frequency | none | — |
| F-04 | The method gave a result here | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-01 judged on one reading of "onset" | Narrower statement stated | group_E, synthesis | E-01 | yes: Contradicted/Critical to Partially Supported/Major |
| 2 | E-05 quoted a sentence without its setting (about 1.5 K) | Judged in context | group_E, methods, synthesis | E-05 | yes: Contradicted to Partially Supported; Minor kept; High to Medium |
| 3 | Phonon-only alternative (2.4 %) needed a mean free path larger than the sample | Bounded fits reported | group_D, methods, synthesis | D-02 | no |
| 4 | C-008 cited without saying weak deformation gives the paper's T³ form | Both regimes stated | group_D, methods, synthesis, citations | D-02, D-05 | no |
| 5 | C-010 misdescribed | See Sources | group_C, methods, synthesis, citations | C-04, C-05 | no |
| 6 | Sample 2 control compared at fields not stated; κxy range too high | Fields and values stated | group_E, methods, synthesis | E-04 | no |
| 7 | Sign-change temperatures 1–1.4 K | 0.8–1.4 K | group_E, synthesis | E-01 | with 1 |
| 8 | C-01 said the text calls 0.1 kOe the intrinsic field (it says 0.3 kOe) | Reworded | group_C | C-01 | no |
| 9 | F-06 listed as evidence for the main gap | Separated | synthesis | F-06 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. C-010 is now marked corrected and is used only for what it says.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Ten sources were read as abstracts only. The paper's reference [31] (specific heat) is not a source of the review and was not read.
