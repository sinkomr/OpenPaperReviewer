# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Blackman et al. (2003), TaP CVD | metadata | could not open | — | stays unverified; marked so in the synthesis; no Critical or Major finding rests on it (A-07 rests on the paper) |
| C-013 | George (2010), ALD overview | metadata | could not open | — | stays unverified; used only as marked judgement |

Valid: C-001 to C-011 and C-014 (12 sources).

Record lookup (`verify_citations.py`): 14 of 14 match. Quotations matched against the downloaded copies: C-001, C-003, C-004, C-005, C-007, C-008, C-010, C-011. Abstracts refetched from OpenAlex: C-002, C-006, C-014. C-009: the Phase 4 quotation and URL stand (used only for Minor and Cosmetic findings). C-001, Fig. 3, viewed again: Ru about 22 and Ir about 24 µΩ·cm near 3 nm, all films below 50.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01 film conductances | 0.90–1.80 mS; 12–21 % of total | same | G = t/ρ; G/(G+6.67) | yes |
| C-01, I-3 error in R_Si | 1 % → 243; 6 % → 375; 12 % → 1080 µΩ·cm | same | 2.3 nm/(1.013 − ΔG) | yes |
| C-01 "Si 5–8 times film signal" | 5–8 | 3.7–7.4 | 6.67/1.80, 6.67/0.90 | no; corrected to 4–7 |
| C-02 | about 375; 65 % | 375; 65 % | 227 × 3.8/2.3; 375/227 | yes |
| C-05 | 4.4 | 4.41 | 1000/227 | yes |
| E-02 | 990 and 100 Ω/□ | 987; 100 | ρ/t | yes |
| D-03 fit | 0.81(4) mS + 0.055(4) mS/nm | 0.807(39), 0.0545(44) | unweighted linear fit, Fig. 1E | yes |
| B-03 | 2θ ≈ 38° | 38.3° | d = 3.32/√2; Cu Kα | yes |
| B-06 | factor 2.9 | 2.9 | 690/240 | yes |
| New in Phase 7 (C-04, D-05) | — | stack increments 0.64, 0.71 mS (358, 326 µΩ·cm); single-film increment 0.085 mS/nm (1170 µΩ·cm); 250 °C 3.5 nm 0.117 mS; Fig. 1E less 0.117 mS: 257–1070 µΩ·cm | t/ρ differences | — |

A-03 values were read again off Fig. 1D: agree, except Si falls to about 3 at.% (stated 4); corrected. Fig. 3F values read again: agree.

## 3. Quotations

All 31 claim texts were matched against the paper's text. 26 matched exactly and 1 as words only. The other 4 (B-04, B-06, D-03, E-01) match once line-break hyphens and spaces are removed. C-07 is split by a page number in the text file; its numbers (~700, ~220, 300 °C, 600 °C) were checked by eye and are verbatim.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks; the synthesis table was updated to the same values. Thirteen summaries were over 40 words or missing, and in many blocks the Summary and "Would settle it" lines held each other's kind of content; both were repaired.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | One bare-wafer value is applied; internal data limit a common error | no | severity lowered (Critical → Major); confidence High → Medium | p. 8; Fig. 2C (3.5 nm film, 0.12 mS) and Fig. 3F (stack increments): the trend survives a common offset; absolute values stay open |
| C-04 | Stacks and the 250 °C series cannot be produced by a common offset | partly (250 °C only) | verdict Unsupported → Partially Supported; severity Critical → Major | Figs. 2C, 3F, p. 8: the falling trend holds if one baseline applies |
| C-03 | 227 ± 41 is one measured series; the other 2.3 nm film is also low | no | verdict Contradicted → Partially Supported; severity Critical → Major | Fig. 1E and Fig. 3F (405 against 605 µΩ·cm at 5.5 nm): "a few hundred µΩ·cm, below thicker films" survives; 227 does not |
| D-05 | Each added layer adds conductance, independent of the substrate | no (review said stacks add no independent evidence) | verdict Unsupported → Partially Supported; severity Critical → Major; confidence High → Medium | Fig. 3F, p. 7: stacking enhances conductance; the interface location is still not shown |
| D-02 | The excess multiplies with layer number, so belongs to the layers | no | answered with evidence; confidence High → Medium | — |
| D-03 | The fit could have given a zero constant term | no | reasoning corrected; confidence High → Medium | — |
| D-01 | p. 7 speaks of "analogues" and possible bonding configurations | yes | none: title and abstract assert topology | — |
| A-07 | Seed-free ALD of amorphous Ta–P on oxidised Si is shown | yes | none: what survives drops "first", "wafer-scale" and "topological", so the headline claim does not stand. A judgement experts might weigh differently | — |
| A-03 | Average P/Ta is near 1; Ar+ sputtering distorts the profile | yes | none | — |
| A-04, A-05 | Temperature sets P/Ta; the trench is coated | yes | none | — |
| A-06 | p. 4 states uniformity on 150 mm wafers | yes | none: no data shown | — |
| B-06 | The drop on first anneal is reported openly | partly | severity kept (abstract omits it); confidence High → Medium | — |
| C-02 | The trend survives without the correction | yes | none: the headline value depends on it | — |
| C-07 | Four temperatures give one plateau; p. 6 introduces 2.3 nm films | no | severity lowered (Major → Minor) | Fig. 3C and p. 6: the observation stands with a caveat; the narrowing of "stability" is counted at B-06 |
| E-01 | The comparison class is topological materials | yes | none: the text says "thin conductive thin films" | — |
| E-02 | "Promising", and NbP/Nb is acknowledged as lower | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Internal checks against a substrate offset were missed (stack increments, 250 °C bound) | Added; claims re-judged | group_C, group_D, 05, 06 | C-01, C-03, C-04, D-02, D-05 | yes: C-03, C-04, D-05 |
| 2 | "Stacks add no independent evidence" was wrong | Removed and replaced | group_D, 05, 06 | D-05 | yes |
| 3 | D-03 said a straight-line fit's intercept is only the assumption's output | Restated: the intercept is fitted; its location is assumed | group_D, 06 | D-03 | no |
| 4 | "5–8 times" and "Si 4 at.% or more" | 4–7; about 3 at.% | group_A, group_C | A-03, C-01 | no |
| 5 | "Blocked by" listed for claims that fail on their own | Removed (kept for A-07) | scrutiny files | C-03, C-04, D-02, D-03, D-05, E-01, E-02 | no |
| 6 | Summaries over limit or missing; lines misfiled | Rewritten | scrutiny files, claims.json | several | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (earlier CVD growth of crystalline TaP, in A-07 and section 6 of the synthesis); C-013 (expectations for ALD saturation, A-01 and checklist item P-13).
