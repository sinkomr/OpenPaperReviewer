# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Suzuki et al. 2016 | metadata | could not open | — | stays unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources).

Record lookup (`verify_citations.py`): 9 of 9 match (C-003's reference shortens the title differently; same work). C-001 to C-006: each quotation found mechanically in the opened preprint text. C-001's thermopower EF, masses, 15 samples and sample G density (1.8×10¹⁸ cm⁻³) read in the text. C-007 and C-008: abstracts fetched again from OpenAlex.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, D-03: 1.5 C/cm², 7 T | Δσ 180; same ρxx 8 | 190; 6 | own eye readings: ρxy 0.576/0.56, ρxx 0.80/1.04; σ = ρxy/(ρxx²+ρxy²) gives 593, 401, 587 S/cm | yes |
| D-01: 3 C/cm², about 10.5 T | same ρxx 23 | 23 | own pixel reading ρxy 0.468/0.429, ρxx 0.906 | yes |
| D-01: low-field ratio | 1.3–1.4 | 1.30–1.39 | 1.14², 1.18² | yes |
| D-05: 7 C/cm², 14 T | 50 vs 9.5 kS/m | 51 vs 9.4 | 0.44/(0.817²+0.44²) (mΩ cm)⁻¹ | yes, factor about 5.4 |
| E-02: thermopower mass | 4, 16, shift 12 meV | 4.0, 15.7, 11.7 | 3.1×(n/1.8×10¹⁸)^(2/3) | yes |
| E-02: 0.23 m0 | shift about 100 meV | 31, 123; 92 | previous row × 1.8/0.23 | yes |
| E-05 | rms 0.007 pt | 0.007 (max 0.053), offset 116.025 pt | review's path script rerun; panels also compared on a 300 dpi render | yes |
| E-06 | 73, 36, 50 at −30 meV; 40, 50, 53 at −130 meV | same | read from the vector paths; peak of 2.5/5 T at −37 meV | yes |
| B-02 | 2.7×10¹⁸, 2.1×10¹⁹ | same | B/(eρxy) at 14 T | yes |
| B-05, B-06 | 2280, 343 | same | ρxy/(ρxx B) | yes |
| A-01 | about 4 % | 4 % | 1.004/0.964, 1.044/1.004 | yes |

Figures in `figures/` were opened: both show what their captions say, except that the caption of `ahe_subtraction.png` did not mention the 7 C/cm² mismatch or the step near 12 T (corrected).

## 3. Quotations

All 43 claim texts compared mechanically with the plain text: 39 exact, 1 as words only (E-09), 3 not found (A-03, D-02, D-03), where figure captions or symbols split the sentence. Those three were read by hand in the text and match. Quotations inside the synthesis are short and match.

## 4. Consistency

`claims.json` rebuilt from registry and blocks; `build_claims.py` reports 0 problems. Synthesis appendix updated for the changes below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | Published recipe (Zhu et al.); ρxy barely differs; the ρxx change may be part of the anomaly | yes | none; Critical because E-06 rests on it | — |
| E-06 | The paper claims only order of magnitude and blames full polarization (p.13) | yes: the abstract states the attribution without that caveat, and no calculated Bmax exists | none | — |
| D-02, D-03 | The low-field ρxy kink is real | yes | none | — |
| D-04 | Bmax ≈ 10 T at 3–4.5 C/cm² survives in ρxy alone | partly | severity lowered to Minor | Fig. 2a: the 10 K kink sits near 10 T, so the sentence's field trend survives |
| D-05 | No conclusion uses the 7 C/cm² magnitude | no | severity lowered to Minor | p.11 says only that no maximum is reached by 14 T; Fig. 5b omits the sample; Figs. 1–3 also give no maximum |
| D-06 | The anomaly does change with dose | yes | none | — |
| E-09 | Both vary non-monotonically | yes | none | — |
| E-05 | A plotting slip; 7.5 and 10 T still show the blurring | partly | Major kept; verdict Contradicted changed to Unsupported: a duplicated panel shows the evidence is missing for one field, not that the data oppose the sentence | — |
| E-02 | The SdH mass 0.23 m0 reproduces −30 and −130 meV | partly | reply added to block and synthesis; Major kept (value is stated as fact in the abstract, not independently tested) | — |
| C-06 | Only the guide law is wrong; the rising trend holds and nothing rests on it | no | severity lowered to Minor | p.9, first statement of the trend; the Weyl conclusions (p.13) rest on LMR and Hall data |
| C-08 | Loose wording; direction is stated correctly elsewhere | no | severity lowered to Minor | p.9 (LMR increases with nH) and p.13 (negative LMR decreases with dose) |
| C-09 | 4.5 and 6 C/cm² have the same Hall density as 7 C/cm² and keep −24 and −43 % | no | evidence and synthesis corrected; Major kept, blocked by E-02, since only the 100 meV figure is unshown | — |
| C-10 | p.7 names current jetting and cites tests | yes | none: the abstract ignores it | — |
| C-11 | p.14 says only "moderate" tuning | yes | evidence extended (equal-density spread); Major kept, the abstract says "irrespective" | — |
| C-12 | nH rises and negative LMR falls together | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-09 and synthesis presented the 7 C/cm² sample as the only one at the 100 meV density | Added 4.5 and 6 C/cm² values; blocked by E-02 | group_C, synthesis | C-09, C-11 | no |
| 2 | E-02 reply from the 0.23 m0 mass not spelled out | Added | group_E, synthesis | E-02 | no |
| 3 | E-05 graded Contradicted | Unsupported | group_E, synthesis | E-05 | yes |
| 4 | Severities above the rubric's test | D-04, D-05, C-06, C-08 to Minor; issues renumbered, moved to section 4 | group_C, group_D, synthesis | D-04, D-05, C-06, C-08 | severity only |
| 5 | Figure caption incomplete | 7 C/cm² and 12 T step noted | synthesis | D-01, D-05 | no |
| 6 | Plain-language sentence said the effect was "calculated" | "extracted from the measurements" | synthesis | — | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (Suzuki et al.), listed under references only; no verdict rests on it. The carrier densities quoted from [20] were not checked (abstract only).
