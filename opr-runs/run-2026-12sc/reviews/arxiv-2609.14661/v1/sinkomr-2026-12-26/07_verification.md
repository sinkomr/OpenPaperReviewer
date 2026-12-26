# Verification log

Done in a fresh context: yes
Web access: yes (the NIST host was refused by the network policy)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | NIST G-10 CR properties page | none | could not open (proxy 403, tried again) | — | stays unverified; only A-02 (not Major) touches it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources). Records: the lookup matched all six identifiers (C-005's title compared by hand, because the record marks up the chemical formula). C-001, which D-03 rests on, was re-checked in the Ref. 26 text and Fig. 4. The abstracts of C-002, C-003 and C-006 were fetched again from OpenAlex. C-004 and C-005 were searched in the downloaded preprints; their recorded quotations did not carry the noise value and were replaced.

## 2. Numbers

The figure data were re-read with the review's extraction code; the checks marked "new" were written for this phase.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03, I-2: match with Ref. 26 S1, ac | bin ratios 0.96–1.01; rms 0.01 decade | 0.957–1.014; 0.0098 | 17 bins, 10.5–1500 Hz, raster trace against vector data | yes |
| D-03: fine structure (new) | not stated before | r = 0.59, 0.71, 0.80 | log spectra, 30–1500 Hz, band-passed in log f at three smoothings; peak at zero offset; shifted controls at most 0.28–0.36 | added |
| D-03: Ref. 26 S1 dc, 100–1000 Hz | ≈14 µΦ0/√Hz, ≈80 fT/√Hz | 13.7; 80.7 | own digitization of Fig. 4c; × Φ0 / 0.35 mm² | yes |
| D-03: median of this paper | 7.05; 41.5 fT | 7.05; 41.47 | 7.02e-6 × 2.068e-15 Wb / 0.35e-6 m² | yes |
| B-02: residuals | −0.015, +0.017, −0.028 kg | −0.0155, +0.0174, −0.0284 | measured minus model at 6, 64, 136 h | yes |
| B-02: holdout RMSE; exponential | 0.014; 0.058 kg | 0.0144; 0.0582 | points after 40 h | yes |
| B-02: late load | 0.323 vs 0.270 W, ratio 1.2 | 0.323, 0.270, 1.195 | slopes over 116–136 h; start of window varied 96–124 h gives ratio 1.18–1.20 | yes |
| B-02: ratio 100–120 h | 1.18 | 1.17 | same | no, corrected |
| Synthesis: "underestimates boil-off by about 20 %" | 20 % | model 16 % below measured; measured 20 % above model | 1 − 0.270/0.323; 0.323/0.270 − 1 | wording corrected (also B-04) |
| B-04: restarts from 135.9 h, 0.339 kg | 218, 204, 188 h | 217.9, 204.2, 187.4 | integral to 0.0386 kg at model rate, rate × 1.2, and 0.323 W | yes |
| B-04: variants | 224.3; 202 h; RMSE 0.008 at 27 % | 224.3; 202.3; 0.0083 at 27.2 % | refits | yes |
| B-04: other variants (new in text) | not mentioned | conduction × 0.67: 236–242 h, last-point residual −0.039 kg | refits | added |
| A-04, I-4: inferred walls | 3.9 and 5.5 mm, within 2 g; 2 mm wall gives r 0.12–0.58 | 3.89, 5.50 mm; max 1.6 g; 0.119–0.578 | fit of the assumed assembly to the vector mass line | yes, as an inference under that assembly; a fit with an added constant mass also works (4.1, 5.9 mm), so the values are not unique |
| C-02: Ic from the R(T) fit at 77 K | ≈30 µA | 29.4 µA | γ = 920 × (1 − 77/89.001)^2.03 / (77/89.001) = 18.2; Ic = γ e k T/ħ | yes; labelled as an extrapolation |
| B-03 | 0.398, 0.385 W | 0.3978, 0.3853 | mass lost × 199 kJ/kg / 137.3 h | yes |
| A-06 | 3.876 kg; 551.8 mm | 3.876; 551.76 | 2.558 + 1.318; Eq. 1 at 39 mm | yes |

## 3. Quotations

All 28 claim texts were matched against the paper's text: 28 exact. Locations of the Major claims were checked by hand. One phrase in the synthesis heading of I-3, "no penalty", was not the paper's wording and was replaced by "no evident system-level penalty". The Ref. 26 quotation (C-001) is verbatim.

## 4. Consistency

`claims.json` was built from the registry and blocks. No verdict or severity differed between blocks and synthesis table. Confidence of B-02 and E-03 was changed in both places (section 6).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | RMSE 0.014 kg, far better than an exponential fit; the claim is only "reproduced" | yes (B-02 strongest reading) | verdict and severity kept, since the drift sets the extrapolation; confidence High → Medium, as experts could weigh "reproduced" differently | — |
| B-04 | Sec. 3.2 and the Fig. 2 caption call 224 h a model-defined extrapolation, specific to the model assumptions; some variants predict more than 224 h | partly | answered with evidence (vapour-cooling variant added). Those passages do not mention the drift, and the abstract gives 224 h without a range; Major kept | — |
| B-07 | Sec. 3.2 limits the agreement to one vessel; Sec. 4 asks for more units | yes in substance | none; Sec. 4 still claims fidelity to compare geometries in the same paragraph, so the at-most-Minor rule for stated limits does not apply | — |
| A-04 | Sec. 2.2 calls Mmodel a proxy and lists its components; Fig. 1b plots the line | yes | none; the outer-wall, plate and shoulder dimensions appear nowhere | — |
| E-01 | Equations and constants are given; code on request | yes | none; the mass constraint still cannot be rebuilt | — |
| D-03 | ac bias is the normal way to quote HTS SQUID noise; the authors may reuse their own data | partly | answered with evidence (dc value; fine-structure correlation). The paper states neither bias nor origin, and Sec. 3.4 uses the figure as in-Dewar performance; Major kept | — |
| D-05 | Secs. 2.1 and 3.4 say the SQUID was operated in the Dewar, and the level is within the literature range | yes | none; "retained" needs a reference measurement | — |
| E-02 | Endurance and noise are each shown; "compatibility" is a modest word | yes (narrower statement given) | none | — |
| E-03 | The sentence is hedged ("no evident"); a level in the published range excludes a gross penalty | no | answered in the block; confidence High → Medium | — |

No severity was changed.

The wording of the Ref. 26 finding was checked: it states what matches and what the paper does not say, gives shared data as an ordinary explanation, and makes no statement about conduct.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "underestimates boil-off by about 20 %" (model is 16 % low; measured is 20 % high) | restated | 06, group_B | B-02, B-04 | no |
| 2 | 100–120 h ratio given as 1.18 | 1.17 | group_B | B-02 | no |
| 3 | 190–220 h range did not say that a variant predicts more than 224 h or that it assumes the drift persists | added | 06, group_B | B-04 | no |
| 4 | Ref. 26 match argued from levels and shape only | fine-structure correlation and reply on ac bias added | 06, group_D | D-03 | no |
| 5 | Ic extrapolation not flagged as outside the fit range | flagged | 06, group_C | C-02 | no |
| 6 | E-03 "none was looked for by comparison" overstated; hedge not addressed | reworded, reply added | group_E | E-03 | no |
| 7 | Confidence High for B-02 and E-03 | Medium | 06, group_B, group_E | B-02, E-03 | no |
| 8 | "no penalty" quoted as if the paper's words | paper's words | 06 | E-03 | no |
| 9 | Quotations for C-004 and C-005 did not support the noise values | replaced | citations.json | D-04 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (NIST G-10 CR page): A-02's conductivity value, checked only against coefficients from recollection (Supported, Medium confidence).
