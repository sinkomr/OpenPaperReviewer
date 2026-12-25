# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none | — | — | — | — |

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources). `verify_citations.py`: 6 records match. Recorded quotations of C-001, C-002, C-004, C-005, C-006 were found verbatim in the downloaded full texts; C-003 against the OpenAlex abstract. C-006 (ref. [33]) was searched for c axis / c-axis, tilt, miscut, vicinal, crystallographic, inclined, misaligned, misoriented, ab-plane and demagnetisation: none occurs. C-002 (ref. [34], arXiv and New J. Phys. PDFs) does not mention demagnetisation; it discusses the c axis, which the review does not deny. The ref. [34] quotation is verbatim; the summary around it overstated a passing remark and was reworded.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02 | Ic(0)/Ic(90) = 0.36 predicted, 2.8 measured | 0.36; 2.75 | 1.33/3.71; digitized YBCO 0.1 T | yes |
| D-02 | exchanged form reproduces YBCO, R² 0.99 | 0.987-0.996; as stated R² < 0 | Table 4 on digitized points | yes |
| D-03 | printed θ0 placement R² 0.82, 0.56, 0.56, 0.67, 0.74 | same for one offset sign; 0.97, 0.82, 0.75, 0.71, 0.74 for the θ-from-normal sign | both signs computed | incomplete: corrected |
| D-03 | θ0 in kL factor 0.996, 0.997, 0.995, 0.979, 0.984 | same | also compared with drawn curves of Fig. 13: median offset 0.05 A, against 0.6-5.8 A (0.1-0.5 T) for printed placement | yes |
| D-04 | reconstructed form R² 0.99, 0.99, 0.98, 0.97, 0.99 | same; 54, 50, 25, 9, 3 points | also compared with drawn curves of Fig. 14: median offset 0.04-0.07 A | yes; point counts added |
| B-04, Topic 4 | Fig. 8 implies γ ≈ 3.4 | 3.33-3.45 | H / smallest x: 0.1/0.030, 0.3/0.089, 0.5/0.147, 1/0.29, 1.5/0.44; a replot at 3.4 reproduces the figure's shape | yes |
| B-04 | RMS in ln Ic 0.19 (γ 3.4), 0.09 (6.7), 0.06 at best γ ≈ 11.6 | 0.19, 0.09, 0.059 at 11.3-11.8 | polynomial degree 3-6 in ln H̃ | yes |
| B-04 | GdBCO best γ ≈ 5.5, 9% | 5.3-5.55, 0.089-0.098 | same | yes |
| B-03 | local exponent 0.7-1.4 (normal), 0.26-0.77 (plane) | 0.69-1.42; 0.24-0.72 | -Δln Ic/Δln H between adjacent fields | yes, within reading error |
| C-04 | I1 ≈ 41.8; R² 0.975 → 0.997 | 41.66; 0.975 → 0.997 | 60.2·π/4.54; 47.74·4.54/π = 69.0 | yes |
| D-07 | spacing 37 nm | 37 nm | sqrt(2.07e-15/1.5) | yes |
| D-08 | vortex path higher in 4 of 15 | 3 beyond rounding, 3 ties, APM higher in 9 | Tables 3 and 4 against three-decimal rounding | no: corrected |
| B-02 | GdBCO R² 0.96, 0.92, 0.89, 0.86, 0.86 | 0.961, 0.917, 0.894, 0.864, 0.862 | Table 2 γ on digitized points | yes |
| C-01 | threshold Γ > 1/√2 | same | stationary points u² = 2Γ² − 1 | yes |

Digitized points were spot-checked against the embedded plots; the curve comparisons for D-03 and D-04 do not depend on them.

## 3. Quotations

All 32 claim texts were matched against the paper's text by `build_claims.py` (32 exact). The claim quotations in the blocks were matched in the same way.

## 4. Consistency

No claim differed between its block, the synthesis table and `claims.json` after the edits (`claims.json` rebuilt from the blocks).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 | The Introduction defines θ from the normal; one later sentence is a slip, and the fits and figures are unaffected | partly | severity lowered Major → Minor | Introduction pp.1-2 ("θ is the angle between the tape normal and the direction of the magnetic field"); Table 4, Figs. 11 and 13: correcting the sentence changes no conclusion |
| D-03 | Eq. (7) is a typographical slip; the plotted fits are right | yes, but incompletely | answered with evidence: the fitted form offsets the dimensional factor, contrary to p.16 and Fig. 12, so more than the equation must change | — |
| D-04 | Fig. 12 and the k1L, k2L values convey the model | yes | answered with evidence: no equation, and Ic0 is redefined | — |
| D-05 | Curves and Table 4 show an accurate description | yes | none | — |
| B-03 | γ still lies outside 5-7 | yes, the block says so | none (the field dependence still has to be withdrawn) | — |
| B-04 | Fig. 8 used the average γ = 6.7 | yes | answered with evidence: the plotted abscissae imply 3.4; at 6.7 the scatter is 9% | — |
| B-05 | Eq. (1) cannot describe three of the four tapes | yes | none | — |
| D-07 | The paragraph is about YBCO and offers several possibilities | no | severity lowered Major → Minor | p.15, paragraph on Fig. 11 ("or within a sparse arrangement of pinning centers or ... weak collective pinning"): the kL = 1 reduction to scaling stands; the structural link is rated in E-05 |
| D-08 | Differences are in the third decimal and R is adjusted | yes | answered; count corrected. Headline claim holds in a narrower form, so Major stays | — |
| D-09 | The preference is worded as a judgement | yes | answered; the Conclusion still presents it as an advantage of the model | — |
| E-01, E-02 | Thickness differences are stated in Table 1; conclusions are called empirical | yes | none: the conclusions do not take the confound into account | — |
| E-03 | The sentence only says Ic depends on the force direction, which a surface effect also gives | no | answered in the block; Major stays because the model reads it as bulk pinning anisotropy | — |
| E-05 | Only a "possibility" is claimed | yes | none: no structural data for these tapes | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-02 severity above what the rubric's test gives; Introduction's definition of θ not mentioned | Major → Minor, passage added | group_D, synthesis | D-02 | severity only |
| 2 | D-03 gave one offset sign for the printed placement; did not note that the fit contradicts the text's interpretation | both signs, curve comparison, interpretation point added | group_D, synthesis, 05_methods | D-03, D-09 | no |
| 3 | D-04 did not say k1L and k2L swap on reversal, or how few points back R² at 1-1.5 T | added | group_D, 05_methods | D-04, D-05 | no |
| 4 | D-07 severity | Major → Minor | group_D, synthesis | D-07 | severity only |
| 5 | D-08 count "4 of 15" included a tie to rounding | 3 of 15, 3 ties | group_D, synthesis | D-08 | no |
| 6 | D-09 cited the opposite table signs of θ0 as a difficulty; they are a formula convention | reworded | group_D | D-09 | no |
| 7 | E-03 did not address that the bare sentence survives a surface mechanism; "free surface" in a buffered, silvered tape | narrower statement and interfaces stated | group_E, synthesis | E-03 | no |
| 8 | ref. [34] note overstated the source's remark on asymmetry | reworded | 04_references/ref_34.md | D-09 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none that the review relies on. C-003 was read at abstract level only.
