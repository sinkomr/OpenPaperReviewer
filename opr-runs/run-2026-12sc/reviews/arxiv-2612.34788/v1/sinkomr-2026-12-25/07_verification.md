# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Cochrane et al., Physica C 232, 89 (1994) | metadata | could not open | none | stays unverified; no verdict rests on it |
| C-014 | Ramshaw et al., arXiv:1409.3990 | full_text | error | other | the quotation recorded in Phase 4 is not in the version read; replaced by a verbatim one; the statement (effective masses of this size) holds |
| C-021 | Kelkar et al. (1997) | metadata | could not open | none | stays unverified (B-02 comparison) |
| C-022 | Prasher and Phelan (1997) | metadata | could not open | none | stays unverified (B-02 comparison) |

Valid: C-001, C-002, C-004 to C-013, C-015 to C-020 (18 sources). C-001, C-004, C-005, C-007, C-008, C-010 to C-013 and C-020 had their quotation matched against the full text saved by the earlier phases (C-008 apart from a symbol lost in text extraction); C-002, C-006, C-009 and C-015 to C-019 against the abstract as served by OpenAlex.

Record lookup: all 22 records match. Six arXiv identifiers first reported a year mismatch because the reference text gave only the journal year; the arXiv year was added. The paper's own reference records were looked up again: 64 matched ([5] under its correct identifier), as the synthesis states.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, I-1 (Fig. 4, re-read at 300 dpi) | STV leaves its band above about 7.2; bridge ends 7.3 | same | band -0.036 mV; points -0.036 at 7.2, -0.040 at 7.5 | yes; the wording "control stops below" was wrong |
| C-02, I-1 | at most 0.045 mV at 9.3 | about -0.047 near 9.0; -0.042 at 9.3 | read from panel | no, corrected |
| D-03 (Fig. 5d) | NUD 0.54 mV at 4.5 | same | read from panel | yes |
| D-04 | 0.06/0.15 against 0.11/0.27 mV at 2 and 3 | same | read from panel | yes |
| D-06 (Fig. 6) | ratios about 4 to 10 | 3.9 to 9.9 | 0.41/0.107 = 3.9; 0.475/0.048 = 9.9; 0.47/0.068 = 6.9 | yes |
| A-02 | 21 and 7.0 MA/cm² | same | 2.3 mA/(220 nm x 50 nm) = 2.09e11 A/m²; /3 | yes |
| D-02, Fig. 5 | 0.3 mA is about 4.5 MA/cm² | 4.5 | 0.3 mA/(3 x 220 nm x 10 nm) | yes |
| E-01 | 17-19 nm | 17.1-19.0 | v = 1.47-1.64 eVÅ/ħ = 2.23-2.49e5 m/s; x 76.4 fs | yes |
| E-05 | 21 nV to 1.0 µV | 21 nV to 1.04 µV | 3 m_e v²/2e, v = 50 and 350 m/s | yes |
| E-03 | 2800-20000 | same | 75 nm/(v x 76.4 fs) | yes |

## 3. Quotations

All 33 claim texts were matched by script: 27 exact, 1 as words only (B-02), 5 not found (B-03, D-05, D-08, E-02, F-06). None of these six is Critical or Major. They sit across column or page breaks or contain symbols; D-08 was checked on the page image.

## 4. Consistency

claims.json was built from the registry and the blocks. The script reported no differences.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 | The text claims only a slight excess at the highest J, visible in the valve and not in the bridge, and offers it as motivation for further study | no | verdict lowered (Unsupported to Partially Supported), severity Major to Minor, confidence High to Medium | Fig. 4 shows the excess over the valve's own band above about 7.2 MA/cm². Sec. III calls it "slight" and "small" and motivates further study with it; neither the abstract nor Sec. V rests a conclusion on confinement to the valve, so every conclusion stands with a caveat |
| F-01 | Sec. IV B bounds inertial voltages at about 1 µV, far below the 45 µV trend, so no flow is needed | partly | answered with evidence; verdict kept | The reply excludes flow as a source but does not explain the Fig. 4 trend, which Sec. III reports as exceeding drift; Sec. I says the observed asymmetry is accounted for by thermoelectric effects, and no thermoelectric account of the 50 nm trend is shown. Severity Major follows from the headline rule. Experts could weigh this differently (confidence Medium) |
| D-02 | The supplement may hold further validation of the thermal model | yes (unavailable, confidence Medium) | none | The sentence rests its validation on Fig. 5c, which tests resistance, and D-03 depends on the temperature field |
| D-03 | The claim is only one of magnitude, and Sec. IV A gives a consistent effective ΔS | yes, I-2 | none | A consistent ΔS does not show the assumed inhomogeneity exists |
| F-02 | Uniform-device null, nonuniform simulation and the geometry change agree | yes, I-2 and I-4 | none | No direct test; 50 nm devices not simulated |
| F-03 | Thermovoltages of this kind are generic (Sec. IV C) | yes, I-2 | none | One device carries the sizeable signal |
| D-07 | Simulations predict the reduction (Sec. III, Supplemental Material V) | no | answered with evidence in I-4 | That simulation was not available (D-05), and one device of each kind cannot separate geometry from inhomogeneity |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "Bridge stops below the current density where the signal leaves the band" (7.3 is not below 7.2) | It stops about where the excess begins | 06, 05, group_C | C-02, F-01 | see 2 |
| 2 | C-02 rating (defence pass) | Partially Supported, Minor, Medium; removed from I-1 and listed in Sec. 4; I-1 retitled | 06, group_C | C-02 | yes |
| 3 | 75 nm valve maximum given as 0.045 mV at 9.3 | About 0.047 mV near 9.0 | 06, 00, group_C | C-02 | no |
| 4 | Table I formula reported as inconsistent with the text | Not an error: Table I is relative to the applied voltage V, and ΔV is twice the even term; point removed | 06, group_E | E-05 | no |
| 5 | Unfindable quotation for Ramshaw et al. | Verbatim quotation; status corrected | ref_63, citations.json, 06 | E-05 | no |
| 6 | I-4 did not mention the simulation offered in support | Added | 06 | D-07 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-003 (source of the model's Seebeck values, D-03; the review says it could not be read); C-021 and C-022 (literature comparison of the thermal boundary conductance, B-02).
