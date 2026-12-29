# Verification log

Done in a fresh context: yes
Web access: yes (the five sources were read from copies downloaded in this run; records were looked up live)

## 1. Sources

No source was found in error or could not be opened.

Valid: C-001, C-002, C-003, C-004, C-005 (5 sources). Records matched by `verify_citations.py`; each recorded quotation was found mechanically in the arXiv copy named in the note. No Major finding and no Contradicted verdict rests on an outside source. Fig. 4 of C-001 was looked at again for A-06 and A-07 and agrees with the blocks. The paper's references mentioned only for record details ([5], [20], [21], [38]) are not sources the review relies on; the remark that [21]'s year was wrong was dropped (see Corrections).

## 2. Numbers

Fig. 4a points and the BC and MBC curves were re-read from the PDF's vector coordinates, calibrated on a 600 dpi render.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-06, I-1 | 0.585 ± 0.027; 0.71 ± 0.02; 0.44 ± 0.06 | 0.585 ± 0.027; 0.709 ± 0.024; 0.441 ± 0.057 | log–log least squares: 14 points; 9 with γ ≤ 72; 8 with γ ≥ 55 | yes |
| B-06 residuals | −9%, +16%, −10% | −9.7%, +16.4%, −10.2% | data / fit − 1 at γ = 13, 71, 130 | yes |
| B-06 PM local slope | 0.66 to 0.52 | about 0.62 to 0.54 | PM curve read at 11 γ values; fits below 72 and above 56 | roughly; text now says 0.62 to 0.54 |
| B-10 | experiment 8–19% below BC, 15–26% below MBC | 10–20%, 16–25% | 2.39/2.65, 2.34/2.73, 2.44/3.03; 2.39/2.85, 2.34/3.01, 2.44/3.27 | corrected |
| B-10 | within about 10% up to γ ≈ 70 | one device at γ ≈ 27 is 16% below BC | 1.04/1.24 | qualified |
| A-01 | ωq/α = 9.2, 14.5, 23.6, 32.6, 95.7 | same at ng = 0.25 | charge-basis diagonalization; at 13 the value runs 8.5–10.2 with ng | yes |
| A-01 | refit 0.630 after conversion | 0.629 | each γ replaced by the sqrt(8EJ/EC) giving that ωq/α | yes |
| C-02 | η ≈ 1.23; rates 2.1, 3.0, 1.45 times | 1.25 from the printed fit; 2.2, 3.2, 1.5 | 10^(−0.80 + 0.59 log 33.3) = 1.255; 1.255/0.849 = 1.48 | corrected to the printed fit |
| C-02 | Table I 3.06, 1.08, 12.74 MHz | same | 0.1·33.33^0.61 = 0.849; (1/3)·150·η³·0.1; 150·η²·0.01; 150·η·0.1 | yes |
| C-02 (added) | — | measured / 0.1γ^0.61 = 1.25–1.65 for all 14 | point by point | — |
| C-13 | experimental fit gives ωq/26 to ωq/16 | measured points give ωq/32 to ωq/14 | η²/γ per point | see Defence pass |
| C-03 | shift ωq/23 at γ = 33 with 0.1γ^0.61 | same; measured points give ωq/16 to ωq/7 | 2η²/γ | yes, but the verdict did not follow |
| A-04 | about 11% | 11.7% | Ω/(1−Ω²) at 0.35 and 0.320 | yes |
| B-07 | 0.71 to 1.06 | 0.706 to 1.054 | η / (√γ/4) | yes |
| C-06 | 4.5 orders | 4.5 | log10(10^(1/0.22)) | yes |

## 3. Quotations

All 38 claim texts were matched against `plain.txt`: 35 exact. B-04, B-10 and C-03 are split by figures or symbols in the extraction and were checked by hand against the layout text (pp. 5–8): verbatim and correctly located. The quoted phrase "a factor of a few" is verbatim (Conclusion, p. 8).

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks after the changes; `build_claims.py` reports no problems. The synthesis table was updated for A-01, C-03, C-05 and C-13.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-06 | 0.61 is the simulated exponent, and the simulations collapse onto it; the data fit gives 0.59 | partly | answered with evidence; verdict and Major kept, since the text says it "establishes" the law from experiment and theory and the measured points are curved | — |
| B-10 | Outliers are resonances; the bulk lies inside the grey band | partly | numbers corrected; Major kept: the band is a maximum deviation, and the high-γ offset is one-sided (a BC dip near γ = 128 could explain only the 130 device) | — |
| C-02 | 0.1 is a conservative value; the conclusion allows a factor of a few with drive frequency | no | answered with evidence; Major kept: Table I calls these maximum rates and names no frequency | — |
| A-01 | The headline 0.61 comes from simulation; converting the data moves 0.585 only to 0.63 | no | severity lowered Major → Minor | Sec. IV p. 6 and Fig. 4b–c: the 0.61 and the collapse use the simulated thresholds, so the scaling conclusion survives either definition; the data exponent stays near 0.61 |
| C-05 | The paper itself says the rates differ by a factor of a few | no | verdict Partially Supported → Supported (Major → none) | Conclusion p. 8: "only a factor of a few difference", slight advantage for lower drive frequency; Sec. II p. 3: resonances can be passed with ramps or chirps. Fig. 4c gives a factor 3–4 |
| C-13 | (g/Δ)² is below 1, so the figure of merit is a valid upper limit, and the measured thresholds give about ωq/20 | no | verdict Partially Supported → Supported (Major → none), confidence Medium | Sec. IV p. 7: the figure of merit is defined without hybridization factors; Fig. 4a points give ωq/32 to ωq/14 |
| C-03 (Contradicted) | The '≈' rests on the nzpf approximation, which matches the data, not on Table I's 0.1 | no | verdict Contradicted → Partially Supported, severity stays Minor | Sec. IV p. 6: trend "closely approximated by nzpf"; measured points give ωq/16 to ωq/7 |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-01 rated Major although the scaling conclusion survives | Minor; moved to minor points; added the evidence from the point plotted at 129.9 | group_A, synthesis, claims.json | A-01 | severity only |
| 2 | B-10 percentages | 10–20% and 16–25%; exception at γ ≈ 27 noted | group_B, synthesis | B-10 | no |
| 3 | C-02 ratios taken from the reviewer's refit but attributed to the printed fit | 2.2, 3.2, 1.5 | group_C, synthesis | C-02 | no |
| 4 | C-03 judged against Table I's prefactor, not the measured thresholds | Partially Supported | group_C, synthesis, claims.json | C-03 | yes |
| 5 | C-05 finding restated what the paper's conclusion says | Supported; former I-4 removed | group_C, synthesis, claims.json | C-05 | yes |
| 6 | C-13 finding did not match the measured thresholds | Supported; removed from I-3 | group_C, 05_methods, synthesis, claims.json | C-13 | yes |
| 7 | "[21] cited as 2026, record gives 2025" treated as a discrepancy | dropped: the record year can be the online date | synthesis | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Sources were read as arXiv versions; published versions were not opened. Not checked: the supplement (unavailable), and the MBC fit point by point.
