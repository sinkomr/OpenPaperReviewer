# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had a result of error or could not open.

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources). Records looked up with `verify_citations.py`: the first run gave one mismatch (C-004, preprint year 2024 against journal year 2025). C-003, C-004 and C-005 were moved to their journal DOIs (confirmed in Crossref); the second run gave 6 matches. All were read as arXiv versions, in the copies already downloaded; supporting quotations were matched against the PDF text.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01 scale | 98 pH; 0.44 GHz | 97.6 pH; 436 MHz | 1/((2π·5.4 GHz)²·8.9 pF); 1/(2π√(15 nH·8.9 pF)) | yes |
| A-04 | 1.43 GHz, 137 MHz; 358 MHz, 34 MHz | same | κ/2π = n/(2π·50 Ω·8.9 pF), n = 4 or 1; `gain.py` | yes |
| A-02 | 22.3 dB at ±48 MHz at 18.7 nH | 22.36 dB at ±48.5 MHz; at 15 nH flat 20 dB, 123 MHz | `gain.py` at zero detuning | yes |
| D-01, Methods | fringes 100-130 MHz | mostly 90-135 MHz near 4.3-8 GHz (some 55-90 near dips) | minima in columns of a 600 dpi rendering of Fig. 4a | yes, ±20 MHz |
| Methods, topic 3 | 0.8-1.0 m | 0.77-1.0 m | 2×10^8/(2Δf) | yes |
| D-01 | gain maxima 60-140 MHz | adjacent 55-80 MHz, outer up to about 160 MHz | peaks of Fig. 6a,c | no, corrected |
| C-01 | plateau 0.2-1 dB above 17 dB | about 16.5 to 18 dB; outer 17 dB crossings 189 MHz apart | 600 dpi rendering of Fig. 6c | no, corrected |
| C-01 reference | pump-off absorption 1-3 dB | about 1.5 to 3 dB or more on branches near 5 GHz | colour scale of Fig. 4a | yes |
| C-02 | gaps 0.1-0.3 GHz | 0.075-0.30 GHz | 5.47 to 5.545, 5.66 to 5.965 and others | no, corrected |
| C-03 | 1.27, 1.42 GHz | same | 6.31-5.04; 6.36-4.94 | yes |
| A-05 | blue 160 MHz, green 30 MHz, ratio 5 | 171, 37 MHz; orange/green about 3.9 | crossings of 17 dB in Fig. 3a | no, corrected |
| B-03 | outer peaks 0.465, 0.535; factor 3.5 | 0.459, 0.531; factor about 4 | pixel positions in Fig. 5d | no, corrected |
| B-03 | theory within 0.02 Φ0 | up to about 0.03 | Fig. 5b peaks | no, corrected |
| C-06, C-09, C-10, A-07 | 3.2-6.1; 4.0%; -8.5 dB; 25 and 100 | same | 105/33, 200/33; 200/5040; -88+11.5+68; common denominators | yes |

## 3. Quotations

All claim texts were compared with the plain text of the paper by `build_claims.py`; its report is reflected in `claims.json`, and `validate_review.py` was run afterwards. The C-11 and A-04 passages, the abstract and Eq. 9c were also read by hand. Result: 28 of 30 exact. E-01 (matched as words only) and C-10 (not found) were checked by hand and are verbatim; in both, a page break or figure caption interrupts the sentence in the text layer. E-01 is in Sec. IV across pages 8-9; C-10 is in Sec. III B on page 8.

## 4. Consistency

`claims.json` is built from the registry and the blocks. The Appendix A table was edited with the two severity changes below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | Single-SNAIL devices are Lorentzian and narrow, the model fits the flux dependence, and the effective LC arises with "network capacitance" (Sec. II B) | partly | answered with evidence; topology and scale arguments rewritten. Critical kept: the mechanism does not stand in a narrower form that is still matching | — |
| D-02 | The devices amplify with broad bands as the concept predicts | yes | none; Critical kept, blocked by D-01 | — |
| A-02 | The inset states the circuit; a calculation need only follow from its assumptions | partly | answered: inset differs from the circuit of Ref. [36]; Major kept | — |
| A-03 | Flux dependence follows from the potential and the fit, not from Eq. 8; Eq. 8 is motivated in Sec. II B | no | severity lowered, Major to Minor | Eqs. 1b and 3, Fig. 4, and the 0.5/R markers in Fig. 5a,c: non-periodicity and gain regions stand without the ansatz, which only scales arbitrary-unit theory curves |
| C-01 | Pump-off referencing is stated (Sec. III B) and common | partly | answered with evidence; Major kept | — |
| C-02 | The text says flux-tuned points, as in Fig. 6c | yes | none; Major kept, because the reference issue can take the 105-110 MHz curves below 100 MHz | — |
| C-04 | A sub-33 MHz unmatched band is expected from the gain-bandwidth relation and Ref. [30] | yes (C-05) | none; Major kept: the measurement used as baseline is not shown | — |
| D-03 | "Qualitatively" is stated | yes | none; Major kept: element values are chosen, so the width is not predicted | — |
| E-01 | Widths exceed published identical arrays, including devices at large κ (Ref. [30]) | yes | none; Major kept: κ of these devices is not measured | — |

A-05 (not Major) was re-rated from Cosmetic to Minor, since it concerns a quoted number.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | 200 MHz curve described as staying above 17 dB | Dips to about 16.5 dB; outer span about 190 MHz | group_C, synthesis, extraction | C-01 | no |
| 2 | Scale argument omitted that the paper defines Cp as the array's shunt capacitance and did not say where LM sits | Rewritten as an unconnected-model argument; input capacitor mentioned | group_D, group_A, synthesis | D-01, A-02 | no |
| 3 | Gain-maxima spacing overstated as comparable to fringes without qualification | Spacings corrected; "same order, not one-to-one" | group_D, synthesis | D-01 | no |
| 4 | Fig. 3a and Fig. 5 readings | Corrected | group_A, group_B, synthesis, extraction, methods | A-05, B-03 | no |
| 5 | A-03 rated Major; A-05 rated Cosmetic | Both Minor; issue I-4 (A-03) moved to the minor list and I-5 renumbered I-4 | group_A, synthesis, methods | A-03, A-05 | severity only |
| 6 | Smaller points: M of devices in Ref. [30]; gain level of Ref. [28]; gaps in C-02; two empty "Would settle it" lines | Corrected or filled | group_C, ref_30 | C-02, C-05, C-08, C-09, C-10 | no |
| 7 | Citation verification recorded as partial because of background references the review does not rely on | Set to all; limit restated | synthesis, run.json | — | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the sources the review relies on. The paper's background references were checked for records only or not at all, as stated in Appendix C of the synthesis.
