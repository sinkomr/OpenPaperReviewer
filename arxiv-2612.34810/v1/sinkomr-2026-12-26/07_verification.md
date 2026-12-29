# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | DECTRIS 2024 application note | none | could not open | — | kept as unverified; only B-01's input rests on it, no Major or Contradicted finding |

Valid: C-001, C-002, C-003, C-004, C-005 (5 sources). Record lookup: C-001 to C-004 match; C-005 is a DataCite DOI unknown to Crossref, confirmed through the Zenodo API; C-006 has no identifier. Quotations of C-001 and C-004 matched against the abstracts, C-002, C-003 and C-005 against the saved full texts. C-003: no median or MAD normalization found in the main article or arXiv:2110.02373v1.

The record lookup of the paper's own reference list (Phase 1) was not repeated.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02 MAD ratios, (100)/(010) | 2.5–10× | 2.46–9.9 | 47.3/19.2 … 57.7/5.8 | yes |
| D-02 annealed (200), (300) | 1.44, 1.66 (F) | 1.44, 1.66; U 1.44, 1.44 | 9.1/6.3, 16.3/9.8 | yes |
| D-02 polar ratios at (200)/(300) | 3.3–3.6 | 3.3–3.6 (F), 3.5–5.7 (U) | 16.3/5.0; 11.4/2.0 | only filtered; corrected |
| F-01 factor 0.564 | 0.564·s·exp(−d²/2) | 0.564 | g(d)/√Σg², Σg = 1, σ = 1: g(0) = 0.159, Σg² = 1/(4π) | yes |
| F-01 positions detected | 3 (s = 10), 7 (s = 20) | continuous area 3.0, 7.4; square grid noise-free 1, 9; expected with noise 3.5, 8.3 | Monte Carlo of Rayleigh/Rice exceedance of 3.5 | partly; restated |
| F-01 share of strong detections | about a third | 0.32 | 11188/(0.5905×60000), from C-005 | yes |
| A-03 | 33–63% | 0.33–0.63 (λ = 113: 0.30–0.59) | 1 − exp(−t/λ) | yes |
| F-03 FWHM | 23.5° | 23.5° | 2.355×10; script template is exp(−½(Δθ/σ)²) | yes |
| C-07 | 1.63× | 1.63 | 19.1/11.7 | yes |
| D-05 | 88.1 vs 82.7 | same | Table S3 | yes |
| F-02 | 0.6–1.3%, 2.3–13% | pooled variants as stated; all trained variants 2.3–18% (three scans), 0.5–1.4% (as-cast U) | kamijo_check.json | yes; 18% located |
| A-02 | 46–49 nm | 46–49 nm | 113×(−ln 0.663, −ln 0.65) | yes |
| B-02 | 3.6%, 0.22% | 3.65%, 0.22% | exp(−12.25/3.7), exp(−6.125) | yes |
| C-01 | 1.5–2.2 | 1.54–2.24 | Table 2 | yes |
| D-03 weak gain | 1.7–2.0 | 1.45–2.0 | 5.8/4.0 … 14.6/7.3 | no; corrected |
| D-04 | 0.67, 0.56 | 0.67, 0.56 | (0.54/0.66)², (0.60/0.80)² | yes |

## 3. Quotations

All 41 claim texts compared mechanically with the paper text: 39 exact, 1 as words only (B-07), 1 not found (F-06). Both checked by hand: B-07 is split by a page number, F-06 by a line-end hyphen; both are verbatim.

## 4. Consistency

After repair, `claims.json` was rebuilt from the registry and blocks; synthesis Appendix A was updated for C-07, D-05 and F-02. No other difference found in verdict or severity.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 (Major) | Results p. 14 restricts the ratio to (100) and (010); as-cast (100), weak by the abstract's wording, gains 3.7–4.7×; against polar peaks every populated band gains several-fold | partly | answered in the block; narrowed statement corrected; Major kept (headline claim standing only in narrower form; abstract and Discussion p. 19 give no band) | — |
| F-01 (Major) | The bound is "at the given dose, filter setting and detection rule", the rule includes pooling, p. 14 states 17 nm resolution and that smaller domains appear at that size, p. 20 refuses a volume-fraction reading | partly | answered in the block; numbers restated; Major kept. The reply supports only a bound on resolution elements, which the paper does not define and the abstract omits. A referee could weigh this as a wording caveat; confidence stays Medium | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-02 narrowing said "weak reflections of the title", although as-cast (100) gains 3.7–4.7× | narrowed to annealed (200)/(300) against MAD sectors | group_D, synthesis | D-02 | no |
| 2 | F-01 position counts were continuous areas, not grid counts | expected grid counts; limits and authors' reply added | group_F, 05_methods, synthesis | F-01 | no |
| 3 | C-07: one method of five does not double | narrower statement holds | group_C, synthesis | C-07 | Contradicted → Partially Supported |
| 4 | D-05: sentence holds at amplitude 1 (Fig. 5G, which it cites) | narrower statement holds | group_D, synthesis | D-05 | Contradicted → Partially Supported |
| 5 | F-02: holds on three of four scans; 18% was said to be possibly untraceable | narrower statement holds; C-005 added | group_F, synthesis, citations | F-02 | Contradicted → Partially Supported |
| 6 | F-03: implied the patch covers little of the arc | about two thirds of the FWHM; explanation weakened, not removed | group_F | F-03 | no |
| 7 | D-01 summary said sectors equal or exceed harmonics everywhere (as-cast (100): 19.1 vs 19.5) | "within 0.4 points or above" | group_D | D-01 | no |
| 8 | A-06 cited C-002, which says nothing on novelty | basis is the paper; C-002 use removed | group_A, citations | A-06 | no |
| 9 | D-03 weak-reflection gain range | 1.45–2.0 | group_D | D-03 | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (event multiplicity 1.51, an input to B-01 and to the charge-sharing dose cost quoted by the paper).
