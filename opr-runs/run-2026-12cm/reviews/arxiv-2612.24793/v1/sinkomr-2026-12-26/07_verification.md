# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Koumlis and Lamberson 2019 | metadata | could not open | none | kept as unverified; no finding rests on it |
| C-007 | Koohbor et al. 2018 | metadata | could not open | none | kept as unverified; no finding rests on it |
| C-008 | iDICs Good Practices Guide | none | could not open | none | kept as unverified; P-7 marked as unverified judgement |

Valid: C-001, C-002, C-003, C-004, C-005 (5 sources). All eight identifier records match (`verify_citations.py`). C-001 was re-searched in its text (isothermal statement, inhomogeneous validation, hysteresis; no back stress found). C-002 abstract was re-opened at Semantic Scholar, C-003 and C-005 abstracts at OpenAlex. C-003's quotation was replaced with one that supports the use made of it. C-004 was checked against the recorded quotation only; no Major finding rests on it after this phase.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-06, zero-stress strain, 28 °C model | 0.73-0.79, all rates | 0.78, 0.73, 0.64 | vector paths of Fig. 14b; data about 0.6 | no: corrected |
| E-06, 50 °C model | 1 and 0.1 /s end far above data | 0.79, 0.72 against 0.48, 0.37; 0.19 against 0.2 | Fig. 14a paths | yes |
| E-07, 28 °C, 1 /s | 165 v. 130 kPa (-20 %) | 155 v. 131 (-15 %); 173 v. 108 (-38 %) at 0.1 strain | Fig. 14b | no: corrected |
| E-07, 50 °C, 0.01 /s | 240 v. over 500 kPa | 241 v. 437 at 0.848 (+81 %) | Fig. 14a | no: corrected |
| E-07, -20 °C peak | +30 % | +20, +16, +34 % | 2345, 2177, 2524 kPa model against about 1950, 1880, 1880 plotted | roughly: now 15-35 % |
| E-03, Fig. 13b at 0.83 | factor five or more | factor 3.0 | 213 / 71 kPa | no: corrected |
| C-03, Fig. 14d | 480 v. 400 kPa | 445 v. 375 kPa at 0.3 strain | symbols | no: corrected; verdict holds (Fig. 7a,b about 430 v. 370) |
| D-01, Fig. 10 | two- to threefold | 1.9 (28 °C), 2.5 (40 °C) | 58/30; 28/11 | yes |
| B-05, Fig. 6d | 58, 36, 63 | same | lowest bin | yes |
| E-04, rise per °C | 0.047, 0.033, 0.013 | same | ln(112/40)/22; ln(285/112)/28; ln(370/285)/20 | yes |
| E-05, width 6 °C | same values | within 0.1 % | tanh(20/6) = 0.9975 | yes |
| Fig. A.16 misses | up to about 40 % | 40 % | 346 e^(-50/29.4) = 63 v. 45; 2307 e^(-50/29.4) = 421 v. 300 | yes |
| C-04 exponents | 0.04, 0.06, 0.15, 0.21 | same | ln(ratio)/ln 100 | yes |
| E-01 | K/G = 2.17 | 2.17 | 2(1.3)/(3 x 0.4) | yes |

## 3. Quotations

All 43 claim texts were matched mechanically: 40 exact. A-03, B-06 and E-05 were not matched because of a line break, hyphenation and an interleaved superscript; all three were read in the text and are verbatim. Other quotations in the scrutiny blocks were not all checked.

## 4. Consistency

No disagreement between blocks, synthesis table and `claims.json` before this phase. `claims.json` was rebuilt after the changes.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-04 | Stress does jump between 28 and 0 °C in compression and tension, and T_ref is only a calibrated centre | partly | verdict lowered (Unsupported to Partially Supported); severity lowered (Major to Minor) | Sec. 4.1.3 defines T_ref as a calibrated centre, not a transition temperature; Sec. 6 claims no transition at 0 °C, so the conclusions stand |
| E-05 | The sentence describes the chosen form; the paper separates it from a DMA glass transition | no | severity lowered (Major to Minor) | Sec. 4.1.3; neither Abstract nor Sec. 6 claims a glass-like transition or predicts between tested temperatures, so a caveat suffices |
| E-06 | Cold and slow unloading match well; Sec. 6 already lists unloading transitions for improvement | partly | answered with evidence (block now states which conditions match); kept Major | — |
| E-07 | The paper calls the curves fits and lists deviations in Sec. 5 | partly | answered in block; kept Major, since the 50 °C densification error is not stated | — |
| E-08 | Sec. 5 concedes the transition and peak | yes, E-08 | none | — |
| E-09 | It is a side remark about one region | no | severity lowered (Major to Minor) | Abstract and Sec. 6 state nothing about dissipated energy, so every conclusion stands |
| E-11 | The wording is hedged ("suggest", "can be") | yes, E-11 | none | — |
| B-05 | Sec. 3.2 says no significant dependence "within the range examined"; rate spread in the tails is smaller than the temperature contrast | partly | answered with evidence; kept Major (Sec. 6 states the null without qualification) | — |
| B-06 | Temperature contrast is larger than rate differences | yes, B-06 | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | All 28 °C model unloading curves said to end at 0.73-0.79 | 0.01 /s ends at 0.64; summary restated | group_E, synthesis, claims.json | E-06 | no |
| 2 | Model errors at 28 and 50 °C misread; "over 100 %" not supported | 15 %, 38 %, 81 %; loading errors 15-90 % | group_E, synthesis, claims.json | E-07 | no |
| 3 | Equilibrium model "beyond 350 kPa, factor five" at 0.83 | about 210 kPa, factor three | group_E, synthesis, claims.json | E-03 | no |
| 4 | Fig. 14d plateau values | 445 and 375 kPa | group_C | C-03 | no |
| 5 | Rate differences in Fig. 6d overstated for the tails; "-20 °C curves differ by rate" | low-strain and tail differences separated | group_B, synthesis, claims.json | B-05 | no |
| 6 | Temperature steps said to be 28 °C or larger | 20 to 28 °C | group_B | B-06 | no |
| 7 | Defence pass | see section 5; old issues I-2 and I-3 moved to minor points, I-4 and I-5 renumbered I-2 and I-3 | group_E, synthesis, claims.json | E-04, E-05, E-09 | E-04 yes |
| 8 | C-003 quotation did not show the rate and temperature dependence it was used for | replaced from the same abstract | citations.json, ref_4 | C-01 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (foam details, A-01), C-007 (the localization factor cited in the introduction, B-03), C-008 (benchmark for checklist item P-7). No Critical or Major finding and no Contradicted verdict rests on them.
