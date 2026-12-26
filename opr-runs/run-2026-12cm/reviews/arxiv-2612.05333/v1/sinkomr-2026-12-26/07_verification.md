# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error or could not be opened at least as an abstract.

Valid: C-001 to C-015 (15 sources). C-014 and C-015 (the paper's Refs. [41], [42]) were named in D-05 without entries; their abstracts were opened and they were added. Records were looked up with `verify_citations.py`: 14 match (C-012: title to be compared by hand because of markup in the record; it agrees), C-011 has no DOI and was checked against the report itself. Sources behind Critical or Major findings and Contradicted verdicts that were re-read: C-001 (Eqs. 40–41, 46–49), C-002, C-011, C-013.

The copy of Ref. [40]'s published XML left by the review was a server error response, not the article. The same URL returned the article on retry; the recorded quotation is in it, and its ref. 28 is the paper's Ref. [37].

## 2. Numbers

The paper page was converted again to vector form (identical to the file the review used) and the review's scripts were rerun.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01, D-01 | 13.37, 25.35, 35.81 cm⁻¹ | same | bright-mode condition, Eqs. (3)–(5), (10) | yes |
| D-01 | largest miss 1.05 cm⁻¹, 4% | 1.05, 3.98% | 26.4 − 25.35; /26.4 | yes |
| D-01 | 0.076 m0: 24.61, 34.76; 7%, 3% | 24.61, 34.76; 6.8%, 2.6% | model rerun | yes |
| D-01 (added) | 0.076 m0 with permittivity 12.8 | 24.04, 33.96; 8.9%, 4.9% | model rerun | new |
| D-02 | model shifts 0.58, 0.82; measured 1.6, 0.8 cm⁻¹ | same | 25.35 − 24.77; 35.81 − 34.99; Table I | yes |
| D-02 | 150 K: model 1.9, measured 3.0 | 1.92, 3.0 | 25.35 − 23.43; 26.4 − 23.4 | yes |
| B-04 | 150 K νr 22.1–23.2, Δ 3.9–7.9; 10 K Δ 4.9–10.2 | 22.10–23.20, 3.91–7.86; 4.88–10.22 | refit, four windows | yes |
| B-03, I-1 | 150 K dip 0.03 below value at 20 cm⁻¹ | 0.033 | 0.680 − 0.647 | yes |
| E-06 | τ from data 0.91, 0.86, 1.5, 0.99 ps | 0.91, 0.86, 1.54, 0.99 | 1/(2πΔ√T), relative T 0.575, 0.60, 0.475, 0.72 | yes |
| E-06 | τ of Fig. 4b 4.0, 3.0, 1.8, 0.93 ps | 4.07, 3.05, 1.79, 0.94 | µ m*/e with 0.0716 m0 | yes |
| E-06 | γ/2π = 0.040 THz at 10 K | 0.040 | 1/(2π × 4.0 ps) | yes |
| E-06 | predicted Tmin 0.77 at 100 K | 0.765 | Γ = γ10(1/√0.575 − 1) = 0.080 ps⁻¹; [0.556/0.636]² | yes |
| E-02 | relative Γ 0.22 : 0.43 : 0.34 and 0.17 : 0.057 : 0.011 | same | m² α exp(−4πmD/L) | yes |
| E-08 | about 60% phonons at 100 K | 58% | 1 − 4.4e4/1.06e5 | yes |
| E-04 | µother 1.06e5 | 1.063e5 | 1/(1/101000 − 1/2.65e6 − 1/8.99e6) | yes |
| B-06 | 39% drop | 39% | (8.0 − 4.9)/8.0 | yes |

## 3. Quotations

All 33 claim texts were matched mechanically against a plain text extraction: 27 exact, 1 as words only (E-08), 5 not found (B-02, B-05, C-01, D-04, E-03). The six were checked by hand and are verbatim; the differences are line breaks, hyphenation and symbols. Quotations within the Major findings (B-03, E-06) are verbatim. Fig. 2 was looked at again for B-03: no marker or resolved dip at 200 K, no N = 3 dip at 150 K.

## 4. Consistency

B-03 as first written (headline, Contradicted, Major) broke the rubric's pairing and the claim check rejected it; see section 6. After the changes, blocks, synthesis table and `claims.json` agree.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | "Up to 200 K" means below 200 K, and the modes survive far above 77 K | partly | verdict changed to Partially Supported; severity kept | p. 2, Table I, Fig. 2: both modes to 100 K, N = 2 weakly to 150 K. N = 3 is gone by 150 K, so the 200 K wording still fails |
| B-04 | Table I positions are sound where the comparisons use them; only uncertainties are missing | partly | severity lowered Major → Minor | Table I (p. 3) and Fig. 2: positions reproduce within 0.3 cm⁻¹ to 100 K. The 150 K weakness is carried by D-02 and B-05, so no further conclusion needs narrowing |
| D-01 | Mass is an independent measurement, nothing is tuned, misses are inside the resolution | no | verdict raised to Supported, severity removed; mass discrepancy kept as a stated caveat | pp. 3–4 (m* from Ref. [37], same heterostructure), p. 3 (permittivity), Tables I and II, Fig. 2 caption (2 cm⁻¹): the claim holds with the paper's stated inputs. It still rests on mass values not verified here (D-03) |
| D-02 | Model matches N = 3 and the 100 and 150 K points of N = 2 within resolution | yes, D-02 | none | — |
| E-06 | Excess width is temperature-independent instrumental or inhomogeneous broadening, with γ(T) taking over above 100 K (p. 4, constant widths) | partly | answered in the block | — (not shown in the paper) |
| F-04 | Persistence to 100 K is what viability for cooled devices needs (abstract, first sentence) | partly | severity and verdict kept; confidence High → Medium | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Headline claim Contradicted with severity Major | Partially Supported, Major; 200 K contradiction still stated | group_B, synthesis, claims.json | B-03 | yes: Contradicted → Partially Supported |
| 2 | D-01 narrowed although the narrower statement was the claim with a caveat | Supported; I-2 now covers D-02 only; caveat moved to section 4 | group_D, synthesis, ref_28, claims.json | D-01 | yes: Partially Supported → Supported; Major → none |
| 3 | B-04 rated Major for missing uncertainties | Minor | group_B, synthesis, claims.json | B-04 | severity only |
| 4 | E-02 held two assertions, one right and one wrong | split: E-02 (mode-number law) and new E-09 (temperature independence, Supported) | registry, group_E, synthesis, claims.json | E-02, E-09 | E-02 unchanged |
| 5 | E-06 called 60–120 GHz in Ref. [28] "extra radiative broadening" | it is the total linewidth of the fundamental mode (12 µm period), attributed to added radiative damping | group_E | E-06 | no |
| 6 | F-04 confidence High for a judgement experts may weigh differently | Medium | group_F, synthesis, claims.json | F-04 | confidence only |
| 7 | [41], [42] said to be checked as records only; no table entries | abstracts read; C-014, C-015 added | group_D, synthesis, citations.json | D-05 | no |
| 8 | Citation verification marked partial although every source relied on was opened | all | synthesis, run.json | none | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified: none. Limits that remain: Ref. [37] was read as an abstract only, so its mass values and relaxation times are unchecked (D-03, E-05 Cannot Evaluate; D-01 and D-02 use the values as the paper gives them). Other abstract-only sources are listed in `citations.json`.
