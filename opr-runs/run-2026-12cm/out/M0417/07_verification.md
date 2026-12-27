# Verification log

Done in a fresh context: yes (a separate agent that had the phase files, the review folder and the work folder, not the reasoning behind the review)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Zenodo record 19250640 | full_text | error | misattributed | patched: cited as "Chen et al." with the paper's title; the record lists one creator (B. Metzger) and the title "… Laws of Granular Rheology". E-04 unchanged (one file, Fig1.pdf, confirmed through the Zenodo API) |

Valid: C-001, C-003, C-004, C-005, C-007, C-008 (arXiv texts searched for the recorded or an equivalent supporting passage); C-006, C-009 (abstracts, read through OpenAlex) (8 sources). C-007's quotation was replaced by the sentence that gives the exponent 2.83.

Record lookup (`verify_citations.py`): 8 match; C-002 is not found because it is a DataCite dataset record, and it was checked through the Zenodo API instead.

Not re-checked: the "no notices" statement about the paper itself (the Crossref request was rate-limited). The publisher's published version was not opened.

## 2. Numbers

Figure values were extracted again from the PDF vector graphics with new scripts (in the work folder, not part of this folder).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, C-01 | triangles at Π/E 0.0110, 0.0221, 0.0331; E = 2.27 kPa | same | 25/0.01103 = 2267 Pa (and 50, 75) | yes |
| I-1, C-01 | diamonds low by 1.40 | 1.40 for all 7 | lowest-rate τ (Fig. 4A)/(0.0602 × 1813) ÷ plotted Π/E | yes |
| I-1, C-01 | soybean factor 1.13; E = 3.20 kPa | 1.13; 3.20 kPa | same method, Fig. S3B, S3C | yes |
| C-01 | squares 0.41, prefactor 0.61; diamonds with stated E give A = 0.63 | 0.411, 0.612; 0.628 | power-law fits; 0.728/1.40^0.447 | yes |
| C-02 | "triangles about 21% above the fitted line, others 3-13%" | 21-22%, 3-13% against the legend formula; 12-14%, -9% to +6% against the drawn line | drawn line fitted: 0.629 (Π/E)^0.419 | no: the line meant was the formula, not the drawn line |
| C-04 | "shape agrees; K inherits normalisation" | K = 0.39-0.45 from the points; 0.32-0.39 from the drawn curve | K = (Π/E)(0.27 - Δ)^0.5/Δ²; 3.2 × 0.107²/0.163^0.5 = 0.090 against 0.011 | no |
| A-03, A-04 | 0.60; 0.759; 0.721 | same | 0.634 + 0.0278ϵ + 0.196ϵ² | yes |
| A-04 | source shows the fit up to about 0.4 | yes | Fig. 2 inset of the source | yes |
| D-02, D-03 | dilute medians 0.63-0.83; dense 0.97-1.07 | same | marker stress ÷ drawn line at the same rate, 14 curves | yes |
| D-02 | unadjusted-parameter medians 0.53-0.67 | 0.41-0.96, depending on the inferred ϕ and ηf | reconstruction of Eqs. 1-4 | no: removed |
| Sec. 4, Topic 1 | ηf about 1 mPa s | order 1 mPa s or less (0.5 fits better than 1; 0.1 Pa s fails) | one ϕ fitted per line | yes, reworded |
| D-05 | Eq. 7 low by up to 35%, Cross form high by up to 55% | 34-35%, 54-56% | numerical solution of Eqs. 2 and 4 | yes |
| D-06, D-09 | 0.50; 0.62 | 0.503; 0.624 | 1/(αβ+1) | yes |
| E-01 | ϕJ = 0.663 | same | formula at 0.32 | yes |
| E-02 | B factor 3-4, A factor 2 | same | parameter table, p. 17 (read from the page image) | yes |
| A-02, B-02 | 1813 Pa; 1.117, 3.34 | same | 2γ/d; 1.29^(1/2.3); 2.99 × 1.29^(0.99/2.3) | yes |

## 3. Quotations

All 28 claim texts were compared with the paper. Against the supplied layout text 16 match exactly; the other 12 (A-01, A-03, B-02, B-03, B-05, B-06, C-01, C-03, D-01, D-03, D-06, E-04) fail because the two columns are interleaved. They were checked by hand in a reading-order extraction (`pdftotext -raw`) and, for C-03, across the page break: all are verbatim apart from symbol and line-break differences. No text was changed.

## 4. Consistency

The synthesis table and `claims.json` (built from the blocks) were aligned after the changes below. No other mismatch was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | The collapse and exponent survive any common rescaling of Π | partly | kept Major: a rescaling does not explain factors that differ between series, and A is not established | — |
| C-04 | The source may use another droplet radius | no | verdict and severity raised (below); radius reply answered: it cannot supply a factor 8 | — |
| D-02 | Adjustments are within one standard uncertainty, and the Fig. 4 caption says so | partly | answered with evidence (caption now cited); kept Major | — |
| D-03 | On seven decades a factor below 1.6 is good agreement | yes | kept Major | — |
| D-04 | SI.5B states that Δϕ is reconstructed | yes: the abstract and conclusions present it as a measured collapse | kept Major; one speculative sentence on the reconstruction removed | — |
| D-05 | The paper says Eq. 7 sums two asymptotes | no | kept Major (headline rule); confidence High to Medium | — |
| E-01 | The exponents are those of the pressure-imposed laws, and SI.3/SI.6 say how they were fitted | no | verdict Contradicted to Partially Supported; confidence High to Medium; kept Major | SI.3, SI.6: similar fitted exponents are reported |
| A-04 | The formula is only corroboration | no | severity Major to Minor | pp. 3-4 and Fig. 2 caption (intercept from yield onset); table p. 17 (ϕJ = 0.74 ± 0.01); Eqs. 2, 4 use differences only |
| C-02 | All three series lie near the drawn line | no | severity Major to Minor | Fig. 2B: all points within about 15% of the line over more than two decades |
| C-03 | ϕJ also follows from the Π-imposed fit, and only differences matter | no | severity Major to Minor | table p. 17; Eq. 4 |
| E-02 | The conclusions concern exponents and form | no | severity Major to Minor | SI.3 last sentence; Conclusion p. 7 |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-04 was rated as agreeing in shape; the paper's own points and curve give K near 0.4, not 3.2 | rewritten; new main problem I-2 | group_C, synthesis, methods, ref_18 | C-04 | yes: Partially Supported/Minor to Contradicted/Major, confidence Medium to High |
| 2 | "fitted line" in C-02 meant the legend formula; the drawn line differs from it | numbers restated against both; the line mismatch added to C-01 | group_C, synthesis, extraction | C-01, C-02 | severity Major to Minor |
| 3 | A-04 and C-03 over-rated; old I-2 | moved to minor points | group_A, group_C, synthesis | A-04, C-03 | severity Major to Minor |
| 4 | E-01 too strong | rewritten | group_E, synthesis | E-01 | Contradicted to Partially Supported |
| 5 | E-02 over-rated; size of the differences in the laws not said | caveat added | group_E, synthesis | E-02 | severity Major to Minor |
| 6 | Unreproducible numbers for unadjusted predictions | removed; Fig. 4 caption's "within uncertainties" added | group_D, synthesis | D-02 | no |
| 7 | ηf and reconstruction statement too precise | reworded | group_D, methods, synthesis | D-02 | no |
| 8 | D-05 confidence; reply added | edited | group_D, synthesis | D-05 | confidence only |
| 9 | Zenodo record misattributed; C-007 quotation not specific | corrected | citations, ref_73, synthesis | E-04, B-03 | no |
| 10 | "cycle check [C-003]" read as a flow-curve check | reworded: the source's cycles are static compression tests | methods | — | no |

Final sweep: C-002 is used only for the file content of the record, which is confirmed. No other source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-006 and C-009 were read as abstracts only. The coefficient and radius convention of the static osmotic law were not seen; the C-04 verdict rests on the paper's own definitions and figures, not on that source.
