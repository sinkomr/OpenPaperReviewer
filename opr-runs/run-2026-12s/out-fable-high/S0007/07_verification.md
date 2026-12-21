# Verification log

Done in a fresh context: yes. This phase was done by a separate agent in a fresh context. It had the method files, the paper and the files of phases 0–6, and had not seen the reasoning that produced them.
Web access: yes

Mechanical checks, run before any reading:

- `verify_citations.py citations.json`: 6 of 6 records match (arXiv identifier lookup: first author, year and title agree for C-001 to C-006).
- `build_claims.py … --paper paper_plain.txt --write`: 50 claims; claim texts 35 exact, 8 matched as words only, 7 not found; 0 problems, 15 warnings (all are these text-match warnings; see section 3).
- Search of phases 1–6 for outside sources: only C-001 to C-006 are cited as sources; all six are in `citations.json`. Works that the review names but did not open (the paper's refs. [25], [27], [38], [39], [51], [53], the Comment and Reply on ref. [52], the earlier preprint arXiv:2511.00803) are stated as not opened wherever they appear and carry no statement of the review.

How the sources were opened in this phase: the full texts are the arXiv copies downloaded earlier in this run (`refs/<id>/p.txt` and `p.pdf`); I read the passages in those copies. Records were confirmed again against the arXiv listing (all six) and Crossref (all six journal records: authors, journal, volume, article number or pages, year). I did not download the PDFs a second time.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Zhao et al., arXiv:1809.06944 (Phys. Rev. Lett. 122, 247001) | full_text | error, in one statement | unsupported | Patched in place. The quotation and the vortex-state reading are confirmed. The review also said that the mechanism the paper names for ref. [52] ("Lorentz force and pinning") "is not that of the source"; the source's description of vortex dynamics includes a "weak pinning effect", and only the Lorentz force is not named in the preprint. E-04, `ref_52.md` and the synthesis were reworded. The verdict on E-04 (Partially Supported, Cosmetic) stands. Status: corrected. |

Valid: C-001, C-002, C-003, C-004, C-006 (5 sources); C-005 is valid after the correction above.

Every quotation attributed to a source anywhere in phases 1–6 was matched against the source text, mechanically where possible and by hand where a line break, a superscript or a symbol defeated the match. All are verbatim. Two descriptions of sources were tightened without any error in the source record:

- C-003: the review called the estimate T_BKT = Tc0(1 − 4Gi) "dirty-limit"; the source gives the formula with the Ginzburg–Levanyuk number and does not use that label for it. The label was removed. The quotation "are unrelated to BKT-physics" refers in the source to the high-power regime above T_BKT; "above T_BKT" was added in B-08.
- C-004: B-14 said the source identifies "a long tail of R(T)" as a typical signature. The source names a marked rounding as the signature and says its inhomogeneous model gives "a marked tail above Tc". B-14 now says that.

Statements checked against each source beyond the recorded quotation: C-001 (cusp term with coefficient (N + β_L)e²/(2πh); susceptibility measurement; L_φ falling with temperature); C-002 (B_φ = ħ/(4eDτ_φ); joint AL + MT + WL fit with free coefficients; 7 nm film, Tc = 2.45 K, L_φ ≈ 223 nm; validity limits of the MT form); C-003 (R_N ≈ 4.1 kΩ; Gi formula; "within 1%"; "within 50 mK"; heating renders V(I) "very complex"; no WAL/WL-to-SF crossover in it); C-004 (abstract; rounding; scale where a = 3); C-005 (abstract; vortex dynamics); C-006 (the quoted sentence and its context).

## 2. Numbers

Constants used: e²/h = 38.74 µS; e²/(πh) = e²/(2π²ħ) = 12.33 µS; π³h/(7e²ζ(3)) = 95.1 kΩ.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03, I-1: normal-state R of B08D | 256.3 Ω at 82 K; 262.3 Ω at 90 K | 256.26; 262.34 | 193.89 + 0.7606·T (legend of Fig. S3a, re-read from the figure) | yes |
| D-03, I-1: measured R (plot read, Fig. 2h) | 234 ± 3 Ω; 255 ± 3 Ω | 233–234 Ω; 254.9 Ω | pixel calibration on the axis ticks of the 400 dpi crop, centre of the marker band at 82 and 90 K | yes |
| D-03, I-1: excess conductance at 82 K | 0.37 mS (0.32–0.43) | 0.371 (0.317–0.427) | 1/234 − 1/256.26; ± 3 Ω | yes |
| D-03, I-1: excess conductance at 90 K | 0.12 mS (0.07–0.16), computed with 254.6 Ω although 255 Ω was stated | 0.110 (0.064–0.156) | 1/255 − 1/262.34; ± 3 Ω | no: corrected to 0.11 mS (0.06–0.16) |
| D-03: in units of e²/h | about ten and three | 9.6; 2.8 | 0.371 mS and 0.110 mS over 38.74 µS | yes |
| D-03, D-04, I-1: excess over fitted cusp | about 140 | 140; 134 | 0.371 mS / 2.65 µS; 0.110 mS / 0.82 µS | yes at 82 K; reworded to "about 140 and 130" |
| D-03: reduced temperatures | 1.23–1.35 (B08D); 1.31 (B18) | 1.233, 1.353; 1.313 | 82/66.5, 90/66.5; 100/76.19 | yes |
| Group D header: B_SF | 9.4 T at 82 K for D = 10⁻⁴ m²/s | 9.43 T | 2k_B·T·ln(T/Tc)/(πeD), ln(82/66.5) = 0.2095 | yes |
| Group D header: MT against HLN at 0.8 T | below 1% | 0.28%, 0.11%, 0.03% at 80, 82, 90 K | [ψ(½+B_φ/B) − ln(B_φ/B)] against [ψ(½+B_φ/B) − ψ(½+B_SF/B) + ln(B_SF/B_φ)], B_φ = h/(8πe·l_φ²) from the panel labels | yes |
| Group D header: low-field form | Eq. (14) → Eq. (9) with α′ = G1 | same function and magnitude, opposite sign as printed | Eq. (14) → −G1·(e²/2π²ħ)[ψ − ln]; Eq. (9) as printed = +α′(e²/πh)[ψ − ln] (both equations re-read from the PDF) | corrected: "prefactor of magnitude G1", with the sign noted |
| D-05: sign of Eq. (9) | bracket 0.76, 0.036, 0.0004 at x = 0.1, 1, 10 | 0.762, 0.0365, 0.00042 | ψ(½+x) − ln x | yes |
| D-04: fitted values (labels of Fig. 2e–g) | α′ 3.76, 0.85, 0.15; l_φ 21.9, 27.5, 34.8 nm; factor 25, 5.7; +60% | same; 25.1, 5.67, +59% | labels re-read; 3.76/0.15, 0.85/0.15, 34.8/21.9 | yes |
| D-01, D-06: cusp at 0.8 T (plot read) | 6.7, 2.65, 0.82 µS | 6.8, 2.8, 0.86 µS | α′·12.33 µS·[ψ(½+x) − ln x] with the printed α′ and l_φ: a cross-check not in the review | yes, within 7% |
| D-11: B18 at 105 K | ΔG = −48 mS against G(0) ≈ 1/223 Ω = 4.5 mS "(Fig. 1d)" | −48 on an axis in mS (Fig. S2f re-read); G(0) ≤ 4.5 mS | Fig. 1d ends at 100 K with R ≈ 222 Ω and is still rising | value yes; source of the 223 Ω corrected |
| B-09, B-14, I-2: R_N needed by the estimate | 2.9, 9.5, 1.2 kΩ | 2.92, 9.51, 1.16 kΩ | (1 − T_BKT/Tc0)/4 × 95.1 kΩ for 0.877, 0.600, 0.951 | yes |
| B-09: one sheet at a few hundred ohms | T_BKT within about 2% of Tc0 | 0.9%, 1.1%, 2.1% | 4·R_N/95.1 kΩ for 222, 266, 500 Ω | yes |
| B-09, B-14: independent bilayers (not computed in the review) | "would approach the required scale" | 5.0 and 6.0 kΩ per sheet; T_BKT/Tc0 = 0.79 and 0.75 | 222 and 266 Ω × 22.7 bilayers (35 nm / 1.54 nm, spacing from recollection), square bar | the estimate does not exclude the claimed 0.88 and 0.60; text corrected (section 5) |
| B-08: fit window (plot read, Fig. 1e) | 1.3–2.6 mA, 0.3 decade | 1.24–2.64 mA, 0.33 decade | positions of the fit lines against the log axis ticks | yes |
| B-08: V/I at the top of the 68.5 K curve; right-panel top curve | ≈ 38 Ω; ≈ 50 Ω | 31–38 Ω; 48 Ω | V and I read against the log axes | yes |
| C-07, I-4: conductance against normal value | "two to five times" at 68–78 K | 5.3, 2.8, 1.25 | (193.89 + 0.7606·T)/R with R = 46, 88, 202 Ω at 68, 72, 78 K (78 K re-read from Fig. 2h) | no at 78 K: corrected |
| C-07: share of the conductance removed at 68 K | 11.5 mS of ≈ 22 mS | 11.5 of 21.7 mS | 1/46 Ω | yes |
| E-05, E-06, I-5: Fig. 3b at +1.7 T (plot read) | zero at 78 ± 1 K; minimum −0.17 Ω at 70 K; "positive and of its normal-state size" in 80–90 K | zero at 77.8 K; −0.17 Ω at 70 K; +0.16, +0.14, +0.12, +0.10, +0.08 Ω at 88, 86, 84, 82, 80 K | 500 dpi crop of Fig. 3b, axes calibrated on the tick labels (± 0.01 Ω) | crossing and minimum yes; "normal-state size" no: R_xy falls by half across the window. Corrected (section 5) |
| F-03, I-6: relative size of the cusp at T/Tc ≈ 1.24 | 6% against 0.2%, "thirty-fold" | 6.5% against 0.18%, 37-fold | 0.30 mS × 215 Ω; 7.5 µS × 234 Ω | reworded to "more than thirty-fold" |

Five others, chosen at random:

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01: Hall coefficient and density | 3.1 × 10⁻⁹ m³/C; 2.0 × 10²¹ cm⁻³ | 3.09 × 10⁻⁹; 2.02 × 10²¹ | R_H = 0.15 Ω × 35 nm / 1.7 T; n = 1/(e·R_H) | yes |
| C-03, methods Topic 7: D from Eq. (13) | 1.0 × 10⁻⁴ to 3.4 × 10⁻⁵ m²/s | 1.01 × 10⁻⁴; 3.37 × 10⁻⁵ | π·k_B·Tc/(2·1.78·e·B_c2), Tc = 66.5 K, B_c2 = 50 and 150 T | yes |
| B-12, section 4: τ_φ against ħ/k_B·T | 2 × 10³; 10²–10⁴ | 2.4 × 10³; 1.4 × 10² to 8.9 × 10³ | ħ/(k_B·75 K) = 1.02 × 10⁻¹³ s; 10⁻¹¹ s at 110 K, 10⁻⁹ s at 68 K | yes |
| B-10: difference of the two T_BKT | 0.79 K; 0.09 K with the SI value | 0.79; 0.09 | 66.85 − 66.06; 66.15 − 66.06 | yes |
| Methods Topic 2: sensitivity of ε | ε = 0.022 at 68 K; 1 K in Tc changes it by 70% | 0.0223; −67%, +68% | ln(68/66.5); ln(68/67.5), ln(68/65.5) | yes |

Figures looked at again in this phase, each for a value a Critical or Major finding rests on: Fig. 1d, 1e, 1f, 2b–h, 3 (panel b re-rendered at 500 dpi), S2, S3a, S5, S6, Tables S1–S2 and Eqs. (9) and (14). The colour reading of Fig. 3a (reversal near 60 K) agrees with what the panel shows on inspection and was not re-measured. The values of B06C in Fig. S4 (F-03) were not re-read.

## 3. Quotations

All 50 claim texts were compared with the paper's text by `build_claims.py`. 35 match exactly and 8 match as words only (A-03, B-03, C-01, C-03, C-04, C-05, C-06, D-05: split symbols such as "𝛼 ′" and "10−4 –10−6"). I checked the numbers of all eight by hand against `paper_plain.txt`; all are verbatim.

Seven claim texts were not found by the match. Those that belong to Critical or Major findings were checked by hand:

- B-08 (p. 4): verbatim. The superscripted symbol "T^α_BKT" between the two quoted parts is set on separate lines in the extraction; the claim text marks the omission with "…".
- B-09 (p. 4): verbatim; the same displaced superscript line interrupts the sentence in the extraction.
- B-14 (p. 6): verbatim; read in the rendered page. The left-column equations interleave with it in the extraction.
- C-07 (p. 6): verbatim; read in the rendered page (Eq. 14 interleaves with it).

The others not matched are B-05, B-07 and B-13, which belong to Minor findings. I happened to read all three while checking the passages above (B-05 spans the break between pp. 3 and 4; B-07 has a line-break hyphen in "high-current"; B-13 is interleaved with Eq. 16) and found them verbatim.

Quotations from the paper inside the blocks of Critical and Major claims were checked where they carry an argument: "layered VdW nature" (p. 4), "WAL-like" and "the functional form that describes it" (p. 5), "a WAL dominated regime" (SI p. 15), "Coexistence of superconducting fluctuation and WAL in BSCCO" (Table S1), "Coexistence of SF and WAL: Yes" (Table S3 headers and entry), "T_BKT ~ 66.15 K using the HN fit" (SI p. 12), "is no longer applicable" (SI p. 12). All are in the paper at the places given. Locations of all 19 Critical and Major claims were checked against the PDF pages; none was mislocated.

## 4. Consistency

After the repairs, a script compared verdict, severity, confidence, headline flag and tier of all 50 claims between the scrutiny blocks, Appendix A of the synthesis and `claims.json` (rebuilt from the registry and the blocks, not retyped): no differences. Each of the 19 Critical or Major claims appears in exactly one issue heading of section 3. The table in section 9 of the synthesis agrees with the verdicts of the nine headline claims.

Found and fixed: the summary line of `group_B.md` gave "7 Partially Supported, 7 Unsupported"; its blocks are 8 Partially Supported and 6 Unsupported. No verdict was involved. `citations.json` did not list D-11 under C-001, nor F-02 and F-07 under C-002, although those blocks cite them; added.

## 5. Defence pass

Severity of a headline claim is fixed by its verdict under the rubric (does not stand: Critical; stands in a narrower form: Major), so for the nine headline claims the question was whether the verdict is right. For the ten other Major claims the severity was rated again on the rubric's tests.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-03 | The linear normal state was fitted at 110–300 K and need not hold at 82–90 K, so the "excess" is not shown to be fluctuation conductance; and "does not exist" means "does not dominate the MC". | In part (Alternatives) | answered with evidence: the paper uses this line as G_normal in the SF fit of this same sample (SI p. 13) and its Eq. (1) assigns what exceeds it to SF; its AL term is non-zero at every temperature; it assigns T/Tc up to 1.31 to SF in B18. The weaker reading is D-04. Contradicted and Critical stand; basis is in the paper. | — |
| D-04 | The paper hedges: "WAL-like", HLN as "the functional form that describes it" (p. 5), and the introduction says a cusp alone does not establish WAL. | In part (the introduction was quoted; the p. 5 hedge was not) | answered with evidence: the sentence judged (p. 6: "quantum interference effects dominate"), the "WAL" band of Fig. 2h, "a WAL dominated regime" (SI p. 15) and Table S3 state the mechanism without the hedge; under the hedge the statement is D-01, which is Supported. Added to the block and to I-1. Unsupported stands. | — |
| D-05 | α′ of order one-half is what WAL gives. | yes (5.7-fold change in 8 K; unknown geometry; sign of Eq. 9, re-derived here from the printed equation) | none. Re-rated Major: the quantitative criterion for the WAL window is not one. | — |
| D-07 | The sentence only says "suggest". | no | answered with evidence: Table S1 lists the coexistence as the first observation of the work and Table S3 enters it as "Yes" for three films. Major stands. | — |
| D-11 | The mS unit of Fig. S2f is a labelling slip. | yes (both readings are followed through) | none, apart from the source of G(0). Major stands. | — |
| C-02 | Bi-2212 is electronically layered, so two-dimensional formulas apply whatever the film thickness. | no | answered in part, and confidence lowered from High to Medium: the paper argues from film thickness, not from layers (p. 4), and if the bilayers are the 2D units the prefactors count layers, which removes the test of α′ against unity in another way. An expert could still weigh the thickness test differently; the verdict and severity stand. | p. 4 (the paper's own criterion); Fig. 2d–g labels |
| F-02 | "At most" makes the interference statement a bound. | yes | none | — |
| B-06 | The abstract says only "signatures consistent with" BKT. | yes (B-09, methods Topic 5); the sentence judged says "implies" | none. Major stands. | — |
| B-08 | The number does follow from the stated procedure. | yes (verdict is Partially Supported for that reason) | none to the verdict. The supporting statement that V/I was "most of the normal resistance" was wrong (38 Ω against 222 Ω) and was replaced by what Fig. 1e shows: V/I rises from about 10 Ω to about 38 Ω along the fitted curve. | — |
| B-09 | Two different analyses give the same temperature; the layered material makes large T_BKT–Tc separations natural. | In part | answered with evidence and one argument withdrawn: the estimate taken from [C-003] was used to say the separations are "10 to 30 times" too large. For independent bilayers of a square bar it gives T_BKT/Tc0 ≈ 0.75–0.8, between the two claimed values, so it does not test the claim. The blocks, I-2, methods Topic 5 and Appendix C now say that. The verdict rests on the rest: no uncertainties, three versions of one value, an exponent from the high-current end, no stiffness, inhomogeneity not excluded. Partially Supported stands. | — |
| B-11 | Quasi-two-dimensionality of Bi-2212 is common knowledge. | yes (the claim is that these data demonstrate it) | none | — |
| B-14 | As for B-09: bilayers make a wide regime possible. | In part | argument withdrawn from the summary line as for B-09. Unsupported, Major, Medium stand on the extrapolation 15 K below the fit window, the 33 K of Table S3 and the absence of any second probe for this film. | — |
| D-09 | At 2 K the control does show no WAL-like feature, and Table S3 says so. | yes (narrower form stated: one film, one temperature, opposite sign) | none | — |
| D-10 | SI p. 15 says the cusp of the superconducting films arises from superconductivity and its fluctuation regimes. | yes (this is the reading the review reaches) | none | — |
| C-07 | The abstract's last sentence already names "superconducting-fluctuation and vortex-dynamics physics" together. | yes (F-02) | none to the verdict; the "two to five times" figure was corrected (1.25 at 78 K). | — |
| F-01 | As for C-07. | yes | none | — |
| E-05 | The paper itself cites ref. [52] and vortex dynamics on p. 6; it does not claim a new mechanism. | no | answered with evidence: p. 6 also states a change from hole-like to electron-like carriers and "a breakdown of simple single-band transport", and the abstract speaks of "the dominant carrier response"; the two panels of Fig. 3 disagree by about 20 K. The block and I-5 now acknowledge the paper's own citation of the vortex account. Partially Supported stands. | — |
| E-06 | By Fig. 3b the Hall resistance starts to fall inside the 80–90 K window and reverses 2 K below it, so the two features do appear together. | no: the block said the Hall resistance in the window was "of its normal-state size" and the window had "an ordinary Hall effect" | verdict lowered from Unsupported to Partially Supported; confidence from High to Medium; severity stays Major. | Fig. 3b (p. 6): R_xy(+1.7 T) = +0.16, +0.10, +0.08 Ω at 88, 82, 80 K and zero at 78 K, against the 80–90 K band of Fig. 2h. The narrower statement that survives: in one film the two features set in over the same 10 K. A link beyond proximity to the transition, and the "restructuring", are still not shown, so the conclusion must be narrowed. |
| F-03 | The sequence of regimes is reproduced; boundaries need not scale with T/Tc. | yes (qualitative agreement is granted) | none. Re-rated Major: the same reduced temperatures are SF in one film and WAL in the other, which bears on the Critical issue. | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Excess conductance at 90 K computed with 254.6 Ω where 255 Ω was stated | 0.11 mS (0.06–0.16); ratio "about 140 and 130" | group_D, synthesis (summary, I-1) | D-03 | no |
| 2 | "Eq. (14) reduces to Eq. (9) with α′ = G1" ignored that Eq. (9) as printed has the opposite sign; B_φ used without saying the paper does not define it | "prefactor of magnitude G1", sign noted; B_φ referred to [C-002] | group_D header, synthesis I-1, methods Topic 3 | D-03, D-04, D-05, D-07 | no |
| 3 | The paper's own hedge ("WAL-like") was not answered | Answer added | group_D (D-04), synthesis I-1 | D-04 | no |
| 4 | The "suggest" of the coexistence sentence was not answered | Table S1 entry added | group_D (D-07) | D-07 | no |
| 5 | G(0) of B18 at 105 K attributed to Fig. 1d, which ends at 100 K | Reworded | group_D (D-11) | D-11 | no |
| 6 | "At the fitted currents the film is most of the way to its normal resistance" (38 Ω against 222 Ω) | Replaced by the rise of V/I along the fitted curve | group_B (B-08), synthesis I-2, methods Topic 5 | B-08 | no |
| 7 | The estimate from [C-003] was said to make the claimed separations "10 to 30 times" too large; label "dirty-limit" not in the source | Reworded: decisive only for a single sheet; label removed | group_B (B-09, B-14 and its summary line), synthesis I-2 and Appendix C, methods Topic 5, ref_24, citations.json note | B-09, B-14 | no |
| 8 | [C-004] described as naming "a long tail" as a typical signature | Reworded to what the source says | group_B (B-14) | B-14 | no |
| 9 | Quotation from [C-003] given without "above T_BKT" | Added | group_B (B-08) | B-08 | no |
| 10 | Layered-material reply not addressed; stray ",." | Reply addressed; confidence High → Medium | group_C (C-02), synthesis Appendix A | C-02 | no (confidence only) |
| 11 | "Two to five times its normal value" at 68–78 K; 78 K is 1.25 | Values given per temperature | group_C (C-07), synthesis I-4 | C-07, F-01 | no |
| 12 | Hall resistance in the 80–90 K window described as of normal-state size; "ordinary Hall effect" | Re-read from Fig. 3b; block rewritten; header reading extended | group_E (header, E-05, E-06, summary counts), synthesis I-5 heading and text, Appendix A | E-05, E-06 | yes: E-06 Unsupported → Partially Supported, confidence High → Medium; severity unchanged |
| 13 | Paper's own citation of the vortex account (p. 6) not acknowledged in E-05 | Acknowledged | group_E (E-05), synthesis I-5 | E-05 | no |
| 14 | Mechanism of ref. [52] said not to include pinning | Reworded | group_E (E-04), ref_52, synthesis sections 4 and 6 and Appendix B, citations.json (C-005 corrected) | E-04 | no |
| 15 | "Thirty-fold" for a ratio of 37 | "more than thirty-fold" | group_F (F-03), synthesis I-6 | F-03 | no |
| 16 | "All plotted ΔG(B) curves are exactly even in field" stated more firmly than checked | Softened: the residual of Fig. S6 is exactly even; the curves look even | methods Topic 1 | — | no |
| 17 | Verdict counts in the Group B summary | 8 Partially Supported, 6 Unsupported | group_B | — | no |
| 18 | `used_for` lists incomplete | D-11 added to C-001; F-02, F-07 to C-002 | citations.json | — | no |

Severity changes: none. Verdict changes: one (E-06). Confidence changes: two (C-02, E-06).

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. The one source with an error (C-005) was corrected in place, and a search of the files of phases 0–6 for the old wording ("not the source's", "not that of the source", "dirty-limit", "most of the normal resistance", "ordinary Hall effect", "normal-state size", "1/254.6", "1/223") finds none of it.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Six sources, all opened as full-text arXiv preprints; five confirmed, one corrected.

Left as found, and noted for a reader:

- Several scrutiny blocks are longer than the rubric's limits by a plain word count of the whole block (B-08, C-02, C-07, D-04, D-05, E-06, F-03). Four were already over before this phase. The validator does not check this and the blocks were not cut further.
- D-04 is judged Unsupported because the registry separates the quality of the HLN fit (D-01, Supported) from the mechanism. A reader who takes the two together would call the pair Partially Supported.
- Two details rest on recollection and are marked as such where they appear: the bilayer spacing of Bi-2212 (used only to show that the BKT estimate does not decide) and the scale of dephasing times. No verdict rests on either.
- `run.json`: only `review.finished`, `review.citation_verification` and `review.verification_context` were set in this phase.
