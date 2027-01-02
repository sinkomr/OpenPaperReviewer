# Verification log

Done in a fresh context: yes (a separate agent that had the skill's phase files and the review folder, not the reasoning behind them)
Web access: yes

## 1. Sources

Record lookup (`verify_citations.py`): C-001 to C-007 match. The supporting quotation of each was found in the downloaded copy. C-001, C-002, C-003 and C-005 were searched again for the specific statements attached to them.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Jalil, thesis, RWTH Aachen (2022) | none | could not open | none | added during verification; recorded as unverified; no finding rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). C-001 was quoted accurately but incompletely: see correction 1.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05, I-2: inner QL spacings, Fig. 9d | 1.78, 1.80, 2.30, 1.71 Å | 1.81, 1.80, 2.29, 1.72 Å | own digitisation of the embedded image, three QLs, 68.75 px/nm from the axis ticks | yes |
| D-05, I-2: gaps in Fig. 9d | 2.67, 2.13 Å | 2.71, 2.12 Å | same; three and two values | yes |
| D-05: Table 1 difference | 0.11 ± 0.06 Å, 1.9σ | 0.11 ± 0.057, 1.94σ | 2.47 - 2.36; sqrt(2) x 0.04 | yes |
| D-05: gaps from C-002 coordinates | 2.40, 2.40; QL bonds 1.97, 1.72 Å | 2.398, 2.398; 1.973, 1.716 Å | layer spacings of the listed coordinates x 41.568 Å | yes |
| A-04: Fig. 2a and 2c values | ten shared values, 42.6-44.65 % | the same ten | read from the embedded image | yes |
| C-03, I-1: Te:Bi arrival rise | 1.2, 2.7, 4.8, 8.1 % | 1.1, 2.7, 4.8, 8.1 % | (1 + 30/W)/(1 + 24/W) | first value corrected |
| C-03: Bi % change at 100, 50 nm | 0.4, 0.8 points | 0.45, 0.87 | interpolation of Fig. 3b values | yes |
| C-07: peak move per Bi point | about 0.08° | 0.081° | (19.05 - 18.47)/7.14 | yes |
| C-04: thickness precision | ±1.3 % at 50 nm | ±1.25 % | 0.04/1.6 x 0.5 | yes |
| C-05: Te flux reduction at 50 nm | about 7 % | 7.5 % | 1 - 1/1.081 | restated as 7.5 % |
| A-01: X-ray density | 8.45 g/cm3 | 8.451 g/cm3 | Z = 3, a = 4.45, c = 41.89 Å | yes |
| B-02: c from Q_z | 41.91 Å | 41.912 Å | 2π x 21 / 31.482 nm^-1 | yes |
| A-11: Si(111) step | 0.314 nm | 0.3136 nm | 0.5431/sqrt(3) | yes |

## 3. Quotations

All 35 registry claim texts were matched against the paper text by `build_claims.py`: 30 exact, 4 as words only (A-02, C-04, C-08, D-07), 1 not found (A-03, split by a page break). All five were read by hand against the text and are verbatim and correctly located.

## 4. Consistency

Before the corrections below, scrutiny blocks, synthesis table and `claims.json` agreed. `claims.json` was rebuilt from the registry and blocks with `build_claims.py --write`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 | Fig. S4 shows (0009) peaks moving, TEM found deviations, and the effect is expected from the group's model | yes, in C-02 and C-07 | none: traces are unlabelled and the one labelled array (Fig. S3e) has the planar c | — |
| C-03 | The mechanism follows from Eq. (1) and was stated for Bi and Sb | yes, in C-03 | none: the observation it explains is not shown | — |
| C-04 | L_D-Te was extracted from Bi4Te3 growth in earlier thesis work | no | answered: the paper presents the value as its own analysis and shows no data; reply added to C-04 and I-1 | — |
| C-05 | Fig. 8 devices were grown with corrected fluxes; p. 15 says this succeeded | yes, in C-05 | none: no composition or flux value | — |
| D-05 | Table 1 rests on several lamellae; the profile itself shows d_QB > d_BQ; broken inversion would allow unequal QL bonds | partly | answered in D-05 and I-2 | — |
| A-01 | Several sweeps pass through the optimum with consistent values (Figs. 4-7) | partly | severity kept: those are not stated repeats. Confidence lowered to Medium, as experts may weigh this differently | — |
| A-04 | A plotting slip in one panel changes no conclusion | partly | severity lowered, Major to Minor | Fig. 3b (p. 6) shows lower Te flux giving Bi-rich films, Sec. 2.1 (p. 5) rests the route choice on the rates of Figs. 2b and 2d, and the recipe rests on Figs. 3-7, so no conclusion depends on the shared values |
| C-07 | The (0009) shifts are visible and large | yes, in C-07 | none | — |
| C-08 | TEM data exist and were not shown for brevity | yes | verdict changed (correction 3); severity kept | — |
| D-06 | Agreement across lamellae argues against tilt | yes, in D-06 | none: no values given | — |
| E-03 | Earlier work already used this growth route in junctions | yes, in E-03 | none: the paper admits one correction cannot serve mixed sizes (p. 15), so "scalable" needs narrowing | — |
| E-04 | The sentence is an outlook | yes, in E-04 | none: it says "demonstrated" control | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-001 was reported as saying only that L_D-Te could not be measured; it goes on to say it was extracted from Bi4Te3-type alloys in a thesis | added, with the thesis as C-008 (unverified) | group_C, ref_29, synthesis, citations.json | C-04 | no |
| 2 | A-04 rated Major although every conclusion stands | Minor; moved to the minor points; main problems renumbered | group_A, synthesis, claims.json | A-04 | severity only |
| 3 | C-08 was Cannot Evaluate although no material is missing from what was supplied | Unsupported | group_C, synthesis, claims.json | C-08 | yes |
| 4 | I-2 caption named the "third and fourth" QL spacings; the unequal pair is the second and third | corrected | synthesis | D-05 | no |
| 5 | Figure caption line was cut off at the right edge | redrawn on two lines; plot unchanged | figures/fig9d_spacings.png | D-05 | no |
| 6 | Review did not say the profile's gaps differ in the claimed direction, or answer the broken-symmetry reply | added | group_D, synthesis | D-05 | no |
| 7 | 1.2 % at 500 nm (1.012) | 1.1 % (1.011); 7 % restated as 7.5 % | group_C, synthesis | C-03, C-05 | no |
| 8 | Garbled sentence and peak range in C-07 | rewritten | group_C | C-07 | no |
| 9 | A-01 confidence High on a judgement of severity experts may weigh differently | Medium | group_A, synthesis, claims.json | A-01 | confidence only |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (thesis), only the note that C-001 points to it for an earlier L_D-Te extraction. Checklist item P-15 remains the reviewer's unverified judgement of standard practice.
