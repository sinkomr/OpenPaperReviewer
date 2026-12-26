# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Sources with result error or could not open:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Engel et al. 2015 | metadata | could not open | — | stays unverified; no verdict rests on it |
| C-007 | Renema et al. 2014 | metadata | could not open | — | stays unverified; description of its content removed from synthesis and F-03 |
| C-008 | Mattioli et al. 2015 | metadata | could not open | — | stays unverified; cited as not opened in E-05 |
| C-009 | Semenov et al. 2008 (paper's [13]) | none | could not open | — | stays unverified |

Valid: C-001, C-002, C-003, C-004, C-006 (5 sources). Records of C-001 to C-008 match by DOI lookup (first author, year, title); C-009 has no identifier. Quotations of C-001 to C-004 were found in the arXiv PDFs; that of C-006 in the arXiv abstract. The Phase 4 open-copy attempts for C-005 and C-007 were not repeated in full.

One statement about an outside item without a citation entry (2026 press items found by a web search, not opened) could not be checked and was removed from the synthesis.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-03, Fig. 8(a) counts | 14 bar heights, k = 0…14 | same within reading error | re-read from the 400 dpi crop, axis calibrated on the decade ticks (237.7 px per decade) | yes |
| E-03 | <k> = 2.52, g(2) = 1.93 | 2.522, 1.927 | moments of the counts; 1.65–2.31 under random ±20 % per bar | yes |
| E-03, not stated before | — | 1.05 without zero-step records; <k²>/<k>² = 2.32 | alternative estimators | added to the review |
| Topic 3 | bound 1.90; 1.09 | 1.895; 1.091 | 1 + (1 − 1/3.22)/λ, λ = 0.77 and 7.6 | yes |
| E-07 | <n> = 0.77, g(2) = 0.97 | 0.772, 0.97 | from Fig. 8(b) probabilities | yes |
| C-05 | 3.7, 7.0, 3.5 µA | 3.75, 7.03, 3.5 | height / 0.45 nV × 0.211 µA | yes |
| C-05 | 6.9 µA | 6.94 | 68 fWb / 9.8 nH | yes |
| C-05 | 0.45 nV per step | 0.45 | Φ0 × 2.13 mΩ / 9.8 nH | yes (Rs for Fig. 4 is not stated) |
| C-03 | 145 against 70 fWb; about 3 times | 145, 70; 2.8–3 at indices 4–16 | read from Fig. 6(a) | yes (larger at index 1) |
| F-01 | about 600; 47 pH; 31 pH | 597; 47; 31 | hc/λ, Φ0²/2L, ħRn/πΔ | yes |
| A-01 | 62.6 nm, 128 | 62.6, 128 | dirty-limit formula | yes |
| D-01 | 10.8 | 10.8 | 4.82/0.445 | yes |

## 3. Quotations

All 30 claim texts were matched against a non-layout extraction: 23 exact, 4 as words only, 3 not found. The seven (B-02, B-03, B-05, D-02, E-01, E-03, F-04) were checked by hand in the text; the differences are hyphenation, superscripts and symbols. B-03, B-02, E-01 and E-03 are verbatim.

## 4. Consistency

`claims.json` was built from the registry and blocks. The synthesis table was updated for E-03, C-04 and F-02.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-03 (was Critical) | "g(2)VAP ≈ 1" refers to Fig. 7 (µin = 10), or to pulses with at least one step (1.05 on Fig. 8(a)); the conclusion claims Poisson statistics only for photon number | no | severity lowered; claim narrowed to the caption's step-count statement; marked not headline; alternatives answered in the block | Sec. IV ("The reconstructed photon-number distribution agrees with the Poisson statistics") and Fig. 8(b): the photon-level result stands, and the abstract and conclusion do not state Poisson step counts. The caption's statement is still contradicted by the histogram shape |
| B-03, C-01, C-02 | area Φ0 independent of Ib, Tb, Rs; theory predicts pairs | yes, Topic 2 | none; circuit equation corrected | — |
| F-03 | pairs are the theoretical expectation | yes | none | — |
| C-03 | resistance appears only after the vortex crossing; fast part keeps nΦ0 (Sec. III A) | partly | answered in the block; kept Major, since Abstract and Sec. IV give no such limit | — |
| C-05 | "approximately 0.2 µA"; calibration tolerance; the cutoff remark is a side explanation | partly | answered in the block; kept Major (judgement): peak index as a step count needs a linearity check at large index | — |
| C-04 (was Major) | weaker modulations than in Fig. 8 mean larger spread; the reading is only motivation | no | severity lowered to Minor | Sec. II B, p. 4 ("motivating the statistical analysis presented in Section III"): headline claims rest on Figs. 7 and 8 and are unaffected |
| E-02 | Fig. 8(a) shows stabilization at specific conditions, as the claim says | partly | answered in the block; kept Major, as the dependence on conditions rests on g(2) alone | — |
| E-04 | Fig. 7 gives suppression, Fig. 8 resolution | partly | block reworded; "Blocked by E-03" removed, its reasons are its own | — |
| E-05 | well separated humps are the usual demonstration | partly | answered in the block; kept Major for range and unquantified assignment (judgement) | — |
| F-02 (was Major, Unsupported) | absorbed energy varies with photon number; wavelength study is stated as future work | no | verdict changed to Partially Supported; severity lowered to Minor | Sec. III C ("Future studies of wavelength dependence…") and Sec. IV (correlation with photon number): no conclusion depends on varying photon energy |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-03 rated Critical although the photon-level result survives | claim narrowed to the step-count statement, not headline, Major | registry, group_E, synthesis, claims.json | E-03 | no (Contradicted); Critical → Major |
| 2 | E-03 did not address estimators that give about 1 | Fig. 7 and zero-excluded readings stated and answered | group_E, 05_methods, synthesis | E-03 | no |
| 3 | E-04 leaned on E-03 as if g(2)VAP had been evaluated on the µin = 1 data | reworded; blocked-by removed | group_E, synthesis | E-04 | no |
| 4 | Circuit equation used the film current Is as zero before and after a pulse | rewritten with the diverted (shunt) current ΔI | group_B, 05_methods | B-03 | no |
| 5 | C-04 severity | Minor | group_C, synthesis | C-04 | Major → Minor |
| 6 | F-02 verdict and severity | Partially Supported, Minor | group_F, synthesis | F-02 | Unsupported/Major → Partially Supported/Minor |
| 7 | Fig. 4(d) spacing narrows above 4 nV and it has 20 marked peaks; not recorded | added | group_B, group_C, 05_methods, synthesis | B-01, C-05 | no |
| 8 | Content of C-007 described although not read; unrecorded press items mentioned | removed | group_F, synthesis | F-03 | no |

Final sweep: no source was found in error, so no erroneous source remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 and C-009 (the paper's [12], [13]: reported as not read); C-007 (mentioned as an earlier experimental test, content not read); C-008 (the paper's [14], mentioned as not opened). No verdict rests on any of them.
