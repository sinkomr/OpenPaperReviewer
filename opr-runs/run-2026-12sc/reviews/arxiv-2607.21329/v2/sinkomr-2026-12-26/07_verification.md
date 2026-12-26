# Verification log

Done in a fresh context: yes
Web access: yes (record lookup by script; source texts read from copies opened earlier in this run, in the working folder)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Pop et al. 2014 | metadata | could not open | none | stays unverified; no verdict or severity rests on it |

Valid: C-001 to C-008 (8 sources). All nine records match on lookup; the years missing from the reference text of C-006 and C-007 were added. Each recorded quotation was found mechanically in the text of the version named. C-006 and C-007 (behind E-03) were also checked for a gap-difference term: none found.

## 2. Numbers

Recomputed with new code: own digitisation of the vector paths of Fig. 4(a, c), harmonic-oscillator-basis diagonalisation, quadrature of Eq. (3), weighted least squares.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, E-01, 05 Topic 2: reduced χ², δΔ = 1.72, 1 and 2 densities | 4.7, 4.4 | 4.8, 4.5 | Σ((data − model)/bar)²/(89 − n) | yes |
| same, δΔ = 0: thermal 2 densities, Eq. (H1), equal densities | 2.1, 2.1, 33 | 2.07, 2.06, 34 | same | yes |
| D-04, E-01: density ratios | 1.20, 0.16, 0.20 | 1.19, 0.154, 0.196 | ratio of fitted linear coefficients | yes |
| D-04: Tqp 0.9, 1.0, 1.4, 1.5 GHz | 2.2, 1.7, 0.94, 0.85 | 2.15, 1.69, 0.93, 0.85 | refit | yes |
| D-04: δΔ 1.5, 1.6, 1.8, 1.9 GHz | 1.7, 1.4, 1.1, 1.0 | 1.68, 1.38, 1.11, 1.03 | refit | yes |
| D-01, E-02, C-05: x_qp, peak ratios | 3.5×10⁻⁶; 0.85; 3.82 | 3.52×10⁻⁶; 0.85; 3.82 | refit; Γ↓(0.5)/Γ↓(0) | yes |
| F-01: measured ΔΓ↑ at 0, 0.1, 0.25, 0.3, 0.5 Φ0 | 11.2, 10.8, 11.5, 14.0, 23.9 | 10.6–11.5, 10.3–10.8, 11.0–11.6, 13.2–13.4, 23.1–23.9 | medians, half-width 0.015 to 0.04 Φ0 | yes, within window choice |
| F-01: model peak at 0 | 6.5 against 3.8 | 7.6 (at exactly 0) against 3.8 | Γ01 of the fitted model | peak confirmed; value restated |
| F-02: 0→3..6 and total at 0.5 Φ0 | 2.2; 18.2 | 2.1; 18.5 at the point | sum over final states | yes; restated as 2.1 and about 18 |
| F-02: flanks (new) | not stated | total 12.4 against model Γ↓ 7.9 at 0.3; 16.0 against 15.1 at 0.43; 17.0 against 17.2 at 0.45 | same, over flux | changes F-02 |
| G-02: all-QP bounds, small and array | 4.3×10⁻⁷, 9.5×10⁻⁸ | 4.5×10⁻⁷, 9.6×10⁻⁸ | min over Fig. 4(a) of rate / Eq. (H1) rate per unit density | yes; interpretation was wrong (section 6) |
| A-06: background Γ↑/Γ↓ and Tq at 0 flux | 23 mK | 0.95/14.6, 24 mK | 66.6 mK / ln(Γ↓/Γ↑) | yes |
| E-03: Table I ratios | about 8 to 400 | 8.3 to 405 | rows with both entries | yes |
| C-02: Tqp from transmon | 1.2 GHz | 1.16 GHz | 3.81/ln(81/3) | yes |
| A-08: small : array at 0 and 0.5 Φ0 | 3.7; 0.23 | 3.7; 0.24 | Γ10 terms | yes |
| F-05: restricted three-level fit | Γ02 0.55, 5.7; Γ01, Γ10 within 5 percent | 0.55, 5.65; within 6 percent | simulate the full matrix, fit without Γ20, Γ21 | yes; bound restated as about 6 percent |

## 3. Quotations

All 40 claim texts were matched against the text extraction. The 16 not matched exactly differ only by symbols, two-column interleaving or line breaks; those the script could not find were compared after stripping non-alphanumerics and agree apart from that. Five locations were wrong and are corrected: F-02 and F-06 (p. 21), F-05 (p. 19), F-03 and F-04 (p. 7). Quotations from sources were matched as in section 1.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. The synthesis table, group summaries and methods were updated to match the changes below. One sentence in the A-06 summary ("far more than 80 mK at half flux") overstated its own block and was corrected. A reference to the paper's [14] in A-02, which had no citations-table entry, no longer leans on that source.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 | Film thicknesses fix δΔ ≠ 0 independently, and injected densities should not differ between elements, so δΔ is needed. | yes for δΔ; the density argument is now recorded in E-01 | none: the headline wording is about modelling the flux data, which an asymmetry-free two-density model fits more closely | — |
| D-04 | "No appreciable imbalance" survives a factor of two, against literature ratios of 8 to 400. | yes, I-1 states "within roughly a factor of two, conditional on the inputs" | none: a headline claim that stands only in the narrower, conditional form is Major | — |
| E-03 | "Helps explain" is hedged, and Sec. V calls it a conjecture. | yes, I-2 | none: the abstract drops the conjecture wording and no earlier dataset is examined | — |
| F-01 | The paper states a quantitative disagreement and attributes it to leakage; the conclusions use de-excitation only. | partly | severity lowered, Major to Minor; verdict stays Contradicted (the data have no zero-flux peak) | Sec. IV D, "a quantitative disagreement is apparent"; Sec. V claims the description for de-excitation rates only, so every conclusion stands |
| F-02 | Simulated leakage does give an inversion over part of the range; the paper says it cannot quantify it. | no for the flanks | verdict raised from Unsupported to Partially Supported; severity lowered, Major to Minor | Fig. 14(a) for the flank inversion; Sec. IV D and Sec. V state that leakage-state readout is the main limitation; no headline claim or conclusion rests on the excitation rates |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | G-02 overlooked that the 4×10⁻⁸ entry is marked ∗ (bound from a competing-loss model, App. A method 2), which may be tighter than an all-QP bound | rewritten; the array value cannot be checked | group_G, 05, 06, claims.json | G-02 | Contradicted → Cannot Evaluate (Minor, Medium) |
| 2 | F-02 missed that the leakage-inclusive model predicts an inversion away from half flux | narrowed | group_F, 05, 06, claims.json | F-02 | Unsupported → Partially Supported; Major → Minor |
| 3 | F-01 severity did not weigh the stated disagreement and the scope of Sec. V | re-rated; moved to minor points | group_F, 06, claims.json | F-01 | no; Major → Minor |
| 4 | Five page numbers | corrected | registry, group_F, claims.json | F-02 to F-06 | no |
| 5 | A-06 summary wording; F-01, F-02, F-05 restated numbers | corrected | group_A, group_F | A-06, F-01, F-02, F-04, F-05 | no |
| 6 | Missing years (C-006, C-007); C-002 use not listed for methods | added | citations.json | none | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: Pop et al. [23] (C-009). G-01 names it as not opened, and the values the paper takes from it were not checked. No verdict or severity rests on it.
