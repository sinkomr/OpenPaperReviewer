# Verification log

Done in a fresh context: yes
Web access: yes (data.4tu.nl blocked by network policy; not attempted)

## 1. Sources

No source has the result error or could not open; `citations.json` holds all eleven.

Valid: C-001 to C-011 (11 sources). Record lookup: 10 matches; C-005 reported a first-author mismatch that is only the diacritic (Søndergård / SONDERGARD). C-008 abstract re-read from OpenAlex. C-011 and C-010 were read in part.

## 2. Numbers

Values from the PDF's vector drawings.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, B-03: D5 per-resonator tan δ | 3.4, 1.4, 1.7, 3.1, 4.1, 2.9, 3.1×10⁻³ | 3.44, 1.36, 1.70, 3.05, 4.10, 2.87, 3.14 | 1/(pMS·Q); Q = 1.71, 4.31, 3.47, 1.56, 1.02, 1.00, 0.51×10⁶ | yes |
| B-07: weighted fit, all seven | 1.8×10⁻³, χ²red ≈ 6 | 1.79, 6.4 (residuals in Q); 1.62, 4.1 (relative); 1.54, 2.7 (in 1/Q); paper's line 1.64, 7.1 | σ = half the error bar (bars are symmetric in Q) | yes; weighting dependence added |
| B-07: without H2, H3 | 3.3×10⁻³, χ²red ≈ 0.1 | 3.26, 0.11 | as above | yes |
| B-03: medians D1-D5 | 5.8, 3.5, 3.2, 2.1, 3.1 | 5.8, 3.5, 3.3, 2.1 (with H7), 3.05 | per-device median; geometric mean D4 2.9, D5 2.6 | yes; geometric mean reverses D4/D5 |
| C-07: δf data/curve, ppm | -5.4/-4.4, -15.5/-8.9, -8.6/-5.8, -21.5/-16.2 | -5.40/-4.36, -15.43/-8.87, -8.59/-5.78, -21.47/-16.17 | Fig. 4e coordinates | yes (D6 now -15.4) |
| C-07: implied scales | shift 0.76-1.1 K against loss fits 0.47-0.88 K | shift/loss slopes 0.79/0.88, 0.77/0.61, 0.74/0.42, 1.10/0.87 K | ln(ratio of last two points)/Δ(1/T), D4, D6, D7, D8 | no: the old text compared point slopes with global fits |
| B-05: devices in Fig. 3b | seven | D1-D5, D8, D10 | rendered page 5 | yes |
| B-06, B-02: Fig. S13, D5 | 1.7, 4.3, 3.5; 1.75, 1.55, 1.95; 1.95, 2.2×10⁶ | same on rendered page 37 | ratios 4.3/1.55 = 2.8, 3.5/1.95 = 1.8 | yes |
| D-03: T1 with 3.1×10⁻³ | 145-225 µs; 90-190 µs with Purcell | 143-223; 90-188 | 270-420 × 1.64/3.1; rates added with 240-1200 µs | yes |
| C-02: QP at 1 K | Q ≈ 2×10⁵, δf/f0 ≈ -18 ppm | 2.0×10⁵, -18 ppm | Eqs. 4-6 | yes |
| A-05: Ti thickness | 0.4, 1.1, 2.4 ML | 0.43, 1.11, 2.39 | Å / 2.34 | yes |

## 3. Quotations

All 42 claim texts matched against the paper text: 37 exact. A-05, A-09, A-12, D-01 and D-02 were not matched because of hyphenation and column or figure breaks; checked by hand, no wording difference found. Source quotations of nine full-text entries and C-008 were compared with the source; C-001's read "we observe" where the source reads "and observe".

## 4. Consistency

`claims.json` rebuilt from the registry and blocks after the changes; the synthesis table was edited to match. No remaining difference found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | Sec. 2 says the full parameter space is not exhaustively explored | no | none | Abstract and Sec. 5 still claim a widened space, so the caveat does not cover the conclusion |
| B-01 | Sec. 5 compares with [18, 27, 29] | no | answered with evidence | — |
| B-02 | H1's fit is poorly constrained (Fig. 3 caption) | no | answered with evidence: other two methods give ≤2.2×10⁶ | — |
| B-03 | Fig. S7k and Fig. 3b put D5 first | partly | severity lowered Major → Minor | Fig. 3b caption ("showing similar TLS-limited performance") and Sec. 5: no conclusion rests on the ranking; parity (B-04) and the absence of activated loss in D5 stand without it |
| B-07 | A weighted fit with χ²-scaled uncertainty, as Sec. S8 states | partly | Contradicted → Unsupported; Major → Minor | Sec. S13: the value is used only for the qubit T1 estimate, which is left open there ("further systematic study"); no abstract or Sec. 5 conclusion uses it |
| C-03 | Sec. 4 and the Fig. 4 caption speak of one seeded film | yes | none | Abstract and Sec. 5 still generalize to extended treatment |
| C-04 | Sec. 5 hedges ("may also be influenced", origin unresolved) | partly | none | Abstract states the role of growth route and processing without the hedge |
| C-07 | Sec. 6.5 discloses the imposed Tact; loss points also exceed curves for D4, D6 | partly | Contradicted → Unsupported; Major → Minor; confidence Medium | Sec. 4 (activated form used "phenomenologically") and Sec. 5 ("leaving its microscopic origin unresolved"): the activated loss (C-03, C-06) stands without the shared scale |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-07 judged Contradicted, Major | Unsupported, Minor; fit weighting described | group_B, synthesis, claims.json | B-07 | yes |
| 2 | B-03 severity | Minor; statistic dependence stated | group_B, synthesis | B-03 | no |
| 3 | C-07 compared point slopes with fitted scales | Like-for-like slopes; Unsupported, Minor, Medium | group_C, synthesis, 05_methods | C-07, C-08 | yes |
| 4 | B-01 omitted the paper's own comparison sources | [18], [27], [29] addressed | group_B, synthesis, citations.json | B-01 | no |
| 5 | Deep-dives labelled reviewer's notes as limitations the authors state | Relabelled or replaced with the authors' own where found | ref_8, 9, 11, 12, 13, 17, 20, 29, 30 | none | no |
| 6 | "All nine read in full were preprints" (eight in full, one abstract) | Corrected | synthesis | none | no |
| 7 | C-001 quotation not verbatim | Corrected | citations.json | none | no |
| 8 | D-07 block implied BOE was shown not to add the loss | "BOE was not tested" | group_D | D-07 | no |
| 9 | 05_methods attributed independent fitting of loss and shift to [20] | Now says both channels are reported | 05_methods | C-07 | no |
| 10 | Limits said log-axis error bars were symmetrized | They are symmetric; limit reworded | synthesis | B-07 | no |
| 11 | Verification line "partial" with every source confirmed | "all" | synthesis, run.json | none | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-008 and C-011 were opened at abstract level (C-011 with passages of the body); all preprint-read sources were not checked against published versions.
