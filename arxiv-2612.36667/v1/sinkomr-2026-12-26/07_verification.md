# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | — | — | none | — | — |

Valid: C-001 to C-010 (10 sources). `verify_citations.py` on `citations.json`: 10 of 10 records match. Every recorded quotation was found in the downloaded preprint (C-001, C-006, C-007 and C-010 by eye, where a two-column layout or symbols defeat the text match). No Critical, Major or Contradicted finding rests on an outside source. For all ten, only the preprint was read, as recorded before.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02, d²f/dP² | 1/χ + 2λ2ρQ − 2λ2²P²/u | same | ρQ = −(r+λ2P²)/2u; F = P²/2χ − (r+λ2P²)²/4u − hP/2; differentiate twice | yes |
| E-02, threshold | \|P\| > Pc/√3 | same | λ2P² > uρQ ⇔ 3λ2P² > −r | yes |
| E-02, ratios | 0.83; 1.0 near 0.65 hc; 1.6 | 0.83; 0.65; 1.67 | χ=λ2=u=1, r=−0.2: F″=1.2, 1.0, 0.6; h=2P(1+2ρQ): 0.585/0.894 | yes |
| E-02, polarization | (not stated) | P ≤ χh/2 inside the pocket | stationarity: h = 2P(1/χ + 2λ2ρQ) | added |
| A-04, D maximum | 0.69 V/nm; 0.20 without ε | 0.687; 0.202 | (3.4·4/16 + 3.4·4/26)/2; Fig. 6 reaches 0.20 | yes |
| A-04, ne maximum | 7.6 vs 6.6 ×10¹² cm⁻² | 7.59; axis ≈ 6.6 | (Ctg+Cbg)·4 V/e; figure re-read | yes |
| D-07, markers | 4.58 … 7.55, factor 1.115 | 4.57 … 7.55; 1.11–1.115 | figure re-read; 2eB/h = 4.11 … 6.77 | yes |
| C-03, 106/210/261 mK | 0.94, 0.73, 0.52 | same | √(1−(T/306)²) | yes |
| C-02, sections (new) | data/model half-widths | ν 0.074/0.076, 0.061/0.066, 0.027/0.040; D 1.96/2.04, 1.72/1.78, 0.84/1.08 | 100 Ω (ln R = 4.6) read from the colour scale of Fig. 3f, g at 450 dpi; model from half-widths 0.077, 2.07 | added |
| D-02/D-04 ratios | 1.10, 1.27; 1.28/1.65, 1.19/1.41 | same | 0.27/0.245, 0.31/0.245; √(14/8.5), 14/8.5, √(12/8.5), 12/8.5 | yes |
| A-05 | ωRC 0.24–0.49; 0.90–0.97 | same | 2π(5–10 Hz)·25.8 kΩ·300 nF | yes |

## 3. Quotations

All 50 claim texts were matched by `build_claims.py` against the reading-order text: 41 exact, 7 as words only (A-03, A-04, B-09, C-04, C-07, E-05, E-10; symbols checked by eye, correct), 2 not found (F-01, F-04; split by a figure and a line-break hyphen, both verbatim on inspection).

## 4. Consistency

No mismatch between blocks, synthesis table and `claims.json` after corrections; `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 (Major) | Eq. (1) is fitted at 10 and 210 mK and then compared with every temperature in Fig. 3f–h; the model is openly phenomenological | no: the review counted only the 106 mK map as a test | verdict lowered to none (Supported) | Fig. 3 caption and p. 4–5: the sections carry the prediction; read at 100 Ω they agree within about one temperature step, so the elliptic form holds. Missing residuals and thresholds remain in C-09 and Topic 3 |
| E-02 (Major) | Polarizability is the linear response; Appendix D states "At balance"; the solid is also less polarized than the liquid at any given field | partly | verdict lowered to Supported | App. D, "Prediction: suppressed polarizability" (Eq. 5) and the last sentence of "Further tests and scope" ("reduced at balance"): the abstract's statement is correct in that sense. The differential excess is kept as a note |
| E-03 (Major) | Same | partly | severity lowered to Minor | Same passages: the condition is stated, so only the p. 5 sentence and "than its surroundings" need it; no conclusion changes |
| E-05 (Major) | The statement is hedged twice; p. 6 proposes capacitance to tell a gradual change from an abrupt switch | yes, after adding the reply to the block | none: severity kept | No passage says why a switch between two insulators of equal σxy must conduct; this is the paper's only transport argument against one of the structures it sets out, so that conclusion must be withdrawn or weakened |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-02 overlooked that Fig. 3f, g test all temperatures | Re-judged | group_C, synthesis, 05_methods, claims.json | C-02 | Partially Supported, Major → Supported |
| 2 | C-03 said the 261 mK data were not shown; they are, in Fig. 3f, g | Re-judged | group_C, synthesis, 05_methods, claims.json | C-03 | Partially Supported, Minor → Supported |
| 3 | C-04 rested on the 10 mK fit input; unfitted 50 and 106 mK data saturate too | Re-judged | group_C, synthesis, claims.json | C-04 | Partially Supported, Minor → Supported |
| 4 | E-02, E-03 rated without the balance condition stated in App. D | Re-judged; calculation kept as a caveat | group_E, synthesis, 05_methods, claims.json | E-02, E-03 | E-02 Partially Supported, Major → Supported; E-03 Major → Minor |
| 5 | D-07 judged Contradicted, but the curves share the markers' scale (14 T reentrant centre ν ≈ −1.53, against −1.545 in Fig. 4g): the axis is off, not the markers | Re-judged | group_D, synthesis, 05_methods, claims.json | D-07 | Contradicted → Partially Supported (Minor) |
| 6 | A-04 omitted that the sign of D in Fig. 6 is also opposite to the formula | Added | group_A, synthesis | A-04 | no |
| 7 | "et al. et al." in Appendix B; C-009 use list lacked C-02 | Fixed | synthesis, citations.json | — | no |
| 8 | Main problems, summary, open questions and limits followed the old verdicts | Rewritten; former I-3 is I-1 | synthesis | — | — |

A-04 and B-08 were checked against the figures and stay Contradicted: Fig. 6 does not show the stated conversion, and panel e of Fig. 7 is labelled c.

Final sweep: after corrections, no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Published versions were not opened; the preprints were read.
