# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Honrubia et al. 1999 | metadata | could not open | — | kept as unverified; statements on it are labelled so |
| C-003 | Sharma et al. 2019 | full_text | error (in the review's description of it) | other | the source is right, the review's account was incomplete: its Fig. 3 had not been read; F-03 redone |

Valid: C-001, C-002, C-004 (3 sources), and C-003 as now described. Records for all five match (re-run; the earlier HTTP 429 on C-001 did not recur). Sources for C-001 to C-004 were checked against the copies fetched in this run; the C-004 quotation was confirmed by hand because of two-column line numbering.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01 peak positions, r330, r49, r327 | 0.29, 0.52, 0.74% | 0.29, 0.52, 0.74% | SVG curve maxima and mid-heights, axis ticks, strain = sin(line/2)/sin(peak/2) − 1, mean of three reflections | yes |
| B-01 r70 | 0.40% | 0.41–0.44% | same | yes |
| B-01 drawn lines | 31.58°, 36.62°, 52.76° | 31.57–31.58°, 36.61–36.62°, 52.76° | from SVG dashed paths | yes |
| B-01 legend colours | shot-to-curve assignment | matches | legend line colours in vertical order; ordering follows ΔT | yes |
| B-01 offset range | low-temperature shots only | 0.13–0.27% over all ten profiles (r70, r74, r387, r79, r330, r49, r327, r46, r324, r37) | measured minus tabulated Au expansion (intermediate values recalled) | extended |
| B-01 nominal line | not stated | 31.80° | λ = 12.398/9.61 Å, a = 4.0786 Å | added |
| B-02 / Fig. 1(b) | 2.1% against 2.668 | 2.2% (Q 2.607 against drawn 2.664) | SVG | corrected |
| F-02 estimate | 100–500 K | 115–530 K | 752 K / (4 to 13) / 1.2 × (2.4 to 3.4); attenuation ratios 25/50 µm recomputed as 4.6 and 13 | yes |
| D-09 | about 100 and 16 | about 80 and 12.5 | own reading of attenuation curves | stated as ranges |
| B-04 | 160–240 K | 163–239 K | 0.01/6.13e-5, 0.01/4.18e-5 | yes |
| F-01 | 560–800 K | 564–799 K | 235 × 2.4, 3.4 | yes |
| B-07 | 158 K; ΔT about cube of irradiance | 158 K; exponent 2.8–3.2 | 1285 − 1127; ln(829/235, 987/235)/ln(5.3/3.4) | yes |
| D-09 geometry, A-05 | 1.41; 1.13 µm | 1.41; 1.13 µm | Eq. (2); sqrt(1.27e-4 × 1e-8) | yes |
| F-03 (new) | — | bcc points 0.7–2.8% above the curve in V/V0 | pixel positions on Sharma Fig. 3 | added |

## 3. Quotations

All 42 claim texts were matched against the paper's text: 40 exactly. A-03 (split by Table I across a page) and F-03 (split by the Fig. 5 caption) were checked by hand and are verbatim.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks; no differences remain. Synthesis table rows for changed claims were updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 (Major) | Ambient parameters were measured per shot; the drawn lines in S1 and S2 are only guides. | partly: the review allows that the lines may not be the reference, but the values above melting and the missing ambient data remain | kept Major (headline, Partially Supported); evidence extended | — |
| B-07 (Major) | Six terms are listed and added in quadrature per shot, and the lineshape term is stated. | yes: no term values, no irradiance uncertainty | kept Major, as the quantitative temperatures rest on it | — |
| F-02 (Major) | The sentence says "expected", and the laser-facing surface is hotter than a 1-µm average. | partly; surface point added | kept Major (needs evidence it lacks) | — |
| F-01 (was Major) | The claim says "mitigated", not removed; the gap factor and the need to assess each application are stated. | no | verdict raised to Supported, severity removed | §IV (temperatures "expected to be higher in conventional experiments with no ablator–sample gap"); §IV B ("should likewise be carefully assessed for each application"). Mitigation relative to the other tested ablators is shown in Figs. 3 and 4. |
| D-07 (was Major) | The threshold is a side result, marked on Fig. 4 as an irradiance for onset of full melt. | no | severity lowered to Minor; verdict unchanged | Abstract and §IV rest only on melting ("exceeding ∼6×1012 W/cm2"); no conclusion uses 7.1e12, so all stand without it |
| F-03 (was Major, Contradicted) | Sharma's Fig. 3 does show the bcc points at lower density than the continuum curve. | no | verdict changed to Partially Supported, severity lowered to Minor | §IV B offers it only as "Consistent with this interpretation"; F-02 does not depend on it. The evidence is Sharma Fig. 3 [C-003] |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Sharma was said to report the opposite; its Fig. 3 was not considered | Text agreement and figure offset both stated; citation verdict "Supports in part" | group_F, ref_5, citations.json, synthesis | F-03 | Contradicted/Major to Partially Supported/Minor |
| 2 | F-01 lowered for something the claim does not assert | Supported, with the residual kept as a caveat | group_F, synthesis | F-01 | Partially Supported/Major to Supported |
| 3 | D-07 rated Major although nothing rests on it | Minor | group_D, synthesis | D-07 | severity only |
| 4 | C-03 Supported although B-01 questions its absolute value | Partially Supported, blocked by B-01 | group_C, synthesis | C-03 | Supported to Partially Supported/Minor |
| 5 | C-06 Contradicted, though Fig. 3 and §S1 support it and §III A does not | Unsupported (paper inconsistent), Medium | group_C, synthesis | C-06 | Contradicted to Unsupported |
| 6 | B-01 offset described for low temperatures only; reflections "within 0.1%" | All ten profiles; 0.15%; Fig. 1(b) and nominal-line checks added | group_B, methods, synthesis | B-01 | no |
| 7 | B-02 strain figure | 2.2%, from the figure | group_B | B-02 | no |
| 8 | Statements on C-005 read as verified | Labelled unverified | group_F, checklist, synthesis | F-07 | no |

Final sweep: after corrections, a search of the phase files found no remaining statement that Sharma reports the opposite. No source is marked removed or nonexistent.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (Honrubia et al. 1999, record only): the remark that earlier work measured preheating by other diagnostics (F-07, Minor, Low confidence) and the note on relevant uncited work in the checklist file.
