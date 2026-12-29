# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had an error or could not be opened. `verify_citations.py` matched all 12 records (first author, year, title). Each recorded quotation was found in the opened arXiv text. The passages behind B-07 (C-001, C-002, C-003) were reread.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012 (12 sources).

## 2. Numbers

Own extraction from the vector graphics of p. 6 and own fit (numpy).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, F from Fig. 4a (1e, 3e, 5e) | 98.05, 98.60, 98.45 % | 98.04–98.06, 98.60, 98.45–98.46 % | Apᵐ + c, 22 points each, unweighted and weighted; p = 0.961, 0.972, 0.969 | yes |
| D-01, uncertainties | ±0.20, ±0.05, ±0.10 | ±0.12, ±0.04, ±0.09 | 1σ scaled by reduced χ²; the review's values are wider and do not change the result | yes, conservative |
| D-01, drawn curve and 95.80 % | curve p = 0.961; 95.80 % needs p = 0.916 | 0.9611; 0.916 | p = 2F − 1; with p fixed at 0.916 the residual sum of squares is about 10 times the best | yes |
| D-01, raw contrast | 0.10, 0.27, 0.16 | 0.10, 0.28, 0.16 | fitted A / s | corrected |
| D-01, D-05, primitive values | 98.96, 99.26, 99.17 % | 98.96, 99.25, 99.17–99.18 % | 1 − (1 − F)/1.875 | yes |
| D-05, infidelity ratios | 7.8 (GST), 1.25 (RB) | 7.8, 1.25 | 3.91/0.50; 1.04/0.83 | yes |
| D-12, Fig. 4b | P3 99.78 → 99.11, 99.59 → 98.59 % | same | gaps 0.665 and 1.001 points; infidelity ratios 4.0 and 3.5 | yes |
| D-11, array means | — | 99.19 % electrical, 99.38 % antenna | mean of eight Fig. 4b values each | added |
| D-07, identity column | (0.10, 0.13); (−0.11, 0.12) | same | area of square relative to the II square | yes |
| D-07, bound | at most 2e = 0.015 | same | e = 1.5 × 0.005. Trace preservation gives \|t_k\| = 4\|Im χij\| ≤ 2(χii + χjj) ≤ 2e; amplitude damping saturates it | yes |
| D-07, gauge offset | s ≈ (0, 0, 0.11) | (0, σ, σ) for X and (−σ, 0, σ) for Y, σ = 0.11 | column changes by s − Rs; unital block unchanged; residuals up to about 0.02 | yes, tolerance added |
| D-08, rotation error | about 0.02 rad | 0.0205 (X), 0.0204 (Y) | π/2 minus the angle of the complex eigenvalue pair, which is gauge invariant | yes |
| D-08, coherent share | 0.3–1.3 % | 0.2–1.3 % | ε²/6 over 5.0×10⁻³ and 7.8×10⁻³, ε from 0.01 to 0.02 | corrected |
| B-07, ratios | 3 to 80 | 3.0 to 79 | 3.1, 5.0, 16.6, 81 over 1.03 | yes |
| Random: B-05 | 0.44, 0.82, 3.3 MHz | same | × 3.16 | yes |
| Random: B-12 | flip probability about 0.2 | 0.21 | f²/(f² + Δ²) · sin²(π√(f² + Δ²) t) | yes |
| Random: C-03 | 11×, 2.4× | 10.7×, 2.35× | 20.6/1.92; 429/182 | yes |
| Random: C-04 | 1.9σ, 2.1σ | 1.9, 2.1 | 1.6/0.86; 2.1/0.99 | yes |
| Random: D-03 | 5.5, 2.3 × 10⁻³ | same | 1.771/323; 0.2423/104 | yes |

`figures/rb_1e_decay.png` was redrawn from the independent extraction: all 22 points with error bars, a y-axis label, and a statement that amplitude and offset of the comparison curve are refitted.

## 3. Quotations

All 42 claim texts match the paper's text exactly (`build_claims.py --paper`). The quoted phrases used in the defence pass and the new passages (pp. 2, 6, 7) were checked against the text.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. The synthesis table was updated for B-07, D-05, D-11 and D-12; no difference remains.

## 5. Defence pass

Findings rated Major before this phase.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | The text may come from fits to the raw data that differ from what is drawn. The affine rescaling cannot change p (Methods), so this does not explain it; 95.80 may be p entered as F | partly | answered with evidence; possible slip noted; stays Major | — |
| D-05 | The abstract pair is GST, a different measurement from RB, and the gain is still positive on RB | yes | stays Partially Supported, Major; confidence High → Medium, since weighing RB against GST is a judgement | — |
| B-07 | Speeds depend on drive amplitude; "at fixed input power"; Section S8 may give a normalized comparison | partly | drive conditions stated; confidence High → Medium; stays Contradicted, Major, because the p. 2 summary of results also has to be narrowed | — |
| D-11 | "Comparable" sets no bound: P2 matches, P4 is equal or better, array means differ by 0.19 points | no | verdict raised to Supported (was Partially Supported, Major) | Abstract and Fig. 4b: the comparison is attached to the fidelities reached, and at P2 the two drives give 99.53 and 99.56 %; array-wide the values overlap. P3 remains an exception, judged in D-12 |
| D-12 | P3 X gap is within its uncertainty; the conclusion is only comparability | partly | stays Contradicted (the Y gap of 1.00 is outside); severity Major → Minor | p. 7, Conclusions: "reaching fidelities comparable with those of a conventional on-chip antenna". No conclusion depends on the 0.5 % bound, so all stand once the number is corrected |
| E-01 | The sentence is a design argument, and the conclusions say only "support a path" (p. 7) | yes | stays Partially Supported, Major: the abstract states direct extension as fact | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-11 judged too strictly for an unbounded "comparable" | Supported, Medium | group_D, synthesis, methods checklist, claims.json | D-11 | yes |
| 2 | D-12 severity above the rubric's test | Minor; moved to section 4 of the synthesis; former I-2 removed and later items renumbered | group_D, synthesis, claims.json | D-12 | no (severity) |
| 3 | B-07 did not address drive conditions | Text and p. 2 passage added; confidence Medium | group_B, synthesis, ref_43, claims.json | B-07 | no |
| 4 | D-05 confidence | Medium | group_D, synthesis, claims.json | D-05 | no |
| 5 | Possible explanation of 95.80 % not mentioned | Added | group_D, synthesis | D-01 | no |
| 6 | Raw contrast 0.27; coherent share 0.3–1.3 %; "entries appear rounded"; gauge fit tolerance unstated | 0.28; 0.2–1.3 %; reworded; tolerance stated | group_D, methods | D-01, D-04, D-07, D-08 | no |
| 7 | Figure lacked axis label and did not say the comparison curve was refitted | Redrawn; caption extended | figures, synthesis | D-01 | no |
| 8 | Citation verification recorded as none before this phase | all | run.json | — | no |

Final sweep: no source was marked as an error, so none needed removal. A search for the old finding numbers and for D-11 found no stale reference.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. All sources were read as arXiv versions, not the published ones. Checklist items marked as unverified judgement (P-21, P-22, and standard practice for T2* and RB reporting) rest on no source and on no Major finding alone.
