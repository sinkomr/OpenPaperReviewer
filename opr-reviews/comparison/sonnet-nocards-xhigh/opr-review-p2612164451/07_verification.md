# Verification log

Done in a fresh context: no (single agent, no sub-agent tool available). The checks below were made by the agent that wrote the phase files, which tends to see what it expects; where it was cheap to do so, checks were made by program against the paper's text and the source files instead of by reading.

Web access: yes

## 1. Sources

List of sources whose result is error or could not open. Seventeen outside sources are in `citations.json`.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-015 | [45] Hikami, Larkin, Nagaoka, Prog. Theor. Phys. 63, 707 (1980) | metadata | could not open (publisher host refused by the agent's proxy; no free full text found) | not applicable | kept as unverified; no verdict rests on it; the validity regime of the fit is taken from C-005, C-006 and C-008, which were opened |
| C-016 | [58] Lee and Ramakrishnan, Rev. Mod. Phys. 57, 287 (1985) | metadata | could not open | not applicable | kept as unverified; E-09 states that it was not opened and stays Partially Supported, Minor, Low confidence |
| C-017 | [31] Ohtomo and Hwang, Nature 427, 423 (2004) | metadata | could not open | not applicable | kept as unverified; D-12 rests on C-001, C-002 and C-012 and says [31] was not opened |

Opened at abstract level only (status confirmed, access abstract; the publisher hosts were not reachable): C-009 ([63]), C-010 ([43]), C-011 ([29]), C-014 ([65]). Their statements in the review are limited to what the abstracts say, and their quotations are the abstracts' own words with the LaTeX markup rendered as plain text. The correction record for [61] (doi:10.1063/5.0329983, 2026-06-25) was seen in Crossref and not read; the quotation from C-004 is from the arXiv preprint.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-014 (14 sources).

## 2. Numbers

Inputs read from figures are marked "read"; they are approximate to a few per cent. Constants: e = 1.602e-19 C, h = 6.626e-34 J s, hbar = h/2pi, m0 = 9.109e-31 kg.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-07, 3.1.1: 2 K sheet conductance, 11.4 nm | about 35.6 S | 35.6 S | rho(2 K) 3.2e-8 ohm cm (read, Fig. 3) / t 11.4e-7 cm = Rs 0.0281 ohm; 1/Rs | yes |
| D-07, 3.1.1: 9 T magnetoresistance | 1230 % | Rxx(9 T) = 0.374 ohm | Rs times (1 + 12.3) = 0.0281 times 13.3 | yes (read, Fig. 4a) |
| D-07, 3.1.1: Hall angle and the mobility it needs | about 20; at least 2.2e4 cm2/Vs | tan(theta) = 20.1; mu = 22,300 cm2/Vs | Rxy(9 T) 7.5 ohm (read, Fig. 6a) / 0.374 ohm = 20.1; mu = tan(theta) / B = 20.1 / 9 T = 2.23 T^-1 = 2.23e4 cm2/Vs. For any mix of carriers in a classical isotropic model, |sigma_xy / sigma_xx| cannot exceed mu_max B, because each term of the numerator is bounded by mu_max B times the matching term of the denominator | yes |
| D-07, 3.1.1: conductance of the fitted channels | 0.025-0.040 S in total; 900-1400 times below 35.6 S | 0.0248, 0.0396 and 0.0361 S; ratios 1438, 900, 987 | G = e (n_2DEG mu_2DEG + n_STA t mu_STA); n_2DEG, mu_2DEG = (3.2e13 cm-2, 3050), (1.0e14, 1900), (1.02e14, 1650) (read, Fig. 6c,d); STA: 2e21 cm-3 times 11.4e-7 cm times 25 cm2/Vs gives 9.1e-3 S | yes; the fraction of 35.6 S is 0.07-0.11 %, written "about 0.1 %" in the summary |
| D-07: STA mobility held fixed | about 25 cm2/Vs | 24.8 cm2/Vs | 1 / (e n rho(300 K)) with n 2.4e21 cm-3, rho(300 K) 1.05e-4 ohm cm | yes |
| D-04, 3.2: Hall n times t | 2.3-2.7e15 cm-2 for 11.4 and 32.5 nm | 2.28-2.74e15 (11.4 nm, n 2.0-2.4e21) and 2.28e15 (32.5 nm, n 0.7e21) | n times thickness | yes |
| D-04: 300 K sheet conductance, 11.4 nm | 1.1e-2 S | 1.09e-2 S | 11.4e-7 cm / 1.05e-4 ohm cm | yes |
| D-03: n against the 5d1 limit | n_theory 1.55e22; 13 % and 4.5 % | n_theory 1.554e22 cm-3; 0.129 and 0.045; 10.7 % Ta4+ is 1.66e21 | 1 / (4.007e-8 cm)^3; 2e21 / n_theory; 0.7e21 / n_theory; 0.107 n_theory | yes |
| D-08 (sheet density against [64]) | 1e14 cm-2 is 0.15 electrons per a2; [64] gives about 0.35 per a2, about 2e14 cm-2 | 0.152 per a2; 2.3e14 cm-2 | 1e14 cm-2 times (3.905e-8 cm)^2 = 0.152; 0.35 / (3.905e-8 cm)^2 = 2.3e14 cm-2 | yes |
| E-01, 3.1.2: amplitude | 5e2 S/um at 5 T gives 11.2 S, about 9e5 e2/(pi h) | 11.15 S; 9.04e5 | 5e8 S/m times 22.3e-9 m = 11.15 S; e2/(pi h) = 1.233e-5 S | yes |
| E-01: fraction of the conductance | 45 % of 24.8 S | 0.45 | sigma_0 = 1/(9e-8 ohm cm / 22.3e-7 cm) = 24.8 S (read, Fig. 5a and 3); 11.15 / 24.8 | yes |
| E-02: the effective prefactor | about 1e6 | 1.67e6 | 11.15 S / g0 divided by the HLN bracket at 5 T for B_phi 0.15 T and B_so 1.3 T, which is 0.542 | yes (the paper quotes about 1e6) |
| E-01, defence pass: size of a 3D quantum correction | 1e6 times too large | 1.4e6 | e2/(pi h) / l_phi (35 nm) = 352 S/m; 5e8 S/m / 352 S/m = 1.4e6 | yes |
| E-01, 3.1.2: transport field | a few mT for l_e of 0.3-0.5 um | l_e 285-495 nm; B_tr 1.3-4.1 mT | l_e = hbar k_F mu / e with k_F = sqrt(2 pi n_2DEG); B_tr = hbar / (2 e l_e^2); (n, mu) as in the sum-rule row | yes |
| E-07, E-10: lengths from fields | 35 nm at 10 K; 10 nm at 50 K; 11.3 nm for 1.3 T; 4 nm | 35.0 nm for 0.134 T; 10.0 nm for 1.65 T; 11.3 nm for 1.3 T; 4.1 nm for 10 T | l = sqrt(hbar / (4 e B)) | yes |
| E-10, 3.1.3: Rashba parameter | 1.2e-12 needs m = 2.8 m0 and 11.3 nm; 4-12 nm gives 3.4e-12 to 1.1e-12 | 1.204e-12 (11.3 nm); 3.40e-12 (4 nm); 1.13e-12 (12 nm); m = m0 needs 31.7 nm | alpha_R = hbar^2 / (2 m l_so) in eV m | yes |
| B-09: text against Table S1 | A 13-38 times smaller; 200 K sum 0.66 uohm cm | 12.8-38.1; 0.665 uohm cm | 0.71e-4 / 5.54e-6 to 2.11e-4 / 5.54e-6; 5.54e-6 times 200^2 plus 5.54e-8 times 200^3 | yes |
| B-10: A/B crossover | 17-19 K for three films; 800-1500 K for the others | 17.7, 19.1, 17.0 K; 1036, 786, 1507 K (8.3, 44.6, 56.8 nm) | A / B from Table S1 | yes |
| B-02: RRR ratio | 126-fold | 125.7 (2.10 decades) | 3897 / 31 | yes |
| B-13: change of rho(2 K) | 4.7 decades | 4.69 | log10(3.3e-3 / 6.7e-8) (read, Fig. 3a) | yes |
| C-02: MR ratios | 3.6 to 6.9 | 6.95, 6.65, 3.62 | 1230 / 177, 1230 / 185, 1230 / 340 (read, Fig. 4a) | yes |
| A-04, A-02: strain | -2.55 % | -2.55 % | (3.905 - 4.007) / 4.007 | yes |
| A-05: Scherrer size | about 2.9 nm | 2.86 nm | 0.9 times 1.5406 A / (3 deg in rad times cos 22.25 deg); (002) peak width 3 deg (read, Fig. 1a) | yes |

## 3. Quotations

All 58 claim texts were compared by program with the text of the arXiv PDF (white space, hyphenation and ligature differences ignored). All 58 were found verbatim. Eight claim texts run across a figure, a page break or a subscript that the PDF text extraction interleaves with the passage, so they were compared in segments; two (B-08, D-04) use "…" for a stretch of the original sentence that was left out inside the quotation. The page number in each claim's location was compared by program with the page of the PDF on which the text is found: 53 of the 58 match or carry no page number; the other five (C-01, D-08, E-01, E-11, F-02) quote the Abstract on page 1 and list the Abstract first among several locations. None was mislocated.

The 14 supporting quotations in `citations.json` were compared with the local text of each source by program (ligatures and white space normalised); all were found verbatim and none exceeds 40 words. The four abstract-level quotations are the abstract text with LaTeX markup rendered as plain text, which is stated in each note. One quotation from [57] failed this test when first drafted (it paraphrased a sentence); it was replaced (correction 4).

## 4. Consistency

The verdict, severity, confidence and tier of every claim were compared by program between `claims.json`, the scrutiny block of the claim, and the Appendix A table of the synthesis. 58 of 58 agree. The registry and scrutiny files and `claims.json` are generated from the same data file, so differences could only arise from later hand edits; none were made. Counts: 9 Supported, 27 Partially Supported, 14 Unsupported, 8 Contradicted, 0 Cannot Evaluate; seven headline claims (C-01 Supported; D-08, E-01, E-11, F-01, F-03 Unsupported with severity Critical; F-02 Contradicted with severity Critical). The validator rules on headline severity (Critical or Major) were met on the merits, not by changing any verdict.

## 5. Defence pass

For each Critical or Major finding, the strongest reply from the paper itself, and whether the review answers it. No verdict was lowered.

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| D-07 (fixed STA mobility; sum rule; Hall angle) | The constraints follow [28, 61] to make the fit unique, the 300 K values are the best available, and the fit reproduces Rxy(B) with high accuracy (Fig. 6a). | yes, in 3.1.1 and Topic 5: [28] fixes STA from a separate insulating-substrate film, not from the same film at 300 K; Fig. S9(b) shows the STA mobility changes about thirty-fold by 100 K; the Hall angle bound holds for any set of carriers; a good fit of Rxy alone does not test the other constraints | none; answered with evidence |
| D-08 (hole-like 2DEG, 3000 cm2/Vs) | Nonlinear, superlinear Rxy(B) is the standard sign of electron and hole carriers; an interface channel is expected from band alignment [28]. | yes, in 3.1.1: D-05 and D-06 grant the nonlinearity and the classical reading, but one curve cannot fix four parameters [C-004], and reduced STO is an alternative source [C-009] | none |
| D-11 (mobility number) | The same method gives 3700 cm2/Vs in [28]. | yes, in D-13: the agreement is not independent because it is the same constrained method, which [28] itself calls semi-qualitative [C-001] | none |
| D-06 ("clear evidence") | Concave Hall curves are read as electron-plus-hole conduction in the literature [14]. | yes: verdict is Partially Supported, not Unsupported, because the classical reading is conceded | none |
| D-04 (high-temperature Hall) | At 300 K the density is high (2e21 cm-3) and the mobility low, so STA dominates. | yes: the review grants film-dominated conduction as plausible and objects only to the identical sheet density for 11.4 and 32.5 nm, a threefold difference that is larger than the read-off error | none |
| E-01 (WAL not established) | The HLN form is routinely extended to 3D with an enlarged alpha, produced by many parallel channels; the fits are good. | yes, in 3.1.2: the amplitude is 45 % of the conductance, which no quantum correction can reach; a 3D estimate with l_phi = 35 nm is 1.4e6 times smaller than the fit amplitude (section 2); 1e6 channels is not physical; l_phi above the thickness is the 2D regime | none; answered with evidence |
| E-02 (alpha contradicts statement) | alpha is quoted as an effective prefactor, and "alpha = -1" is the textbook value for one channel. | yes: the review compares the paper's own two statements and the opened sources; the rating of E-02 is Medium confidence | none |
| E-10 (m not stated; l_so range) | m = 2.8 m0 as for SrNbO3 in [30, 59]. | yes, in 3.1.3: the review shows that m = 2.8 m0 and l_so = 11.3 nm reproduce the number, and that the l_so range gives 3.4e-12 to 1.1e-12 | none |
| E-11 (Rashba parameter established) | The value agrees with [30] (8.8e-13 to 1.7e-12) and the cusp and B_so are the usual signatures. | yes: the value is within the range of [C-002] (said in the references section) but the underlying fit is not valid and no direct probe is shown | none |
| F-01 (observation) | "Observation" refers to the transport signatures commonly taken as evidence. | yes: the review states that neither a splitting nor an interface mobility is measured; both are fit outputs | none |
| F-02 (ranking) | Fig. 5(d) mixes semiconductors, metals and oxides, and the claim is about thin-film oxide interfaces in general. | yes: the claim cites oxide interfaces, and four oxide interfaces in the figure lie above STA; the narrower statement about metallic oxide films is rated separately (F-04) | none |
| F-03 (platform) | It is a statement of significance, not a measurement. | yes: it rests on F-01 and F-02; no device or spin-charge data are shown | none |
| B-03 (RRR as defect metric) | RRR is a standard quality metric and [28] reports it. | yes, in Topic 2: [28] states the single-slab interpretation is not valid because STA on GdScO3 has a low RRR [C-001] | none |
| B-07 (parallel channels) | The paper states that parallel channels exist and calls the resistivity "nominal". | yes: the verdict is Partially Supported for that reason; the missing piece is a measurement that separates them | none |

## 6. Corrections made

These were corrections made while checking, before the files were final; none changed a verdict.

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Abstract in the extraction ended with "spintronic" instead of the paper's "spin-orbitronic" | restored from the paper | 00_extraction.md | none | no |
| 2 | Stray text "[66-n/a]" in the reference triage | removed | 01_checklist_and_references.md | none | no |
| 3 | Four claim texts (B-08, D-04, D-05, E-10) did not match the PDF text because figure text and subscripts were interleaved | compared in segments; "…" marks elisions in B-08 and D-04 | claims.json, 02, 03 | B-08, D-04, D-05, E-10 | no |
| 4 | Quotation from [57] drafted from a sentence that did not match the source text | replaced by a verbatim sentence from the same section | 04_references/ref_57.md, citations.json | E-04 | no |
| 5 | Numerical slips in drafts: 300 K sheet conductance in D-04 (now 1.1e-2 S); A/B range for non-crossover films in B-10 (now 800-1500 K); 200 K sum for the text values added to B-09 | recomputed (section 2) | 03_scrutiny/group_B.md, group_D.md, claims.json | D-04, B-10, B-09 | no |
| 6 | Speculative or unsupported sentences: the rocking-curve centre in A-05, a clause about 50 K traces in C-04, a paraphrase of [28] in D-04 | removed or replaced by a verbatim fragment | 03_scrutiny/group_A.md, group_C.md, group_D.md | A-05, C-04, D-04 | no |
| 7 | E-02 block exceeded the word limit | shortened | 03_scrutiny/group_E.md | E-02 | no |
| 8 | D-08 sheet density was given per unit-cell area and per cm2 inconsistently | corrected: 1e14 cm-2 is 0.152 per a2; [C-013] gives about 0.35 per a2, about 2.3e14 cm-2 | 03_scrutiny/group_D.md | D-08 | no |
| 9 | The alignment notes in 04_references/ref_28.md said [28] does not fix mu_STA; in fact [28] fixes it at about 1 cm2/Vs from a film on insulating GdScO3 | corrected; the "How the paper uses it" tables of the reference files were re-checked against the paper text (locations, wording, rows removed where the paper does not cite the source) | 04_references/ | D-07, B-03 | no |
| 10 | E-08 and E-09 attributed a statement to [58], which was not opened | rewritten so that no statement rests on [58]; the exponent is marked as general knowledge | 03_scrutiny/group_E.md, claims.json | E-08, E-09 | no |
| 11 | Draft synthesis counted sources as eleven in full and three at abstract level | corrected to ten in full and four at abstract level (section 1) | 06_synthesis.md | none | no |
| 12 | Draft methods text said the paper reports a Kohler check and that RRR rises toward thinner films without the paper's own wording | rewritten from the paper's sentences | 05_methods.md | C-04, B-06 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. The three unverified sources (C-015, C-016, C-017) appear only where the text says they were not opened, and none is a basis for a Contradicted verdict or a Critical severity.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them:

- C-015 ([45], Hikami-Larkin-Nagaoka): the statement that the HLN form is two-dimensional, diffusive and perturbative in its regime of validity is taken from C-005, C-006 and C-008, not from [45]. E-01, E-02 and E-11 do not depend on [45] for their verdicts.
- C-016 ([58], Lee-Ramakrishnan): E-09 says the exponent 1/2 for two-dimensional electron-electron dephasing is general knowledge and that [58] was not opened.
- C-017 ([31], Ohtomo-Hwang): D-12 says [31] was not opened; the verdict rests on C-001, C-002 and C-012.

Four further sources were confirmed at abstract level only (C-009, C-010, C-011, C-014); the statements about them in the review are limited to their abstracts.
