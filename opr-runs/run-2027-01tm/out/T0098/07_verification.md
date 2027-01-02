# Verification log

Done in a fresh context: yes (a separate agent with the phase files, not the reasoning that produced them)
Web access: yes (identifier lookups by `verify_citations.py`; sources checked in the copies downloaded during this run)

## 1. Sources

No source is an error or could not be opened. All six records match on lookup.

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources).

Notes. The quotations of C-001, C-002, C-004, C-005 and C-006 match the source text mechanically; C-003 matches apart from the glyph for the bold vector l. C-001 was opened for the ordering temperature, the susceptibility (Fig. 4b), band folding, gap onset, site positions and high-field magnetization. C-003 was opened for the Cn-axis and Wyckoff-position statements. C-002 to C-006 were read as preprints, in the relevant passages.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02, I-3: 12-A1g at 4 K | 134.3 cm-1 | 133.8 ± 0.3 cm-1 | Fig. 4(d) at 900 dpi: ticks 130 and 125 are 133 px apart (26.6 px per cm-1); the point is 101.5 px above 130 | no, corrected |
| B-02: fit curve at 4 K | 129.1 cm-1 | 129.1 cm-1 | grey curve 23.5 px below the 130 tick | yes |
| B-06: 12-A1g hardening | about 10 %, about 5 cm-1 beyond fit | 9.3 %, 4.7 cm-1 | (133.8 − 122.4)/122.4; 133.8 − 129.1 | yes |
| I-2, D-03: 16-A1g antisymmetrized DCP, 120–220 K | 1.1 ± 0.4 % | 1.2 ± 0.3 % | (red − blue)/2 = 0.9, 1.1, 1.25, 1.15, 1.8, 1.0; per-point 1σ √(1.0² + 1.1²)/2 ≈ 0.75, divided by √6 | yes, within reading error |
| I-2: 6-A1g, same range | 0.8 ± 0.5 % | 0.9 ± 0.5 % | (red − blue)/2 = 0.45, 0.5, 1.4, 1.2, 1.1, 0.65 | yes |
| B-02: 12-A1g width | about 5.5 to 2.6 cm-1 | 5.45 to 2.6 cm-1 | Fig. 4(j), 100 K and 10 K | yes |
| B-03: width ratios | two- to threefold | 2.1, 3.0 | 5.5/2.6; 3.9/1.3 | yes |
| A-04: DFT against measured | 1–6 % | 1.1–5.3 % | \|calc − meas\|/meas for six modes | yes |
| C-06: contrast from Eq. (5) | −2 Re(e/a) | same to first order | ((a−e)² − (a+e)²)/(sum) = −2ae/(a² + e²) | yes |

## 3. Quotations

`build_claims.py` matched 30 of 33 claim texts exactly. The three others were compared by hand and are verbatim: A-03 (line-break hyphen in "helicity-exchanging"), C-02 (sentence split across the Fig. 5 caption), D-04 (line-break hyphen in "thermal-expansion").

## 4. Consistency

`claims.json` is built from the registry and the blocks. After the corrections, the synthesis table was compared with it and agrees.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 (Critical) | Magnetic order could lower the symmetry and allow in-plane motion | no | answered with evidence in the block; rating kept | — |
| D-06 (Critical, Unsupported) | Hedged "suggests"; the bulk data deviate from Curie-Weiss below 100 K, which the cited source shows | no; the review described only a 200 K ferromagnetic-like anomaly | verdict lowered to Partially Supported, severity to Major | p. 5 ("comparable deviation from the Curie–Weiss law below 100 K [55]"), borne out by Fig. 4b of [55], with Fig. 5(e,f). The narrower statement that the contrast grows in the range where bulk data indicate correlations survives |
| B-02 (Major) | Eq. (3) counts spin-phonon terms within Δω_anh | no | answered; confidence High to Medium; rating kept | — |
| B-04 (Major) | "Within the spectral window" means the frequencies are in range | yes | none | — |
| B-05 (Major) | The sentence already says "within our experimental sensitivity" | yes: no sensitivity is given and B-06 builds on the null | none | — |
| B-06 (Major) | No soft or folded mode is seen | yes | none | — |
| B-08 (Major) | Hedged "most plausibly"; departures exceed the errors; γ can include anharmonicity | partly | verdict Unsupported to Partially Supported; severity kept | p. 4 (hedge; effective γ) and Fig. 4(d,e): the departures are established, the assignment is not |
| D-02 (Major) | The sentence concerns direction only, which is right | yes (blocked by D-01) | none | — |
| D-03 (Major) | The ±8 T traces clearly separate at 100 K and below | partly | severity lowered to Minor | Fig. 5(e,f): resolution below about 100 K and growth on cooling hold; what fails is a caveat on "onset" and "40 K" that leaves D-04 and the rating of D-06 unchanged |
| E-03 (Major) | Eg phonons could still carry angular momentum | yes | none | — |
| E-04 (Major) | A magnetization-dependent Raman tensor is a form of spin-phonon coupling | no | answered in the block; rating kept at Medium confidence | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The account of [55]'s susceptibility left out that Fig. 4b shows M/H below the Curie-Weiss curve under about 90 K | D-05 re-judged; D-06 reasoning rewritten and re-judged | group_D, ref_55, synthesis, citations.json | D-05, D-06 | D-05 Partially Supported to Supported; D-06 Unsupported, Critical to Partially Supported, Major |
| 2 | E-01 called contradicted although [55] states band folding (q = a*/2) and discusses hybridization with folded electron bands | Re-judged | group_E, ref_55, synthesis | E-01 | Contradicted to Partially Supported |
| 3 | B-08: part of the claim holds; "volume-only baseline omits anharmonicity" ignored the paper's statement on its effective γ | Re-judged and reworded | group_B, 05_methods, synthesis | B-02, B-08 | B-08 Unsupported to Partially Supported |
| 4 | D-03 severity higher than its effect | Lowered | group_D, synthesis | D-03 | severity Major to Minor |
| 5 | 12-A1g position at 4 K misread (134.3) | 133.8 | 00_extraction, group_B, synthesis | B-02 | no |
| 6 | Error bars above 100 K in Fig. 5 given as ±1.3 % | about ±1.0 % | 00_extraction | D-03 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. The paper's supplement was not obtained (C-03, D-07).
