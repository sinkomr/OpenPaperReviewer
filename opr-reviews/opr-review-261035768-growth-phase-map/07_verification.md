# Verification log

Done in a fresh context: no. This session had no sub-agent tool, so the whole method, Phase 7 included, was run by a single agent that had seen the reasoning behind the review (SKILL.md allows a single-agent run). To make up for this in part, the checks below were done mechanically where possible: scripted quotation matching against the paper text, scripted consistency checks between the scrutiny files, the synthesis and `claims.json`, and `verify_citations.py` on `citations.json`.
Web access: yes
Run: started fresh (the output folder did not exist at the start). During Phase 7 the coordinating session reported that the run had been interrupted by a usage limit, at the point of the F-08/F-12 registry split, and asked for the run to continue from saved files. On checking, the saved files were complete. The split was present in `02_claims_registry.md` (57 entries, F-12 at its own heading) and in `03_scrutiny/group_F.md`, and all phase files 00–07 and `claims.json` (57 claims) were present and consistent. Work continued from the saved files with nothing redone: run.json was finalized and the validator was run.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Colin et al., Acta Mater. 126, 481 (2017) | metadata | could not open | — | Kept as unverified. It is cited only as the paper's own support for the "not a necessary cause" limitation in B-07, and no verdict rests on it. |

Valid: C-001, C-002, C-003, C-004, C-006, C-007 (6 sources). Every record was re-checked with `verify_citations.py` (7 of 7 match; no notices). Each supporting quotation was re-read in the opened text: the abstract for C-001, C-004, C-006 and C-007, and the arXiv full text for C-002 and C-003. C-001 confirms Eₐ = 1.10 eV. The D₀ value quoted by the paper is not in the abstract, and the review marks it unverified (G-06 Medium confidence; ref_47.md).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-04 | flux ratios 4.8e-6 … 19.3 | 4.76e-6, 2.16e-4, 3.46e-3, 0.0190, 0.0866, 19.3 | 2 × 3.58e20 × P / 8.27e15 | yes |
| A-04 | ΦTa 8.26e15 | 8.26e15 | 16.65 × 6.022e23 / 180.95 × 1.49e-7 | yes |
| A-03 | Ar check 3200× below working | 3200 | 3.2e-2 / 1e-5 | yes |
| A-03 | 1 ppm → 3.2e-8 Torr; 0.1 ppm → 3.2e-9 Torr | same | 3.2e-2 × 1e-6; × 1e-7 | yes |
| B-01 | 2θ(110) 38.4°, (220) 82.4°, (222) 107.4°, β(002) 33.8°, β(004) 71.0° | same | 2 asin(1.5406 / 2d), d = a/√(h²+k²+l²), c/l | yes |
| C-01 | 1/μ = 3.73 µm | 3.73 µm | 1 / (161 × 16.65) | yes |
| C-01 | G ≈ 0.17 to 0.065 | 0.169 (β002), 0.064 (α222) | 1 − exp(−2 × 0.027 / sinθ) | yes |
| C-02 | Cα220/Cα110 mean ≈ 0.7, spread ≈ ±0.4 | 0.68, SD 0.43 | 11 ratios read from Fig. 4 | yes |
| D-02 | 300 °C trace dose weights 0.04 / 0.72 / 0.24 | 0.042 / 0.723 / 0.235 | P110 = (8+2)/2, P111 = 86, Pβ = (37+19)/2 | yes |
| D-03 | 900 °C trace dose α(111) ≈ 0.47; ratio 0.89 | 0.472; 0.893 | 46 / ((72+31)/2) | yes |
| D-03 | doubled ratio → 64%; 3.5e-3 doubled → 80% | 64.0%; 79.9% | 2 × 0.893 = 1.79 → 1.79/2.79; 2 × 74.5/37.5 = 3.97 → 3.97/4.97 | yes |
| D-04 | 300 °C β weights ≈ 0.24 and ≈ 0.17 | 0.235; 0.174 | (37+19)/2 over 119; (29+16)/2 over 129.5 | yes |
| D-06 | 700 °C c ≈ 0.59, ln ≈ +0.36 | 0.589; 0.359 | Pβ = (66+25)/2 = 45.5, Pα = (50+13.5)/2 = 31.75 | yes |
| D-06 | 500 °C c ≈ 0.78, ln ≈ 1.3 | 0.784; 1.29 | Pβ = (2+118)/2 = 60, Pα = 33/2 = 16.5 | yes |
| D-07 | β volume share ≈ 0.24–0.37 | 0.24 (text) – 0.38 (Fig. 4) | (Pβ/Pα) × 2/12 = 0.32 or 0.61; share = r/(1+r) | yes (upper end 0.38, stated as ≈ 0.37) |
| E-01 | ΔE = 1.066 eV, ±0.16 | 1.066; 0.160 | 3.29 / (15.012 − 11.927); 0.35√2 / 3.086 | yes |
| E-01 | Fig. 4-based ΔE ≈ 0.3 eV | 0.30 | (1.29 − 0.36) / 3.086 | yes |
| E-02 | extrapolated 6.27, −4.81 | 6.27; −4.81 | 0.66 + 1.066 × (20.252 − 15.012); −2.63 − 1.066 × (11.927 − 9.893) | yes |
| E-03 | |ΔE| ≲ 0.05 ± 0.06 eV | 0.052; 0.059 | ln(200/130) / (20.25 − 11.93); 0.49 / 8.33 | yes |
| E-03 | Fig. 4 ratio at 300 °C ≈ 17, about 4× below 500–700 °C | 17.2; 4.4 | 86 / 5; 75 / 17 | yes |
| F-02 | βG ≈ 0.51 rad ≈ 29° | 0.514 rad = 29.5° | 4 × tan(54.1°) × 0.093 | yes |
| F-12 | axis ratios 1.36 and 1.64 | 1.364; 1.643 | 30/22; 23/14 | yes |
| G-01 | Zener 1.56; M(100) 232; M(111) 315 GPa | 1.558; 232.2; 314.5 | as in block | yes |
| G-02 | 0.468 nm; 1.7% | 0.4681; 1.66% | √2 × 0.331; (0.4759 − 0.4681)/0.4759 | yes |
| G-03 | 1.2e14 O/cm², 0.093 ML, 0.75 L, 5.4e14, 4.5× | 1.20e14; 0.093; 0.75; 5.37e14; 4.48 | 2 × 8.95e11 × 67; / 1.29e15; 2.5e-9 × 300 × 1e6; 2 × 3.58e20 × 7.5e-7 | yes |
| G-06 | 5.4 nm, 96 nm, 0.52 µm, 1.6 µm | 5.4 nm; 96 nm; 0.52 µm; 1.60 µm | √(2.03e-5 × exp(−1.10/kT) × 67) | yes |
| F-11 | ≈ 1.2σ | 1.24; 1.14 | (48−22)/√(20²+6²); (39−14)/√(20²+9²) | yes |

## 3. Quotations

All 57 claim texts in `claims.json` were matched by script against the extracted paper text, with ellipses splitting the fragments. 56 matched exactly. H-03 matched except for a line-break hyphen ("phase- and", printed as "phaseand" in the extraction), which was confirmed against the rendered page. Other quotations from the paper used in the scrutiny and reference files were spot-checked by exact search: "These possibilities cannot be distinguished…", "The location and chemical state…", "consistent with, but does not establish", "Excluding trace contributions…", "where c ≤ 0.9", "available upon request", "identify growth conditions for reproducible Ta films", "dominated at 500 °C", "a = 1.00211 nm" and "These two points give…". All were found. One quotation in ref_33.md ("does not directly establish") was not verbatim; it was corrected (Section 6, item 1).

## 4. Consistency

The synthesis Appendix A was checked by script against `claims.json`, which was generated from the scrutiny verdict blocks. All 57 rows agree on tier, verdict, severity and confidence. The headline flags (D-01 to D-05, E-01, F-05, G-05, H-03, H-04) agree between the registry, `claims.json` and synthesis Section 9. No Supported claim has a blocked-by entry. Every Contradicted verdict has a paper-location basis, or (H-01) confirmed sources C-002 (full text), C-006 and C-003.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| C-02, D-02, D-03, D-04, D-06 (Fig. 4 vs text) | "Fig. 4 shows an intermediate or uncorrected set of coefficients; the text values come from the final analysis." | Yes. III.B states that Fig. 4 presents the Eq. (1) coefficients. At 700 °C the raw scan (Fig. 2(c)) agrees with Fig. 4, not with c = 0.07. An absorption-correction difference would not remove the scatter in C-02 or the ×20 at 700 °C. The review says the conflict could reflect a figure error and keeps Medium confidence. | none |
| C-02, D-* (bar-reading accuracy) | "The reviewer misread the bars." | Yes. The segments are distinct colour blocks on a 0–153 axis, read to about ±2 units, and the discrepancies (0.07 vs 0.59; 0.98 vs 0.72) are far larger than the reading error. | none |
| D-03, D-09 (factor of 2) | "Our ratio uses a different but legitimate normalization." | Yes. The review identifies the factor of 2 and states that the qualitative drop at 900 °C holds on either reading. It keeps Partially Supported because the stated definition gives ≈ 47%. | none |
| E-01 | "We called it an apparent energy from two points bracketed by bounds." | Yes. The verdict rests on the input conflict (D-06) and on the missing temperature-calibration uncertainty, not on the label. | none |
| G-05, G-08 | "We only said 'consistent with'." | Yes for G-05: the comparison needs ΔE itself. For G-08 the Conclusions say "supports", stronger than the Discussion. | none |
| F-05 | "The abstract refers to the clear contrast in the 300 °C, 0.087 film." | Yes. The strongest reading grants exactly that film. The general statement rests on one unreplicated film with a misreported strain. | none |
| H-03 | "Windows are meant for this system." | Yes. The strongest reading grants windows in this chamber. "Reproducible" is untested, and transfer depends on an unmeasured O₂ supply during growth. | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | ref_33.md quoted the paper as "does not directly establish" (not verbatim; location given as p. 4) | Replaced with the verbatim "Neither observation directly establishes how oxygen affects phase selection" and the location I, p. 3 | 04_references/ref_33.md | none | no |
| 2 | Phase 1 counted 12 broken cross-references | Corrected to 16 (exact count in the extracted text) | 01_checklist_and_references.md | none | no |
| 3 | Group A summary line initially miscounted the verdicts | Corrected to 5/2/1 | 03_scrutiny/group_A.md | none | no |
| 5 | E-01 and G-05 were given severity Major, on the grounds that "a narrower form stands". On re-examination (prompted by the validator, but decided on the merits), the narrower statement cited, that β decreases with temperature, is a separate claim (D-05/D-06), not a weaker form of a quantitative energy value or of its comparison with oxygen diffusion. Neither headline stands in any narrower form. | Severity changed Major → Critical for E-01 and G-05. Synthesis gains a Critical section (K1), with Sections 8 and Appendix A updated. Both rest on checkable paper locations (III.E, Fig. 8, Fig. 4(b,c), Fig. 2(c), II.A), not on unverified sources. | 03_scrutiny/group_E.md, 03_scrutiny/group_G.md, 06_synthesis.md, claims.json | E-01, G-05 | severity only; verdicts unchanged (Unsupported) |
| 4 | F-08 bundled "larger, more uniform" with "more elongated" (one holds, one does not) | Split into F-08 and F-12 in the registry and in group_F | 02_claims_registry.md, 03_scrutiny/group_F.md | F-08, F-12 | new claim F-12 (Contradicted) |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was marked as an error). C-005 is used only as "unverified" and carries no verdict.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (Colin et al. 2017; metadata only). It rests behind the paper's own caveat in B-07 that β-Ta can nucleate without oxygen; B-07's verdict does not depend on it. In addition, the D₀ value attributed to C-001 is not in the abstract that was read and stays unverified (G-06).
