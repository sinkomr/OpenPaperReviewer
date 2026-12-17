# Verification log

Done in a fresh context: yes (a separate agent that had the skill files, the paper and the review files 00 to 06, but not the reasoning behind them)
Web access: yes (arXiv, Crossref, Semantic Scholar; publisher and several open-access hosts such as pure.rug.nl, journals.iucr.org and pmc.ncbi.nlm.nih.gov were not reachable)

## 1. Sources

Sources whose result is error or could not open. `citations.json` holds all sixteen entries.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | [9] Iida et al., SUST 33, 043001 | full text (arXiv version) | error | unsupported | The Phase 3 to 6 files cited it (abstract only) for the statement that Bean loop widths mix intragranular and intergranular currents. The full text does not say this. Reworded as unverified standard reasoning in E-07, 01 (P-27) and 05 (Topic 6); source kept for the weak-link point in E-03. Status corrected. |
| C-004 | [31] Bhoi et al. | full text (arXiv version) | valid, but upgraded from abstract | | Read in full: only mention of density is an assumed theoretical density for a shielding fraction. The review's statement (does not bear on density or connectivity) is confirmed and stated more firmly in F-08, 04_references/ref_31.md and the synthesis. |
| C-005 | [8] Zhao et al. | full text (arXiv version) | valid, but upgraded from abstract | | Read in full: supports the lattice-contraction statement (a, c smaller with F, low temperature), says nothing on density. F-08 and ref_8 updated. |
| C-006 | [38] Maki | metadata only | could not open | | Stays unverified; no finding made against the paper. |
| C-007 | [28] Palstra et al. | metadata only (two Crossref records) | could not open | | Record mismatch confirmed (title and authors of Appl. Phys. Lett. 54, 763 given with the venue of Phys. Rev. Lett. 61, 1662). Stays unverified. |
| C-009 | [22] Marconi et al. | metadata only | could not open | | Stays unverified; A-04 stays Cannot Evaluate. |
| C-010 | [30] Kaciulis, Mezzi et al. | metadata only | could not open | | Record difference (first author) confirmed; stays unverified. |
| C-011 | Bean 1964 | metadata only | could not open | | Stays unverified; used for a standard statement only. |
| C-013 | McCusker et al. 1999 | metadata only | could not open | | Stays unverified; marked as unverified judgement in the review. |
| C-014 to C-016 | [4], [15], [26] | metadata only | could not open | | Added to the table: the synthesis cites their record differences (year, page ranges). The Crossref records agree with what the synthesis says. Stay unverified. |

Valid: C-001, C-002, C-003, C-004, C-005, C-008 (6 sources). C-008 ([21]) was read at abstract level only; what the review says of it (a review of iron-based wires and tapes) is confirmed, and whether its text supports the paper's sentence is not decided, which is why A-04 is Cannot Evaluate.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, synthesis | a falls by about 0.002 A, about 7 times the error bar, S1 to S5 and S6 | 0.0017 A (5.7 times) to S5; 0.0022 A (7.3 times) to S6 | 3.9764 - 3.9747; 3.9764 - 3.9742; error bar 0.0003 | partly; reworded to give both figures (05 Topic 2 too) |
| B-03 | V change S1 to S5 about 0.17 A^3, 0.13% | 0.17 A^3, 0.125% | 135.93 - 135.76; 0.17/135.93 | yes |
| B-04 | spread of c about twice that of a in relative terms, about five times in angstrom | 2.15 and 4.6 | a: 0.0028/3.9756 = 0.070%; c: 0.013/8.5965 = 0.151%; 0.0028 against 0.013 | yes |
| B-05 | S5 above S6 by 3.5 points, above S4 by 5.6 | 3.5, 5.6 | 54.3 - 50.8; 54.3 - 48.7 | yes |
| C-02 | EDX change about four times what a implies | about 4 to 5 | [6] Fig. 1d (read again): a falls 3.9768 to 3.9705 for nominal x = 0.2 to 0.3, i.e. 0.0063 A for 0.05 in actual x (0.15 to 0.20, [6]), 0.126 A per unit; observed 0.0017 to 0.0022 A gives 0.014 to 0.017 in x; EDX S3 to S7 changes by 0.081; 0.081/0.017 = 4.8, 0.081/0.02 = 4 | yes, within the reading uncertainty |
| D-04 | rank correlations of Tc with -a, density, x_act: 0.96, 0.71, 0.04 (seven); 1.0, 0.9, 0.5 (S1-S5) | 0.96, 0.71, 0.04; 1.0, 0.9, 0.5 | Spearman with average ranks on the values read from Figs. 1, 2c, 2f, 5c | yes |
| D-04 | rho = 0.9 at n = 5 has about 4% two-sided probability | 8.3% two-sided (4.2% one-sided) | exhaustive count of the 120 permutations with abs(rho) >= 0.9: 10 of 120 | no; corrected to about 8% two-sided |
| D-06 | RRR S5 4.7 and S1 3.2 from Fig. 5a | 4.7 and 3.2 | 5.4/1.15; 6.8/2.1 | yes |
| D-10 | slopes 2.3 times [6] | 2.37 and 2.25 | 14.9/6.3; 14.2/6.3 | yes |
| D-11 | Hirr ratios 1.4 and 1.1 | 1.37 and 1.08 | 1.78/1.3; 1.4/1.3 | yes |
| D-12 | U0 ratio S5/S6 1.6 to 1.8 | 1.6 (1 T) and 1.8 (9 T) | 1500/950; 500/280 | yes |
| E-02 | offsets 1.7, 2.0, 3.5, 2.8, 1.4, 3.1, -0.3 K; "four of seven are 2.8-3.5 K" | offsets agree; the count is three (3.5, 2.8, 3.1) | Tc onset minus Tc,mag from Fig. 9b | no; corrected to three of seven |
| E-04 | S5 over S1 and S2: 2.0 and 2.5 at the peak; 1.6 and 2.3 at 6 T (Fig. 8b); 1.4 and 2.1 at 6 T, 2.3 and 3.1 at 0.5 T (Fig. 9c) | same | 550/280, 550/220; 105/65, 105/45; 95/68, 95/46; 370/160, 370/120 | yes |
| F-02 | 87 MPa step S6 to S7 with Tc down 5.7 K; about 20 MPa for [6] | 87 MPa; 5.7 K; 200 bar = 20 MPa | 1131 - 1044; 43.4 - 37.7 | yes |
| A-06 | quoted ~45 K is 1 to 3 K below [6] | 1.0 to 3.3 K | 46 - 45; 48.3 - 45 | yes |

## 3. Quotations

All 50 claim texts were matched against the paper text with `build_claims.py --paper`: 48 exact, 2 matched as words only (D-07, F-05), 0 not found. D-07 and F-05 were checked by hand: they differ from the extraction only by a page number or a line break after an en dash. The page of each claim was recomputed per PDF page (the printed page number equals the PDF page): all agree except D-14, whose sentence is on p. 18 and not p. 17 (registry, group D, Phase 0 Q-18, 05 Topic 1 and the synthesis corrected).

Every other double-quoted string in files 00 to 06 was matched mechanically against the paper text. The following were not verbatim and were corrected: 00 (volume sentence omitted "the sample"; "than along c" shortened a longer phrase), B-03 (quoted "with increasing pressure up to ~900 MPa"), C-05 (shortened quotation of the Raman caveat, which also sits in a different passage from the claim), E-03 (quoted "absent for S3-S7"), the synthesis (quoted "up to about 900 MPa"), F-02 (two paraphrases in quotation marks), ref_28 (cut quotation), ref_6 ("of the order of" for "on the order of"). Quotations from [6], [7], [41], [31], [8] were checked against the texts opened in this phase.

Figure readings were checked on renders of Figs. 1, 2c-f, 4, 5, 6, 7c, 8 and 9: the values in 00_extraction.md, B-03, B-05, C-04, D-01 to D-06, D-10, D-12, D-13, E-01 to E-05 and E-08 agree within the stated reading uncertainty. In particular Fig. 8a shows a clear second step for S7 (E-03), Fig. 8b gives a S5 peak of about 550 A/cm^2 and S6 about 1600 (E-04, E-05), and in Fig. 6a the level rho/rho55K = 0.9 lies near 48 to 50 K while the plotted Hc2 points sit at about 0.75 to 0.8 (D-10).

Factual statements about [6] were also corrected where the source disagreed: F-02 said that [6] differs in "reagent grades"; the purities in [6] (3N, 3N, 4N, 6N, 4N) are the same as in the paper (99.9, 99.9, 99.99, 99.99, 99.9999%), so that was removed (mixing time and pellet diameter do differ). D-12 said [6] obtains U0 of about 500 K "for x = 0.3"; [6] gives about 500 K for its samples generally, reworded. C-05 compared the Pr(A1g) shift with [6] without scaling: [6] reports about 10 cm^-1 softening of Pr(A1g) and about 4 cm^-1 hardening of Fe(B1g) over nominal x = 0 to 0.7, so a change of 0.09 in F implies shifts of about 1 and 0.5 cm^-1, the size of the scatter in Fig. 4b; C-05, C-05's summary and the synthesis reworded (verdict Unsupported, Minor, unchanged).

## 4. Consistency

`claims.json` was written by `build_claims.py --write` from the registry and the scrutiny blocks after the corrections below. Before this phase the blocks, the synthesis table and Appendix A agreed on every claim's verdict, severity and confidence. After this phase's changes (E-04 severity, E-06 verdict) the synthesis table, section 2, section 3, section 4, Appendix A, the E group summary and ref_41 were updated together. The synthesis header said citation verification `none`; it now says `partial`, as `citations.json` and `run.json` do.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| B-03 (Major) | The abstract says a and V decrease "up to an intermediate-pressure range (~900 MPa)", S5 (870 MPa) and S6 are both near the minimum of a, a falls 6 to 7 times its error bar, and the paper itself says changes may be comparable to uncertainties. | yes: the review gives the 6 to 7 times figure, the minimum at 1044 MPa and the non-monotonic V | none. Severity re-rated on the rubric tests alone: the headline "a and V decrease then increase" must be narrowed to "a decreases by about 0.002 A, V is flat within 0.2 A^3", and survives in that form: Major. |
| E-04 (Major) | The sentence says "based on the reported orders of magnitude": S1 and S2 are of the order of 10^2 and S5 of the order of 10^3, which is accurate as stated. The abstract does not claim a factor of ten. | partly: the review notes that the comparison is of rounded exponents | severity lowered Major to Minor. If the finding is right, the sentence is corrected to a factor of 1.4 to 3 and every conclusion stands (the headline Jc claim E-07 and the ranking F-01 do not rest on the factor of ten): the rubric's Minor test. Verdict Contradicted kept: the ratio of plotted values is inconsistent with "approximately an order of magnitude". |
| F-02 (Major) | The sentence is limited to "within the investigated pressure range and under the employed CSP-AP schedule"; S5 leads in Tc, Tc,mag, density, RRR, U0 and high-field Jc together, which scatter would be unlikely to produce; Supp. Fig. Z8 shows reproducibility for S5 and S7. | yes for the first two (F-01 Supported, S5 leads most quantities; F-02 block quotes the qualifier and says one specimen per pressure cannot separate pressure from scatter); Z8 is addressed in D-14 (not supplied, Cannot Evaluate) | none. Major kept: if the finding is right, "the pressure 870 MPa is the most favourable" narrows to "the S5 specimen is the best of seven". |
| F-03 (Major) | At 1044 and 1131 MPa Tc, density and Jc(6 T) are all lower than at 870 MPa, so "deteriorates" is accurate; the abstract ties the lattice and secondary-phase clauses to "higher pressures" in general. | yes: F-03 lists S6 and S7 separately and says the deterioration with larger a holds at S7 only | none. Major kept: the lattice and secondary-phase clauses must be narrowed to S7, and S7 is one specimen. |
| F-04 (Major) | Pressure was the only intended difference between pellets of one batch, and relative density rises monotonically from 37.6% to 54.3% over S1 to S5, which no scatter explains; Tc rises by 4.5 K over S1 to S5 against a 1.3 K dip. The paper itself says the results are correlations, not an intrinsic pressure effect (F-05). | partly: the block listed the density rise but did not credit it | answered with evidence: F-04's "Strongest reading" now states that pressure changing the final density is plain on its face, and that what is not shown is that Tc, transition width and Jc changes exceed run-to-run variation. Verdict and severity kept: "establish" for the superconducting properties must be weakened to "suggest" without replicates. The paper's closing remark that "replicated synthesis" would be needed concerns separating composition from density, not the pressure effect, so it does not answer the point. |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-04 rated Major although no headline claim or substantial conclusion needs narrowing | severity Minor, reason added to the block; synthesis moved the point from 3.2 Major to section 4 | 03_scrutiny/group_E.md, 06_synthesis.md | E-04 | severity Major to Minor |
| 2 | E-06 judged Supported although the paper's sentence names x = 0.3 for [41], which is x = 0.2 (field range to 0.7 T), as the review itself recorded | Partially Supported, Minor, Medium; basis, summary and strongest reading rewritten | group_E.md, 06_synthesis.md (section 2, section 4, Appendix A), 04_references/ref_41.md | E-06 | verdict Supported to Partially Supported (severity none to Minor) |
| 3 | C-012 (Iida) cited for a statement its text does not contain | statement reworded as unverified standard reasoning; E-03 keeps the weak-link use; status corrected | group_E.md, 01 (P-27), 05 (Topic 6) | E-03, E-07 | no |
| 4 | [31] and [8] recorded as abstract-only; full texts now read | F-08 and refs rewritten; do not support the F-08 sentence ([8] supports lattice contraction) | group_F.md, ref_31.md, ref_8.md, 06_synthesis.md | F-08 | no |
| 5 | F-02: "reagent grades" differ from [6] (they do not) | removed; pellet diameter kept | group_F.md | F-02 | no |
| 6 | C-05: Raman comparison with [6] unscaled; quotation shortened and from another passage | rewritten with the [6] shift sizes; verbatim quotation | group_C.md, 06_synthesis.md | C-05 | no |
| 7 | D-14 located on p. 17; it is on p. 18 | corrected everywhere | 02_claims_registry.md, group_D.md, 00_extraction.md, 05_methods.md, 06_synthesis.md | D-14 | no |
| 8 | D-04: two-sided probability 4% (is 8%) | corrected | group_D.md | D-04 | no |
| 9 | E-02: "four of seven" offsets are 2.8-3.5 K (three) | corrected | group_E.md | E-02 | no |
| 10 | B-03: "about 0.002 A, about 7 times the error bar" for S1 to S5 and S6 | 0.0017 A (about 6 times) to S5 and 0.0022 A (about 7 times) to S6; synthesis summary sentence about "comparable" uncertainty replaced by the paper's own wording | group_B.md, 05_methods.md, 06_synthesis.md | B-03 | no |
| 11 | Non-verbatim quotations (list in section 3) | made verbatim or unquoted | 00, group_B, group_C, group_E, group_F, ref_6, ref_28, 06_synthesis.md | B-03, C-05, E-03 | no |
| 12 | D-12 gave U0 of about 500 K "for x = 0.3" for [6] | "for its samples" | group_D.md | D-12 | no |
| 13 | Synthesis said no citation was verified and left Phase 7 undone; Appendix B was out of date; three sources it cites ([4], [15], [26]) had no entry | header `partial`, Appendix B and C rewritten, C-014 to C-016 added | 06_synthesis.md, citations.json | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error: C-012 is no longer cited for the granular-Jc caveat anywhere (01, 05, group_E, synthesis); [31] and [8] are no longer described as abstract-only or "could not be confirmed" anywhere. No source is marked `removed`.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [38] Maki (C-006, the paper's porous-current-path sentence; no finding made), [28] Palstra (C-007, record mismatch only; the Arrhenius source for D-12), [22] Marconi (C-009, A-04), [30] Kaciulis and Mezzi (C-010, the EDX precedent cited in C-01), Bean (C-011, the Jc formula caveat in E-07), McCusker (C-013, the Rietveld practice note in B-03) and the record statements about [4], [15], [26] (C-014 to C-016). [21] (C-008) was read at abstract level only, and A-04 is Cannot Evaluate for that reason. No Contradicted verdict and no Critical severity rests on an unverified source; the Contradicted verdicts (B-04, E-03, E-04) rest on locations in the paper.

Verdicts and severities after this pass: 22 Supported, 19 Partially Supported, 2 Unsupported, 3 Contradicted, 4 Cannot Evaluate; severities 4 Major (B-03, F-02, F-03, F-04), 24 Minor, 22 none, no Critical. Headline claims (11): 7 Supported (B-05, C-01, C-03, D-01, D-05, E-07, F-01) and 4 Partially Supported, all Major (B-03, F-02, F-03, F-04).
