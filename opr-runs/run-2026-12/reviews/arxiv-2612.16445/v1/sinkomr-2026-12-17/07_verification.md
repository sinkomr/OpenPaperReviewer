# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the paper, not the reasoning behind the review)
Web access: yes

## 1. Sources

No source was found to be misattributed, unsupported or nonexistent. Sources whose result is "could not open" or only partly opened:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Lee and Ramakrishnan, Rev. Mod. Phys. 57, 287 (1985) | abstract | could not open (the abstract does not carry the dephasing exponents the paper cites it for) | none | stays unverified; E-07 does not rest on it |
| C-011 | Ohtomo and Hwang, Nature 427, 423 (2004) | metadata | could not open (record and its erratum notice only) | none | stays unverified; D-11 does not rest on it (the paper quotes no LAO/STO value) |

Valid: C-001, C-002, C-003, C-004, C-005 (full text, re-opened in this phase from arXiv and read for the statements attached to them); C-006, C-007, C-008, C-009, C-012 (abstract via OpenAlex, re-opened in this phase; C-008 and C-012 are new to the confirmed list, see section 6). 10 sources valid, 2 unverified, 12 in all. All 12 records were also matched with `scripts/verify_citations.py` (12 matches; the only notice is the erratum on C-011).

Statements checked in the sources: the C-001 alpha_R range, the LSAT substrate, the absence of any 80 nm critical thickness, the degradation above about 25 nm, m = 2.8 m0, and the FWHM of 0.6 degrees or more (Fig. 1f read); the C-002 "comparable to or smaller than" sentence and its 1e-12 value; the C-003 GdScO3 control, the "chosen to be the 2DEG" sentence, the Fermi-surface-curvature alternative, the 40 000% MR and the "several thousand" mobility; the C-004 e^2/(pi h) = 1.2e-5 S normalisation, the 4 T limit and the alpha axis reaching about 5e-12 eV m; the C-005 "0.1 to 1 T" sentence.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-06, E-01, I-1 | e^2/(pi h) = 1.2e-5 S; 5.5e-4 S/um per sheet of 22.3 nm | 1.23e-5 S; 553 S/m = 5.5e-4 S/um | (1.602e-19)^2 / (pi x 6.626e-34); / 22.3e-9 m | yes |
| C-06, E-01 | fitted change ~9e5 times one sheet | 9.1e5 | 500 S/um / 5.5e-4 S/um (Fig. 5a axis: -5 x 10^2 S/um at 5 T, 2 K) | yes |
| C-06, E-01 | sheet conductance ~28 S; change ~40%; correction ~4e-7 | 27.9 S; 40%; 4.4e-7 | 22.3e-7 cm / 8e-8 ohm cm; 500 / 1250 S/um; 1.23e-5 / 27.9 | yes |
| E-01 | 3D WL scale ~350 S/m, ratio ~1e6 | 352 S/m; 1.4e6 | e^2/(2 pi^2 hbar) / 35 nm | yes (formula recalled, not opened; the review says so) |
| D-03, D-04 | n_theory 1.55e22 cm^-3 | 1.554e22 | 1/(4.007e-8 cm)^3 | yes |
| A-08 | strain -2.55% | -2.55% | (3.905 - 4.007)/4.007 | yes |
| A-12, D-03 | 10.7% x 1.55e22 = 1.7e21 | 1.66e21 | | yes |
| D-04 | rho(300 K) = 1.0e-4 ohm cm | 1.04e-4 | 1/(2.4e21 x 1.602e-19 x 25) | yes |
| D-06 | 2 K mobility 7.9e4 cm2/Vs | 7.9e4 | 1/(2.4e21 x 1.602e-19 x 3.3e-8) | yes |
| D-08 | sheet conductance 34 S | 34.5 S | 11.4e-7 cm / 3.3e-8 ohm cm | yes |
| D-08 | 2DEG 0.016 S (4.5e-4 of 34 S) | 0.0156 S | 1.602e-19 x 0.32e14 x 3050 | yes |
| D-08 | Hall angle ~20 at 9 T | 19.6 | 7.5 ohm / (3.3e-8 x 13.2 / 11.4e-7 ohm) | yes |
| D-08 | mu B = 2.75; shortfall factor 7 | 2.75; 7.3 | 0.305 m2/Vs x 9 T; 19.6 / 2.75 | yes |
| D-08 | STA channel ~0.009 S; STO channel at most ~0.1 S; sum ~0.1 S | 0.009 S; 0.08 S; 0.105 S | n = 2e21 cm^-3, t = 11.4 nm, mu = 25; n = 1e16 cm^-3 over 0.5 mm, mu = 1000 | yes |
| D-08 (alternative) | 0.5 mm substrate, n = 1e17 cm^-3, 2e4 cm2/Vs gives ~18 S | 16.0 S | 1e17 x 0.05 cm = 5e15 cm^-2; x 1.602e-19 x 2e4 | no: corrected to ~16 S (D-08 block and 05_methods Topic 3); the argument is unchanged |
| E-05 | l_phi 28.7 nm (0.2 T), 9.6 nm (1.8 T); l_so 4.0 nm (10 T) | 28.7; 9.6; 4.06 | sqrt(hbar/(4 e B)) | yes |
| E-08 | alpha_R 1.24e-12 eV m (m = 2.8 m0, 11 nm); 1.1e-12 to 3.4e-12 (12 to 4 nm); 3e-12 to 1e-11 (m0) | 1.24e-12; 1.1e-12 to 3.4e-12; 3.1e-12 to 9.6e-12 | hbar^2/(2 m l_so) | yes |
| E-07 | exponent 0.75-0.9 from the drawn lines; T^-0.5 would give a ratio 2.2 | 0.76-0.88; 2.24 | ln(3.4 to 4.1)/ln 5 (Fig. 5e re-read at 300 dpi); 5^0.5 | yes |
| C-02 | ratios 6.9, 6.6, 3.6 | 6.85, 6.6, 3.57 | 1220/178, 1220/185, 1220/342 (Fig. 4 re-read) | yes |
| B-01, B-02 | 4.6 orders at 2 K, 2.6 at 300 K; RRR 33 and 3.9e3 | 4.7, 2.6; 33, 3.9e3 | Fig. 3a re-read | yes |
| B-09 | text A is 12-38 times, B 2-140 times below Table S1; mean rho0 0.101 | 12-38; 2-140; 0.1010 | Table S1 against 5.54e-6 and 5.54e-8 | yes |
| B-10 | A T^2 0.18-0.33, B T^3 0.50-0.96 at 50 K; crossover 17-19 K | 0.18-0.33; 0.50-0.96; 17.0-19.1 | Table S1 | yes |

The review's Fig. 5(d), 3(a), 4, 6 and S4, S9 readings were re-read at 300 dpi and agree within the stated reading uncertainty. Fig. 5(d): this work is the third lowest of seven oxide entries.

## 3. Quotations

All 59 claim texts were matched with the paper's text by `scripts/build_claims.py --paper`: 58 exact, 1 (E-04) matched only with symbols ignored; compared by hand, E-04 differs from the paper only by a space before a comma (a subscript artefact), so it is verbatim. Every other quoted string in files 01 to 06 was matched mechanically against the paper's text and the opened sources, after ignoring spacing, hyphens and symbols; the unmatched ones were ellipsis-joined quotations and paraphrases marked as such, and were checked by hand against the passages. Source quotations in the 04 files and in `citations.json` were found in the sources. No claim text was mislocated.

## 4. Consistency

The verdict, severity and confidence of each of the 59 claims agree between its scrutiny block, the Appendix A table of the synthesis and `claims.json` (checked row by row by script: 0 differences). The headline table (section 9 of the synthesis) agrees with the blocks. Counts after this pass: 15 Supported, 23 Partially Supported, 15 Unsupported, 6 Contradicted, 0 Cannot Evaluate; 7 Critical, 6 Major, 28 Minor, 3 Cosmetic, 15 none (the three counts are unchanged from the blocks as received).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-06 (Critical) | The HLN form is "routinely adapted to 3D systems, with an enlarged effective alpha"; the sharp low-field cusp of Fig. 4 is the WAL signature | yes, in C-06 and I-1: the scale of the fitted change is 10^6 times e^2/(pi h) per sheet, and the 3D scale is also 10^6 below it | none | p. 8, alpha ~ 10^6 and Fig. 5(a) (-5 x 10^2 S/um at 5 T); the change equals the whole MR of Fig. 4(b), which the paper's own Eq. (2) assigns to a quantum correction |
| E-01 (Critical) | Same as C-06; the fit tracks the data at all temperatures | yes (E-01, E-02) | none | p. 8 and Fig. 5(a) |
| E-08 (Critical) | alpha_R follows from l_so by the standard relation | yes: mass, film and temperature are unstated and l_so comes from the invalid fit | none | p. 8 |
| E-09 (Critical) | Inversion symmetry is broken at the interface (Introduction, p. 2), so the Rashba origin is natural | yes: no test, and the nearest control (C-001, STA on insulating LSAT) gives the same alpha_R | none | Introduction p. 2 (expectation only), Fig. 5 |
| F-01 (Critical) | The WAL analysis yields the splitting through alpha_R | yes: no splitting is measured or stated, and the route fails on amplitude | none | Abstract, Sec. III.B (no splitting energy) |
| D-08 (Critical) | The fit is of R_xy only and the 2DEG need not carry the conductance; MR and Hall may come from different pieces | yes: the Hall angle bound applies to any set of Drude channels and fails by a factor of 7, beyond the factor of 2 the sample ambiguity allows | none | Figs. 3(c), 4(a), 6(a), (c) |
| E-10 (Critical) | The Introduction words it narrowly ("exceeds values reported in other metallic oxide thin films") and Fig. 5(d) puts the value above SrNbO3 and SrIrO3 | not fully before this phase (the review did not cite the Introduction wording) | answered with evidence: added to E-10 and to I-4; severity kept | Introduction p. 2 and Fig. 5(d): the margin over SrNbO3 is 1.2 against 1.0e-12 eV m with no uncertainty, C-001 gives 8.8e-13 to 1.7e-12 for STA on LSAT, and the value is not established (E-08); no narrower form stands |
| B-04 (Major) | The text says "correlates", and both Ta4+ and conductance do rise as pO2 falls | yes: a 1.35-fold change against ~4e4 in rho(2 K), no control | none; it needs a caveat and a control, the conclusion survives in a weakened form | Fig. 2(d), Fig. 3(a) |
| D-06 (Major) | Fixing parameters is needed for convergence | yes: the fixed mobility is 30 times below the paper's own 100 K value | none | Fig. S9(b), Fig. 3(a) |
| D-07 (Major) | The hole-like 2DEG follows ref. [28] | yes: [28] calls it a choice (C-003) | none; Partially Supported keeps the multi-channel result | p. 10 (s = +1 imposed) |
| D-11 (Major) | Mobilities of [14, 30, 31] are the comparison | yes: none concerns an LAO/STO mobility in the text quoted | none | p. 10 |
| F-02 (Major), F-03 (Major) | Hall angle and RRR show a high-mobility channel, and SOC is shown by WAL | yes: the review accepts the first (narrower form) and rejects the second | none | Figs. 3 to 6 |

Severity re-rated on the rubric's tests alone for every Critical and Major finding: none went down, none went up. No verdict changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "~18 S" for a 0.5 mm substrate at 1e17 cm^-3 and 2e4 cm2/Vs | ~16 S | 03_scrutiny/group_D.md, 05_methods.md | D-08 (alternatives only) | no |
| 2 | E-04 said the statement held only "up to ~30 K, not below 50 K for all films", although every measured temperature below 50 K (2 to 30 K) shows B_so above B_phi | wording corrected; B_so is below B_phi only at the 50 K point | 03_scrutiny/group_E.md | E-04 | no |
| 3 | E-10 and I-4 called a narrower form "consistent with the figure" without testing it against the paper's Introduction wording and the sources | narrower form tested and found not established; severity kept | 03_scrutiny/group_E.md, 06_synthesis.md | E-10 | no |
| 4 | C-008 ([45]) was recorded at metadata level only | abstract opened in this phase; access abstract, status confirmed; E-01 text and ref_45 updated | 04_references/ref_45.md, 03_scrutiny/group_E.md, 01_checklist_and_references.md, 06_synthesis.md | E-01 (wording only) | no |
| 5 | Vurgaftman et al. [60], named as a checklist source (P-30), had no citation entry | added as C-012 (abstract, confirmed) | 01_checklist_and_references.md, 06_synthesis.md, citations.json | none | no |
| 6 | Synthesis header, Appendix B and Appendix C still said "provisional", "to be set in Phase 7" and "Phase 7 not done" | set to the Phase 7 outcome | 06_synthesis.md | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was found in error), no remaining "18 S", and no remaining description of [45] as metadata only.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (Lee and Ramakrishnan; abstract only) is attached to no statement beyond "could not be used for the exponents" in E-07; C-011 (Ohtomo and Hwang; record only, with an erratum) is attached to no statement beyond "not opened" in D-11. No verdict, and no Critical severity, rests on either. Sources confirmed from the abstract alone (C-006, C-007, C-008, C-009, C-012) are marked as such in `citations.json`; the Critical findings rest on the paper itself and on C-001 to C-004, all read in full.
