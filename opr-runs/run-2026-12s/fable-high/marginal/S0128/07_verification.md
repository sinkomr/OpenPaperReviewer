# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the paper, not the reasoning behind the review)
Web access: yes

## 1. Sources

Every outside source cited in phases 1 to 6 (found by searching the files for citation ids, DOIs and arXiv identifiers) has an entry in `citations.json`: 14 sources, C-001 to C-014. The record lookup (`verify_citations.py`) returned 14 matches; it reports correction notices on the records of C-008 and C-011.

All 14 sources were opened again in this phase. C-001, C-002, C-003, C-004, C-005 and C-010 were fetched as arXiv preprints and read as full text; C-006, C-007, C-008, C-009, C-011, C-012, C-013 and C-014 were read as abstracts or publisher summaries from the OpenAlex records (C-011 also from its Crossref record). Every recorded quotation was found in the text fetched.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Polash et al., J. Mater. Chem. C 8, 4049 (2020) | abstract (two-sentence publisher summary; no open full text found) | error | unsupported | Patched in place. The D-03 block said the source "concerns magnon-drag thermopower in MnSb and CrSb"; the summary names no material. The sentence now says only what the summary supports. No verdict leaned on it (D-03 Minor, A-04 Cannot Evaluate). |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-012, C-013, C-014 (13 sources).

Checks made on the sources behind Critical and Major findings:

- C-001 (full text): "Syx is zero above Tc, consistent with the fact that ANE is proportional to the spontaneous magnetization" is there; the Mott relation is written with ∂σ_yx/∂E; the power law ρ_xy = λ M_z ρ_xx^n and "the exactly same magnetization from the identical part (i.e. the Hall cross) of the sample" are there; the data are zero-field (figure caption). The text contains no word beginning "fluc".
- C-002 (full text): "we assume a fully magnetized ferromagnet and disregard the magnetic-field-dependent contributions"; ρ_AHE "negative for all the magnets", Π_II "positive"; S_ANE = 3.1 × 10⁻⁶ V K⁻¹ at 300 K.
- C-003 (full text): the calibration against a reference thermometer through the CaF2 window and ΔT = 2A_0Hz(M_s/M_r) are there; no accuracy is quoted.
- C-004 (full text): "to linear order in magnetic field" (abstract).
- C-005 (full text): "pronounced Nernst signal near Tc"; "ANE was measured under an applied magnetic field of 2kOe" (Fig. 2 caption); no occurrence of "Kubo".
- C-010 (full text, arXiv v1): "starts to increase just below TC, being almost proportional to M" and "αxy just below TC is subject to the factor (dσxy/dε)" are there, both said of α_xy.
- C-006 (abstract): "a canted spin structure is formed" as CrSb is substituted into MnSb; the abstract gives no composition or temperature range. The D-06 block went beyond this (correction 2 below).
- C-008, C-013 (abstracts): the quotations are there and support the statement attached to them in F-01.

## 2. Numbers

Plot readings were checked on crops at 400 dpi of Fig. 4a, 4b, 4c and Extended Data Figs. 2a, 3a,b, 4a, 4c. The readings the review uses were reproduced within its stated reading uncertainty; the right-hand axes of Fig. 4a,b run from 0 at the bottom to negative values at the top, so S_xy, S_I and S_II are all plotted negative, ρ_AHE is plotted positive (Extended Data Fig. 4c) and S_xx negative (Extended Data Fig. 3a), as the review says.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Synthesis 1, I-2; C-01, D-01 | μ0M ≈ 0.12 T at 480 K and 0.33 T, 17 % of the 335 K value | 0.115 T; 16.7 % | Extended Data Fig. 2a, 480 K curve read at 0.33 T (scale 254 px per T at 400 dpi); 0.12/0.72 | yes |
| I-2; C-01 | S_xy/μ0M = 1.3, 1.6, 1.7, 2.3, 4.2; 3.0 with M_s at 470 K | 1.29, 1.58, 1.69, 2.35, 4.17; 3.03 | 0.93/0.72, 0.82/0.52, 0.65/0.385, 0.61/0.26, 0.50/0.12; 0.50/0.165 | yes |
| I-3; C-05 | a = 0 peak 1.2 and 1.4 combined error bars above its neighbours | 1.15 and 1.39 | (1.11 − 0.73)/√(0.27² + 0.19²); (1.11 − 0.59)/√(0.27² + 0.26²) | yes |
| C-04 | S_I maximum 1.2 and 1.3 combined error bars | 1.23 and 1.35 | (0.44 − 0.28)/√(0.11² + 0.07²); (0.44 − 0.24)/√(0.11² + 0.10²) | yes |
| I-3; C-05 | α_xy below 0.8 T_C: −1.77, −1.46, −1.13 at T/T_C = 0.70, 0.735, 0.77 | −1.77, −1.46, −1.13; 0.698, 0.735, 0.775 | −0.58/3.27, −0.49/3.36, −0.39/3.45; 335/480, 353/480, 372/480 | yes |
| C-05 | α_xy at 480 K = −1.1; at 389 K = −0.91 | −1.10; −0.91 | −0.44×10⁻⁷/4.0×10⁻⁶; −0.32×10⁻⁷/3.53×10⁻⁶ | yes |
| I-3; C-06 | S_I with S_II of the other sign: −1.30, −1.37, −1.13, −0.94, −0.57, −0.23 | the same | −(0.93 + 0.37), −(0.82 + 0.55), −(0.65 + 0.48), −(0.61 + 0.33), −(0.50 + 0.07), −0.23 | yes |
| C-06 | S_II at 407 K = 5.6×10⁻⁸ V K⁻¹ | 5.56×10⁻⁸ | 2.02×10⁻⁸ × 9.9×10⁻⁶ / 3.6×10⁻⁶ | yes |
| E-02, E-03 | Model curve −1.25 (T_C), −0.117 (1.2 T_C), −0.048 (0.8 T_C); −0.48, −0.30, −0.22, −0.16; −0.49, −0.29, −0.20 | −1.250, −0.117, −0.048; −0.476, −0.296, −0.216, −0.164; −0.490, −0.290, −0.204 | −0.025 × F(0.5) × 100 from Eq. (11), with μ_GL = \|a_GL\| above T_C and 2\|a_GL\| below | yes |
| E-02 | F(Q) is the closed form of ∫₀^Q x⁴/(x² + μ)² dx | 0.124448 against 0.124448 | midpoint rule, Q = 0.5, μ = 0.07 | yes |
| I-1; E-03 | curve a factor of two above a = 0.2 at 1.033 T_C, about three error bars | 2.09; 2.8 | 0.49/0.235; (0.49 − 0.235)/0.09 | yes |
| I-1; E-03 | curve 3 to 17 times below the data on the ferromagnetic side | 2.6 to 17.6 | data/curve at the plotted points, e.g. 0.66/0.256, 0.91/0.052 | yes (lower end rounds to 3) |
| I-1; E-03 | error bars 40–170 % of the values | 44, 64, 123, 167 % | 0.26/0.59, 0.25/0.39, 0.32/0.26, 0.25/0.15 | yes |
| Section 4; F-02 | ref. 10 value about 60 times S_xy at T_C; 0.05 μV K⁻¹ | 62; 0.050 μV K⁻¹ | 3.1×10⁻⁶ / 0.50×10⁻⁷ | yes |
| D-04 | S_II at 480 K follows from ρ_AHE = 0.2 | 0.065×10⁻⁷ against −0.07 plotted | 0.2×10⁻⁸ × 12.9×10⁻⁶ / 4.0×10⁻⁶ | yes |

One figure of my own, made to test the B-08 finding: between 459 and 480 K, S_II changes from −0.33 to −0.07, about 0.12 per 10 K, against a peak excess of 0.16 to 0.20 in S_I. A 10 K offset between the Hall thermometry and the camera would therefore remove most of the a = 0 maximum, as well as moving it.

## 3. Quotations

All 33 claim texts were matched against `paper.txt` by `build_claims.py`: 28 exact, 3 as words only (B-01, B-05, E-02), 2 not found (C-01, D-03).

Checked by hand, because they belong to Critical or Major findings:

- C-01: verbatim (p. 5). The plain match fails on the hyphen at a line end ("ferromagnetic-/paramagnetic").
- E-02: verbatim (Methods, p. 10), with the ellipsis standing for Eq. (9), as the registry says; the mathematical italics of Λxy defeat the match.

The other three, not belonging to Critical or Major findings, were read against the text and are also verbatim: B-01 (a page number falls inside the sentence), B-05 (page break), D-03 (hyphen at a line end, "magnon-/drag").

Quotations from the paper inside the Critical and Major blocks and issues I-1 to I-3 were compared with the text and are verbatim and correctly located: the definition of ρ_AHE (p. 9), "a phenomenological constant Λxy" and "T-independent" (pp. 6, 10), the parameter sentence of p. 11, "under the same condition" (p. 8), "This agreement validates …" (p. 6), the caption of Fig. 4, "can be a driving force of the Nernst effect" (p. 7).

One location was imprecise: the synthesis gave the a = 0.2 value −0.39 ± 0.07 as "at T_C"; it is the point at 447 K, 3 K below T_C = 450 K (correction 4).

## 4. Consistency

After the last rebuild, the verdict, severity, confidence and tier of all 33 claims agree between the scrutiny blocks, Appendix A of the synthesis and `claims.json` (compared by program; no mismatch). Each of the 13 Critical or Major claims appears in exactly one issue heading: I-1 (E-04, D-06, E-02, E-03, F-01), I-2 (C-01, C-02, D-01, D-02), I-3 (C-04, C-05, C-06, B-08). The headline table of section 9 lists the seven headline claims of the registry.

One formatting fault: the Basis line of E-04 had semicolons inside a parenthesis, which split one location into three broken entries in `claims.json` (correction 6).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-04 (Critical) | At 500 K the Hall isotherm is zero at 0.33 T while S_xy at 498 K is −0.23 ± 0.09; S_xy/μ0M at T_C is two to three times its value in the ordered phase; the a = 0.6 null excludes an ordinary term; and the model reproduces the tail. | yes, in I-1 and I-2: the isotherm is irregular and single, the ratio rises through the whole ordered phase and depends on a few kelvin of offset, the paper makes neither argument, and the model has no field-odd factor | none | — |
| C-01 | The field (0.33 T, p. 4) and the meaning of M_s (spontaneous, p. 5) are stated, so the sentence is true as written. | yes: the 480 K isotherm of Extended Data Fig. 2a shows 0.12 T of magnetization at the measuring field, so the claim stands only as "in 0.33 T, against the zero-field M_s"; the paper's conclusions do not carry that qualifier | none | — |
| C-02 | ρ_AHE is the standard definition of the anomalous part, and it falls with M_s; the 500 K isotherm is flat at low field. | yes: the definition is zero above T_C by construction, no value is plotted above T_C, and the Hall response at the LIT field is not reported | none | — |
| D-01 | The sentence describes the textbook expectation for the anomalous effect, with citations. | yes: true for the spontaneous effect [C-001]; the measurement is in field, where Extended Data Figs. 2a and 4a show a finite magnetization and Hall response | none | — |
| D-02 | In ref. 32 the Mott relation with the scaling law gives S_yx proportional to ρ_xy, so a finite S_xy beside a vanishing ρ_AHE does contradict it. | in part. The block answered it (the proportionality needs the power-law assumption and one magnetization state); the synthesis gave only the weaker argument that a finite α_xy where σ_xy is zero is allowed, which the authors could meet | answered with evidence: synthesis and block reworded to rest on the same-state argument (correction 3); verdict and severity unchanged | — |
| D-06 | Reasons are given for each earlier mechanism; a finite Hall anomaly accompanies them elsewhere and is absent here. | yes: the discriminator is the zero-field intercept, and the response to field-induced magnetization is not among the mechanisms considered. The canting point was overstated and is now qualified (correction 2) | none to the verdict | — |
| C-04 | "Peak-like … around TC" is a modest wording, and both panels show a maximum within 0.1 T_C of T_C. | yes: one point at 1.2–1.3 error bars for a = 0, the maximum 20–35 K below T_C for a = 0.2, and the construction by subtraction | none | — |
| C-05 | The same, on the normalized axis; the model is only meant qualitatively. | yes: recomputed above; the unplotted points below 0.8 T_C are as large as the peak | none | — |
| C-06 | ρ_AHE in Eq. (2) follows the convention of refs. 7 and 10 and need not have the sign of the plotted ρ_xy_odd; the decomposition is standard. | yes: the block says exactly that either reading is possible and that the paper states no convention; ref. 10 states its signs [C-002], this paper does not | none | — |
| B-08 | The camera is calibrated against a reference thermometer through the same window and ink (p. 8), and the surface of each bar is read directly (p. 5). | yes: the objection is the agreement between five temperature scales, on which the paper has no passage; the sensitivity is real (section 2, last paragraph). Re-rated on the rubric: a missing uncertainty would be Minor if every conclusion stood with it, but the one-point maximum does not survive a 10 K offset, so the headline claim lacks evidence it needs | none | — |
| E-02 | The model is called semi-phenomenological and qualitative; Λ_xy is an anomalous velocity from spin–orbit coupling and Γ2 is taken from fluctuation theory in a field, so the field-odd character is implicit. | yes: the paper calls Λ_xy a constant and gives neither factor any dependence on H or M, while the template it follows is linear in field [C-004]; the review flags this as its own reasoning (Appendix C) and rates confidence Medium | none | — |
| E-03 | The claim is limited to "especially in the paramagnetic regime", and the paper admits the mismatch below T_C. | yes: above T_C the curve fits a = 0 only, with two hand-set numbers, and lies 2.8 error bars from the first a = 0.2 point | none | — |
| F-01 | "Can be" is a weak modal. | yes: the statement is offered as shown by this work and rests on E-04 | none | — |

Severity re-rated on the rubric's tests for all thirteen: E-04 is a headline claim that does not stand in any narrower form its evidence supports (the surviving in-field signal is an observation, not a narrower form of the attribution), so Critical; its basis is checkable (locations in the paper, C-001 and C-005 read in full). The twelve Major findings each require a headline claim or a substantial conclusion to be narrowed or given evidence it lacks; none is answered by a passage of the paper, and no limitation among them is one the paper states and then respects. No verdict, severity or confidence was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-03 block said ref. 36 "concerns magnon-drag thermopower in MnSb and CrSb"; the two-sentence summary that was read names no material | Sentence reworded to what the summary supports; C-011 set to corrected (unsupported), with the change described in its note | `03_scrutiny/group_D.md`, `citations.json`, `06_synthesis.md` (Appendix B, Appendix C) | D-03 | no |
| 2 | D-06 block said non-collinear order "is therefore documented for … a = 0.2"; the abstract of ref. 35 gives no composition or temperature range for the canting | Statement qualified in the D-06 and E-04 blocks, in issue I-1 and in the ref. 35 note; C-006 note extended | `03_scrutiny/group_D.md`, `03_scrutiny/group_E.md`, `04_references/ref_35.md`, `06_synthesis.md`, `citations.json` | D-06, E-04 | no |
| 3 | Issue I-2 argued that a finite α_xy where σ_xy vanishes "does not violate" the Mott relation; if σ_xy vanished at all energies its derivative would too, so the argument could be met from ref. 32 | Synthesis paragraph rewritten to rest on the argument already in the block (power-law assumption; one magnetization state; in-field against zero-field); block sentence qualified | `06_synthesis.md`, `03_scrutiny/group_D.md` | D-02 | no |
| 4 | Section 2 of the synthesis gave the a = 0.2 value of S_xy as "at T_C"; the point is at 447 K, 3 K below T_C | Sentence corrected | `06_synthesis.md` | C-01 | no |
| 5 | Citation-verification line said partial although every source had been opened at abstract level or better | Set to `all` after the checks of section 1 | `06_synthesis.md`, `run.json` | — | no |
| 6 | Basis line of E-04 had semicolons inside a parenthesis, producing broken basis entries | Semicolons inside the parenthesis replaced by commas; `claims.json` rebuilt | `03_scrutiny/group_E.md`, `claims.json` | E-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. The phrases corrected under 1 to 3 no longer occur in any phase file.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Two limits remain and are stated in Appendix C of the synthesis: C-011 was reached only as a two-sentence publisher summary, which supports what the review says of it but not the points the paper cites it for (A-04 stays Cannot Evaluate); and eight sources were read as abstracts only (C-006, C-007, C-008, C-009, C-011, C-012, C-013, C-014), none of them the sole basis of a Critical or Major finding.

Not checked in this phase: the text of the correction notices on C-008 and C-011 (the records give none); the record check of the paper's 58 references reported in section 6 of the synthesis (not re-run); plot readings behind Minor and Cosmetic findings; and the physical sign of the Hall and Nernst coefficients of MnSb, which cannot be decided from the paper.
