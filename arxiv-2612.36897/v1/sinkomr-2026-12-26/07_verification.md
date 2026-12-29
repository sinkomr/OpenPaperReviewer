# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and outputs, not the reasoning that produced them)
Web access: yes (OpenAlex and the skill's scripts; some publisher and repository hosts are blocked)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-014 | D. Cherns, G. Feuillet (1985), the paper's ref 23 | none | could not open | - | kept as unverified; no verdict rests on it |

Valid: C-001 to C-013 (13 sources). `verify_citations.py`: 13 records match, 1 has no identifier. The quotations of C-001 to C-012 were found in the OpenAlex abstracts fetched in this phase, none flagged as retracted; the C-013 phrase was found in the downloaded arXiv text. C-002, C-007 and C-008 rest on abstracts only.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02 | vacancy term independent of r | yes | ∂/∂r of CA kT ln(C/C0) at fixed C, A is 0 | yes, as written |
| D-02 (new) | C·A 3.5 to 4.7 nm^-1; step needs 5.1 | - | C×π(0.395 nm)²; 2×0.1595×0.368/0.02283 | added |
| D-02 (new) | conservation model: 3.8, 3.9, 4.0 nm; at most 4.5 nm | - | rmax with work N kT ln(C/C0), calibrated at 3.8 nm; C ratios of the paper, then 1:2:3 | added |
| D-03 | 0.276, 0.285 nm | 0.276, 0.285 | Ω/(b_e c); 0.148/0.5185 | yes |
| D-07 | curves 3.7, 5.2, 5.8 nm; C0 ≈ 7×10^16 cm^-3 | 3.67, 5.17, 5.80 | printed rmax, γ = 5.72; curves compared with Fig. 4C at 0, 4, 9.5 and 11×10^21 | yes |
| D-07 | A ±20 %: 4.0 to 10 nm; C0 ≤ 10^10 diverges | 4.04 to 10.08; diverges | same | yes |
| D-07 | 22 % of N sites; rate about four times higher | 21.7 %; 3.6 to 4.2 | 9.5×10^21/4.38×10^22; 0.093 to 0.109 over 0.026 | yes |
| D-09, B-01, figure | S17H mean 3.28±0.56, max 4.48, start 1.3 nm | 3.11±0.57, 4.32, 1.16 | re-digitised; the S17H axis zero is at pixel 1515.5 at 300 dpi, and the S16H zero had been used | **no, corrected** |
| D-09 | S16H mean 3.09±0.40, max 3.78 | 3.12±0.40, 3.81 | re-digitised | yes (rounding) |
| B-02 | 6.1, 5.85, 5.75, 6.6 nm | same | read from Fig. 2I | yes |
| B-03 | panels about 5 nm wide | 5.0 nm | panel 498 px, 1 nm bar 100 px | yes |
| E-07 | 2.0 events per surface N atom in 30 s | 2.02 | 5.09×10^8 × 30 × 1.32×10^-10 | yes |
| E-02 | 61 and 12 eV | 60.8, 12.2 | eq. S28 | yes |
| E-04 | 4 ns between electrons | 4.0 ns | e / 40 pA | yes |
| E-06 (sample) | 1.6×10^-6 K | 1.6×10^-6 K | eq. S31 | yes |
| D-04 (sample) | 1.9 nm | 1.88, 1.94 | Σ/(2πγ) | yes |
| D-08 (sample) | 7.1, 9.0, 9.5×10^21 | 7.14, 9.02, 9.51 | ηΦτ(1−e^(−t/τ)) | yes |

## 3. Quotations

All 46 claim texts were matched with the paper's layout text: 39 exact, 2 as words only (B-08, D-07), 5 not found (C-03, D-02, D-03, D-08, E-02). All seven were then checked by hand against the text: they are verbatim; the mismatches come from symbols, equations and line breaks.

## 4. Consistency

`claims.json` was built from the registry and blocks by `build_claims.py` (0 problems). The synthesis table was updated for the five claims changed below. The Group D verdict count was updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | The claimed novelty is site-selected control, which none of the sources reports | partly | severity lowered, Major to Minor | Abstract and p. 2 (TKO as selected-site delivery): only the gap sentence changes; no conclusion does |
| B-02 | Fig. 2I shows a saturation stage, and saturation near 6 nm is what the paper needs | partly | severity lowered, Major to Minor | Fig. 2I, 180 to 270 s: the narrower statement holds and no conclusion depends on "no additional expansion" |
| B-03 | "Expanded core" is not said to be the 6.6 nm one; the core is still extended | yes | none | - |
| C-01 | Three T-site series give straight ribbons; kinks came from S-site exposure | no | answered with evidence (Fig. 2C has a 4/4 kink under T-site irradiation) | - |
| D-01 | The model is called simplified; both partials move as vacancy absorption predicts | yes | answered: abstract and conclusion rely on the model | - |
| D-02 | Each step consumes the reservoir C·A, as the rmax equation assumes (p. 5) | no | answered with evidence; verdict Contradicted to Unsupported, confidence High to Medium | p. 5: the reservoir reading makes the statement unshown rather than contradicted; severity stays Major because a fixed count per step does not reproduce Fig. 4C |
| D-03 | 0.368 nm may be one of two unequal halves of the 5-/9-ring cycle; the fit barely depends on it | no | verdict Contradicted to Unsupported; severity lowered, Major to Minor | Fig. 2G and S4 (two-stage alternating cycle); refitting C0 with 0.276 nm leaves Fig. 4C and every conclusion as before |
| D-07 | η within a factor of a few of a measured rate is fair agreement at another energy | yes | none; added that the 30 s plateau agrees with its curve | - |
| D-09 | The claim is about maxima, and both maxima occur | yes | none; the paper's model uses them as a step-time dependence that the plateaus do not show | - |
| E-04 | The text says events "may" occur concurrently | yes | none: the same sentence says the dose rate "ensures" it, and Ga displacement by knock-on depends on it | - |
| E-07 | Loss of a few surface atoms cannot move partials through 34 nm | no | severity lowered, Major to Minor; answered in the block | S2 (34±3 nm foil, about 66 N atoms per column): surface sputtering still does not explain the climb |
| F-01 | Choosing the end irradiated does switch the width at will | yes | none | - |
| F-02 | Discussion words generality as prospect | yes | none: the abstract asserts it | - |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. S17H digitised with the wrong axis zero (values 0.17 nm high) | recomputed; figure redrawn | 00_extraction, groups B and D, 05_methods, synthesis, figure | B-01, D-09 | no |
| 2 | D-02 did not meet the reservoir reading | argument rewritten with a conservation-based test | group D, synthesis, 05_methods | D-01, D-02 | D-02: Contradicted to Unsupported |
| 3 | D-03 "matches neither" was too strong | allows unequal half-steps | group D, synthesis, 05_methods | D-03 | Contradicted to Unsupported; Major to Minor |
| 4 | Severity overstated | lowered after defence pass | groups A, B, E, synthesis | A-03, B-02, E-07 | severity only |
| 5 | C-01 did not address the T-site series | added Fig. 2C counter-evidence | group C | C-01 | no |
| 6 | D-07 did not say the 30 s plateau agrees with its curve | added | group D, synthesis | D-07 | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 (the paper's ref 23); A-03 notes that it was not opened, and its verdict rests on C-002, C-003, C-004 and C-012.
