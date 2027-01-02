# Verification log

Done in a fresh context: yes
Web access: yes (limited: the session's proxy refused some repository hosts)

## 1. Sources

No source had a result of error or could not open.

Valid: C-001 to C-006 (6 sources). The record lookup (`verify_citations.py`) matched all six; for C-001, C-002 and C-006 it could not match the title automatically, and the titles were compared by hand. The C-001 and C-002 abstracts were reread on OpenAlex. The recorded quotations of C-003 to C-006 were matched against the downloaded arXiv texts. Full text of C-001 and C-002 was not reached: the Dortmund handle did not resolve and a Bayreuth record (not open access) is on a host the proxy refuses. The paper's other references named in the scrutiny files ([11], [40], [47], [52], [57], [58]) carry no finding of the review and have no entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04, integrals of Fig. 2(b), 80/100/115 K | 1.6e-9, 9.9e-9, 3.0e-9 | 1.6e-9, 9.9e-9, 3.0e-9; 1.8e-9, 9.5e-9, 2.4e-9 from fit-line end points | S1 × 1e-3 × (1 − 1000^(1−α))/(α − 1), crops at 900 dpi | yes; ratio restated as 3-4 |
| C-04, Fig. 2(d) | 2.3e-8, 1.1e-9 at 115 K | 2.25e-8, 1.0e-9 | read at 900 dpi | yes, 115 K value adjusted |
| C-04, sample II at 97 K | 1.9e-9 | 1.8e-9 | as above, S1 = 7.5e-7, α = 1.38 | yes |
| C-06, (δR/R)² at 100 K for 2 mK | 5.3e-8 | 5.3e-8 | (0.5 × 2303/1e4 × 2e-3)² | yes |
| C-06, at 115 K | 9.6e-9 | 8.8e-9 | derivative 0.27 | adjusted |
| C-06, added: slope ratios | — | 6 (100/115 K), 16 (100/85 K) | (0.115/0.047)², (0.115/0.029)² | new |
| E-02, Fig. S4(f) slope | -225 µV/K | -225 µV/K | (247 − 697) µV / 2 K | yes |
| E-02, Fig. 4(a) at 80 K | +250 µV/K | about +270 µV/K | read at 900 dpi | adjusted |
| E-04, Eq. 5 at 80/100/150/200 K | 4200, 3600, 2350, 1700 | 4179, 3598, 2352, 1722; d, h range -5095 to 12333 at 100 K | printed equation, checked on the page image | yes |
| E-05, derivative dip | -8.2 µV/K² | -8.2 µV/K² at 100.3 K | read at 900 dpi | yes |
| D-02, σ and P(0)σ | 1.99, 2.40, 1.78 Ω | 1.99, 2.41, 1.78 Ω | σ² = X0/(2 ln10 Y0) | yes; inference withdrawn |
| F-01, change in c, 145 to 95 K | 0.02 Å | 0.030 Å | read at 300 dpi | no, corrected |

## 3. Quotations

All 40 claim texts were matched mechanically: 36 exact. C-02, C-07, F-06 and G-07 were not found whole because columns, figures or hyphenation split them; their fragments were found in the text. Quotations in the Critical and Major blocks were spot-checked against the text and page images.

## 4. Consistency

`build_claims.py` reported no difference between registry, blocks and `claims.json`. The synthesis appendix table was regenerated from `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| G-01, G-06 | Noise, resistance and thermopower change at about the same temperature, in two crystals | yes, I-1: all are transport; no order parameter | none | — |
| F-02 | The distorted cell is 71 meV lower in energy and reachable through I4 | partly | answered with evidence (F-02 block; Fig. 5 caption) | — |
| F-03, G-07 | The calculation shows a gapped, lower-symmetry state | yes: it is the imposed CDW model | none | — |
| E-06 | Worded as "suggests" and "possible" | yes: no Fermi-surface probe | blocked-by E-05 removed | — |
| E-05 | S turns over from +360 µV/K to negative values near T*, a large anomaly | no | verdict lowered (Unsupported to Partially Supported), severity Critical to Major | Fig. 4(a) and Sec. II.C ("anomalous drop in S"): the turnover stands as a narrower claim; the sharp 100 K feature does not |
| E-07 | Sample II has a maximum near 104 K in both cycles | partly | verdict lowered (Unsupported to Partially Supported); Major kept | Fig. S5 insets: the maximum is shown; the drop is not |
| E-02 | Data do reach 80 K, and both sets show a fall in S | partly | verdict lowered (Contradicted to Partially Supported); Major kept, as the sign at 80 K is unresolved | Figs. 4(a) and S4(f): the measurement range stands |
| C-04 | Fig. 2(d) and sample II show an order of magnitude | partly | answered; Major kept | — |
| C-06 | Trace steps exceed what ±2 mK allows; the peak is steeper than the slope on one side | no | answered with evidence; Major kept, since (dlnR/dT)² peaks at the same temperature | — |
| D-04, D-05 | Kurtosis peaks reproducibly, as at other transitions [43, 46] | yes | none; blocked-by removed from D-05, which fails on its own grounds | — |
| F-01 | c is flat to 145 K, then drops at 95 K | no | answered (F-01 block); confidence High to Medium | — |
| F-06 | The symmetry analysis identifies the displacing atoms | yes: I4 already preferred at 220 K | blocked-by removed | — |
| G-02 | "Argued the possibility"; observed only far below T_CDW | partly | answered; verdict kept at Medium confidence | — |
| G-03 | Tetramerization is a further ingredient beyond the acoustic wave | yes: the abstract places it in the modulated phase | none | — |
| G-04 | The sources do give a Higgs-like massive phason at low temperature only | no | verdict lowered (Contradicted to Partially Supported); Major kept | Sec. III cites [15, 64]; the low-temperature mode stands, the secondary transition does not |
| G-05 | Rests on [15] | yes | blocked-by removed | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-01 judged Contradicted from trace width; both traces span about 0.3 % and the 100 K slow excursions are larger | Supported, no severity | group_C, synthesis, methods, extraction, claims | C-01 | yes: Contradicted to Supported |
| 2 | E-04 applied "The fit ... deviates largely" to Eq. 5; it refers to the earlier Δ/T fit | Partially Supported; rounding named as likely cause | group_E, synthesis, claims | E-04 | yes: Contradicted to Partially Supported |
| 3 | E-05 rated as having no surviving narrower form | Partially Supported, Major | group_E, synthesis, claims | E-05, E-06 | yes |
| 4 | E-07, E-02, G-04 judged more harshly than their narrower forms allow | Partially Supported | group_E, group_G, synthesis, ref_15, ref_64, claims | E-02, E-07, G-04 | yes |
| 5 | D-02 treated panel normalizations as inconsistent, which assumes an unstated definition of P | Stated as not checkable | group_D, methods, synthesis | D-02 | no |
| 6 | Methods Topic 4 claimed a factor-2 error against a free-electron formula recalled from memory, which depends on the scattering model | Sentence removed | methods | E-03 | no |
| 7 | F-04 said it was unstated whether 71 meV is per cell; the paper says the 22-atom primitive cell | Corrected | group_F | F-04 | no |
| 8 | F-01 read the drop in c as 0.02 Å | 0.03 Å | group_F, extraction, synthesis | F-01 | no |
| 9 | D-01 block relied on an unchecked recall of the literature | Replaced by "No source was checked" | group_D | D-01 | no |
| 10 | C-04 and C-06 numbers and replies | Updated as in section 2 | group_C, synthesis | C-04, C-06 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-001 and C-002 were verified from abstracts only; G-02 and G-03 rest on them.
