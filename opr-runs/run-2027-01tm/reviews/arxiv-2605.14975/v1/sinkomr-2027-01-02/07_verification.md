# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had an error. Record lookup (`verify_citations.py`): 12 of 12 match; the only notice is the known correction to C-004 (C-005). Quotations for C-001 to C-004 and C-006 to C-011 were matched mechanically against the downloaded arXiv texts. The statements behind Critical and Major findings were checked in C-003, C-007, C-008 and C-009, and those used beside them in C-001, C-002 and C-004. C-005 was not reopened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Kato et al. 2004 | metadata | could not open | — | stays unverified; no Critical or Major finding rests on it; search logged in Phase 4 |

Valid: C-001 to C-011 (11 sources).

## 2. Numbers

Values were re-read from the images embedded in the PDF (Figs. 2a–c and 4b–d, circle centres located by template matching) and the page renders at 250–400 dpi. They agree with the review's readings within about 6%. Both sets were refitted.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02, I-1: measured exponents (nc, µ, ρxx) | −1.19±0.12, 2.04±0.20, 1.55±0.51 | −1.20±0.12, 2.04±0.20, 1.56±0.53 | least squares, log10, 8 points | yes |
| C-01: against ρ̄ | 1.74±0.60 | 1.73±0.62 (1.75±0.60 with the review's readings) | same | yes |
| C-01: without low-ρ device; film means; 95% | 2.4±0.5; 2.0±0.8; 0.3–2.8 | 2.46±0.56; 1.86±0.88; 1.56 ∓ 2.447×0.51 | same; t(6) | yes, film means 1.9 |
| E-02: parabolic, intrinsic EY or skew DP | −1.31, 1.82, 2.11 | −1.27, 1.74, 2.10 (re-read) | fit of n^(1/3) µ ρxx^2 | yes; µ is 1.1–1.5 s.e. low, 2.2–2.4 with ρ̄ |
| E-02: parabolic, ls constant; skew | −1.12, 1.33, 2.00; −1.64, 2.33, 2.60 | −1.08, 1.25, 2.00; −1.61, 2.25, 2.59 | fit of ρxx^2; µ ρxx^2 | yes |
| E-02: parabolic intrinsic DP (added) | — | −0.78, 0.82, 1.51 | fit of n^(1/3) ρxx^2 | added to the block and synthesis |
| E-01 table, α = −0.2 and −1/3 | as listed | same | A = β+(1+δ)/2−2(3α+2)/(3α) | yes |
| E-01, α = −0.32 (added) | — | skew EY −1.33, 2.04, 3.85 | same | no row fits all three |
| A-07: α | −0.197, −0.316 | same | −α−2/3 = −0.47; −(3α+2)/(3α−1) = 0.54 | yes |
| A-08 | ρ ∝ nc^(−1/3) | same; the page render shows the paper prints nc^-1 | −(−1/3)−2/3 | yes |
| D-02: calc/measured | 1.7, 0.27, 0.16, 0.47 | same from Fig. 4a | 19/11.2, 0.85/3.1, 0.15/0.93, 0.17/0.36 | yes; spin only, total (Fig. 7c) now also given |
| D-02: ls = 2.3 nm | more than 10× lower | about 28–37× | ls^2/(ls+d), d = 11 or 21 nm | yes, as an estimate |
| I-2, B-03 (random) | Bi/Pt 10^4.25–4.43, Bi/V 10^3.78–3.96 | 10^4.25–4.43, 10^3.77–3.95 | log10 ratios | yes |
| C-04 (random) | line 3.2×, 4.2×, 2.3× above Pt, V, InGaAs | 3.1×, 4.1×, 2.3× | fitted line at 17, 41, 3.5e4 µΩ cm | yes |
| A-02 (random) | 21–11 nm | 21.4, 11.1 nm | 633/(4πk) | yes |
| Methods Topic 2 (random) | j changes −33%, +16% | −33%, +16% | parallel conductances at 3030 µΩ cm | yes |
| Methods Topic 2: Table III | within about 2% | 4014 vs 3913 (2.6%), 912 vs 910 | parallel circuit | no; now "about 3%" |

## 3. Quotations

`build_claims.py` on the reading-order text: 20 exact, 2 words only (A-07, D-07), 8 not found (A-08, B-01, B-05, C-02, C-04, D-06, E-01, E-02). All eight and the two were read against the text and page renders: line breaks, sub- and superscripts and figure-layer text explain them. No misquotation or mislocation. Short paper quotations in the synthesis were found in the text.

## 4. Consistency

Before the defence pass the blocks, synthesis table and `claims.json` (built from the blocks) agreed. After the changes `claims.json` was rebuilt and the table edited to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-02 | The comparator is defined as α = 0 (p. 4), and under it no variant gives a positive µ exponent (Fig. 5c,d) | partly | answered with evidence (Critical kept): that model already fails transport (Table I); Dirac and parabolic factors are identical for two scattering cases with per-film inputs. The narrower α = 0 statement is about τ(n), not parabolic bands, so it is not counted as a surviving form; a reader could weigh this as Major | — |
| E-03 | The signal tracks transport parameters, and the limits on mechanism are stated (p. 5) | yes | none; no narrower form of "characterize the nature of spin current" survives once E-02 and mechanism are undetermined | — |
| A-06 | The free-electron row of Table I fails the data | no | answered with evidence | — |
| A-07 | −0.32 is very close to −1/3; ref. 21 finds −1/3 in doped Bi | yes (C-002; E-01) | answered with evidence: no row fits at −0.32 either | — |
| E-01 | The claim is conditional ("can be accounted for if") and α is disclosed as fitted (p. 4) | yes | none: holds only near α = −0.2 | — |
| C-01 | The uncertainty ±0.6 is stated and covers the refits | no | verdict lowered, Partially Supported/Major to Supported; confidence High to Medium | Abstract and Fig. 5 caption state the uncertainty; p. 5 "roughly agrees". The claim survives because refits (1.56, 1.75, 1.9, 2.4) lie in or next to 1.1–2.3; the label mismatch is a correction |
| D-02 | p. 3 states the magnitude shortfall and that orbital terms mitigate it | partly | answered with evidence (Major kept for the unvaried ls); total-signal figures added | — |
| D-03 | p. 3 says "estimated previously"; exponents do not use the value | no | severity lowered, Major to Minor; confidence High to Medium | p. 3 and Tables I–II: the scaling conclusions do not use ls; its sensitivity is carried by D-02 |
| D-04 | The paper also computes EY and says the mechanism is undetermined | no | severity lowered, Major to Minor | p. 5 and Fig. 5a,b: exponent conclusions include EY; under EY the calculated trend still falls (estimate ls 18 to 8 nm) |
| B-05 | The observation is reported; extrinsic terms are named as open (p. 6) | yes | none: no data, and the only test against a non-spin origin | — |
| B-06 | The method is established (refs. 1–5), with orbital terms in the Appendix | yes | none: no thickness or polarization data separate the sources | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-01 rated down for an uncertainty the paper states | Supported; former issue I-3 moved to minor points | group_C, synthesis, claims.json | C-01 | yes |
| 2 | D-03, D-04 severity above what the findings do to conclusions | Minor; moved to minor points; issues renumbered | group_D, synthesis, claims.json | D-03, D-04 | severity only |
| 3 | "Low by up to about 6×" and the ηK statement omitted the spin-plus-orbital total and the lo = 100 nm bar | added | group_D, synthesis | D-02 | no |
| 4 | Parabolic comparison showed no row for the paper's own intrinsic DP case and overstated "both band models" | row added; wording limited to suitable scattering cases; identity argument added | group_E, synthesis | E-02 | no |
| 5 | Table III agreement "about 2%" | about 3% | methods | none | no |

Final sweep: no source was marked as an error, so none is in use as one.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (Kato et al.): the InGaAs point in Fig. 4b and its comparability (C-04, rated Supported with Medium confidence).
