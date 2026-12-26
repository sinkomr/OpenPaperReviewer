# Verification log

Done in a fresh context: yes
Web access: yes

Source texts were checked against the copies downloaded earlier in this run; record lookups were run again with `verify_citations.py`.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-014 | Kumar et al. 2020 | metadata | could not open | none | stays unverified; C-09 does not rest on it alone |
| C-015 | Tsunoda et al. 1974 | none | could not open | none | stays unverified; C-04 rests on C-005 |
| C-016 | Pouget et al. 1983 | metadata | could not open | none | stays unverified; blue bronze amplitude marked not checked |

Valid: C-001 to C-013 (13 sources). The recorded quotations of C-006 and C-011 are broken by a page number or column break in the extracted text and were matched by hand. The record lookup flags C-011 for year (arXiv 2025, journal 2026); this is not an error.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-07 | Ni1 0.058 Å at 300 K (11 σ) | 0.058 Å, 10.8 σ | (0.2500−0.2392)×5.3551 | yes |
| B-08 | O2 0.134 Å (15 K), 0.150 Å (300 K) | same, 8.3 σ and 9.3 σ | (0.750−0.725)×5.3639; (0.750−0.722)×5.3551 | yes |
| B-08 | simple-cell translation preserved only at x = 1/4, 3/4 | same | c_m = (b+c)/2 in the P21/n cell equals the n-glide translation | yes |
| B-11 | 1.9 σ; 0.1% | 1.86 σ; 3.943 to 3.938 Å | 0.016/√(0.007²+0.005²); distances from Tables S1, S2 | yes |
| C-03 | 0.002, 0.012, 0.036 Å at Q = 6 Å⁻¹ | 0.0024, 0.0114, 0.036 Å | u = 2·141·√(5×10⁻⁵)/(6·F_mod), F_mod = 141, 29.2, 9.2 | yes |
| C-03 | Ni 0.008, O 0.02 Å at "higher Q" | 0.008, 0.022 Å at Q ≈ 10 Å⁻¹ | same with smaller form factors | yes; Q now stated |
| C-04 | 0.015 Å | 0.0145 (±0.006) Å | 0.005×2.9 | yes |
| D-02 | a −3.0%, b −2.2%, c −2.5% | same | Fig. 4a readings | yes |
| D-04, D-07 | cos β − a/2c about +0.002 / −0.002 | +0.0016 to +0.0024 / −0.0018 to −0.0024 | Fig. 3 readings; error bar ±0.0012 | yes |
| D-05 | 0.49, 0.43, 0.04, 0, 0 | same | Fig. 3; 35/70 = 0.50 and 4/70 = 0.06 from SI | yes |
| D-06, E-07 | (135) at 15.07° or 15.6° | 15.07°, 15.59° | Bragg law, λ = 0.40255, 0.4165 Å | yes |
| E-03 | Ni-O 1.63 to 2.34 Å | 1.631 to 2.343 Å | Table S3 coordinates with P21/m symmetry | yes |
| E-08 | 553 Å³ against about 535 Å³; ratio sin β | 553.2, 534.6 Å³; 19.537/20.24 = 0.965 | a²c and a²c·sin β | yes |

## 3. Quotations

All 51 claim texts compared by script: 50 exact. B-01 spans the break between pp. 2 and 3 and was matched by hand. Locations of the Critical and Major claims are correct.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks after all changes; the synthesis table was updated to match. No other difference was found by the validator.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-08 | O1-O3 offsets are within the real precision of light atoms; SI says only O4 and O5 leave the mirror | yes, in the block | none | — |
| C-01 | The (a*, b*) planes were searched; Fig. S3 is illustrative | partly | answered with evidence (wave vectors by setting) | — |
| C-02 | The limit follows from the measured noise | yes | none | — |
| C-03 | A CDW would move heavy atoms too | yes | none | — |
| C-04 | A few thousandths of an Å is still below chromium's 0.015 Å | no | severity lowered, Major to Minor | p. 5: the inequality stands with the corrected chromium value; the weakness of the bound is C-03 |
| C-05 | La3Ni2O7 has at most a very weak charge order | no | answered in the block; confidence High to Medium; Major kept because the null is not shown | — |
| C-07 | [39] shows strong CDW peaks coexisting with SDW | partly | answered; Major kept because [30] calls its modulation weak and [39] argues against the stated mechanism | — |
| C-09 | The inference is hedged ("one can infer") | yes | none | — |
| D-04 | cos β is flat to 14.4 GPa and then falls | yes | none | — |
| D-05 | The ratio does fall to zero | yes | none | — |
| D-07, D-09 | 15 GPa is a room-temperature value; the ratio is at 10 K | no | answered in block and synthesis; Major kept | — |
| D-08 | Fig. 4b shows a single narrow peak at 21 GPa | partly | answered; Major kept (headline claim lacks the instrumental width) | — |
| E-01 | Limits of the average structure and completeness are stated (p. 4) | yes: the abstract does not carry them | none | — |
| E-03 | Stated as within the accuracy of the refinements | yes | weak occupancy argument removed | — |
| E-05 | 180° follows from I4/mmm and the trend starts from a sound ambient value | partly | severity lowered, Major to Minor | p. 4: the sentence specifies the tetragonal phase; 162.6° recomputes from Table S1 |
| E-08 | Tables S4, S5 give the correct tetragonal c | no | severity lowered, Major to Minor | Table S4 and Fig. S6: volumes and equation of state use the correct cell, so only the curve's label is wrong |
| F-01 | "Identical synthesis" means the growth route (p. 2 "similar to reference [23]") | no | verdict Contradicted to Unsupported; Major kept | p. 2: growth route and EDX agree; oxygen state is still not shown |
| F-02 | Both pressures are near 15 GPa | yes | headline flag removed (not in title or abstract); Major kept | — |
| F-03 | The coincidence and the Tc maximum in the tetragonal phase suggest a link | no | severity lowered, Critical to Major; headline flag removed | p. 6 is discussion; title and abstract do not depend on it (Phase 2 headline rule). A correlation can stand; incompatibility cannot |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-03 marked headline and Critical | not headline; Major | registry, group F, synthesis | F-03 | no |
| 2 | F-02 marked headline though title and abstract do not depend on it | not headline | registry, group F, synthesis | F-02 | no |
| 3 | F-01 Contradicted from a preprint, against a fair reading of "identical synthesis" | Unsupported; cooling difference noted | group F, ref_23, synthesis, citations | F-01 | yes |
| 4 | Text said q1 and q2 both have k = 1/2 regardless of setting | stated by setting | group C, synthesis | C-01 | no |
| 5 | Severity of C-04, E-05, E-08 above what the rubric's test gives | Minor | groups C, E, synthesis | C-04, E-05, E-08 | no |
| 6 | C-06 listed as blocked by C-04 | blocked by C-03 only | group C | C-06 | no |
| 7 | C-07 did not say that [39] reports strong CDW peaks | added | group C, ref_30, ref_39, synthesis | C-07 | no |
| 8 | C-09 omitted the trilayer bulk modulus of [30] | added | group C, citations | C-09 | no |
| 9 | E-03 cited an occupancy change of 1.4 σ as impossible | reworded | group E | E-03 | no |
| 10 | D-07 did not note the error bars or the two temperatures | added | group D, synthesis | D-07 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 (coupling premise of C-09), C-015 (Tsunoda's own value in C-04, taken second-hand from C-005), C-016 (blue bronze amplitude in C-04).
