# Verification log

Done in a fresh context: yes (a separate agent with the phase files, not the reasoning that produced them)
Web access: yes

## 1. Sources

Every source cited in phases 1 to 6 has an entry in `citations.json`, after adding reference 36 as C-017. `verify_citations.py` was run on C-001 to C-016: 16 records match (C-014's title carries a line break in the record and was compared by hand). Each of the 16 quotations was searched for in the text of the arXiv copy. Published versions were not opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Onoda et al., PRL 97, 126602 | full_text | valid after change | none: recorded quotation did not match the extracted text and did not itself support the statement | quotation replaced; statement stands |
| C-003 | Miyasato et al., PRL 99, 086602 | full_text | valid after change | none: recorded quotation ("in the dirty limit with") supported nothing on its own | quotation replaced; statement stands |
| C-008 | Vu et al., Nat. Mater. 20, 1525 | full_text | valid after change | none | quotation replaced by the one giving the g values the review cites |
| C-017 | Gong et al., Small Methods 2400517 (paper's ref. 36) | none | could not open (not attempted in Phase 4 or here; no DOI given) | none | added as unverified; no finding rests on it |

Valid: C-001, C-004, C-005, C-006, C-007, C-009, C-010, C-011, C-012, C-013, C-014, C-015, C-016 (13 sources), and C-002, C-003, C-008 after the quotation change.

## 2. Numbers

Figures 3c, 3d,e, 4c and 5a were rendered at 600 dpi and read again.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03, I-4 | SdH area 2.8e-4 A^-2 | 2.81e-4 | 2πeF/ħ with F = 2.94 T | yes |
| A-03, I-4 | at least 58 T, about 20 times | 59 T, 20 times | ħ π (0.14/3.3)^2 / (2πe) | yes (the bound assumes no velocity above 3.3 eV A) |
| B-07, I-1 | n = 1.6: c = -200, rms 24 | -211, 22 | least squares on 9 points digitized again | yes, within reading error |
| B-07, I-1 | n = 1.92: -40, 9; n = 2: -5, 11 | -47, 9; -14, 12 | same; best exponent 1.90 | yes, within reading error |
| B-07 | curve meets σyy = 0 near -180 S/cm | about -190 | read from Fig. 3c | yes |
| B-09, B-10 | σxy about 35 and 140 S/cm at the dashed E_F | about 33 and 140 | read from Figs. 3d,e | yes |
| D-05 | σyy from 5.5e3 to 21e3 S/cm | 5.5e3 to 21e3 | log axis of Fig. 5a | yes |
| E-03, I-3 | Δ_T/kBT = 1.7, 1.3, 1.0 | 1.66, 1.28, 1.02 | Δ/(0.08617 meV/K × T) | yes |
| E-04, E-07 | 0.018, 0.025, 0.008 A^-1; mixing above about 0.6 T | 0.0181, 0.0250, 0.0078; 0.0030 at 0.6 T | sqrt(eB/ħ) | yes |
| E-06 | g = 88.4 | 88.39 | 0.11 eV / (5.788e-5 eV/T × 21.5 T) | yes |
| B-08 | 20.8° | 20.84° | atan(1.85/4.86) | yes |
| D-03, D-04 | WP2 separation 0.118; WP1 width about 0.003 A^-1 | 0.118; 0.0033 | read from Fig. 4c | yes |

## 3. Quotations

All 45 claim texts were matched against the paper's text with `build_claims.py`: 42 exact, D-01 matching as words only, B-02 and B-07 not found. The three were checked by hand and are verbatim; the misses come from mathematical symbols split onto separate lines. All source quotations in `citations.json` now match the extracted source text. Page numbers in the claim locations and the review's own page references were compared with the PDF pages: several were off by one (mostly the Methods, given as pp. 9-10 instead of 8-9, and parts of the Results) and were corrected.

## 4. Consistency

`claims.json` built from the registry and blocks did not differ between scrutiny, synthesis table and `claims.json` for any claim before corrections. It was rebuilt afterwards.

## 5. Defence pass

Severities were re-rated on the rubric's tests. None changed.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 (Major) | Calculation shows only Bi-p bands; the other band is pushed away by field (p. 3) | partly | none: the transport Fermi surface is still not shown | — |
| A-03 (Major) | ARPES and DFT agree on 0.14 eV; field moves E_F (p. 5) | yes | none: the oscillation frequency is not explained by either | — |
| A-04 (Major) | Landau degeneracy moves the chemical potential in the quantum limit | yes | none | — |
| B-03 (Major) | Fig. S5 shows the multi-band fits | yes (unread) | none | — |
| B-06, B-07 (Major) | Fig. S9 compares exponents | yes (unread; main-text points favour an exponent near 1.9) | none | — |
| B-09 (Critical) | The calculated 140 S/cm is to be compared with the 169 S/cm scattering-independent term only, and matches it; doping level is treated in Fig. S12; E_F moves with field | no: the review compared 140 with the total 1850 S/cm | answered with evidence: comparison rewritten; verdict and severity kept because the constant has the opposite sign and is undetermined, the step is then mostly an uncalculated hopping part, and no step is computed | — |
| B-10 (Major) | Same; Fig. S11 gives details | no | answered in part; confidence lowered High to Medium | — |
| D-04 (Major) | The ring is composed of opposite-chirality pairs (p. 6; refs. 19, 55) | yes | none | — |
| D-05 (Critical) | Anisotropy, onset after quantum limit, strip electrodes across the full width (Fig. 3a) against current jetting | contacts not addressed | answered with evidence in D-05 and I-2 | — |
| D-06 (Major) | Fig. S13 | yes (unread) | none | — |
| E-02, E-03 (Major) | Δ_T is quoted at B1 and comparable to kBT as expected | partly | answered: B1 is equal at 4.2 and 20 K while Δ_T rises | — |
| E-04 (Major) | The magnetic-length scale is standard (refs. 18-20) | yes | none | — |
| E-05, E-06 (Major) | g = 88.4 is similar to 77.5 in Bi-Sb (p. 9) | not in E-05 | answered with evidence in E-05 | — |
| E-08 (Critical) | Tunnelling across the zone boundary, with the ring still present (p. 7) | one sentence treated the persisting ring as a problem | sentence corrected; other grounds suffice | — |
| F-01 (Major) | Each mode has calculation and data | yes | none | — |
| F-02 (Major) | Intrinsic AHC agrees with the fitted constant | no | reason rewritten; verdict kept on the fitted node separation and the Fermi-level mismatch | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Calculated intrinsic AHC compared with the total measured AHC ("13 times"), ignoring the paper's decomposition | Comparison with ~169 S/cm stated, with why it does not establish the claim | 03_scrutiny/group_B.md, group_F.md, 05_methods.md, 06_synthesis.md | B-09, B-10, F-02 | no (B-10 confidence High to Medium) |
| 2 | Strip electrodes in Fig. 3a not weighed against current jetting | Added | group_D.md, 06_synthesis.md | D-05 | no |
| 3 | Persisting ring at 22 T offered against tunnelling; 77.5 comparison and equal B1 not addressed | Corrected and added | group_E.md, 06_synthesis.md | E-03, E-05, E-08 | no |
| 4 | Synthesis suggested the Methods composition labels were inconsistent | Reworded: they agree with each other, not with the crystal | 06_synthesis.md | A-01, A-05 | no |
| 5 | Weak or non-matching quotations for C-002, C-003, C-008; no note of Eq. (23) for C-001 | Replaced and noted | citations.json, ref_41.md, ref_42.md, ref_10.md | B-06, B-07, E-06 | no |
| 6 | Reference 36 mentioned without a citations entry | C-017 added as unverified | citations.json, 06_synthesis.md | A-03 | no |
| 7 | Page numbers off by one in several places | Corrected | 00, 01, 02, group_A to F, 05, ref_10.md | locations only | no |

Final sweep: no source was found to be misattributed, nonexistent or not to support its statement, so no use of such a source remains.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-017 (the paper's ref. 36), mentioned in A-03 as the origin of the n-type doping; no verdict or severity rests on it. The Onsager relation used in A-03 is textbook physics and was not opened; the A-03 and I-4 estimate rests on it together with the paper's own figures.
