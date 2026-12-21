# Verification log

Done in a fresh context: yes (a separate agent that had the phase files, the paper and the method, not the reasoning behind the review)
Web access: yes, partial. Reachable in this run: Crossref, OpenAlex, Semantic Scholar and arXiv. Publisher sites were not reachable, so a source with no abstract in those services and no arXiv copy could be confirmed only as a record.

## 1. Sources

All 24 entries of `citations.json` match their Crossref records (first author, year, title) on the record lookup. Every source with access `abstract` or `full_text` was opened again in this run: fifteen abstracts through OpenAlex and the two arXiv copies (arXiv:1101.4737, arXiv:2405.10397) as full text. Each recorded quotation was found in the text opened and is within the 40-word limit (longest: C-005, 36 words). Three abstracts (C-001, C-012, C-013) carry LaTeX markup for symbols in the OpenAlex copy; the quotations give the same words with the symbols rendered.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-016 | Nogués and Schuller, J. Magn. Magn. Mater. 192, 203 (1999) [59] | metadata | could not open | — | stays unverified; no verdict rests on its content |
| C-017 | Biesinger et al., Appl. Surf. Sci. 257, 2717 (2011) [48] | metadata | could not open | — | stays unverified |
| C-018 | Demirci et al., J. Supercond. Nov. Magn. 25, 2591 (2012) [76] | metadata | could not open | — | stays unverified |
| C-019 | Roy, Singh, Kumar, J. Mater. Sci.: Mater. Electron. 34, 762 (2023) [20] | metadata | could not open | — | stays unverified |
| C-020 | Singh and Kumar, J. Mater. Sci.: Mater. Electron. 33, 24942 (2022) [14] | metadata | could not open | — | stays unverified |
| C-021 | Singh, Yadav, Khiangte, J. Magn. Magn. Mater. 629, 173222 (2025) [9] | metadata | could not open | — | stays unverified |
| C-024 | Han et al., Erratum, Appl. Phys. Lett. 118, 189902 (2021) | metadata | could not open | — | entry added in this phase (see correction 5); the review uses only the existence of the erratum, which the record shows |

For C-016 to C-021, OpenAlex, Semantic Scholar and Crossref were each asked for an abstract by DOI and hold none.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-014, C-015, C-022, C-023 (17 sources). No source was found to be misattributed, unsupported or nonexistent. One sentence of the synthesis attached more to C-006 than that source says; it was reworded (correction 3) and the source stays valid for the statement as now written.

Sources named without a citation id: the Phase 1 table lists further references of the paper ([8], [17], [24], [44], [50], [52], [55], [57], [77]) with a record check only. The review attaches no statement to their content, so they have no entry, with one exception: the erratum to [24] is a source this review found and cites, and now has the entry C-024.

## 2. Numbers

Values read from figures were read again from 300 dpi crops in this run; where a row depends on one, the last column says whether the new reading agrees.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, I-1: oxide thickness and Co consumed | 1.96 nm; 1.11 nm | 1.957 nm; 1.112 nm | 1.2 nm × ln(1 + 1.76 × 70/30) = 1.2 × ln 5.107; ÷ 1.76 | yes |
| B-03, I-1: same with a 10% metallic share | 3.4 nm; 1.9 nm | 3.39 nm; 1.93 nm | 1.2 × ln(1 + 1.76 × 90/10) = 1.2 × ln 16.84; ÷ 1.76 | yes |
| B-03: limit of three mean free paths; 12% of d | 3.6 nm; ± 0.25 nm | 3.6 nm; 0.24 nm | 3 × 1.2; 0.123 × 1.957 | yes |
| B-01, I-1: metallic share of the Co 2p3/2 area in Fig. 5b | about 10% (7–15%) | 6–9% | pixel integration of the blue (metallic) and olive (main Co²⁺) curves above the baseline of a 300 dpi crop; metallic line 1.25 eV wide and 0.4 of the main line's height | yes, at the low end of the stated range; a smaller share strengthens the finding |
| B-01, I-1: metallic share of the peak heights in Fig. 5b | 25–29% | 27–29% as a share of the two summed heights; 0.37–0.40 as a ratio of the heights | heights 227 and about 590 px | yes as a share; the wording "ratio" was corrected (correction 4) |
| C-05, I-1: inactive Co per stack at 300 K | 2.6, 3.5, 4.0, 2.7 nm | 2.59, 3.48, 3.96, 2.66 nm | 2 tCo (1 − MS/1422), MS = 503, 804, 953, 1233 | yes |
| C-05: same at 175 K | 2.4, 3.4 (3.1), 3.9, 2.4 nm | 2.43, 3.44 (3.14), 3.89, 2.38 nm | MS = 558, 811 (863), 961, 1253 | yes |
| C-05: MS read from Fig. 7a | 558, 811, 961, 1253 (175 K); 503, 804, 953, 1233 (300 K); ± 5 | 557, 810, 959, 1252; 502, 803, 951, 1233 | axis: 400 at pixel row 735, 1200 at row 124 | yes, within ± 5 |
| C-05: MS predicted by 2.6 nm for the 4 and 6 nm stacks | 960, 1114 | 960, 1114 | 1422 × (1 − 2.6/8); 1422 × (1 − 2.6/12) | yes |
| C-05, I-1: refit of Eq. (2) at 300 K | δ = 0.80 ± 0.17 nm; 4δ ≈ 3.1 nm; δ ≈ 1.05 nm with tox in the model | slope 1429 ± 97, intercept −2289, δ = 0.801 ± 0.167 nm; 4 × 0.777 = 3.11 nm (3.2 nm with the refitted δ); 2 × 0.801 − 0.55 = 1.05 nm | least squares of MS·tCo on tCo, four points; δ = −intercept/(2 × slope) | yes |
| C-03: slope and residuals | 1429 ± 97; about −210, −560, +440, +330 | 1429 ± 97; −209, −564, +438, +334 | same fit | yes |
| C-06, I-1: XRR totals above nominal | 2.1 and 3.1 nm | 2.1 and 3.1 nm | 11.1 − 9; 16.1 − 13 (inset table of Fig. 3b, read again) | yes |
| E-04, I-3: thickness ratios from Table 1 | 1.9 and 3.7 | 1.91 and 3.73 | 4.2/2.2; 8.2/2.2 | yes |
| E-04, I-3: predicted shifts | 25 and 13 Oe | 25.1 and 12.9 Oe | 48/1.91; 48/3.73 | yes |
| E-04: the paper's ratios fit a 3 nm stack | 3.7 and 7.1; 14 and 7 Oe | 3.65 and 7.13; 14.3 and 7.1 Oe | 4.2/1.15, 8.2/1.15 with 3 − 1.85 = 1.15; 50/3.5, 50/7 | yes |
| E-04 (added in this phase): shifts of the 6 and 10 nm stacks at 250–380 K | within ± 5 Oe | +2, −5, 0 and +4, −3, 0 Oe | read from Fig. 11 | agrees with the values in the E-02 block |
| E-03, I-3: moment share of the bottom layer, 4 nm stack | 60% | 60% | 3.3/(2.2 + 3.3) | yes |
| E-03, I-3: coercivity enhancement | ninefold | 8.9 | 1134/127 | yes |
| E-03, D-09, I-2: single-stage reversal of the 4 and 6 nm loops at 175 K (Fig. 6a) | one transition at 1.1 kOe and at 0.42 kOe | 4 nm: flat branch to about 0.5 kOe, reversal between about 0.8 and 1.3 kOe, no low-field step larger than about 10% of the swing; 6 nm: one step at 0.41 kOe | zoomed crop, scaled by the tabulated 1134 Oe | yes |
| D-09: moment shares of the layers | 40:60 (4 nm); 44:56 (6 nm) | 40:60; 44:56 | 2.2/5.5; 4.2/9.5 | yes |
| D-09, I-2: step heights in Fig. 9 | 4 nm: 72 and 73 px; 6 nm: 79 and 37 px, 43 px slow rise | 4 nm: about 70 and 73; 6 nm: about 79, 37 and 40 | read from the crop of Fig. 9a–d | yes, within ± 5–8 px |
| D-06, I-2: 6 nm lower rise | starts near 125 K, about 60% complete by 175 K | starts at 115–125 K; 60–75% complete by 175 K | same crop, 2.11 px per kelvin | yes, within the reading uncertainty |
| Others, chosen at random: | | | | |
| D-08: crossings of 200 Oe | log: 242, 234, 214, 187 K; linear: 245, 245, 226, 193 K | 242, 234, 214, 187; 245, 245, 226, 193 | 175 + 75 × ln(HC175/200)/ln(HC175/HC250); 175 + 75 × (HC175 − 200)/(HC175 − HC250) | yes |
| C-02: change of MS, 175 to 380 K | 11%, 1.6%, 1.0%, 2.3% | 11.1%, 1.6%, 1.0%, 2.3% | (558 − 496)/558 and so on | yes |
| F-02: share of the oxide | 42% of 2.6 nm; 35% of 3.1 nm | 42.3%; 35.5% | 1.1/2.6; 1.1/3.1 | yes |
| A-09: exchange length | 5.8 nm | 5.77 nm | √(1.5 × 10⁻¹¹ / 4.5 × 10⁵) m | yes |
| E-03: interfacial energy | 0.015 erg cm⁻² | 0.0150 | 48 × 1422 × 2.2 × 10⁻⁷ | yes |
| C-04: ratio of fit error to the claimed change | about seventeen | 17 | 0.17/0.010; refit gives δ = 0.787 ± 0.187 (175 K) and 0.801 ± 0.162 (380 K) | yes |

No number of the review failed to reproduce.

## 3. Quotations

All 46 claim texts were compared with the paper's text by `build_claims.py`: 34 match exactly, 3 match as words only (A-01, C-01, E-04) and 9 are not found by the plain match (A-02, A-09, B-01, B-04, B-05, B-06, B-07, D-10, F-02). For these twelve, every run of three words was searched for separately; the only runs not found sit where the extraction interleaves the two columns, breaks a line or a page, or drops a symbol (for example "X–ray", "√", "Néel"). The three that belong to Major findings were read by eye in the paper's text and are verbatim and correctly located: B-05 (Sec. 3.1.3, p. 4), B-06 (Sec. 3.1.3, p. 4) and E-04 (Sec. 3.2.3, pp. 9–10, across the page break). The other nine were not read word by word.

Other quotations behind Major findings, found verbatim by search: "Co–Si intermixing is expected [20]" (p. 1); "interdiffusion creates magnetically disordered interfacial regions [14, 20]" (p. 1); "not the Si/Co interface" (p. 3); "Which step belongs to which layer cannot be decided from these data" (p. 9); "tentatively attribute" (p. 8); "uncontrolled remanent state" and "open" (p. 10); "should be checked against capped references" and "would also establish the sign of the bias and the oxide pinning in the present stacks" (Conclusion); "1–2 nm" (abstract), "about 2.2 nm" (p. 8), "only 2 nm" (Conclusion); "as for 3nm" in the text box of Fig. 12. The caption of Fig. 7 reads "fits of Eq. (2) with tox = 1.1 nm", and Eq. (2) as printed has no tox, as the review says.

## 4. Consistency

After the corrections below, verdict, severity, confidence and tier agree for all 46 claims between the scrutiny blocks, Appendix A of the synthesis and `claims.json` (compared by script). The ten headline claims are the ten rows of section 9. Each of the nine Major claims appears in exactly one issue heading of section 3. Every Supported claim is named in section 2 and no other claim is. The group summaries and the counts line match the blocks. No difference was found before the corrections either; the claim split changed the counts from 19 to 20 Supported and from 45 to 46 claims.

Not corrected: five scrutiny blocks are longer than the rubric's block length by a plain word count (B-01, C-05, D-08, E-03, E-04). Their content was checked, not shortened.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | The claim says "about"; the overlayer estimate is a standard one with its inputs stated, and Fig. 5a plots 71:29. | yes, in the B-03 block and I-1: the fit drawn in Fig. 5b gives the metallic line far less than 30% of the area (6–9% on this run's reading), which moves the result to about 1.9 nm of Co; no uncertainty is given. | none | — |
| B-05 | It is stated as an assumption, the stacks were handled alike, and the 2 and 10 nm stacks both lack 2.6 nm. | yes, in the B-05 block: a total moment cannot separate the oxide from the interface terms, and the 4 and 6 nm stacks lack 3.5 and 4.0 nm. Re-rated on the rubric's tests: a stated assumption would be Minor, but the paper says it was tested and its conclusion applies 1.1 nm to every stack without the caveat (Conclusion, p. 10; Table 1), so the headline C-06 needs evidence it lacks: Major. | none | — |
| B-06 | HF cleaning leaves an oxide-free surface, deposition was at room temperature, and any loss at Si/Co is absorbed in the fitted δ. | yes, in the B-06 and C-06 blocks: the paper itself expects intermixing there (p. 1), no measurement reaches that interface, and a loss absorbed in δ changes the split between the layers, which is the point at issue. Stated as "we take as sharp", but the conclusion's 1.1 nm asymmetry ignores it: Major. | none | — |
| C-05 | "≈ 2.6 nm" is approximate, MS has an error, and the fit is the best estimate over the series. | yes, in the C-05 block: the middle stacks differ by 0.9 and 1.4 nm, a 5% error on MS is 0.4 nm, and the fit itself gives 3.1 nm. This run added that the values printed in Table 1 give the same result without any figure reading, and that thicker-than-nominal Co moves the deficit the wrong way. The half of the sentence that does hold was split off as C-09. | answered with evidence; claim split | — |
| C-06 | The oxide is on the top layer only, so the top layer is thinner by the oxide's 1.1 nm whatever the common dead layers are. | yes, in the C-06 block: this needs equal Co/Ir dead layers and no loss at Si/Co, neither measured, and the oxide term itself is 1–2 nm. Headline, narrower form stands: Major by the headline rule. | none | — |
| D-09 | Two steps appear exactly in the two stacks where both layers carry comparable moments, and single steps in the other two; the body already says the assignment of steps to layers is open. | yes, in the D-09 block and I-2: the 175 K loops of both stacks reverse in one stage, which this run confirmed on Fig. 6a, and the single steps are explained after the fact (D-10). Appendix C states that a specialist may weigh sweep-rate effects differently. | none | — |
| E-03 | Co on CoO is the textbook exchange-bias pair; coercivity enhancement and shift vanish together below the Néel temperature; a bias can be set after zero-field cooling [70, 71]; the conclusion says field-cooled loops are still needed. | yes, in the E-03 block and I-3: no test separates the shift from an artefact, an unexplained −55 Oe appears in the 2 nm stack, the 4 nm loop reverses as a whole although 60% of its moment is in the layer away from the oxide, and the abstract states as fact what the body calls tentative. Both cited sources were opened again and say what the review reports. | none | — |
| E-04 | "3 nm" is a slip for 4 nm; with the right ratios the predicted shifts (25 and 13 Oe) are still of the size of the 20 Oe field offset, so dilution stands. | in part. The block gave the corrected predictions and the measured +7 and −10 Oe. It did not say how large the offset is for these two stacks. This run added it: at 250–380 K their shifts are within ± 5 Oe (Fig. 11), so an offset does not bring 25 Oe down to 7 Oe or turn +13 into −10 Oe. Re-rated: the dilution account is in the conclusion ("In thicker layers the pinning is diluted") and carries the thickness selectivity of E-03; it must be weakened to an untested possibility: Major. | answered with evidence | — |
| F-01 | The measurements form one consistent picture, and capped references are proposed as the next step. | yes, in the F-01 block and I-4: every sample has the oxide, the layers also differ in substrate and growth surface (p. 1), and consistency is not isolation. Headline, narrower form stands: Major. | none | — |

No verdict and no severity was lowered or raised. Both Contradicted verdicts (C-05, E-04) rest on locations in the paper, not on an outside source.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-05 carried one verdict (Contradicted) for a sentence whose second half holds, as its own block said; the rubric asks for a split. | First half stays C-05 (Contradicted, Major, High). Second half is the new claim C-09 (Supported, High). The C-05 block was rewritten for the shorter claim, with two checks added (Table 1 values alone; direction of the thickness error). | 02_claims_registry.md, 03_scrutiny/group_C.md, 03_scrutiny/group_B.md (cross-reference in B-05), 05_methods.md (P-15 row), 06_synthesis.md (section 2, I-1, Appendix A, counts), claims.json | C-05, C-09 | C-05 no; C-09 new, Supported. Counts: 20 Supported, 46 claims |
| 2 | E-04 did not answer the reply that the corrected predictions fall within the field offset. | Added the shifts of the 6 and 10 nm stacks at 250–380 K (within ± 5 Oe, Fig. 11) and Fig. 11 to the basis. | 03_scrutiny/group_E.md, 06_synthesis.md (I-3), claims.json | E-04 | no |
| 3 | A sentence in I-3 said that both [C-005] and [C-006] treat the reversed-field control as the way to exclude magnet remanence. Only C-005 does; C-006 names remanent field and minor loops as artefacts. | Sentence reworded to say what each source says. | 06_synthesis.md (I-3) | E-03 | no |
| 4 | "The ratio of the two peak heights is 25–29%" (Fig. 5b). The figure gives 25–29% as the metallic line's share of the two summed heights; the ratio of the heights is about 0.4. | Wording corrected. | 03_scrutiny/group_B.md (B-01 text and Summary), 06_synthesis.md (I-1), 05_methods.md (Topic 2), 00_extraction.md, claims.json | B-01, B-03 | no |
| 5 | The erratum to reference [24] was cited in Phase 1 and in section 6 of the synthesis without an entry in the citations table. | Entry C-024 added (record confirmed, status unverified) and cited at both places; Appendix B and Appendix C updated (seven unverified sources). | citations.json, 01_checklist_and_references.md, 06_synthesis.md | none | no |
| 6 | Citations table: the labels in `used_for` missed the synthesis for three sources; three notes did not say that the stored abstract carries markup. | `used_for` and notes completed for C-001, C-005, C-006, C-007, C-012, C-013. | citations.json | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was), every citation id used in the phase files has an entry in `citations.json`, and every entry is used.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them:

- C-016 [59], C-018 [76]: the paper's statements that coercivity enhancement and loop shift vanish together near the blocking temperature, and that the bias scales inversely with the ferromagnet's thickness (D-04, E-03, E-04). The review does not judge what these sources say; E-04 is judged on the paper's arithmetic.
- C-017 [48]: the Co 2p binding energies and line shapes of CoO (B-01, B-04). B-04 rests on the spectrum in Fig. 5b; the comparison with [48] is the paper's.
- C-019 [20]: the paper's own statement that Co–Si intermixing is expected (B-06). The review quotes the paper, not the source.
- C-020 [14]: the source of Eq. (2) (C-05). The review judges the equation as printed.
- C-021 [9]: the source of Eq. (1) and of the remark on oxidation and roughness (A-06).
- C-024: the existence of an erratum to [24], shown by the record; no claim depends on it.

No Contradicted verdict and no Major finding rests on an unverified source. The review has no Critical finding.
