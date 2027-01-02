# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has an error or could not be opened. The record lookup returned 7 matches of 7.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). C-001 (the reviewed paper's ref. [19]) was rechecked in the arXiv:2201.11261v3 text for the pump-selection sentence that I-2 rests on; C-003 was reread as its OpenAlex abstract; the other quotations were matched against the downloaded preprint texts. Published versions were not opened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, C-03: noise power ratio | 300 to 600 | 290 to 580 | (1.8 mV)²/50 Ω = 6.5×10⁻⁸ W (×2 for rms); k_B·1 MHz·10^6.731·2.99 K = 2.2×10⁻¹⁰ W; σ reread from Fig. 4 | yes |
| C-02, C-03: compression equal to signal | 0.054, 0.075 dB | 0.054, 0.076 dB | n_add = 12.0; (1−S)/2/12.5 = 1.24 %, 1.74 % | yes |
| C-02, C-03, C-07: error from σ(Gsys) | 0.20, 0.12 dB | 0.200, 0.117 dB | 0.26·(1/S−1), S = 0.565, 0.689 | yes |
| C-04: gain and added noise | 67.25 dB, 3.1 K | 67.26 dB, 3.04 K | slope and intercept of the Fig. 8 end points | yes |
| E-01: anti-squeezing | 6.0, 4.4 dB | 5.98, 4.39 dB | S+ = 1/(μ²S−) | yes |
| A-04: Δk·N | 12, −18 rad | about 13, −18 rad | Fig. 2(b) reread (0.019, −0.026) × 700 | yes |
| B-02: single-pump gains | 1.1/0.4, 3.2/1.3, 9.0/3.5 | 1.1/0.5, 3.2/1.4, 8.5/3.6 | curves of Fig. 9(a) read from the PDF's vector paths | yes, within reading error; text updated |
| D-04: imbalance on the sweep | 5.5 dB "at −72.5 dBm per pump", set against points at −72.5 to −69 dBm total | 1.5, 2.4, 5 dB at −72.3, −71.4, −69.3 dBm total | per-pump power = total − 3 dB | no: total and per-pump power were mixed |
| B-04: gain at (−77, −77) dBm | 7 dB against a 3.8 dB maximum | 7.1, 3.8, −5.0 dB | Figs. 6(a) and 3(c) reread | yes |

Fig. 6(a) marker colours were read from the vector file and set against its colour bar and Fig. 9(a). The star markers read 2.6, 4.3 and 5 dB at −74.0, −73.1 and −72.3 dBm total; Fig. 9(a) at equal power gives 0.6, 1.0 and 1.5 dB.

## 3. Quotations

All 38 claim texts were run through the claim check against two text extractions. With the plain (non-layout) extraction, 34 matched exactly and D-04 matched as words only; its sentence was compared by eye with Sec. V and is correct. A-05, D-07 and F-02 were not found mechanically (page or column breaks, arXiv stamp); A-05 was compared by eye and is correct, D-07 and F-02 are on no Critical or Major finding and are listed here as not matched.

## 4. Consistency

claims.json was rebuilt from the registry and blocks after the changes. No verdict, severity or confidence differed between the blocks, Appendix A of the synthesis and claims.json before the changes; the changes were applied to all three.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02, C-03 | App. B gives a 500 MHz instantaneous bandwidth, so the Fig. 4 scale is that of unfiltered samples and the analysis can use the matching BW | no | answered with evidence: the calibration was made in 1 MHz (App. C), and no mode or filter is stated | — |
| D-01 | The optima lie on the trajectories where the gains differ by under 1 dB, as the sentence says | partly, in the block | none: the sentence presents balance as what selects the optimum, and no constant-total-power comparison isolates it | — |
| B-02 | The points are stated to be approximate, and the stars drawn in Fig. 3(a) differ by at most about 1.4 dB | no | verdict lowered (Contradicted to Partially Supported); Major kept, because the sweep used in Secs. IV and V goes on to about 5 dB | Sec. III.A, "approximate operating conditions"; Fig. 3(a) |
| D-04 | By Fig. 9(a), half the squeezing is lost while the gains differ by about 1.5 dB | no | answered with evidence; confidence lowered to Medium; Major kept, since imbalance grows with power along the sweep and Fig. 6(a) marks these points 4 dB or more | — |
| A-04 | The sentence ends "without precluding degenerate 4WM", which the measurements show, and phase matching is said not to be isolated | no | severity lowered (Major to Minor) | Sec. II.A, last sentence; Figs. 4-6; Sec. IV, "do not isolate this contribution". No measured conclusion rests on the calculated mismatch |
| B-04 | No conclusion depends on the value of the half-flux gain | partly (D-07) | severity lowered (Major to Minor) | Sec. V and Fig. 6: the flux dependence rests on the two depths, and the turn-up is seen along each flux's own gain curve |
| F-04 | Eq. (F1) favours balanced intensities, and the gain-based points are called approximate | partly | severity lowered (Major to Minor) | Eq. (F1) and Sec. III.A; the conclusion about balance is judged under D-01 and D-04 |
| A-03 (Contradicted, Minor) | "The single-pump value" is the saturation value 0.02 of the preceding paragraph, which the dual curve reaches near −77 dBm | no | verdict lowered (Contradicted to Partially Supported) | Sec. II.A, second paragraph, "reaching Δk ≃ 0.02 a−1 near saturation" |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-03 did not consider the saturation-value reading | Partially Supported, Medium | group_A, synthesis, claims.json | A-03 | yes |
| 2 | A-04, B-04, F-04 rated Major although no conclusion has to change | Minor, with a defence paragraph; moved to section 4 of the synthesis | group_A, group_B, group_F, ref_19, synthesis, claims.json | A-04, B-04, F-04 | severity only |
| 3 | B-02 said the paper's marker colours agree with Fig. 9(a); they do not, and the drawn stars are roughly balanced | Block rewritten; Partially Supported, Medium | group_B, synthesis, 05_methods, claims.json | B-02, D-01 | yes |
| 4 | D-04 compared per-pump gains with total-power points | Values corrected; confidence Medium | group_D, synthesis, claims.json | D-04 | no |
| 5 | Numbers or remarks in the synthesis with no block (σ read to ±20 %, Fig. 10 dotted line, Fig. 11 colour) | Added to C-02, C-03, E-02, E-03; the remark on the two dates of the paper was dropped | group_C, group_E, synthesis | C-02, C-03, E-02, E-03 | no |
| 6 | C-02, C-03 did not give the authors' 500 MHz reply; B-03 summary said 7.9 dB against 8.0 in its check | Added; corrected | group_C, group_B | C-02, C-03, B-03 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none.
