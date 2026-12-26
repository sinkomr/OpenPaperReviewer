# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open.

Valid: C-001 to C-018 (18 sources). All 18 records were looked up with `verify_citations.py` (18 match). C-001 (arXiv:2006.04718v2, Eq. 8) and C-002 (arXiv:cond-mat/0605612v1, renormalized penetration depth and the 1/T bound-state upturn), on which Major or Contradicted findings rest, were downloaded and checked again in this phase. For C-006 the exponent 2.09 and for C-011 the attribution of loss partly to two-level fluctuators were also checked. For the others the recorded quotation was compared with the statement it is cited for.

The C-011 quotation did not show the statement about two-level systems made in F-04. It was replaced by a sentence of the same abstract that does.

## 2. Numbers

Figure values were digitized again from new `pdftocairo -svg` exports with scripts written in this phase.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, moment density | c = n × 7.8×10⁻³⁰ K m³; 19 and 12 per cell; range 10 to 34 | 7.81×10⁻³⁰; 19, 12; 10 to 34 | µ0 (1.73 µB)²/(3kB); n = c/that; × 174 Å³; c = 0.45 to 1.55 K | yes |
| D-01, D-02, c/θ | 0.08 to 0.14 | 0.085 to 0.143 | 0.45/5.32; 1.55/10.81 | yes |
| D-02, consistency check (not in review) | none | about 3×10⁻⁴ | ½ α × ½ × 0.39 × Δ(c/(T+θ)) from 0 to 6 K, with α ≈ 0.074, c = 0.86, θ = 8.4; the observed rise is about 2.7×10⁻⁴. The thin-film factor does not rescue small c | n/a |
| B-04, Fig. 2(a) | chip 1 1 to 7 %; chip 2 −4, −6, −21, +18, −10 % | same | end points at −130 and −80 dBm | yes |
| B-04, error bars and loss | half-heights 0.35, 0.26; 2.3×10⁻⁵, 3.6×10⁻⁵ | 0.355, 0.26; 2.3×10⁻⁵, 3.6×10⁻⁵ | caps at −130 dBm; differences of 1/Qi | yes |
| B-02, F-03, Fig. 2(c) | 6831 to 16564; peaks 5.6 to 7.9 K | same | maxima of the ten curves; Table A1 | yes |
| C-01, C-04 | rms 0.037 and 0.0081×10⁻³ (54 points) | 0.0368 and 0.0081 | data minus plotted curves | yes |
| C-01 refit | 0.025 to 0.028×10⁻³ | 0.025 to 0.028 | y0 + A g(T) − bT², f = 4.17 to 5.67 GHz | yes |
| C-02 | minimum at 0.104 K; dip −0.044×10⁻³ | 0.104 K; −0.0435 | Eq. 2; plotted curve | yes |
| C-03 | 0.42, 1.15, 1.59 at 1, 10, 40 K | 0.423, 1.152, 1.593 | Eq. 2 with a digamma series | yes |
| D-03 refit | rms 0.029×10⁻³ at Γ = 1 K, "worse at smaller Γ" | 0.029 at 1 K; 0.0082 at 8 K; 0.0062 at 15 K; 0.0059 at 30 K | y0 − K/(T+Γ) − bT² | values yes; the conclusion drawn was incomplete (correction 1) |
| E-01 | 1/Qi = 1.335×10⁻⁴ + 6.47×10⁻⁵ tanh, rms 0.4; Q_TLS ≈ 4×10⁴ at 1 K | 1.3346×10⁻⁴, 6.473×10⁻⁵, 0.46; 4.05×10⁴ | fit to the dashed curve | yes |
| E-03 | 1/Qi = 1.451×10⁻⁴ − 1.506×10⁻⁵ ln T; rms 119 against A + B ln T; 34 for data against Table A1 | 1.4505×10⁻⁴, 1.5056×10⁻⁵ (rms 0.06); 119; 34 | fits to the solid curve and data | yes |
| A-03 | about 8 % in λ per 0.5 % in fs | 8.4 % | 0.5 × 27 / 1.61 | yes |
| E-05 | ωτ = 0.03 and 0.6 | 0.031, 0.63 | 2π × 5 GHz × τ | yes |

## 3. Quotations

All 38 claim texts were matched by `build_claims.py` against `plain.txt`: 28 exact, 8 as words only (symbols and line breaks), 2 not found. The two (A-03, F-02) were checked by hand and are verbatim apart from line-end hyphenation in the extraction ("zerotemperature", "dwave"). The source quotations of C-001 and C-002 were found in the downloaded texts.

## 4. Consistency

No differences between blocks, synthesis table and `claims.json` after `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | Sec. V gives the right range (7×10³ to 1.7×10⁴, 6 to 8 K), so only the abstract and Sec. II need a number changed. | yes, the block names Sec. V | none; it stays Major under the rubric's headline rule | — |
| B-04 | The text says "negligible"; most of the loss does not change and the chip 2 changes have both signs. | yes, in the block's strongest reading | none; the abstract says "no observable", which the chip 2 traces do not allow | — |
| D-01 | Bound states remain possible, and the paper says the two origins are not distinguished. | partly | none; moments at the fitted size are excluded and no bound-state expression is tested, so the attribution is narrower than written | — |
| D-02 | The fit is called only phenomenologically consistent, so c need not be read literally. | yes (the Curie-Weiss shape is only a fitting form) | none; Sec. VI names "dilute magnetic moments", which the fitted size contradicts | — |
| D-03 | Broadening cuts off the 1/T term, so 1/(T+θ) with θ of several kelvin is a fair stand-in, and no origin is claimed as established. | no; the refit shown did not report large Γ | verdict lowered to Partially Supported; severity lowered to Minor | Sec. III, p. 4: divergence "cut off ... by finite broadening", no separate bound-state fit, and "data do not distinguish". The claim of consistency survives, and the paper states the limit itself |
| C-03 | The case against TLS also rests on the line shape and curvature. | yes (C-01, C-02) | severity lowered to Minor | Sec. III, p. 4 (missing minimum near 100 mK and different curvature): the conclusion against TLS stands without the saturation argument for the frequency |
| E-08 | Sec. IV says quasiparticle loss may dominate, and the origin is called unresolved. | partly | severity lowered to Minor | Sec. IV, p. 5 ("quasiparticle loss may also dominate"), Abstract and Sec. VI (origin unknown): every conclusion rests on these hedged statements; only the Sec. I sentence overreaches |
| F-02 | σ1 rising with T matches earlier reports, and nothing else in the paper needs τ. | partly (F-01 covers λ) | severity lowered to Minor | Sec. IV, p. 4, Fig. 4(a), which reports σ1 only: with "σ1" for "τ" the high-temperature statement and all other conclusions stand |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-03 reported the cut-off 1/T refit only up to small Γ; at Γ ≥ 8 K it fits as well as the paper's curve | Block, summary and synthesis I-1 rewritten; D-01 wording adjusted; group D counts updated | group_D.md, 06_synthesis.md | D-01, D-03 | D-03 Unsupported → Partially Supported; Major → Minor |
| 2 | C-03 rated Major although every conclusion stands without the argument | Severity Minor; moved to the minor points | group_C.md, 06_synthesis.md | C-03 | no (Major → Minor) |
| 3 | E-08 rated Major against hedges the paper states | Severity Minor; moved to the minor points | group_E.md, 06_synthesis.md | E-08 | no (Major → Minor) |
| 4 | F-02 rated Major; no other conclusion depends on τ | Severity Minor; moved to the minor points | group_F.md, 06_synthesis.md | F-02 | no (Major → Minor) |
| 5 | C-011 quotation did not show the TLS attribution | Quotation replaced from the same abstract | citations.json | F-04 | no |
| 6 | Citation verification said partial although every cited source is confirmed | Set to all; limits reworded | 06_synthesis.md, run.json | none | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-010 to C-015 and C-018 were read as abstracts only.
