# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none | — | — | — | — |

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources). `verify_citations.py`: 6 records match (the titles of C-005 and C-006 compared by hand; the registry titles carry MathML). Quotations of C-001, C-002, C-003 and C-004 found in the downloaded arXiv texts; those of C-005 and C-006 found in the OpenAlex abstracts, fetched again. C-005 and C-006 were read as abstracts only.

One unopened reference to the paper's Refs. [6]–[13], used in the E-03 block, was replaced by C-001, which makes the same point.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04, I-1 | rise of at most 2 for Γt ≥ Γe | same | Γe·Γt/(Γt+Γe) runs from Γe/2 to below Γe; 50/0.1 = 500 | yes |
| B-04, I-1 | narrow-window G falls | same | 4ΓtΓe/(Γt+Γe)² decreases for Γt > Γe | yes |
| B-05, I-2 | weight 0.74 and 0.60 | 0.741, 0.602 | 1 − 0.034^0.4; 1 − 0.1^0.4 | yes |
| B-05 | 7×10⁻³ | 6.7×10⁻³ | (0.0345/0.42)² | yes |
| B-05, I-2 (first version) | estimate "5–10%" with fitted Teff, ω0 | 1–2% | 0.055 and 0.104 left out the fitted background: divide by ρ(0) = 4.75 | no, corrected |
| B-05, I-2 (added) | vortex: up to about 6% | 6.4% at 0.5 mV | numerical convolution, ω0 = 0.342, bv = 3.75, r = 0.193 | yes |
| B-05, I-2 (added) | gap peak 1.49 → 0.96 | same | Δ = 1.435, Γ = 0.286, r = 0.206, at 1.7 mV | yes |
| C-02 | 1.13 → 0.36 | same | read from Fig. 2(a), 300 dpi | yes |
| D-02, I-3 | model G(0) 0.19 against 0.04 | same | read from Fig. 3, 300 dpi | yes |
| D-03 | spread 0.041, about 20% | same | 0.222 − 0.181; 0.041/0.2005 | yes |
| D-03 | Teff varies 3.7-fold | 3.68 | 1.893/0.515 | yes |
| A-03 | 1.005 → 1.04 at −1.4 mV | same | Fig. 1(b) | yes |
| A-04 | data differ from model by up to 0.06 at −4 mV | about 0.05 | Fig. 6: data 0.98–1.04, curves 0.97–0.99 | wording corrected |

The convolution values are zero-temperature, weak-tunneling, constant-matrix-element calculations, not refits.

## 3. Quotations

All 29 claim texts were compared with the plain-text extraction: 25 matched exactly in `build_claims.py`; C-01, D-06, E-03 and E-04 differ only by line-break hyphens and matched after removing them. Quotations in the scrutiny blocks, synthesis and methods file were matched the same way. One, the heading of I-4, was not verbatim and was corrected.

## 4. Consistency

`claims.json` was built from the registry and blocks. The synthesis table was updated for B-05, C-04 and D-03. No other difference was found. Final counts: 9 Supported, 15 Partially Supported, 4 Unsupported, 1 Contradicted; 16 Major, 4 Minor.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | App. A reports the controls: exponential height law, no abrupt changes, maps before and after | partly; reversible motion during spectra is not covered | none | — |
| A-03 | The valley is visible at every setpoint and deeper at 7–8 nA | yes | none | — |
| A-04 | The anomaly survives 1 T and is fitted with r near 0.22 | yes | none | — |
| A-05 | The claim only reports a fit value | partly; the value feeds the r cross-check, which lacks support | none | — |
| B-04 | Other channels, such as the undercoupled one, carry the setpoint current | partly | answered with evidence: the overcoupled share would then collapse; verdict kept | — |
| B-05 | The estimate is for the zero-bias curvature, and larger corrections near coherence peaks are admitted | no | verdict lowered (Contradicted → Partially Supported); severity kept, since the gap fits use the form at finite bias | App. D, p. 11: the estimate is small "for the zero-bias curvature argument"; at zero bias the kernel is thermal, so it holds there |
| C-04 | The sentence is about the vortex flow and its two-channel fit, not the gap fit | no; the first version judged it on Fig. 3 | verdict lowered to Supported; confidence High → Medium | Sec. I, p. 2 and Fig. 4(b) with its caption: zero-bias values follow the data within a few hundredths (0.06 at 50 nA); missing goodness of fit is a caveat |
| C-05 | Sec. VIII restricts the statement to the dominant spectral weight | yes; absolute conductance and tip effects remain open | none | — |
| C-06 | r comes out near 0.2 in an independent data set | yes | none | — |
| D-02 | Two energy scales are visible in the data | yes | none (convolution numbers added) | — |
| D-03 | All four values lie far below 0.5 and agree within about 20% | yes | confidence High → Medium; severity kept (free Teff per data set, no intervals) | — |
| D-04 | The change of gap scale is directly observed | yes | none | — |
| D-05 | The paper says the regimes are imposed and assumed | no | answered: a stated assumption, kept Major because the abstract and Sec. VI go on to present the channel contrast as a result | — |
| E-01, E-03 | The paper claims a falsification test, not a full classification, and speaks of dominant weight | yes | none | — |
| E-02 | A failed Majorana prediction is informative on its own | yes | none | — |
| E-04 | The 1 T series establishes the environment used later | yes: r is refitted per data set | none | — |

No severity level was changed apart from C-04, whose severity is now empty because the verdict is Supported.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-05 judged a zero-bias estimate as contradicted by a finite-bias argument; "5–10%" omitted the background | rewritten with numerical convolution; I-2 rewritten | group_B.md, 06 | B-05 | yes |
| 2 | C-04 (vortex flow) judged on the gap fit | rejudged on Fig. 4; removed from I-3; gap-fit evidence moved to D-02 | group_C.md, group_D.md, 05, 06 | C-04, D-02 | yes |
| 3 | B-04 did not address the second-channel reply or the weak-tunneling qualifier | added | group_B.md, 06 | B-04 | no |
| 4 | D-05 did not say the paper states its assumption | added | group_D.md, 06 | D-05 | no |
| 5 | E-03 cited unopened references | replaced by C-001 | group_E.md, citations.json | E-03 | no |
| 6 | Fig. 6 reading in A-04 loosely stated | reworded | group_A.md | A-04 | no |
| 7 | I-4 heading quoted words not in the paper | verbatim quotation | 06 | — | no |
| 8 | Reproduced figure was cut off at top and bottom (axis labels missing) | cropped again from the PDF | figures/fig3_data_vs_fit.png | D-02 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-005 and C-006 were read as abstracts only.
