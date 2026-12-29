# Verification log

Done in a fresh context: yes
Web access: yes (some hosts refused by the session's network)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Geng et al. 2025 [3] | full_text | error | other | D-02 said it reports nanosecond-scale radiative decay; it takes an 8 ns lifetime from earlier work. Patched; still cited |
| C-004 | Wu et al. 2023 [14] | abstract | error | unsupported | B-09, C-02 and I-3 attributed to it a gap shift that evolves during thermalization; patched and marked as the review's inference |

Valid: C-002, C-003, C-006, C-007, C-008 (5 sources). C-001 and C-004 are confirmed for their other uses and carry status corrected.

Records: verify_citations.py gave 7 matches of 7 (C-007's title was compared by hand; the record's title holds MathML). Supporting quotations were checked against the downloaded texts for C-001, C-002, C-003 and C-007, and against OpenAlex abstracts for C-004, C-006 and C-008. An open copy of C-008 is listed but the network refused its host.

Paper references [1] and [18] appear only in the Phase 1 triage table, as record checks; no statement of the review rests on them, so they have no citation entry. Both identifiers resolve in Crossref, to the titles of the paper's references.

## 2. Numbers

Curve values were re-read independently from the PDF's vector paths, with axes calibrated on the drawn ticks.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03, I-1: N at 9.7 ps | 0.49, 0.37, 0.31 | 0.49, 0.37, 0.31 | Fig. 4c paths | yes |
| C-03, I-1: crossing | all N0 above 2.5 cross at 3.3–4.5 ps | N0 ≥ 3.05 at 3.2–4.4 ps; 2.54 by 6 ps | sign of smoothed difference from the 2.03 trace | no, corrected |
| C-03, I-1: Eq. (1) at 9.5 ps | 0.14; measured 0.32–0.52 | 0.14–0.16; 0.31–0.51 | closed-form solution from each peak time | range corrected |
| B-09, I-3: loss in 1 ps | 50%, 68% | 50%, 68% | e^(−1/7)/[1+γτN0(1−e^(−1/7))] | yes |
| C-07, I-1: line intercept | −0.50 ps^-1 | −0.51 ps^-1; slope 0.381 per 10^17 | drawn line of Fig. 5b | yes |
| C-04, I-1: slope/N0 | 1.5–2.9×10^-6 | 1.4–2.8×10^-6 | plotted points 0.285 … 1.371 ps^-1 divided by N0 | no, corrected |
| C-04, I-1: window dependence | 3.8, 4.0, 4.7, 5.6×10^-6 | 3.7, 4.1, 4.8, 5.9×10^-6 | refit of the drawn curves | updated |
| D-01, I-2: fits | C = 0.172, 0.085, 0.059; 13–16 ps without C | C = 0.173, 0.086, 0.060; τ = 6.47, 8.61, 6.95; 12.7, 14.2, 16.1 ps | least squares on the drawn fit paths | yes |
| D-02: trace at 0.23 µJ cm^-2 | 0.53 at 2 ps | about 0.46 at 2 ps, 0.23 at 20 ps | Fig. 4a path | no, corrected |
| I-2: 7 ps decay left at 20 ps | about 6% | 8% | e^(−18/7) (6% is the value at 22 ps) | no, corrected |
| C-01: raw decay factors | 4.5 and 1.8 | about 4.9 and 1.65 | Fig. 4a, 2 ps over 10 ps | no, corrected |
| C-02: Auger rate | 0.19 ps^-1 | 0.19 ps^-1 | 2 × 4×10^-25 × (4.87×10^17)^2 | yes |
| C-08 | 905 | 905 | 3.8×10^-6 / 4.2×10^-9 | yes |
| B-05 | 6.64×10^16 cm^-3 | 6.64×10^16 | 2.06×10^12 × 0.28 / 87 nm | yes |
| D-03 | about 1.3 combined errors | 1.27 | 2.1 / (1.6² + 0.4²)^½ | yes |
| A-04 | 1.256–1.258 eV | 1.256 eV | maximum of the drawn Fig. 2 path | yes |

## 3. Quotations

All 34 claim texts were matched against the paper: 33 exact, and D-01 as words only, checked by eye on p.9 and verbatim. The quoted phrases "effective low-injection decay time" (p.10) and "effective second-order" (p.11) are verbatim.

## 4. Consistency

No claim differed between its block, the synthesis appendix and claims.json before the defence pass. build_claims.py reports 0 problems after the changes.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-03 (Critical) | The claim is about early times at high density, and Sec. IV says "effective" second order; crossings could come from a late signal component | no | answered with evidence; verdict and severity kept: slope/N0 doubles within the early window, so no second-order form of the claim stands; nonlinear decay is claim C-02 | — |
| C-04 (Critical) | It is an effective coefficient for the early window | partly (block's strongest reading) | kept: the number is the gradient of a line with a large negative intercept, not a rate constant | — |
| D-02 (Critical) | The text calls it an "effective low-injection decay time", and the Fig. 6 curves follow the data over 2–11 ps | no | verdict lowered to Partially Supported; severity lowered to Major | Sec. III p.10 and Fig. 6: a component near 7 ps does describe 2–11 ps, so a narrower form of the headline claim stands. Fig. 4a still rules out a single 7 ps carrier lifetime |
| D-01 (Major) | A fit with a baseline is still called single-exponential (Fig. 6 caption) | partly | kept: the text states N0 exp(−t/τ), which gives 13–16 ps | — |
| B-09 (Major) | The calibration is empirical and the rise is under 1 ps | partly | kept; noted in the block that the 50–68% loss uses rates the review disputes, so it shows inconsistency only | — |
| C-02 (Major) | The raw traces decay faster at higher fluence, which is nonlinear | yes | none | — |
| C-07 (Major) | The high-density slopes are linear in N0 | yes | none | — |
| C-10 (Major) | Low-density slopes level off near 1/τ, as a first-order floor would | no | answered with evidence: Eq. (1) requires 1/τ + γN0 at all densities | — |
| E-03 (Major) | The data do show a change of behaviour with density | yes (strongest reading) | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-02 rated Critical and Contradicted although a narrower form stands | Partially Supported, Major; finding I-2 moved to Major; blocked-by removed, as the narrowing also rests on Fig. 4a | group_D, 06 | D-02 | yes |
| 2 | Unsupported attribution to C-004 | reworded as inference | group_B, group_C, 05, 06 | B-09, C-02 | no |
| 3 | Misdescribed C-001 | reworded | group_D, group_C, 06 | D-02, C-08 | no |
| 4 | Crossing range, Eq. (1) range, slope/N0, window values | recomputed values | group_C, 06 | C-03, C-04 | no |
| 5 | Raw-trace values, 6% at 20 ps | recomputed values | group_C, group_D, 06 | C-01, D-02 | no |
| 6 | Authors' replies not stated for C-03, C-10, D-02 | added | group_C, group_D, 06 | C-03, C-10, D-02 | see 1 |
| 7 | Citations table and claims.json not yet written; verification line "partial" | written; line set to "all" | citations.json, claims.json, run.json, 06 | — | no |

Final sweep: after corrections, a search of the phase files found no remaining use of a statement marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-004, C-006 and C-008 were read as abstracts only; the 10–20 meV binding-energy range (a claim of the paper, B-03) stays Cannot Evaluate.
