# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Record lookup (`verify_citations.py`): 7 match, 1 year mismatch (C-001), 2 without identifier. OpenAlex abstracts were re-read for C-001 to C-005; the preprint of C-001 was re-read from the Phase 4 copy.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Kopylov et al. [36] | full text (preprint) | error | misattributed (year 2023, record 2022) | patched; argument unaffected; status corrected |
| C-006 | Min and Nam [55] | metadata | could not open | — | stays unverified; no verdict rests on it |
| C-007 | Bai et al. [26] | metadata | could not open | — | stays unverified |
| C-008 | Aydoğdu and Aydinol [49] | metadata | could not open | — | stays unverified |
| C-009 | Segal et al. [52] | none | could not open | — | stays unverified; F-03 rests on the paper |
| C-010 | GOST 9.914-91 | none | could not open | — | stays unverified; criterion taken as the paper states it |

Valid: C-002, C-003, C-004, C-005 (4 sources). The quotation recorded for C-005 was replaced by one that carries the statement attached to it (corrosion, surface attrition).

## 2. Numbers

Fig. 14 and Fig. 15 were re-extracted from the PDF's vector paths, with the axes calibrated on the tick paths.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-04, E-05, I-7: Fig. 14a area ratios, full/surface/centre | 7 / 22 / 18 × 10⁻³ | 7.0 / 17.8 / 22.4 × 10⁻³ | reverse area / forward area; leader lines: grey = entire area, orange = centre, blue = surface | no: surface and centre were swapped |
| E-02: Fig. 14b, 450–700 °C | 0.021, 0.025, 0.030, 0.031, 0.021, 0.020 | 0.0216, 0.0255, 0.0308, 0.0310, 0.0209, 0.0203 | same | rounding updated |
| E-01: CG curve up to 500 mV | 1.4 × 10⁻⁴ | 1.4 × 10⁻⁴ | same | yes, but over the whole scan to 1200 mV it is 1.0 × 10⁻² (up to 900 mV 4 × 10⁻⁴) |
| E-02: peak-current ratios | 0.005–0.020 | 0.0057, 0.0064, 0.0144, 0.0154, 0.0182, 0.0206 | reactivation peak / activation peak | yes |
| E-02: unannealed curve lies on the 450 °C curve | on | close, not identical (area ratio 0.018 vs 0.022) | dotted path against solid paths | reworded; the dotted curve coincides with the Fig. 14a surface curve (median difference 0.001 decade) |
| E-04 to E-06: Fig. 15, as swaged full/surface/centre | 1.6 / 2.1 / 1.1 × 10⁻³ | 1.7 / 2.1 / 1.1 × 10⁻³ | vector coordinates | yes |
| Fig. 15 error bars | not mentioned | ±0.01 on every point | bar end points | omission; added |
| D-02, D-03: Fig. 13c | 0.247, 0.260, 0.233, 0.236, 0.173 | same on the rendered figure; 0.173/0.247 = 0.70 | 1 − 0.70 = 30 % | yes |
| C-09 | 0.77 mm/year from n = 3 | 0.771 | 3.27×10⁻³ × 100 × (55.85/3)/7.9 | yes |
| B-04 | 5.04 GPa; 1545, 1540 MPa | same | Table 2 | yes |
| F-01 | BCC 5.9–7.7 % (150 °C), up to 17.4 % (450 °C); K 2.22 × 10⁻⁴ | same | preprint text and Table 3 | yes |

No other definition of K tried (area over narrower windows, peak ratio) reproduces Fig. 15 from the curves at 450 °C.

## 3. Quotations

All 45 claim texts were matched mechanically against `plain.txt`: 41 exact, 4 as words only (A-09, B-04, C-07, E-04: symbols and exponents), none missing. The words-only cases were compared with the layout text and are as quoted.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks; the synthesis appendix was edited to the same values. The headline flags numbered 21, above the extraction phase's 5 to 15; they are now 15. A-06, B-02, B-03, B-04, C-05 and E-07 are no longer headline claims.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | Activation peaks of CG and swaged steel are alike in Fig. 14a | no | answered with evidence | — |
| D-01 | No reply found: no CG pitting data | yes | none | — |
| D-02 | Conclusion 2 says only "slightly" | yes | none | — |
| D-04 | 750–800 °C values are clearly lower | yes | none | — |
| A-05 | [16] and the hardness peak support TiC | yes | answered with evidence (Fig. 6 is credited to [40]) | — |
| B-05 | 650–700 °C keeps strength with K below 0.11; p.31–32 concerns 450–550 °C only | no | verdict lowered (Unsupported to Partially Supported), severity Critical to Major | Table 2, Fig. 15 and the criterion on p.10: a narrower statement stands, so the headline rule gives Major |
| E-01 | Reactivation current is plainly higher below 500 mV | yes | added the integration-window and error-bar limits | — |
| E-02, E-03 | Fig. 15 is a mean over samples; curves are examples | yes | none to verdicts | — |
| E-04 | Differences lie within the ±0.01 bars of Fig. 15 | no | verdict lowered (Contradicted to Partially Supported), severity Major to Minor | Fig. 15 bars and Fig. 14a: the direction stands in the curves and no conclusion quotes the number |
| E-05 | Curve labels or examples may be at fault | partly | verdict kept; confidence High to Medium | — |
| E-06 | 350 °C overlaps 450 °C within errors | yes | none: the value at 350 °C still approaches the threshold | — |
| E-09 | A lower vertex is customary | yes | none: the Methods state 1.2 V | — |
| F-01 | The 150 °C ECAP steels hold less BCC phase than this rod | no | answered with evidence | — |
| F-02, F-03 | Offered as hypotheses | yes | none: stated as primary and necessary | — |
| B-02 | "Surface" means the near-surface layer | no | severity lowered, Major to Minor | p.17 and p.33 (iv) state equal surface and centre values and the subsurface ring; only the Abstract's wording changes |
| B-06 | Hardness and tensile-yield fits are good | no | severity lowered, Major to Minor | Fig. 17 prints R² 0.95 and 0.92; Conclusion 3 stands for these |
| D-03 | The direction is right | no | severity lowered, Major to Minor | Fig. 13c: 800 °C is lower than as swaged; Conclusion 3 stands |
| C-05 | The p.9 uncertainty (0.1–0.15) makes the sentence true | partly | answered (the Results use ±0.01); confidence High to Medium | — |
| B-04, D-05, E-07 | No reply that changes the rating | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Surface and centre area ratios of Fig. 14a swapped | surface 0.018, centre 0.022; the curves order them opposite to the text | group_C, group_E, 06 | C-04, E-05 | no |
| 2 | Fig. 15 error bars of ±0.01 not considered | added; limits what Fig. 15 alone shows | group_E, 05, 06 | E-01, E-04, E-05, E-07 | E-04 yes |
| 3 | CG value said to confirm the extraction without saying it depends on the integration window | window stated | group_E, 05, 06 | E-01 | no |
| 4 | Dotted curve of Fig. 14b not identified | coincides with the panel-a surface curve | group_E, 06 | E-02, E-05 | no |
| 5 | Narrower reading of B-05 missed; p.31–32 applied too widely | rewritten | group_B, 06 | B-05 | yes |
| 6 | ECAP 150 °C fractions omitted; Blocked-by on F-01 although it does not fail only through E-07 | added; removed | group_F, ref_36, 06 | F-01 | no |
| 7 | Fig. 6 source not noted | credited to [40] | group_A, 06 | A-05 | no |
| 8 | Severity ratings above the rubric's test | lowered (see section 5) | group_B, group_D, 06 | B-02, B-06, D-03 | no |
| 9 | 21 headline flags | 15 | 02, group blocks, 06 | A-06, B-02, B-03, B-04, C-05, E-07 | no |
| 10 | Year of [36] | 2022 | citations.json | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error other than as corrected.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [55] (what it is cited for in F-02), [26] (martensite context), [49] (DLEPR method), [52] (the grain-boundary model behind F-03 and F-04), GOST 9.914-91 (the 0.11 criterion, also used in B-05 and E-06 as the paper states it). No Contradicted verdict or Critical severity rests on them. [40], cited for Fig. 6, was not opened; the review uses only the paper's own caption.
