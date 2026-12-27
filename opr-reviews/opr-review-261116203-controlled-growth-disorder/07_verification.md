# Verification log

Done in a fresh context: no. The tool set in this run offered no way to launch a sub-agent, so the whole method, including this phase, was run in one agent (SKILL.md allows this). The checks below were done by re-opening sources and re-reading the paper's text and figures, not from memory of the earlier phases; a reader should bear in mind that the checker is the author of the review.
Web access: yes
Run status: not resumed; the output folder did not exist at the start of the run.

## 1. Sources

All nine sources in `citations.json` were re-checked with `scripts/verify_citations.py` (8 records match; C-001 has no identifier). Supporting quotations for C-002, C-004, C-005, C-006 and C-007 were compared with the text fetched in this run.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Gül, master's thesis (2012), Ref. 21 | none | could not open | none | keep as unverified; B-06 and B-07 are Cannot Evaluate; no negative verdict rests on it |
| C-003 | Li et al., J. Alloys Compd. (2017), Ref. 24 | metadata | could not open | none | keep as unverified; A-03 rests on the paper's own cross-sections |
| C-008 | Basarić et al., Phys. Rev. Materials (2026) | metadata | could not open | none | record only; used only to note a published version of Ref. 15 |
| C-009 | Vaitiekėnas et al., Science (2020), Ref. 19 | metadata | could not open | none | record and notices only; used only to note the notices on a background reference |

Valid: C-002, C-004, C-005, C-006, C-007 (5 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03 | up-sweep means 4805, 3845 cm²/Vs; ratio 1.25 | same | (4910+4700)/2; (3980+3710)/2; 4805/3845 = 1.2497 | yes |
| B-03 | down-sweep means 4195, 3430 cm²/Vs; ratio 1.22 | same | (4180+4210)/2; (3630+3230)/2; 4195/3430 = 1.223 | yes |
| B-03 | error bar ≈ ±135 for x = 0.15 up | 135 | (3980−3710)/2 | yes |
| B-04 | Welch t ≈ 5.6, df ≈ 1.9, p ≈ 0.03 (up) | 5.61, 1.89, 0.035 | sample SDs 148.5 and 190.9; SE = √(148.5²/2+190.9²/2) = 171.0; numerical t-tail integration | yes |
| B-04 | Welch t ≈ 3.8, df ≈ 1.0, p ≈ 0.16 (down) | 3.81, 1.01, 0.161 | SDs 21.2 and 282.8; SE = 200.5 | yes |
| B-02 | C/L ≈ 26.0, 26.0, 24.7, 24.9 aF/µm | same | 26.3/1.013; 32.4/1.246; 26.6/1.075; 24.0/0.964 | yes |
| B-05 | a(x=0.15) = 5.720 Å, a(x=0.35) = 5.808 Å | same | 5.6533(1−x) + 6.0959x | yes |
| B-05 | 6.8%, 5.6%, 4.2% reproduced with mean denominator | 6.84%, 5.61%, 4.22% | 0.40/5.85; 0.33/5.885; 0.25/5.925 | yes |
| B-09 | Vth difference ~38 V up, ~29 V down | 38.4, 28.5 | mean(−47.78, −45.83) − mean(−9.65, −6.48); mean(−35.55, −26.40) − mean(−4.35, −0.85) | yes |
| C-02 | A = 10 340 nm², r = 63.1 nm | same | 4.1357×10⁻¹⁵/0.4 = 1.0339×10⁻¹⁴ m²; √(10 339/2.598) | yes |
| C-02 | FFT bin ≈ 0.28 T⁻¹; r ≈ 59.5–66.5 nm | 0.278; 59.6–66.6 | 1/3.592 T; periods 1/(2.5±0.278); r = √((h/e)/(ΔB·2.598)) | yes |
| C-02 | core radius 39.5 nm → period ≈ 1.0 T | 1.02 T | 2.598 × 39.5² = 4054 nm²; 4136/4054 | yes |
| C-05 | A = 8 270 nm², r = 56.4 nm | same | 2.0678×10⁻¹⁵/0.25; √(8271/2.598) | yes |
| C-06 | period 0.31 T, area ≈ 13 200 nm² | 0.3125 T, 13 234 nm² | 1/3.2; 4.1357×10⁻¹⁵/0.3125 | yes |
| C-07 | expected 2.22 T⁻¹ for r = 59.5 nm; bin 0.23 T⁻¹ | 2.22; 0.230 | 2.598 × 59.5² = 9198 nm²; /4136; 1/4.352 | yes |
| Group C preamble | moving-average high-pass response 0.23 at 1 T⁻¹, 0.77 at 2 T⁻¹, 1.0 at 2.5 T⁻¹, max ≈ 1.22 near 3.6 T⁻¹ (W = 0.4 T) | 0.235, 0.766, 1.000, 1.217 at 3.58 | 1 − sin(πfW)/(πfW); maximum where tan x = x, x = 4.493, f = 4.493/(0.4π) | yes |
| A-06 | Poisson ±4 on 16, ±2.8 on 8 | 4.0, 2.83 | √16, √8 | yes |
| A-13 | mean core 81.0, 83.4, 114.0 nm; mean shell 17.5, 24.6, 19.0 nm | same | sums of the ten bar values in Figs. S1–S3 divided by 10 | yes (synthesis rounds 83.4 to 83) |
| A-11 | Ga region ≈ 83 nm flat-to-flat in Fig. 3e | 83 nm | 146 px across the red region / (88 px per 50 nm scale bar) at 250 dpi | yes, ± a few % |
| A-11 | Fig. 3h Ga plateau ≈ 130 nm | ≈ 130 nm | read from the axis, ~135 to ~265 nm | approximately (read by eye) |
| D-06 | mobilities 3200–4900 cm²/Vs | 3230–4910 | Table S1 min and max | yes |

## 3. Quotations

All 38 claim texts in `claims.json` were compared programmatically with the extracted paper text after removing whitespace and hyphens; every fragment between ellipses was found. Four fragments matched only after page numbers or a stray superscript inserted by the PDF extraction were discounted (A-12, B-02, B-07, C-01); the quoted wording is the paper's. Quotations from sources (C-002, C-004, C-005, C-006, C-007) were compared with the fetched text. Locations were spot-checked against the PDF pages for all headline claims.

## 4. Consistency

Verdict, severity and confidence were generated into `claims.json` from the Phase 3 blocks and compared with the synthesis Appendix A table: all 38 agree. One inconsistency was found and fixed before this check (row 1 of section 6).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| A-06 / A-08 (defect halving, mismatch cause) | Counts are over >30 whole wires per composition, so selection bias is small; mismatch is the obvious variable changed. | yes: A-07 credits the design and the trend; A-06/A-08 rest on missing spread and on core-inherited faults, not on selection | none |
| A-04 (core quality) | Ref. 23 established high-quality zinc-blende GaAsSb cores in this growth system. | yes: C-002 abstract covers phase, not twin/stacking-fault density of these cores | none |
| B-06 / B-07 / D-02 (GaAs/InAs comparison) | It is common knowledge that GaAs/InAs core-shell wires have low mobility. | yes: common knowledge is not evidence here; the cited source could not be reached; verdict is Cannot Evaluate, not negative | none |
| B-10 (Vth) | Larger hysteresis at x = 0.15 shows more trap states, consistent with more defects. | yes: noted in B-10; traps at the oxide or surface would do the same | none |
| C-03 (AB) | Raw traces show the oscillations before any processing, and the period matches the cross-section in two devices of different radius. | yes: credited in C-01, C-02, C-07; the remaining gap (window robustness, fluctuation exclusion) stands | none |
| D-04 / D-05 (attribution) | Radii are similar across compositions (Table S1), so size cannot explain the mobility difference. | yes: B-04 and D-04 state that total radius does not explain it; core diameter, shell thickness and band alignment remain uncontrolled | none |
| D-03 (misfit dislocations) | Lower mismatch necessarily means fewer misfit dislocations for relaxed shells. | partly: true for equilibrium relaxation, but the claim compares with GaAs cores that were not grown and dislocations that were not measured | none; Unsupported kept |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-06 is a headline claim judged Partially Supported but was given severity Minor; the rubric makes a headline claim that stands only in narrower form Major | severity set to Major on the merits of the rubric rule | 03_scrutiny/group_D.md | D-06 | no (severity only) |
| 2 | A-08 listed A-04 under Blocked by, although it also fails on its own evidence | Blocked by removed | 03_scrutiny/group_A.md | A-08 | no |
| 3 | A-04 alternatives presented a recalled literature point (Sb suppressing twinning) as if established | reworded as unverified, not a basis for the verdict | 03_scrutiny/group_A.md | A-04 | no |
| 4 | C-06 mentioned Ref. 13 though it was not opened | removed | 03_scrutiny/group_C.md | C-06 | no |
| 5 | A-13 means rounded inconsistently (84 nm, 24.7 nm) | corrected to 83 nm, 24.6 nm | 03_scrutiny/group_A.md | A-13 | no |
| 6 | Methods close-out used answers outside the template's set ("complies in part") | answers normalised; notes moved to the last column | 05_methods.md | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was marked as an error).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-001 (Ref. 21): B-06, B-07 (Cannot Evaluate) and the GaAs/InAs comparison in D-02 and B-11.
- C-003 (Ref. 24): cited for A-03, which rests on the paper's cross-sections instead.
- C-008: only the existence of a journal version of Ref. 15.
- C-009: only the notices on background Ref. 19.
