# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Record lookup (`verify_citations.py`): all ten records match.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Shapir et al., Science 364, 870 (2019), read as arXiv:1803.08523v1 | full_text | error | unsupported | dropped: the scanned nanotube is a charge perturbation, not a scanning charge detector; the detector is on the sample-side device. No verdict rested on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-009, C-011, C-012 (9 sources).

C-012 had only a bibliographic record; it was opened as arXiv:1510.06944v2 and supports varactor tuning for impedance matching. Quotations for C-003, C-005 and C-006 were replaced by ones that support the statement the review attaches to them (OpenAlex abstracts).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02 | 8.5 MHz, crossings 218.2 and 226.7 MHz | 8.7 MHz (218.1, 226.7) | re-digitised from the embedded Fig. 3 image | yes, within the stated ±0.5 |
| D-02 | 5.6 MHz at half depth in linear amplitude | 5.7 MHz | half depth against the sloped line | yes |
| D-02 | 1.4 MHz at half depth in dB | 1.5 MHz | same | corrected |
| D-02, figure | 0.29 MHz, 3 dB above the minimum | 0.22 to 0.33 MHz | line centres and line envelope; the tip is one sampled point | yes, within reading precision; range now stated |
| D-02 | "about twenty times" wider | 20 to 29 | 5.7/0.29, 8.5/0.29 | reworded |
| D-02 | Q 26 for 8.5 MHz; 40 or lower | 26; 39 | 221.75/8.5; 221.75/5.7 | yes |
| C-04 | ΔV_G about 2.2 V, about 30 periods | 2.25 V, 32 | 0.2/0.089; /0.070 | yes |
| C-04 | period near 0.16 ± 0.02 V in Fig. 3d | 0.13 to 0.16 V | spacings of dark features, by eye | yes |
| C-03 | extrema 16 to 29 % low; end values +0.02 and -0.08 V | same | read from Fig. 2e | yes |
| C-05 | h^-1.3; ±30 nm | h^-1.3 between 170 and 270 nm (h^-1.7 between 270 and 370); ±26 nm | ln(0.22/0.12)/ln(270/170); 170 × (1.2^(1/1.3) − 1) | corrected to ±25 nm |
| B-02 | 8.9 %, 6.2 meV, 70 mV | 8.95 %, 6.23 meV, 69.7 mV | C_G/C_Σ, e²/C_Σ, e/C_G | yes |
| B-02 | bias window adds about 2 % to the width | about 1 % | √(0.97² + 0.14²)/0.97 | corrected |
| B-04 | 4.3 × 10⁻⁴ e/√Hz; C_G gives 9 % | 4.31 × 10⁻⁴; 8.7 % on charge only | 30e-6 × 2.3e-18/e; 0.2/2.3 | corrected: the 9 % does not apply to the voltage figure |
| B-05 | 190 Hz, 0.56 nF | 189 Hz, 0.56 nF | 1250/√(6.7² − 1); 1/(2π × 190 × 1.5e6) | yes |
| D-03 | 0.056 e/√Hz | 0.056 | 3.9e-3 × 2.3e-18/e | yes |

`figures/fig3b_width.png` was checked against the paper's image: both bars and labels stand; no change.

## 3. Quotations

All 24 claim texts were matched by `build_claims.py`: 21 exact, 1 as words only (D-03), 2 not found (B-04, C-04). The three were checked by hand and are verbatim; the misses come from square-root symbols and line-break hyphenation. Page locations of the claims were consistent with the PDF where spot-checked.

## 4. Consistency

No claim differed between its block, the synthesis table and `claims.json` before the changes below; `claims.json` was rebuilt from the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 (Major) | The paper calls 4.5 µV/√Hz a "dc-slope-derived limit", gives the measured 30 µV/√Hz beside it and names the RC filter; no conclusion uses it | no | severity lowered to Minor; verdict kept | p. 3 ("Compared to the dc-slope-derived limit, …") and App. III. Abstract and Conclusions quote neither number, so every conclusion stands |
| C-03 (Major) | The Abstract claims only "agreement"; p. 4 states the deviations; one height is fitted and the two other planes follow from interferometric offsets | partly | verdict raised to Supported, severity removed, confidence High to Medium | p. 4: "relative height differences … are determined using laser interferometry" and "clear deviations are observable"; Fig. 2e upper planes agree within about 30 % or better. Shape, sign and height trend do not depend on α. The calibration and height objections remain under C-04 and C-05 |
| C-04 (Major) | Three planes, tabulated lever arm, reference subtraction, ac cross-check | no, now added | answered with evidence; kept | none: the paper gives no V_G range and no α over it |
| C-05 (Major) | "approximately", an estimate (p. 4), and plane-to-plane ratios constrain the height without α | no, now added | answered with evidence; kept Major; confidence High to Medium | none that removes it: the measured fall-off is weaker than simulated, and the Conclusions state "quantitative agreement" without the caveats |
| D-02 (Major) | The number is used by no headline claim or conclusion; a wider resonance helps the high-bandwidth case | no | severity lowered to Minor; verdict Contradicted kept | Abstract and Conclusions quote no bandwidth; D-01 rests on Fig. 3c,d and E-04 on resonant read-out (p. 5). The value and the "modest bandwidth" remarks (p. 2, p. 5) need correction, and nothing has to be narrowed |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-03 judged more strictly than the Abstract's wording | see section 5 | group_C, synthesis, methods | C-03 | yes: Partially Supported to Supported |
| 2 | Severity of B-03 and D-02 | Major to Minor | group_B, group_D, synthesis | B-03, D-02 | no |
| 3 | Confidence of C-05 | High to Medium | group_C, synthesis | C-05 | no |
| 4 | Shapir et al. misdescribed | dropped | checklist, group_E, synthesis, citations | E-01 | no |
| 5 | Ares et al. unverified | opened and confirmed; verification now all | citations, synthesis, run.json | D-01 | no |
| 6 | Three weak supporting quotations | replaced | citations, ref_19, ref_28 | D-04, E-01 | no |
| 7 | Numbers in section 2 marked corrected, and wording of the 0.29 MHz reconstruction | fixed | group_B, group_C, group_D, synthesis | B-02, B-04, C-05, D-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-002 to C-006 were read as abstracts only.
