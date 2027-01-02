# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Li et al., arXiv:2512.21612 | abstract | error | other | drop the remark that the paper cites [45] under a wrong title (it is the v1 title; v2 postdates the paper) |

Valid: C-001 to C-008 (8 sources). `verify_citations.py`: 8 of 8 records match (C-003 title compared by hand: markup in the record). Supporting quotations of C-001 to C-008 were matched literally against the source text (C-001 in reading-order extraction, because of the two-column layout). Also confirmed in the sources: Choi et al. h/4e² with Rxx < .01 h/e², around a decade of activation fitted with exp(-Δ/2T), metallic anomalous Hall switching near ν = -2.5 at 200 mK; Ref. [22] larger D and narrower D range for the C = 1 state at shorter period; arXiv:2611.14067 pentalayer C = -2, -1, 2 at 12 mK, quantization of a weak state lost above about 150 mK.

The paper's other references (including the correction notices noted for [15] and [53]) were checked as records in Phase 1 only and no finding rests on them; they have no entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02, 05 §2 | dν/dB = 0.044, 0.042, 0.036, 0.031 T⁻¹ per C | 0.043, 0.042, 0.036, 0.031 | (e/h)·√3λ²/2, e/h = 2.418e14 | yes |
| C-02 | 3.9 kΩ = 0.15 h/e² | 0.151 | 3.9/25.81 | yes |
| D-03 | 0.075 h/e² ≈ 2 kΩ; ρxx/ρxy ≈ 0.23 | 1.94 kΩ; 0.23 | 0.075×25.81; 0.075/0.32 | yes |
| D-09 | slopes match 0.74, 0.90 K as exp(-Δ/2T) | 0.72, 0.88 K | 2·ln(4.35/2.3)/(2.87-1.11); 2·ln(4.9/1.65)/(3.33-0.85), read from S7 | yes |
| D-09 | "two to six points" | 4 and 6 points | S7b,c | no; corrected |
| C-03 | Δν = 0.29 over 2 T | 0.29 | 4×0.0364×2 | yes |
| C-06 | region widest at 13.18 nm | D span yes; near-quantized area no | pixel colours of Fig. 2b,f,h against each colour bar: area at ≤ -5 kΩ 0.013, 0.009, 0.004 | partly; verdict changed |
| D-05 | C = +1 at most 0.72-0.8 h/e² | about 0.9 h/e² in maps | Fig. 4b,d,f pixel colours, about 23-24 kΩ / 25.81 | no; corrected |

## 3. Quotations

All 43 claim texts were matched by `build_claims.py` against the paper's text: 34 exact, 7 as words only (A-03, B-05, B-08, C-04, C-06, D-07, F-02: symbols and line breaks), 2 not found (B-06, F-06). B-06 (symbol rendering of the valley Chern number) and F-06 ("non-volatile" hyphenated at a line end) were checked by hand against the layout text and are verbatim. Neither belongs to a Critical or Major finding; C-06 and F-02 were read against the text by hand.

## 4. Consistency

Scrutiny blocks, synthesis table and `claims.json` agree after the corrections. Group C counts were updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-06 (Major, Contradicted) | "Region hosting the Chern insulating state" means where it is near h/4e²; that part shrinks with λ | no | verdict lowered to Partially Supported; severity lowered to Minor; confidence Medium | Fig. 2b,f,h and Fig. S1b,d,f: the area near h/4e² falls 14.41 → 14.13 → 13.18 nm, so the λ conclusion survives once the criterion is stated; only the D outline fails to narrow |
| C-07 | Device 4's scan overlaps the top of Device 3's window | no | answered with evidence; Major kept; confidence Medium | — |
| C-08, F-02 | The ν = -1 state weakens gradually over three devices and is absent in two; the paper calls the fractional dependence "more subtle" and Device 4 unexplained (p. 5) | partly | reply added; Major kept: the abstract's attribution to λ still rests on one device per wavelength and a cut-off D range | — |
| D-02 | p. 6 says the states may not be fully gapped and may be an electronic crystal | no | answered: abstract and conclusions still call them symmetry-broken Chern insulators | — |
| D-03 | The paper states ρxx ≈ 2 kΩ (p. 6); C = +3 stands in Device 3, so the abstract is unaffected | partly | none: the rubric fixes a narrowed headline claim at Major, and the text's "In both devices ... nearly vanishing ρxx" is narrowed | — |
| D-05 | Fig. 4b,d,f and 4e show C = +1 near h/e² under field | no | answered with evidence and wording corrected; verdict and Major kept (no cut or loop, ρxx not small); confidence Medium | — |
| F-03 (Major, Contradicted) | The pentalayer null at ν = -1 is informative at 1.7 K; the contrary report is a later preprint on another twist angle | partly | answered with evidence; temperature wording corrected; verdict kept; confidence Medium | — |
| C-02 (Contradicted, Minor) | "≈1.5 K" is approximate | yes | none: at 1.5 K ρxy(0) is about 0.14 of 0.25 h/e² (Figs. 2c,d, S7a) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "Widest, not narrowest" ignored that the near-quantized area shrinks | Block, Issue I-4, summary, section 4, table and figure caption rewritten | group_C, 06 | C-06, C-08, F-02 | yes: C-06 Contradicted/Major → Partially Supported/Minor |
| 2 | "No panel shows C = +1 quantized; 0.72-0.8 h/e²" omitted the maps near 0.9 h/e² | Reworded | group_D, 05, 06 | D-05, E-06 | no |
| 3 | Fractional states "invisible at 1.7 K"; C = -4 not distinguished | "Faint at best"; ν = -1 null acknowledged | group_F, 06 | F-03 | no (confidence High → Medium) |
| 4 | [45] title remark was wrong | Dropped (C-009) | 01, 06, citations | none | no |
| 5 | Device 4 overlap with Device 3 window not stated | Added | group_C, 06 | C-07 | no (confidence High → Medium) |
| 6 | Arrhenius point count | Four to six | group_D | D-09 | no |
| 7 | Figure crop cut off axes and colour bars | Recropped from Fig. 2 | figures/ | C-06 | no |
| 8 | Citation verification recorded as partial | Set to all under the rubric's definition | run.json, 06 | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Published versions of [20], [46] and [49]-[52] were not opened (preprint versions read).
