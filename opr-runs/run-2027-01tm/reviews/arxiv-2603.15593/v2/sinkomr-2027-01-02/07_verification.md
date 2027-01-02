# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

No source had an error or could not be opened. Valid: C-001 to C-007 (7 sources: records matched by identifier, quotations found in the downloaded copies; C-002 and C-006 checked by eye because the two-column extraction breaks the match). Added in this phase and valid: C-008 (abstract of ref. [15], opened so that A-06 no longer rests on unopened sources) and C-009 (ref. [6], which the triage had opened but not listed).

C-003 to C-005 were opened. Each supports its quotation, but all were measured at higher density than the paper's sample; the review's wording was narrowed accordingly (corrections 1 and 2).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05, I-3: CB1 cyclotron mass | 0.060–0.064 mₑ | 0.060–0.064 | digitization script rerun; independent local quadratic fit around k_F gives 0.0605–0.0622 | yes |
| B-05: CB1 curvature mass | 0.037–0.049 mₑ | 0.037–0.049 | script rerun, fit orders 6–10 | yes |
| B-07, F-02: flat region and E_F | 0.5 meV at 0.05 nm⁻¹; E_F about 4.4 meV above edge, k_F ≈ 0.10 | 0.52 meV; 4.3–4.6 meV; 0.099–0.102 | Fig. 2A digitization | yes |
| F-02: density in the flat part | 3 × 10¹⁰ cm⁻² | 3.2–4.0 × 10¹⁰ | k²/2π for k = 0.045–0.05 nm⁻¹ | yes; synthesis now gives the range |
| D-05: FFT peaks | 5.2 and 2.5 T | 5.19 and 2.48–2.56 | independent colour-traced digitization of Fig. S3; background removed in B and in 1/B | yes; ratio to the plotted 1.32 and 2.77 T is about 1.9, not "near 4" |
| F-03: R_xx peak ratios | 1.7–2.4 | 2.4, 1.7 | 0.82/0.34, 0.90/0.53; checked against Fig. 4A | yes |
| E-04 | within about 15% | 11–15% | 0.061/0.055, 0.061/0.053 | yes |
| D-04 | 0.053; 0.049 for ν ≥ 5 | 0.0530; 0.0493 | 0.371/7; 0.296/6 | yes |
| E-01 | 0.055 mₑ | 0.0551 | 0.9337 × 0.059 | yes |
| C-07 | 2.6 ps, 2.2 ps | 2.63, 2.18 | ħ/0.25 meV; μm/e | yes |
| C-03 | 463 Ω | 463 | 1/(neμ) | yes |
| D-01 | 0.121, 0.023 kΩ | 0.121, 0.023 | 0.308 X/sinh X, X = 14.69 × 0.048 T/1.53 | yes |

## 3. Quotations

All 35 claim texts were matched mechanically against the paper's text: 32 exact, 1 as words only (C-03: the quotation stopped before the final exponent and was completed; the exponent falls on a new line in the extraction), 2 not found (F-02, F-05). These two are line-break hyphenations ("magneto-spectroscopy", "flat-band") and match the layout extraction by eye.

## 4. Consistency

`claims.json` was built from the registry and blocks. The Appendix A rows for B-07 and D-05 were updated with their blocks. `run.json` recorded citation verification as partial while the synthesis said all; both now say all. The extraction lists nine headline statements, two of which (B-02, B-07) the registry does not flag as headline; a note was added to the extraction.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-07 | The sentence compares the calculated mass at E_F with bulk InAs, and a heavier mass is a less dispersive band; the cited comparison masses are at higher density, where non-parabolicity makes them heavier, not lighter | partly | verdict lowered (Unsupported to Partially Supported); severity stays Major | Sec. IV A, p. 5 (Eq. 2 and the sentence itself), Fig. 2A: the literal comparison holds; attribution to the design still does not |
| D-05 | The claim is that two masses agree, and they do (0.056 ± 0.008 against 0.053); a wrong frequency scale would not change the amplitudes | no | verdict lowered (Contradicted to Unsupported); severity lowered (Major to Minor) | Sec. IV B, p. 6 and Table 1: the 0.053 mass rests on the amplitude analysis of individual filling factors, and Sec. IV C gives 0.055 independently, so every conclusion stands without the Fourier check |
| B-02 | It is stated as the aim of the design and not repeated in the abstract or summary | yes | none: it is the stated reason for using a quad layer and no comparison supports it | — |
| B-05 | Eq. 2 is stated openly and the numbers follow it approximately | yes | none: the values are then compared with cyclotron masses | — |
| E-04 | 11–15% is still good agreement and the two experiments agree | yes | none: a headline statement must be narrowed from "excellent" | — |
| F-01 | MBE growth is generally reproducible and needs no twisting | yes | none | — |
| F-02 | The paper says E_F is above the flat part ("even at this Fermi energy") and presents the flattening through k·p | yes | none: the abstract says the experiments illustrate it | — |
| F-03 | Sec. IV B claims only the same Landau level occupancy | yes | none: Sec. V claims accurate reproduction | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Comparison masses presented as showing the sample's mass is ordinary, without saying they bracket it only at much higher density | Wording narrowed; B-07 re-judged | group_B, group_F, 06 | B-02, B-07, F-02 | B-07: Unsupported to Partially Supported |
| 2 | "A mislabelled axis (ratio near 4) would not explain the drift": peaks were paired wrongly; the ratio is about 1.9 for both | Rewritten; D-05 re-judged and moved to minor points | group_D, 05, 06 | D-05 | Contradicted/Major to Unsupported/Minor |
| 3 | A-06 rated Supported with no cited source opened | Abstract of ref. [15] opened (C-008) | group_A, citations, 06 | A-06 | no |
| 4 | Bulk InAs mass rested on an unopened source | C-001's 0.024 mₑ added | group_B, 06 | B-06 | no |
| 5 | C-03 quotation truncated | Completed | 02, group_C | C-03 | no |
| 6 | Citation-verification field and source list inconsistent | Fixed; C-008, C-009 added | run.json, citations, 06 | — | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none relied on. Paper references listed in the limits of the review as not opened support no verdict. The cyclotron-mass relation used in B-05 and E-04 is standard kinetic theory, not taken from an opened source.
