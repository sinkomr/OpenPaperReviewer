# Verification log

Done in a fresh context: yes
Web access: yes (records looked up with `verify_citations.py`; source texts read from the copies downloaded in this run)

## 1. Sources

No source has the result error or could not open.

Valid: C-001 to C-009 (9 sources). All nine records match (`verify_citations.py`). All nine recorded quotations were found in the downloaded copies, each within the quote limit. The passages behind the Critical or Major findings (C-001, C-003, C-006, C-007, C-009) were read again. One sentence that cited the paper's refs. 40 and 41 without opening them was reworded to rest on the paper's own statement. C-007's note now says that its inference builds on its authors' earlier devices.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04, I-2: Ryx_ac peak area | 0.0011 kΩ V/nm | 0.0012 (Dc2), 0.0011 (Dc1) | red trace of ED Fig. 4c digitized at 300 dpi, integrated | yes |
| D-02, I-2: Dc2 FWHM; share of QAH range | 0.0014 V/nm; 6% | 0.0014; 5.8% | same trace; 0.0014/0.024 | yes |
| D-04: D_ac from area | 0.0002 V/nm rms | 0.00022 | area = D_ac(rms) x ΔR, ΔR ≈ 5 kΩ (ED Fig. 6e,f) | yes |
| D-04: D_ac from gate voltages | 0.001-0.003 (assumed hBN thickness) | 0.0013 | C_bg = e x 3.45e13 m^-2 / 6 mV = 9.2e-4 F/m^2; C_tg = C_bg/1.5; D_ac = C_tg x 18 mV/ε0 | replaced: uses the paper's numbers, convention caveat stated |
| D-04: height of a modulation-limited peak | 2.3 kΩ | 2.25 | sqrt2 x 5/π, independent of D_ac | yes |
| C-02: δM for 1.2 meV; harmonic factor | 0.23 µA; 2.2 | 0.232 µA; 2.22 | 5 x 3.874e-5 x 1.2e-3; π/sqrt2 | yes |
| C-03: share of Fig. 3c at the colour limit | about 40% (37-50%) | 39% (30-47%) | pixels of the central 72% within 3-30 of the end colour (5,48,97) | yes, within reading error |
| E-05: domain offset from Dc2 | 0.009-0.016 V/nm; 6-11 widths | same | 0.187 - 0.178, 0.194 - 0.178; divided by 0.0014; ED Fig. 9 checked | yes |
| D-05: peak ratios | 0.89; 0.6 | same | 5.6/6.3; 22/36 | yes; summary said 0.55, now 0.6 |
| B-06: δn ratio | 3 and 10 | 3.2 and 10.3 | 0.8e10 x 2.355/5.9e9; 2.59e10 x 2.355/5.9e9 | yes |
| D-13: growth factors | 1.8; 2.0 | 1.8; 1.96 | 2.1/1.17; 0.049/0.025 | yes |

## 3. Quotations

All 38 claim texts were compared with the paper's text by `build_claims.py` and a second matcher that undoes the doubled italic letters of the extraction. Those still unmatched (A-01, B-03, B-06, C-01, D-01, D-04, D-07, D-12) are split by symbols and sub- and superscripts; each was read against the extracted text by hand and is verbatim. E-03's page reference for the a-1/4M statement was p. 19 and is p. 20.

## 4. Consistency

`claims.json` was built from the registry and the blocks (so the file written before this phase was overwritten, not compared) and rebuilt after the changes below. All 38 rows of the synthesis table then agree with it in tier, verdict, severity and confidence.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | A one-component in-plane map is nearly determined by Bz apart from the uniform mode, so the forward match constrains bulk averages | no | severity lowered (Major to Minor) | p. 30 (single-channel map, Biot-Savart forward model), Fig. 3d: the gap conclusion uses a bulk average, whose open uncertainty is the lock-in conversion carried by C-02 |
| C-02 | The step is measured with weak dependence on amplitude (p. 7) | no | answered with evidence | — |
| C-03 | The disorder conclusion does not depend on the gap map | no | severity lowered (Major to Minor) | p. 6, Figs. 2g-l and ED Fig. 2: regions enter the gap at different n and the pattern is static in D, so the disorder conclusion stands; only the uniformity remark needs an unclipped map |
| D-01 | The paper says Dc1 is much weaker; transport is sharp there | partly | severity lowered (Major to Minor) | pp. 8 and 24, Fig. 4c: the caveat is stated, the two peaks and positions stand, and the order question is carried by D-02 |
| D-02 | Widths are modulation-limited and match the simulation | yes (D-04) | none | — |
| D-03 | M1 and M2 are the coexistence region of the neighbouring phases (p. 13, Fig. 4e) | partly | answered with evidence | — |
| D-04 | The simulation agrees quantitatively with the width (p. 24) | partly | answered with evidence; reasoning corrected | — |
| D-09 | Equal magnetization at a continuous transition | yes | none | — |
| D-10 | A lag would show at 20 mK and at Dc1 too (p. 24) | no | answered in part; lag alternative narrowed; severity kept, since no rate test and slow activated processes remain | — |
| D-14 | The sentence is only about this model's curve, which is broad where the data are narrow | no | verdict changed to Supported | p. 23 and ED Fig. 4c,d, 5f: the claim as written holds; the general exclusion of continuous transitions is judged under D-02 |
| E-03 | Only QAH has large self-rotation magnetization (p. 28) | no | answered with evidence | — |
| E-05 | Near-degeneracy extends over a broad range around the transitions (p. 13) | yes | none | — |
| F-02 | Earlier compressibility inferences are not direct evidence | partly | reason restated: blocked by D-02, D-03; severity kept (headline rule) | — |
| F-03 | One device is a complete demonstration of the microscopic picture | yes (blocked by D-03, E-05) | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-14 was judged on a wider statement than its quoted text | Supported; removed from issue I-3 | group_D, synthesis, claims | D-14 | yes: Partially Supported (Major) to Supported |
| 2 | Severity above what the rubric's tests give | Minor | group_C, group_D, synthesis, claims | C-01, C-03, D-01 | severity only |
| 3 | Line attenuation was offered as explaining the peak mismatch; attenuating the gate drive cannot change a modulation-limited height. Gate capacitance was assumed although n_ac fixes it; the implied D_ac of the simulation was missed | Reasoning rewritten | group_D, synthesis | D-04 | no |
| 4 | Sweep lag listed without the temperature argument against it | Added | group_D, synthesis | D-10 | no |
| 5 | Replies from the paper not addressed | Added to blocks | group_C, group_D, group_E, group_F | C-02, D-03, E-03, F-02 | no |
| 6 | Wrong page; 0.55 against 0.6; uncited-by-entry refs. 40, 41; Appendix C listed ref. 63 as unopened | Fixed | group_C, group_D, group_E, synthesis | E-03, D-05, C-02 | no |
| 7 | Verification line said partial though every relied-on source is confirmed | all | run.json, synthesis | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Statements from lock-in theory, thermodynamics and stray-field resolution are the review's own derivations or judgements, not checked against an outside source.
