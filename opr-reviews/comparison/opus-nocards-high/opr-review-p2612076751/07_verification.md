# Verification log

Done in a fresh context: no. The tool provided no sub-agent, so the whole method, this phase included, ran in one agent that had produced the earlier phases. To make up for part of that, the checks below were run mechanically where possible: scripts compared quotations with the paper, compared the verdict tables with the scrutiny files, and re-queried every citation record.
Web access: yes

Interruption: the run stopped after Phase 2 (the registry) had been written, because the usage limit was reached. When the coordinator sent a resume message, the brief and every saved file (run.json, prompt.md, 00-02) were re-read and the review continued from Phase 3 under the same isolation rules. Nothing written before the interruption was lost or redone. The context was also compacted once during Phase 3; the work after that relied on the saved files rather than on memory.

## 1. Sources

No source had the result "error" or "could not open". `verify_citations.py` on `citations.json` returned 14 matches (output saved in the work folder as verify_citations_review.txt). For four entries it reported that the record title was "not found in the reference text" (C-002, C-005, C-006, C-011). For C-002 and C-005 this is because the Crossref titles contain MathML; for C-006 and C-011 the reference text gives the title but in a different form. All four were compared by hand and agree.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Al-Sawai et al., PRB 82, 125208 [16] | abstract | valid for what the review uses it for (the abstract's content); the paper's LuPtSb statement could not be checked | none | keep; F-02 stays Cannot Evaluate; the deep-dive verdict is "Could not access" for the paper's use |

Valid: C-001 to C-014 (14 sources). Each quotation in `citations.json` was checked against the downloaded text (C-001 to C-007, C-009 to C-014 full text; C-008 the OpenAlex abstract).

Sources added in this phase (step 1, collect): C-013 (ref. [25], DyPtBi) and C-014 (ref. [26], DyPdBi). Both were downloaded during Phase 1 triage but had not yet been listed; they are now cited in C-03 and in Topic 4.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03 | mu_eff 9.7 muB, theta -12 K from the plotted line | 9.66 muB, -11.6 K | slope (24.74-4.98)/(277.2-46.5) = 0.08565; C = 11.68; sqrt(11.68/0.12505) = 9.66; theta = 46.5 - 4.98/0.08565 = -11.6 K | yes |
| A-03 | chi^-1(277 K) = 21.5 with the stated parameters | 21.49 | C = 0.12505 x 10.41^2 = 13.55; (277.2 + 14)/13.55 | yes |
| C-04 / group C | n = 1.5 x 10^18 cm^-3, mu = 670 at 120 K | 1.55 x 10^18, 667 | R_H = 3.55e-5 Ohm m / 8.8 T = 4.03e-6 m^3/C; n = 1/(e R_H); mu = R_H/rho = 4.03e-6/6.05e-5 m^2/Vs | yes |
| C-04 / group C | n = 1.3 x 10^18, mu = 1100 at 2 K | 1.30 x 10^18, 1100 | slope 4.8e-6 Ohm m/T; rho(2 K) = 4.35e-5 Ohm m | yes |
| B-09 | mu B about 4 at 9 T | 3.5-4.1 | mu = 0.39-0.46 m^2/Vs (3900-4600 cm^2/Vs) x 9 T | yes |
| B-07 | mu B = 0.2 at 0.4 T | 0.16-0.20 | 0.40-0.50 m^2/Vs x 0.4 T | yes |
| D-03 | mu0 M about 0.6 T | 0.61 T | 4 f.u./(6.5 Å)^3 = 1.457e28 m^-3; M = 3.6 x 9.274e-24 x 1.457e28 = 4.86e5 A/m; x 4 pi e-7 | yes (the lattice parameter is assumed, as stated) |
| group E table | eps_inf = 27.5 | 27.5 (5 K), 27.5 (295 K) | (180.5/34.4)^2 = 27.53; (150.5/28.7)^2 = 27.50 | yes |
| E-03 | 231 and 277 cm^-1 | 231.5, 277.5 | 28.7 and 34.4 meV x 8.0655 | yes |
| group E | Eq. 3 gives 0.135 x 10^3 S/cm at 5 K | 0.135 | omega_p = 0.1805 eV x 1.519e15 = 2.742e14 s^-1; gamma = 2 pi c x 26200 m^-1 = 4.94e13 s^-1; eps0 omega_p^2/gamma = 1.35e4 S/m | yes |
| group E | Eq. 3 gives 0.158 at 295 K | 0.158 | omega_p = 2.286e14; gamma = 2.92e13 s^-1 | yes |
| E-06 | omega_p ratio about 5 | 4.84 | 180.5 meV = 1456 cm^-1; /300 | yes |
| E-06 | screened ratio 8-9 | 7.7-9.2 | 277/(300/sqrt(70)) = 7.7; 277/(300/sqrt(100)) = 9.2 | yes, "about 8-9" covers it |
| E-08 | Drude weight ratio about 23 | 23.4 | 4.84^2 | yes |
| E-05 | transport +85%, optics +27% (35 to 295 K) | +85%, +27% | 0.22/0.119; 0.162/0.128 | yes |
| E-04 | agreement within about 10% below 50 K | 5-11% | 5 K 0.133/0.149; 20 K 0.131/0.125; 35 K 0.128/0.119; 50 K 0.129/0.123 | yes |
| E-09 | Dirac T_F about 200-1000 K | 200-1000 K | k_F = (6 pi^2 n/4)^(1/3) = 2.68e8 m^-1 for n = 1.3e24 m^-3; E_F = hbar v k_F = 18-88 meV for v = 1-5 x 10^5 m/s | yes |
| E-10 | 18000 cm^-1 = 2.23 eV; peak 19500 cm^-1 = 2.4 eV | 2.232, 2.418 eV | / 8065.5 | yes |
| C-05 | sigma_xx(0) 1530 against 230 S/cm (factor 6.7) | factor 6.65 | from the SI S3 three-band values (recomputed in group C); 1/4.35 mOhm cm = 230 S/cm | yes |
| F-03 | ninefold gap change | 9.3 | 0.25 eV/27 meV | yes |

## 3. Quotations

All 57 claim texts in `claims.json` were compared with the paper's text by a script after normalizing whitespace and ligatures. 51 matched directly. The 6 that did not (A-04, B-01, B-08, C-06, E-01, E-02) were checked by hand: in each case the text extraction breaks the sentence with a figure caption, a page number or a lost en dash ("4–50 K" extracted as "450 K"), and the quoted text is verbatim in the PDF. E-09 was shortened with ellipses to stay within the 60-word limit; the parts kept are verbatim. The quotations from the paper in the scrutiny blocks were checked against their locations for the Critical and Major findings (D-05, D-08, B-09, C-03, C-07, F-06, F-08, G-01, G-02, G-03).

## 4. Consistency

The verdict, severity and confidence of all 57 claims were compared by a script across the scrutiny blocks, `claims.json` and Appendix A of the synthesis. There were no differences. Counts: 26 Supported, 18 Partially Supported, 6 Unsupported, 6 Contradicted, 1 Cannot Evaluate. Every headline claim's severity follows the rubric: D-05 is Contradicted and Critical; C-03, D-08, F-06, G-01 and G-03 are Partially Supported and Major.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| D-05 (Critical) | With free phases, C2 can flip sign through a 90-degree phase jump, so "both change sign" may describe the fitted amplitudes before a phase convention was fixed; or the C2 axis in Fig. S4(c) may be offset. | yes, in D-05: no phases are reported; the raw rho(theta) curves (Fig. S4(a)) and the map (Fig. 3(n)) keep their 90/270-degree maxima at all fields, and Sec. IV itself mentions only the four-fold sign reversal. The C2 axis tick labels run from -0.08 to -0.15, so an offset would have to be a labelling error. | none; the abstract statement remains contradicted by the paper's figures |
| D-08, G-01, G-02, B-09 (Major) | The paper only "suggests" a modification; and the band calculations show strong sensitivity to the magnetization, which makes an electronic origin plausible. | yes: "suggests" is the wording judged; the review grants the change at 4 T (D-07 Supported) and rates D-08 Partially Supported, not Unsupported. G-02 is stronger ("likely the reconstruction of Fermi surface", "independent") and is the one judged Unsupported. | none |
| D-03, F-08 (symmetry) | The text's geometry may be wrong and the caption's right, in which case B passes through I and a two-fold term is allowed. | yes, added to D-03 in this phase: in that case the two-fold term is the ordinary TMR-LMR difference, which is no more evidence of an electronic-structure change. F-08 still stands, because no transport is calculated in either geometry. | D-03 text extended; no verdict change |
| C-03, C-07 (Major) | The anomalous Hall term may be small in DyPtSb; the fits reproduce sigma_xy well. | yes: C-03 grants the two-carrier reading (Partially Supported); the point is that neither the anomalous term nor sigma_xx(0) was checked, and that sigma_xx(0) from the fits is off by factors of 2-7, which is not a matter of the AHE. | none |
| F-06, G-03 (Major) | MBJ is known to give better half-Heusler gaps than GGA, so choosing MBJ is standard. | yes: F-06 grants the MBJ result as a calculation; the gap is still lattice-parameter dependent ninefold per 1%, and the value used is not given. The cited [C-007] uses experimental lattice constants. | none |
| F-08 (Major) | The paper says only that the band anisotropy "can account for" the transport anisotropy, a possibility. | in part: the review agrees that it is offered as a possibility, but no calculation or symmetry argument supports it, and for the two-fold term the symmetry argues against it. | none; Unsupported stands, since nothing is shown |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The D-03 demagnetization estimate used a TMR slope of "about -12% per tesla at 4 K and 2-3 T", which was not checked; Fig. 2(b) shows a steep fall near 2 T but a plateau above 3 T. | Rewrote the alternatives: demagnetization matters near 2 T but not on the plateau, where C2 stays about constant, so it cannot be the whole story. Added tilt of the rotation plane (LMR and TMR differ strongly at 4 K) and the caption-geometry possibility. | 03_scrutiny/group_D.md | D-03 | no |
| 2 | Sources C-013 and C-014 had been opened in Phase 1 but were missing from the citations table. | Added both; cited them in C-03 and Topic 4. | citations.json; 03_scrutiny/group_C.md; 05_methods.md; 06_synthesis.md | C-03 | no |
| 3 | C-008 had no quotation, so it could not be confirmed. | Re-fetched the abstract from OpenAlex and quoted it; marked confirmed at abstract level for the content the review cites; the paper's LuPtSb statement is still unchecked. | 04_references/ref_16.md; citations.json | F-02 | no |
| 4 | The claim blocks for A-03 (393 words) and B-07 (355 words) exceeded the 350-word limit. | Shortened the wording without changing the content. A-03 also referred to "the same group", which describes the authors; changed to "the paper's ref. [31]". | 03_scrutiny/group_A.md; group_B.md | A-03, B-07 | no |
| 5 | run.json gave citation_verification as "partial" (a placeholder set in Phase 0). | Set it to "all", which is what citations.json implies. | run.json | none | no |

Final sweep: no source was marked as an error, so no source needed to be removed from any phase file.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. One source (C-008) was confirmed from its abstract only; the paper's claim F-02 that relies on it is Cannot Evaluate.
