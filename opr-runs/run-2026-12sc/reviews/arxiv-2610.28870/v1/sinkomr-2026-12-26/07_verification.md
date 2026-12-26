# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Ciovati et al., single-cell HTC test | full_text | error | unsupported | "a few µT" replaced by Table III values (components up to about 15 µT); argument in C-05 kept |
| C-004 | Eremeev et al., SRF2015 | none | could not open | — | host blocked; search found no open copy |
| C-005 | Geng et al., SRF2025 | none | could not open | — | left unverified |
| C-006 | Vennekate et al., SRF2023 | none | could not open | — | left unverified |
| C-007 | Ciovati et al., SRF2021 | none | could not open | — | left unverified |
| C-008 | Safa et al., SRF1995 | none | could not open | — | left unverified |
| C-009 | [15], OST response | metadata | could not open | — | publisher returned 403; reference now names the registry's first author |

Valid: C-001, C-003, C-010 (3 sources). C-001 and C-003 quotations and the numbers attached to them were re-read in the downloaded preprints. C-010 was opened in this phase. No Major finding rests on an unverified source. For C-005 to C-008 no separate open-copy search was made; no verdict rests on them.

Record lookup: C-001, C-002, C-003 matched; C-009 reported a first-author mismatch (the paper's own reference [15]).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, I-1 | 4.3 MV/m | 4.28 | 18.4/4.30 | yes |
| C-09 | 3.9 MV/m | 3.93 | 16.9/4.30 | yes |
| D-01 | cavity about 3.1 MV/m | 3.10 | peaks 3.6, 7.5, 11.45; square roots 1.90, 2.74, 3.38; ratios 0.561, 0.809, 1; mean 0.790 × 3.93 | yes |
| D-03 | ratio 0.53; like for like 2.3 vs 3.1 | 0.535; 0.74 | 2.3/4.3; 2.3/3.1 | yes (garbled wording in I-1 fixed) |
| B-07 | 10.3 MV/m | 10.28 | 44.2/4.30 | yes |
| B-07 | Q0 fall at least about 3-fold (added) | 3.4 | B²/P: 14²/0.4 = 490, 44²/47 = 41; ratio 12; square root 3.4; fixed coupling assumed | — |
| B-04 | Q0 about 4×10^8 at 4.5 MV/m | 3.3-4×10^8 | Fig. 13 decade axis, 300 dpi crop | yes |
| C-05 | 44 nΩ; 6 µT (4-22) | 43.7; 6.3 (3.6-22) | 272.6/3.3e9 − 272.6/7e9; ÷7, ÷12, ÷2 | yes |
| C-05 | Q0 1.6-1.8×10^9 against 1×10^9 near 17 mT | same | Figs. 30, 13 | yes |
| B-08 | 158.4 nm, 17.830 K; 186.7 nm, 17.94 K; 174 nm, 17.89 K | 158.4, 17.830; 186.7, 17.939; 173.7, 17.889 | 139 markers re-extracted from page 7 vector paths; least squares in λ0 with a Tc scan; rms 3.9, 3.55, 2.33 nm | yes |
| B-08 | 8.6 nm at 10 K | 8.5 | 158.4 × (g(10/17.83) − 1) | no, corrected |
| C-01 | −1254, −150, −1337.5 kHz | same | Tables I, II | yes |
| C-08 | 1 : 1.45 : 1.8 | 1 : 1.44 : 1.78 | square roots of bead-pull peaks | yes |
| A-06 | Q0 about 4.3-4.5×10^9 at 8.9 MV/m | 4.3-5.0×10^9 at 8.85-8.95 MV/m | 500 dpi crop of Fig. 9 | no, corrected |

## 3. Quotations

All 37 claim texts were matched against the paper text: 33 exact, 1 as words only (C-04), 3 not found (B-09, C-02, D-09). The four were checked by hand and are verbatim; differences are hyphenation and a column break. A-07's quoted sentence was verbatim but did not state the claim judged; it was replaced by the Sec. II-C wording.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` was found before the corrections. All three were updated together afterwards and `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | The abstract says "in one of the cells" and Sec. III-C names the π/3 mode and gives the π-mode 3.9 MV/m | yes: the abstract and conclusion still present a π/3 field as an accelerating gradient | none (Major) | — |
| D-02 | The deformed cavity already stopped at 4.5 MV/m in the last vertical test; before damage it reached 8.9 | no | verdict lowered to Supported (was Partially Supported, Major) | Sec. II-B2, Fig. 9 against Sec. II-C, Fig. 13: deformation accounts for most of the gap to 10 MV/m whether or not the input line ended the conduction run |
| D-03 | "Less than half" is a rounding, and the conclusion that individual cells are in the order of recent results survives | yes: 0.53 on the paper's own numbers, and about 0.74 like for like | none (Major); the only external benchmark has to be restated | — |
| B-07 | The claim concerns gradient only and says "suggested"; Fig. 15 shows 10.3 MV/m equivalent | partly | answered with evidence (flattening of Fig. 15 implies a Q0 fall); confidence High to Medium; Major kept because the headline rule applies and Q0 is the missing evidence. Experts might weigh this differently | — |
| A-08 | Single-cell qualification is stated, and Figs. 5 and 9 show no early Q-slope with covers in place | yes: that is the narrower statement granted; the qualification data are not shown | none (Major) | — |
| C-05 | A 1.3 MHz shift is far above the level that damaged the film before; low-field Q0 fell at lower temperature; the text says "likely" | partly | verdict Unsupported to Partially Supported; severity Major to Minor | Sec. II-C, Figs. 9, 13 and Sec. III-A, Table II, Fig. 20: film degradation from handling (D-08) and the shortfall (D-02) stand without this claim, so a caveat on trapped flux suffices |
| D-04 | The claim is about the 10-12 MV/m gradient, is hedged "appears", and is conditional on better handling | partly | severity Major to Minor | Sec. IV and V name the gradient as the target; Sec. II-B2, Fig. 9 and Sec. II-C, Fig. 15 show fields near it; a caveat that Q0 is not shown suffices |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-02 objection was answered by the vertical tests | Supported | group_D, synthesis, methods | D-02 | yes |
| 2 | C-05 verdict and severity too strong; its summary said peak field was not worse although 16.9 < 19.4 mT | Partially Supported, Minor; rewritten | group_C, synthesis, citations | C-05 | yes |
| 3 | D-04 severity | Minor | group_D, synthesis | D-04 | severity only |
| 4 | A-06: a plotted point near 8.85 MV/m is at 5.0×10^9 | Supported, Medium | group_A, synthesis, extraction, methods | A-06 | yes |
| 5 | A-09 marked Contradicted, but the claim names no reference temperature for "lower" | Unsupported, Medium | group_A, synthesis | A-09 | yes |
| 6 | C-002 ambient field misdescribed | Table III values | group_C, synthesis, methods, ref_17, citations | C-05 | no |
| 7 | B-08: 8.6 nm | 8.5 nm; added that [20] references Δλ to T0 | group_B, citations | B-08 | no |
| 8 | A-07 claim text did not state the judged claim | replaced | registry, group_A | A-07 | no |
| 9 | Synthesis: garbled ratio wording; "comparison does not follow"; bead-pull proportionality described as unchecked though the paper states it | reworded; main problems renumbered | synthesis, group_C | D-03, C-08 | no |

Final sweep: after corrections, a search of the phase files found no remaining use of the misdescribed C-002 statement; no source was removed.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-004 ([12], precedents noted in A-05 and B-05, neither verdict depends on it); C-005 ([23], D-04 outlook); C-006 ([6], B-01 model inputs); C-007 ([19], B-02 comparison value); C-008 ([13], Ti risk noted in A-08); C-009 ([15], OST method, A-07). The π/3 mode's unsuitability for acceleration (D-01) is standard cavity physics and was not checked against a source.
