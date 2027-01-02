# Verification log

Done in a fresh context: yes
Web access: yes (some publisher hosts blocked by the network proxy; not worked around)

## 1. Sources

No source had the result error or could not open. Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009 (9 sources).

- Record lookup: C-001 to C-003 and C-006 to C-009 match. C-004 is flagged on the first author only, because Crossref stores "Ionin A. S." as the family name; the record is the cited work. C-005: the arXiv API lookup failed (time-out, then HTTP 429); title and authors agree with the full text opened.
- Access: full text for C-001, C-005, C-006, C-007, C-009; abstract for C-002, C-004 (Crossref) and C-003, C-008 (OpenAlex).
- Support: C-001, which the Major findings rest on, was searched for the statements attached to it (screen size, placement on the axis, Msq values and accuracy, 2–5 fH sensitivity limit, one common screen). Quotations matched the saved text or abstract. The URLs of C-002, C-003, C-004 and C-008 were changed to the records actually read, and the C-009 quotation was replaced by one that shows the linear component.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1 | κ = 0.41; κ/4 = 0.10; f′(0) ≈ 0.09 | 0.408; 0.102; 0.093 | 0.29/0.71; κ/4; 0.102/1.102 | yes |
| I-2 | f′(0) ≈ 0.001 | 0.0010 | 0.08/12 × 0.15; 0.08 fH seen on Fig. 4(c) at Δw = 0 | yes |
| C-06, I-2 (added) | tenfold error leaves ≈ 0.01 | 0.010 | 0.8/12 × 0.15 | yes |
| A-06 | δσ ≈ 0.18 | 0.179 | √(0.08² + 0.16²) | yes |
| C-03 | f′(0) 0.34 to 0.195 | 0.343, 0.195 | refit script re-run | yes |
| B-02, B-11 | α 0.354, σ −1.010; α 0.370, σ −1.075 | same | refit script re-run | yes |
| B-04, B-05 | rms 3.5·10⁻³ and 6.0·10⁻³; one-parameter 3.7·10⁻²; minimum 3.08·10⁻³ at α = 0.377 | same | refit script re-run | yes |
| B-05 | sample 2 midpoint 0.468 | 0.470 with the four-parameter fit (0.468 with two parameters) | refit script re-run | corrected to 0.470 |
| Minor points | screen reduced 15-fold (paper) | 15.9 | 400 000/(140 × 180) | yes |

## 3. Quotations

All 31 claim texts were matched by the claim check: 17 exactly, 12 as words only (A-03, A-04, B-05, B-06, B-08, B-09, B-10, B-12, C-01, C-08, C-09, D-01; their numbers were compared by eye) and 2 not found (C-04, C-10). Both were checked by hand and are verbatim: a line-break hyphen (C-04) and the Fig. 4 caption (C-10) split them. Locations of the headline and Major-finding claims agree with the text.

## 4. Consistency

The claim check found no difference between scrutiny blocks and `claims.json` before the corrections. `claims.json` was rebuilt from the registry and blocks afterwards, and the synthesis Appendix A was updated for C-06 and C-11.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-05 (I-1) | An on-axis orthogonal SQUID picks up no return-current flux (p. 4); Fig. 4(c) gives 0.08 fH at the symmetric point against 12 fH off it; Ref. 41 also advises removing parallel sections | no | answered with evidence; narrower statement now includes the simulation. Verdict and severity kept: the simulation varies position, not orientation, and no measurement separates the changes | — |
| C-06 (I-2) | The claim asserts that the Ω line allows miniaturisation, not that it is the only way; sample 2 is a small working device | partly | answered in the review; confidence lowered to Medium because the sufficiency reading is one an expert might weigh differently. Severity kept: the simulation gives no sign that the Ω shape contributed at the symmetric point | — (confidence only; p. 5, Fig. 4(c)) |
| C-11 (I-3) | The sentence is conditional and only about off-axis placement; Msq has the greatest effect (p. 4) | partly | answered with evidence (p. 4 limits that ranking to the first prototype; neighbouring lines not simulated); confidence lowered to Medium. Severity kept: an array statement resting on one simulated neuron must be narrowed | — (confidence only; p. 4) |

No finding is Critical, and no claim is Contradicted. No verdict or severity changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The paper's own support for orthogonalisation (Fig. 4c at Δw = 0) was not weighed | Reply and its limits added | group_C.md, 06_synthesis.md | C-05 | no |
| 2 | "Line width" listed as a change between sample 1 and the earlier designs, although the second prototype already used the finer process [C-001]; the difference in junction critical current was missing | Replaced by junction critical current (20 µA here, 12 µA in C-001); B-08 wording made specific | group_C.md, group_B.md, 06_synthesis.md | C-05, B-08 | no |
| 3 | Robustness of the 0.08 fH argument to simulation error not stated | Added | group_C.md, 06_synthesis.md | C-06 | no |
| 4 | Confidence High on two judgements an expert might weigh differently | Medium | group_C.md, 06_synthesis.md, claims.json | C-06, C-11 | no (confidence only) |
| 5 | Citation verification given as partial although every source relied on is confirmed | all | 06_synthesis.md, run.json | — | no |
| 6 | Source URLs did not show where abstracts were read; C-009 quotation did not show the linear component | Fixed | citations.json, ref_38.md | — | no |
| 7 | Sample 2 midpoint 0.468 taken from a different fit form than sample 1's 0.524 | 0.470 | group_B.md, 06_synthesis.md | B-05 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-002, C-003, C-004 and C-008 were read as abstracts only; the equations and earlier-prototype values the paper takes from Refs. 33, 34 and 39 were not checked, and the claims that depend on them (B-06, B-07, B-09, C-12) are Cannot Evaluate.
