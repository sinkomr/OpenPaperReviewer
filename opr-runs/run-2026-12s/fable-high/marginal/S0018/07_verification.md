# Verification log

Done in a fresh context: yes (a separate agent that had the phase files but not the reasoning behind them)
Web access: yes

## 1. Sources

Thirteen outside sources are cited in phases 1 to 6 (found by searching every phase file for citation ids, DOIs and arXiv numbers); each has an entry in `citations.json`. The record lookup matched twelve; the thirteenth (C-013) failed with HTTP 429 and was confirmed by a separate Crossref request and on the publisher page. Every source was fetched again in this phase. Nine were opened in full text (C-002 to C-008, C-011, C-013) and four as abstracts (C-001, C-009, C-010, C-012). The recorded quotation of each was found in the text fetched, and every statement the phase files attach to a source was compared with that text.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Yao and Li, Phys. Rev. B 101, 085120 (2020) | full_text | error | unsupported | patched in place: the C-10 block said the entropy in this source is not "defined from a 2 K zero"; the source integrates "from 2 K … up to 40 K". The sentence was rewritten. The verdict on C-10 rests on the paper's own figures and is unchanged |
| C-006 | Xu et al., Phys. Rev. B 108, 174432 (2023) | full_text | error | unsupported | patched in place: the same sentence made the same statement about this source, whose text does not give the lower limit of its entropy integral. The sentence now says that |

Valid: C-001, C-002, C-003, C-004, C-007, C-008, C-009, C-010, C-011, C-012, C-013 (11 sources).

Notes on valid sources:

- C-001 was reached only as an abstract (OpenAlex and Semantic Scholar). The publisher page returns HTTP 403 and two repository copies are on hosts this session may not reach. The review attaches only abstract-level statements to it, and those are supported.
- C-002: the arXiv listing serves v1. The fit there is over 100 < T < 300 K with a constant term; the transition, the 0.05 μB moment, the metamagnetic transitions at 10 and 30 kOe and the warning about the fitting range are as the review states. The words "heat capacity", "specific heat", "short-range", "broad" and "frustration" do not occur in the text, as E-07 and E-03 state.
- C-007: the recorded quotation is verbatim except that a reference superscript after "BCAO" is left out.
- C-013: the DOI embedded in the paper's hyperlink for reference [18] (10.1038/s41467-023-43626-3, read from the PDF's link annotations) returns 404 at Crossref; the printed reference matches the record of 10.1038/s41467-023-43858-z.

## 2. Numbers

Recomputed with a script kept outside the repository. Digitized readings were taken as the review gives them; the panels behind Critical and Major findings were cropped again from the PDF at 300 dpi and looked at.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-03; synthesis I-1 | gμBB/kB ≈ 29 K at 7 T, g = 6.2 | 29.2 K | 6.2 × 0.6717 K T⁻¹ × 7 T | yes |
| E-03; synthesis I-1 | \|θ\| ≈ 7–10 K from the saturation field | 7.3–9.7 K | spin-1/2 mean field: θ = −zJ/4 and gμBBs = zJ = 4\|θ\| (bipartite); gμBBs = 4.5J and θ = −1.5J, so 3\|θ\| (triangular); 29.2/4 and 29.2/3 | yes |
| B-05; E-03; synthesis I-1 | θ ≈ −9, −7, −6 K; μeff ≈ 5.6, 4.2, 4.4 μB; g ≈ 6.5, 4.8, 5.1 | −8.9, −6.8, −6.4 K; 5.59, 4.15, 4.41 μB; 6.45, 4.79, 5.09 | C = (T2 − T1)/(1/χ2 − 1/χ1), θ = T1 − C/χ1, μeff = √(7.998 C), g = μeff/√0.75, from the review's readings (0.2068, 0.1376; 0.1284, 0.0820; 0.148, 0.092) | yes |
| B-05 | readings shifted by ±0.003 move θ by ±2–3 K | −7.0 to −11.1 K (H ∥ a); −4.3 to −10.0 K (H ∥ c) | same formula, the two readings shifted in opposite directions | yes |
| B-05 | Curie constants 5.20, 3.32, 4.40 emu K mol⁻¹ | 5.20, 3.32, 4.40 | μeff²/7.998 | yes |
| E-03 | ratio (6–9 K)/(2.2–3.1 K) ≈ 2–4 | 1.9–4.1 | 6/3.1, 9/2.2 | yes |
| E-03 summary; synthesis sec. 1, I-1 | 6–10 K is "2–4 times" the anomalies | 1.9–4.5 | 6/3.1, 10/2.2 | in part; changed to "about 2–5" (correction 3) |
| E-03 | CaCoV2O7 has "the same ratio as here" | 6.5 there; 5.3–20.7 from the paper's numbers | 22.5/3.44; 21.2/4 to 45.5/2.2 | no; corrected (correction 2) |
| C-10; synthesis I-2 | Maxwell estimate −0.8 J mol⁻¹ K⁻¹ at 4.5 T | −0.80 | slope (0.1146 − 0.1461)/4 K = −0.00788; × (4.5 × 10⁴ Oe)²/2 = −7.97 × 10⁶ erg mol⁻¹ K⁻¹ | yes |
| C-10; synthesis I-2 | observed change −0.57 | −0.57 | 4.28 − 4.85; Fig. 3(d) again: curves end at 4.85 and about 4.3 | yes |
| C-10 | Cmag/T at 9.57 K rises from 0.10 to 0.21 | 0.10 and about 0.2 | Fig. 3(c), read again from the image | yes |
| C-03; C-04; synthesis I-3 | peak 6.0 J mol⁻¹ K⁻¹ = 0.72 R; limits 0.44 R = 3.65 and 0.51 R = 4.25 | 0.722 R; 0.439 R = 3.65; 0.512 R = 4.25 | 6.0/8.314; maximum of x² g e⁻ˣ/(1 + g e⁻ˣ)² for g = 1, and for g = 3 divided by two spins; Fig. 3(a) inset again: maximum at 6.0, three points below it | yes |
| C-03 | lattice term 0.005 J mol⁻¹ K⁻¹ at 2 K | 0.0048 | 1943.8 × [4.60 (2/251.13)³ + 6.67 (2/731.45)³] | yes |
| A-03 (Contradicted); A-04 | V = 569.5 Å³; 1.63 and 3.25 g cm⁻³; 23.7 and 11.9 Å³ per atom | 569.48; 1.626 and 3.252; 23.73 and 11.86 | triclinic volume formula; Z × 278.854/(0.60221 V); V/(12 Z) | yes |
| A-03 (Contradicted); A-04 | Co–O 2.57, 2.76, 2.76, 2.78 Å; two P–O per P at 1.72–1.80 Å; Co–Co 3.07 Å | 2.57, 2.76, 2.76, 2.78 (next 3.43); 1.73, 1.80 and 1.72, 1.77; 3.07 | metric tensor of the printed cell, inversion images, ±2 cells | yes |
| C-06 (Contradicted) | crossing at 3.9 K; maximum at 2.85 K | about 3.9–4.0 K; about 2.9 K | Fig. 3(c) and Fig. 2(e), read again from the images | yes |
| D-07; synthesis I-5 | M² from 3.2 to 9.7 μB²; 91 % | 3.17, 9.73; 91.4 % | 1.78², 3.12²; 1.92/2.1; Fig. 4(a) again: maxima near −2.2 and +3.0 T, zero crossing near 4.5 T, −0.12 % at 9 T | yes |
| synthesis I-3 (sentence added in this phase) | about 70 % of R ln 2 between the maximum and 9.57 K | 71 % | (4.85 − 2.8 × 0.27)/5.763 | — |
| B-06; synthesis sec. 2 (random) | 78 % and 97 % for free spins; 18 % measured | 77.8 %, 96.9 %; 17.7 % | tanh(6.2 × 0.6717 × B/4) for B = 1, 2 T; 0.55/3.1 | yes |
| C-07 (random) | 84 % of R ln 2; lattice 0.52 against magnetic 0.96 at 9.57 K | 84.1 %; 0.524, 0.96 | 4.848/5.763; Debye sum as above; 0.10 × 9.57 | yes |
| B-07 (random) | direction average 5.87 μB | 5.87 | √((6.45² + 5.15² + 5.93²)/3) | yes |
| A-06 (random) | axis and plane normal differ by 17° (a) and 26° (c) | 16.8°, 25.6° | arccos(V/(abc sin α)), arccos(V/(abc sin γ)) | yes |

Other values read off figures and looked at again: Fig. 2(a) 3.1, 2.5 and 2.1 μB at 9 T; Fig. 2(b) the 1.1 T peak with a loop beside it for H ∥ a and the zero-field peak for H ⊥ a,c; Fig. 2(d) the 0.1 T curve falling from about 0.30 to 0.21 below its maximum (stated 28 %, read here as about 30 %); Fig. 4(b) curves separating below about 6 K; Fig. 1(a), (b) octahedra in pairs, with unexplained dotted lines in (b). None disagrees with the review.

## 3. Quotations

All 46 claim texts were matched mechanically against the paper's text: 46 exact.

Every other quoted string of three words or more in the scrutiny blocks, the synthesis, the methods file, the registry and the reference files (173 strings) was matched against the paper's text and the texts of the sources fetched in this phase. 158 matched. Of the 15 that did not:

- Nine are not quotations: the match paired a closing quotation mark with the next opening one.
- Two are verbatim and were checked by hand: the Sec. I phrase quoted in E-10 ("a rare example of a strongly interacting and highly frustrated Co2+ magnet with pronounced magnetodielectric coupling"), which runs across the break between pages 1 and 2, and a registry quotation ending in an ellipsis that runs across the break between pages 6 and 7.
- One is the C-007 quotation in `04_references/ref_29.md`, verbatim except for the omitted reference superscript.
- Three were not verbatim and were corrected (corrections 5 to 7): "closely follows the magnetization" in the D-07 block, "broad maxima above TN" in section 6 of the synthesis, and "corner-sharing dimers on a nearly triangular lattice" in `04_references/ref_22.md`.

Not matched and left as it is: "somewhat more than a doublet" in the C-08 block, which is the review's own phrase set in quotation marks, not a quotation from the paper.

The quotations added in this phase ("whose microscopic origin remains to be clarified", Sec. III E, p. 7) were matched against the paper's text.

## 4. Consistency

`claims.json` was built from the registry and the blocks by the method's script, before and after the corrections: no problem and no warning. No claim differs in verdict, severity or confidence between its scrutiny block, Appendix A of the synthesis and `claims.json`. The totals line of the synthesis (21 Supported, 17 Partially Supported, 6 Unsupported, 2 Contradicted, 0 Cannot Evaluate) matches. Each of the nine Critical or Major claims appears in exactly one issue heading of section 3, and I-1, which holds two Critical claims and one Major, is under Critical. The table of section 9 agrees with the verdicts of the twelve headline claims.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-03 (Critical) | Weiss temperatures of −21 to −46 K are measured, nothing orders down to 2 K, and \|θCW\| over the lowest anomaly is 10–20, the usual index of strong frustration; fits at 100–300 K are what the comparison paper [32] also uses | yes, in the E-03 block: the paper's own 10–20 K data and its saturation field put the exchange scale at 6–10 K; [C-003] and [C-002] say why the high-temperature value is not the exchange scale; the comparison compound has a ratio of 6.5 and orders. Checked here: curvature of 1/χ near the maximum can only make the 10–20 K estimate of \|θ\| too large, so the argument does not depend on the two-point reading | none; severity re-rated Critical: no narrower statement about frustration is supported | — |
| E-04 (Critical) | The sentence offers a "natural" origin, not a demonstrated one, and the dimer network is the published structure | yes, in the E-04 block: the abstract and title state the origin as fact; no bond geometry, exchange constant or model is given; what is to be explained is not established (blocked by E-03) | none; Critical follows from a headline claim judged Unsupported | — |
| C-10 (Critical) | The abstract hedges ("suggesting"), and a published precedent [31] draws the same inference from the same observation | yes, in the C-10 block: the quantity is a window difference, Fig. 3(c) shows the weight moving above the window, and the Maxwell relation reproduces its size from the measured susceptibility; [C-005] reads the observation differently and [C-006] does not test it | none to the verdict; one sentence about the two precedents corrected (correction 1); severity re-rated Critical | — |
| C-03 (Major) | The maximum is low and rounded with a long tail to 8 K, unlike a λ anomaly, and most of the entropy is released above it | in part: the block answers the shape (one side is unmeasured, three points below the maximum). The entropy argument was not addressed | answered with evidence, under C-04 | — |
| C-04 (Major) | The sentence is hedged ("more likely"); most of R ln 2 is gained above the 2.2 K maximum, as in the cited γ-BaCo2(PO4)2; and the paper says the 2.22 K anomaly's origin "remains to be clarified", so it does not rule out a transition there | no | answered with evidence, added to the C-04 block and to I-3: the entropy gained above the maximum shows correlations above 2.2 K, not what forms below it; and Sec. III E, which states that caveat, also states "even in the absence of long-range magnetic order" as fact and calls the state a short-range-correlated ground state, so the conclusions go on to ignore the caveat and the rubric's rule for a stated limitation does not cap the finding at Minor. Verdict and severity unchanged | — |
| E-01 (Major) | "Suggest" is a hedge, and two probes agree that correlations develop | yes: the verdict is Partially Supported and grants exactly that; breadth, short range and the 4 K value are what is not shown | none; Major follows from a headline claim judged Partially Supported | — |
| A-04 (Major) | The structure is the published model of [22], refined against the powder pattern in Fig. 1(d) and drawn in Fig. 1(a), (b); a known structure need not be derived again | yes, in the A-04 block and Appendix C: the finding is that the paper documents the connectivity with no distance, angle or usable coordinate table, not that the description is wrong; the full text of [22] could not be opened, and the block says so | none; re-rated Major: the title's premise needs evidence it lacks (Table S1 as printed gives no CoO6 octahedra), which is more than a clarification. Confidence stays Medium because [22] was read only as an abstract | — |
| D-07 (Major) | "Follows" was meant as shared features: an even response, larger for the direction of larger magnetization, with a kink near the magnetization anomaly | yes, in the D-07 block: these are granted as the narrower statement; Δε changes sign while M rises monotonically, and for H ∥ c it is flat while M reaches 91 % of its 9 T value | none; Major follows from a headline claim judged Partially Supported | — |
| E-10 (Major) | "A platform for exploring" is a modest claim that large crystals of an effective spin-1/2 magnet with a magnetodielectric response satisfy | yes: the block grants that form and withholds only "frustrated", "strongly interacting" and "pronounced" | none | — |

No verdict, severity or confidence was changed in this phase.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The C-10 block said that in neither precedent is the entropy "defined from a 2 K zero as here". [C-005] integrates from 2 K; the text of [C-006] does not state its lower limit | Sentence rewritten: [C-005] also starts at 2 K but runs across its 27 K transition to 40 K with a measured lattice reference; [C-006] does not state the limit. Both sources set to `corrected` | `03_scrutiny/group_C.md`, `citations.json`, `06_synthesis.md` (Appendix B) | C-10 | no |
| 2 | The E-03 block called the ratio in CaCoV2O7 "the same ratio as here"; it is 6.5 against 5–21 from the paper's numbers | Reworded to give both numbers | `03_scrutiny/group_E.md` | E-03 | no |
| 3 | "2–4 times" was paired with an exchange scale of 6–10 K, for which the range is 1.9–4.5 | "about 2–5" in the E-03 summary, in section 1 and in I-1 of the synthesis; the block's own line for 6–9 K (2–4) is unchanged | `03_scrutiny/group_E.md`, `06_synthesis.md`, `claims.json` (summary) | E-03 | no |
| 4 | I-1 and I-3 of the synthesis described [C-002] and [C-003] more strongly than the sources read: "the same kind of fit" (the fit in [C-002] has a constant term), "the same energy scales", "has these features" (powder data there), "has to be taken at low temperature" | Reworded to what the sources report | `06_synthesis.md` | E-03, C-04 | no |
| 5 | D-07 block: a shortened phrase stood in quotation marks | Replaced by the verbatim phrase | `03_scrutiny/group_D.md` | D-07 | no |
| 6 | Synthesis section 6: "broad maxima above TN" in quotation marks is not verbatim | Quotation marks removed and the sentence reworded | `06_synthesis.md` | E-07 | no |
| 7 | `ref_22.md`: a paraphrase of the paper stood in quotation marks | Quotation marks removed | `04_references/ref_22.md` | A-04 | no |
| 8 | The defence for C-03, C-04 and E-01 (entropy gained above the maximum; the paper's own remark on the 2.22 K anomaly) was not answered | Answer added to the C-04 block and to I-3 | `03_scrutiny/group_C.md`, `06_synthesis.md` | C-03, C-04, E-01 | no |
| 9 | Appendix C listed the sources read as preprints without [5] | [5] added | `06_synthesis.md` | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. No source was removed; the one statement that was wrong about C-005 and C-006 no longer occurs in any phase file.

Note added after this phase by the context that wrote the review: the wording of the C-04 and E-03 blocks was shortened to fit the rubric's word budget, keeping the answer added in correction 8. No verdict, severity, confidence, basis or summary was changed, and `build_claims.py` and `validate_review.py` were run again afterwards with no problem reported.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Four sources were reached only as abstracts (C-001, C-009, C-010, C-012); the statements attached to them are within what the abstracts say. What could not be checked because the full text of C-001 (the paper's reference [22]) was out of reach: whether that source describes corner-sharing dimers on a nearly triangular lattice, its space group, and its atomic coordinates. This limits A-04 (confidence Medium) and is listed in Appendix C of the synthesis. The abstract of C-010 does not mention XPS, so the paper's use of [26] for XPS (A-05) was not judged.
