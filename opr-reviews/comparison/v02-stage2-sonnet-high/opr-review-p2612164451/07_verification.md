# Verification log

Done in a fresh context: yes (a separate agent that had the phase files, the paper and the skill, and not the reasoning behind the review)
Web access: yes

## 1. Sources

Eleven outside sources are cited in phases 1 to 6 (C-001 to C-011). Each was opened at the level shown in `citations.json`: C-001, C-002, C-003 and C-010 in full text (arXiv versions), C-005, C-006 and C-007 as abstracts, and C-004, C-008, C-009 and C-011 as bibliographic records only (the publisher pages were not reachable). All 11 records match their reference text (`scripts/verify_citations.py`: 11 matches; for C-003, C-006 and C-007 the Crossref title carries markup, so the titles were compared by hand and agree). C-011 carries an erratum on record (doi:10.1038/nature04773); it does not touch any statement used.

Only sources whose result is error or could not open are listed.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | [30] Okuma et al., Appl. Phys. Express 17, 093001 (2024) | full text (arXiv preprint) | error in one use | unsupported | the A-03 block said [30] states that no experimental bulk crystal exists; it says only that its 0.4007 nm value is from DFT calculations and that thin-film structure had not been determined experimentally. Reworded to what the source says; status corrected. |
| C-004 | [45] Hikami, Larkin, Nagaoka (1980) | metadata | could not open | | stays unverified; used only for "the theory is two-dimensional" (D-01), which also rests on C-002, C-003 and C-010 |
| C-008 | [33] Ali et al. (2015) | metadata | could not open | | stays unverified; A-03 also rests on C-002 (opened) |
| C-009 | Knap et al. (1996) | metadata | could not open | | stays unverified; relevant work not cited; used for no verdict |
| C-011 | [31] Ohtomo and Hwang (2004) | metadata | could not open | | stays unverified; the LAO/STO mobility attributed to it in the paper could not be checked (E-13) |

Valid: C-001, C-003, C-005, C-006, C-007, C-010 (6 sources). Specific statements checked against the opened sources and found right: [28] reports nominal 2 K resistivity about 8×10^-9 ohm cm as the sum of parallel channels, MR "nearly 40,000%" at 9 T, STO 2DEG mobilities "in excess of 100,000", a three-carrier fit it calls semi-qualitative, mobility of SrTaO3 "of order 1", n 1.7×10^22 cm^-3; [30] has films on LSAT, 5.8-74 nm, ILP with m = 2.8 m0, Lso 9-17 nm, degradation above about 25 nm, no 80 nm critical thickness, and its published abstract says "up to 9.9 × 10-13 eVm"; [59] has SrNbO3 on LSAT, m = 2.76 m0, αR "on the order of 1×10-12 eVm", and HLN rejected for momentum lengths "nearly two orders of magnitude" off; [55] has a fixed prefactor, a Kohler B² term, m = 0.7 m0 and Bφ linear in T; [43] abstract "as high as 150 000%"; [29] abstract "430 cm2 V-1 s-1".

## 2. Numbers

All recomputed in Python (`work/2612.16445v1/v7/calc.py`) from values read from the rendered figures and the paper's text. Figure readings were re-checked on renders of Figs. 3, 4, 5, 6, S4 and S9.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01 | Qz/2π 7.41 and 7.68 nm^-1 | same | 3/4.046 Å and 3/3.905 Å | yes |
| A-04 | strain −2.55%; −2.9% with 4.02 Å; volume −4% | −2.55%; −2.86%; −4.0% | (3.905−4.007)/4.007; 3.908²×4.046 = 61.8 against 4.007³ = 64.3 Å^3 | yes |
| A-05 | −3.5% on LSAT | −3.47% | (3.868−4.007)/4.007 | yes |
| A-09 | ≈ 1.7×10^21 cm^-3 | 1.66×10^21 | 0.107 × 1.55×10^22 | yes |
| B-01, B-02 | ×370 (2.6 orders), ×4.7×10^4 (4.7 orders); 3897/31 = 126 | same | Fig. 3a: 10^-1, 2.7×10^-4, 3.3×10^-3, 7×10^-8 Ω cm | yes |
| B-04 | µ ≈ 9×10^4 cm²/Vs, l ≈ 23 µm; ≥ 6 µm | 8.9×10^4; 22.9 µm; 5.8 µm | µ = 1/(e n ρ), n = 2×10^27 m^-3, ρ = 3.5×10^-10 Ω m; l = ħ kF µ/e, kF = (3π²n)^(1/3); repeated with n = 1.55×10^28 m^-3 | yes (with 2 K n unknown; a lower n only raises l) |
| B-05 | Table S1 gives 8.9, 9.2, 15.5 and 67, 88, 129 µΩ cm at 250 K; mean ρ0 0.101 | 8.9, 9.3, 15.5, 67.1, 88.0, 128.6; 0.101 | ρ0 + A T² + B T³ at 250 K from Table S1; B ×100 needed for the first three | yes |
| B-06 | T³ = T² at 18, 19, 17 K; 0.044 and 0.063 at 25 K | 17.7, 19.1, 17.0; 0.044, 0.063 | A/B; A T², B T³ | yes |
| C-02 | 6.7, 6.5, 3.5 | same | 1220/180, 1220/185, 1220/340 (Fig. 4) | yes |
| C-05, D-01 | Δσ/σ −47%; 11.6 S per square; 3×10^5 e²/h; α ≈ 10^6 | −46.7%; 11.6 S; 3.0×10^5 e²/h; 9.4×10^5 e²/πh | Δσ(5 T) = 5.2×10^8 S/m (Fig. 5a, axis "×10² S/µ.m", read −5.0 to −5.2); σ(2 K) = 1/8.98×10^-8 Ω cm; ×22.3 nm; e²/h = 3.87×10^-5 S. Cross-check: MR(5 T) of the 22.3 nm film is about 100% (Fig. 4b), so Δσ/σ ≈ −50%, consistent, so the axis units are right | yes |
| C-05 | 3D scale ≈ 10^-3 S/µm, "5 orders below" | 1.7×10^-3 S/µm; 5.5 orders | e²/(h t) | yes |
| D-05 | p = 0.78; 0.68; 0.8-1.0; drawn curve 0.75; T^-1/2 gives 15.7 nm; Bφ ∝ T^1.4-1.8 | same | ln 3.5/ln 5; ln(35/16.5)/ln 3; ln(35/9.5)/ln 5, ln(35/6.5)/ln 5; ln(37/11)/ln 5; 35/√5 | yes |
| D-08 | 3.2-3.8×10^-12 (m0); 1.1-1.4×10^-12 (2.8 m0); 1.1-3.4×10^-12 over 4-12 nm | 3.2-3.8; 1.13-1.36; 1.13-3.40 | ħ²/(2 m lSO) | yes |
| D-08 | "reproduced only with 2.8 m0" | needs m = 2.6 (12 nm) to 3.2 m0 (10 nm) | ħ²/(2 lSO × 1.2×10^-12 eV m) | no, overstated: reworded (see 6) |
| E-03 | 7.8, 22, 1.7×10^21 | 7.75, 22.1, 1.7×10^21 | 1.55×10^22/2×10^21 etc. | yes |
| E-05 | interface channel "well under 1%" at 300 K with n = 10^14 cm^-2, µ = a few hundred | 4.8×10^-3 S (about 30% of the total) at µ = 300; 1.6×10^-4 S (about 1.5%) at µ = 10 | n e µ against film t/ρ = 11.4 nm/1.05×10^-4 Ω cm = 1.1×10^-2 S | no: corrected (see 6) |
| E-07, E-11 | film 9×10^-3 S; 2DEG 1.4×10^-2 S; total 2.3×10^-2 S = 1/1600 of 38 S | film 9.1×10^-3 (1.1×10^-2 at n = 2.4×10^21); 2DEG 1.5×10^-2; with the substrate channel up to 8×10^-2 S the sum is ≤ 0.1 S; measured 32 S (Table S1), 35 S (Fig. 3c), 38 S | n e µ t; t/ρ for ρ = 3.53, 3.3, 3.0×10^-8 Ω cm | partly: the ratio is at least 1/300, not 1/1600 (see 6) |
| E-09 | substrate channel ≈ 10^-2 S per square | 8×10^-2 S | 10^16 cm^-3 × e × 1000 cm²/Vs × 0.05 cm | no: corrected (see 6) |
| E-10 | factor 3-4.5 | 3.3 and 4.6 | 1.0/0.3, 1.14/0.25×10^14 cm^-2 | yes |
| E-04 | µ ≈ 25 at 300 K | 25 | 1/(e n ρ) with n = 2.4×10^21 cm^-3, ρ = 1.05×10^-4 Ω cm; n also recomputed from Rxy(9 T) = 2.05 Ω, 11.4 nm: 2.4×10^21 | yes |
| (new) | n for one electron per cell | 1.55×10^22 | 1/(4.007 Å)³ | yes |

## 3. Quotations

All 57 claim texts were matched against `paper.txt` by `scripts/build_claims.py --paper`: 57 exact, none missing. Locations were then checked by searching each claim text on every page of the PDF: all pages agree with the stated locations except E-11, whose quoted text is in the abstract only (the p. 10 text says "µ2DEG ≈ 3000 cm2 V−1 s−1 at 2 K"); the location was corrected. The C-03 claim text ended mid-sentence ("isostructural (4d1"); it was completed to the end of the sentence, still within the word limit. Every other quotation from the paper in files 00 to 06 was matched mechanically with whitespace, minus signs and line breaks normalised; the remainder were checked by hand. Quotations that were not verbatim: A-08 ("no extraneous impurities" is not in the paper, whose words are "without extraneous secondary phases"); D-04 (the quoted fragment reverses the paper's word order); B-06 (an ellipsis quote that ends differently from the paper); B-08 ("comparable to Pt" for "comparable to conventional spin Hall metals like Pt"); ref_43 (the parenthetical "(4d1 oxide films)" dropped without an ellipsis, twice); ref_28 (a non-verbatim fragment inside quotation marks). All were fixed. Quotations from the opened sources (in ref_28, ref_30, ref_59, ref_55 and the claim blocks) were checked against the downloaded texts and are right; one statement of ref_30 that rested on recall (the published abstract's "up to 9.9×10^-13") was verified in this phase from the OpenAlex abstract.

## 4. Consistency

`claims.json` was built from the registry and the blocks with `build_claims.py --write` (57 claims). The synthesis table (Appendix A) and the headline table were compared with it by a script: one difference, E-07 confidence (High in the synthesis, Medium in the block after the correction in section 6); the synthesis was updated. Verdict counts (25 Partially Supported, 18 Supported, 9 Unsupported, 4 Contradicted, 1 Cannot Evaluate) and severity counts (6 Critical, 6 Major, 25 Minor, 2 Cosmetic, 18 none) agree between blocks, the synthesis and `claims.json`. Three statements in the narrative contradicted other parts of the review and were fixed (section 6, items 10 to 12).

## 5. Defence pass

Each Critical or Major finding, with the strongest reply the authors could make from their own paper, and a re-rating on the rubric's tests alone.

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| C-05 (Critical) | The cusp is the standard WAL cusp; Bφ rises with T, Bso is nearly constant, lφ > thickness, as in LAO/STO; Δσ is a 3D conductivity and α "adapted" to 3D; a −DB² term covers classical MR | yes: amplitude 3×10^5 e²/h against about e²/h, 3D scale recomputed (1.7×10^-3 S/µm against 5×10^2 S/µm), the cross-check with the MR confirms the units; D-05 shows lφ(T) does not follow the quoted law | none; Critical stands (the headline WAL claim does not stand in a narrower form either) |
| D-01 (Critical, Contradicted) | α counts "numerous parallel channels", not layers | partly: layers answered; bands or valleys not | answered with evidence (sentence added: a few channels, not 10^6); Contradicted and Critical stand because the paper's own lφ and thicknesses allow at most 1-2 coherent layers and the amplitude equals the whole classical Δσ |
| D-08 (Critical) | The standard formula is used; lSO = 11-12 nm agrees with the 9-17 nm measured in [30] on LSAT; the mass 2.8 m0 is the literature value | no: the agreement with [30] was not stated | answered (sentence added: same order of magnitude, plausible for STA, not a validation); the mass wording corrected; Critical stands |
| D-12 (Critical) | WAL is the standard route to a Rashba parameter; "observation" is loose wording for an extraction | yes (no splitting computed or measured, mechanism untested) | none |
| D-13 (Critical) | A cubic perovskite film is centrosymmetric, so any Rashba term must come from the interface | no | answered (sentence added: an expectation, not a measurement; free surface and strained layer; the WAL fit is not shown to measure spin-orbit scattering); Critical stands because it depends on D-08 |
| F-05 (Critical) | Mobility and spin-orbit strength are both reported and compared with the literature | yes (both are fit outputs; Fig. 5d) | none |
| D-10 (Major) | "Among the highest" is relative; the figure includes semiconductors; STA exceeds SrIrO3 and LSMO | yes (four oxide points above, 6-10 times) | none; Major stands by the headline rule (a narrower form stands). The synthesis heading said "contradicted" while the verdict is Partially Supported: reworded |
| E-06 (Major) | The curvature of Fig. 6a (slope growing with field) requires opposite-sign carriers | no; the review had argued that two electron-like channels could give the same nonlinearity | answered with evidence: in the Drude model same-sign carriers cannot give a slope that grows with field (Cauchy-Schwarz; a numerical scan of 20,000 same-sign three-carrier sets confirmed it), and the 2 K curve's slope grows from about 0.6 to about 1.05 Ω/T. The block was rewritten: the curvature does indicate carriers of both signs; what is not shown is that they are separate parallel channels ([28] itself notes that negative-curvature parts of the Fermi surface give the same sign) and the fitted values. Verdict stays Partially Supported on that narrower basis; severity Major by the headline rule |
| E-07 (Major, Contradicted) | The film is a minor term in the Rxy fit; fixing it at the 300 K value is a normal constraint; [28] fixes its film mobility too (at order 1 cm²/Vs) | partly | the argument was rewritten, because the first version used the film RRR to say the film mobility must rise at 2 K, which contradicts the review's own B-04 (the current is carried by parallel channels). It now rests on the paper's own statement that the mobility rises on cooling and on the fitted channels summing to at most 0.1 S per square against 32-38 S measured. Confidence lowered from High to Medium because the sum depends on how Eq. 4 combines volume and sheet densities, which the paper does not say. Verdict and severity stand |
| E-11 (Major) | The mobility is an output of a standard three-carrier fit, as in [28] (3700 cm²/Vs) | yes | one inconsistent sentence fixed (see 6); stands |
| E-12 (Major) | Opposite-sign carriers are required by the data; the interface is where the charge transfer is expected [28] | no for the first part | answered with the E-06 evidence: the sign is not arbitrary; the location remains assumed. The statement that hole-like transport at STO interfaces "would be unusual" contradicted [28] (hole-like slopes are common in STO 2DEGs) and was removed. Stands |
| E-13 (Major) | "Conventional oxide 2DEGs such as LAO/STO" means LAO/STO, not doped or gated STO | partly | none: [28] (opened) puts STO 2DEG mobilities above 10^5 cm²/Vs, and the LAO/STO value could not be checked ([31] unverified). Re-rated on the tests alone it stays Major, because the "exceptionally high" and "ultra-high" wording in the abstract rests on this comparison |

No finding was lowered, and no severity or verdict was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-05 arithmetic: an interface channel with n = 10^14 cm^-2 and µ of a few hundred cm²/Vs does not carry "well under 1%" (it carries about 30%); the cited support from B-04 concerns 2 K, not 300 K | recomputed (1.5% at µ = 10 cm²/Vs, the room-temperature value in [28]; 30% at 300); conclusion reworded as a reasonable inference, not tested | 03_scrutiny/group_E.md, 05_methods.md, 06_synthesis.md | E-05 | no (Supported, Medium) |
| 2 | E-07 reasoning contradicted B-04 (RRR used as film property); ratio 1/1600 | rewritten (section 5); ratio "at least 300"; the 38 S figure given as 32-38 S (Table S1 gives 32 S, Fig. 3c about 35 S) | group_E.md, group_C.md, 05_methods.md, 06_synthesis.md | E-07, E-11 | no; confidence High to Medium |
| 3 | E-11 said "the film carries essentially all the current", contradicting B-04; speculative "would change substantially" stated as fact | reworded; marked as not tested | group_E.md | E-11 | no |
| 4 | E-06 and E-12: the alternative "two electron-like channels also give a nonlinear Hall curve" does not hold for the observed curvature; "a sign change of the slope is not shown" was not the right test | rewritten (section 5); E-12 statement that hole-like transport at STO interfaces is unusual removed ([28] says it is common) | group_E.md, 05_methods.md, 06_synthesis.md | E-06, E-12 | no |
| 5 | E-09 substrate sheet conductance 10^-2 S (should be 8×10^-2 S) | corrected | group_E.md | E-09 | no |
| 6 | A-03 attributed to [30] a statement it does not make (no experimental bulk crystal) | reworded; C-002 status corrected | group_A.md, citations.json | A-03 | no |
| 7 | D-08: "reproduced only with 2.8 m0" | "needs m ≈ 2.6-3.2 m0"; masses of [30] (2.8 m0) and [59] (2.76 m0) stated; the same in the synthesis | group_D.md, 06_synthesis.md | D-08 | no |
| 8 | D-11 and the synthesis used only the preprint range of [30]; the published abstract says up to 9.9×10^-13 eV m | both stated; 1.2×10^-12 is about 20% above the published maximum | group_D.md, 06_synthesis.md, ref_30.md | D-11 | no |
| 9 | E-03: "[28] and [29] checked only by their abstracts"; [28] was read in full | corrected; 1/(4.007 Å)³ = 1.55×10^22 cm^-3 added | group_E.md | E-03 | no |
| 10 | Synthesis section 2 said Kohler scaling is shown (C-04 says it is not); methods Topic 4 the same | removed | 06_synthesis.md, 05_methods.md | C-01, C-04 | no |
| 11 | Synthesis said the 2 K resistivity is "five or more orders below the 300 K value" (RRR 3900 is 3.6 orders) and the mean free path is "tens of micrometres" (6-23 µm) | corrected | 06_synthesis.md | B-01, B-02, B-04 | no |
| 12 | Methods Topic 6 said the 2 K sheet conductance is "consistent with the film dominating (B-04)" (B-04 says the film cannot carry it), used ρ = 6×10^-8 Ω cm for 38 S (that is 14 S for 8.3 nm), and gave the fit range as "below 20 K" (the text says 2-200 K, the SI 2-250 K); Topic 3 said film dominance at 100-300 K is "well supported" | corrected | 05_methods.md | B-04, B-05, E-05 | no |
| 13 | Synthesis heading for D-10 said "contradicted" while the verdict is Partially Supported | reworded | 06_synthesis.md | D-10 | no |
| 14 | Non-verbatim quotations (A-08, D-04, B-06, B-08, ref_43, ref_28); C-03 claim text truncated; E-11 location | fixed (section 3) | group_A.md, group_D.md, group_B.md, 02_claims_registry.md, ref_43.md, ref_28.md | A-08, D-04, B-06, B-08, C-03, E-11 | no |
| 15 | Synthesis: E-07 confidence; the header said Phase 7 was not run; Appendix B statuses and Appendix C | updated; model row now lists the Phase 7 agent | 06_synthesis.md | E-07 | no |
| 16 | D-01, D-08, D-13: strongest replies not answered | sentences added (section 5) | group_D.md | D-01, D-08, D-13 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the statement marked as an error for C-002 (no experimental bulk crystal), and no remaining use of "1/1600", "well under 1%", "five or more orders" or "tens of micrometres".

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-004 (the theory of [45] is two-dimensional: D-01 literature remark; the verdict rests on the paper's numbers and on the opened sources), C-008 (A-03: that [33] is a theoretical study, which also rests on the opened [30]), C-009 (relevant work not cited; no verdict), C-011 (the LAO/STO mobility in E-13, which stays marked as not checked). The paper's own references [31], [41], [56]-[58] and [62]-[65] were not opened and are marked as not read where the blocks mention them; no Contradicted verdict and no Critical severity rests on an unverified source.
No verdict or severity changed in this phase. One confidence changed (E-07, High to Medium).
