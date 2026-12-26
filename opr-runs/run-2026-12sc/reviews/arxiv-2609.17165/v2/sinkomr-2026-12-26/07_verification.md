# Verification log

Done in a fresh context: yes (separate agent with the phase files only)
Web access: yes

## 1. Sources

No source had the result error. Not opened (record only, marked unverified):

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Albert et al. 2024 (paper's [15]) and its correction notice | metadata | could not open (not attempted) | — | entry added; statement is a record fact |
| C-010 | Ma et al. 2021 (paper's [6]) | metadata | could not open (not attempted) | — | entry added |
| C-011 | Dong et al. 2021 (target of the [6] hyperlink) | metadata | could not open (not attempted) | — | entry added |
| C-012 | Höhe et al. 2025 (paper's [24]) | metadata | could not open (not attempted) | — | entry added |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008 (7 sources). Records match; each recorded quotation was found in the arXiv text read in this run (ignoring spaces and punctuation). There is no C-005.

The benchmark documents behind the core checklist cards are cited nowhere in the review (only card item labels such as C-CONTROLS 1 appear), so they have no entries. The one ad hoc benchmark is C-004.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-06, Fig. 3(a) | 200–250 MHz per turn | about 203 MHz | own extraction from a 600 dpi page render (no flip ambiguity); 11.95–12.05 GHz, 12.00–12.01 skipped (cursor line) | yes; narrowed to "about 200" |
| C-06, Fig. 5(c–e) | 48°, 150–165 MHz | 19.5°, 41°, 67° | 2 × 47.7° over 40 MHz → 151 MHz | yes |
| C-06, formula | 500 MHz, 14° | 500 MHz, 14.4° | R/L = 5e8 s⁻¹ | yes |
| C-06, Fig. 4(c) | about 390 mean, 460 centre | 420–460 MHz | linear fits to the second-harmonic phase | corrected |
| C-06/C-07, Fig. 4(d) | about two turns per 500 MHz | 1.9–2.0 | second-harmonic phase | yes |
| C-06 figure | phase rises with bias; factor 2 for ellipse | same | stripe moves to higher input phase with rising fdc on the rendered page | yes |
| D-02, D-03 | 2.8 %, 1.91, 1.25 %, 2.2σ | 2.78 %, 1.910, 1.250 %, 2.2 | 1 − 0.986²; √2·√(2/25,599) | yes |
| B-08 | dip 0.65–0.8, neighbours 1.05–1.39, "only at exactly 6.000" | dip about 0.65, a few MHz wide; 1.0–1.4 beside it | pixel read of Fig. 2(d) | corrected |
| B-08 | 1.2/1.8 = 0.66; ideal 1/4 | 0.667; 1/4 (best-phase gain), 1/2 (averaged gain) | sinh² r / e^(2r); sinh² r / cosh 2r | incomplete; second case added |
| A-01 | 2.4 GHz | 2.40 GHz | √(2eI_c/ħC)/2π | yes |
| A-04 | 46 dB at 12.0, 62 dB at 11.8 | about 46, 62 | pixel read of Fig. S2(e) | yes |
| B-05 | 12–18 MHz | 10–18 MHz | centre line and outer edges of the orange trace 3 dB below peak | corrected |
| C-02 | about 4 dB | about 4 dB | Fig. 3(b) | yes |
| C-09 (random) | −111 dBm | −111 dBm | −65 − 46 | yes |
| D-04 (random) | 3.33 % | 3.33 % | 0.5/15 | yes |
| C-01 (random) | 17.4 dB at r = 2 | 17.4 dB | 20 log₁₀ e² | yes |

## 3. Quotations

All 31 claim texts were matched against the text extraction: 27 exact, 2 as words only (B-02, B-03), 2 not found (B-08, C-05). B-08 and C-05 were checked by hand and are verbatim apart from line-break hyphenation. B-02 and B-03 differ only in symbols and line breaks.

## 4. Consistency

claims.json was built from the registry and the blocks. After the changes below, verdict, severity and confidence agree across blocks, synthesis and claims.json. Counts: 13 Supported, 10 Partially Supported, 5 Contradicted, 3 Unsupported; 4 Major, 14 Minor, 0 Critical.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-06 | A "phase turn" is 2π on the input-phase axis (Fig. 4 caption's "squeezing angle"): then Fig. 3(a) gives about 400 MHz and Fig. 4(d) 500 MHz. Fig. 4(c) is near 500 MHz. Table S2 coils sum to 25 nH, which gives 200 MHz. | no | Added to the block and synthesis. Verdict and Major kept: Eq. S15 and the ϕ formula (p. 4) make one turn π of input phase; the sentence follows the discussion of Fig. 3; only 10 nH lies between JVS and ICTA node in Fig. S2(b). The mechanism still needs evidence. Confidence High → Medium. | — |
| D-02 | The 91 % antisqueezing and the model make squeezing expected, and 2.8 % fits the 3.33 % ceiling. Fig. S6 shows other gain settings. | yes, except S6, which shows phase-space gain, not a vacuum-variance measurement | none; Major kept | — |
| D-03 | The 0.6 % is a fit error, or uses more data than stated. | partly | Added that 0.6 % equals the error of the standard-deviation ratio (hypothesis). Major kept: the significance of a headline result rests on it. | — |
| B-08 | With the phase-averaged degenerate gain an ideal amplifier gives exactly 0.5; the noise improvement in the abstract does not depend on this value. | no | Answered: the text ties 0.5 to the constructive-gain trace, and neither ratio is a quadrature noise. Major kept: it is the paper's claim to reach the degenerate quantum limit. Confidence High → Medium, since the gain used is inferred. | — |

No severity changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Junction-phase hypothesis presented as "the missing term", said to return to 500 MHz for wide steps as Fig. 4(c) shows; Fig. 4(d) omitted as counter-evidence | Softened; Fig. 4(d) and the near-linearity of Fig. 3(a) stated | group_C, 06, 05 | C-06 | no |
| 2 | Larger inductance dismissed as "not supported by Table S2", whose coils sum to 25 nH | Sum and circuit argument stated | group_C, 06 | C-06 | no |
| 3 | Alternative reading of "phase turn" not considered; range and Fig. 4(c) values | Added; numbers corrected; confidence Medium | group_C, 06 | C-06 | no |
| 4 | Dip width, neighbouring values, and the averaged-gain case of the ideal limit | Corrected; confidence Medium | group_B, 06 | B-08 | no |
| 5 | Bandwidth 12–18 MHz; gain–bandwidth product at 13 dB | 10–18 MHz; 360 MHz | group_B, 06, 05 | B-05 | no |
| 6 | Possible origin of ±0.6 % not noted | Added | group_D, 06 | D-03 | no |
| 7 | Sources behind statements on [6], [15], [24] missing from the citations table | C-009 to C-012 added as unverified | citations.json, 06 | E-01 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (the correction on [15]), C-010 and C-011 (the wrong hyperlink on [6]), C-012 (identifier of [24]). No verdict or severity rests on them.
