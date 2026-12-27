# Verification log

Done in a fresh context: yes (a separate agent that had the skill files and the review files but not the reasoning behind them)
Web access: yes (Crossref, arXiv, publisher abstract pages for the sources; the paper itself was re-read from its PDF)

## 1. Sources

Sources whose result is error or could not open. No source was found to be an error: none is misattributed, unsupported or nonexistent as the review uses it.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Sun et al., ACS Nano 16, 20272 (2022) [ref 46] | metadata | could not open | none | stays unverified; B-07 is judged on C-001, C-003, C-004 and the paper's own SI-2d, and the note on ref 46 in section 4 of the synthesis now says "by its title, record only" |
| C-013 | Muller and Burkard, Phys. Rev. B 19, 3593 (1979) [refs 33, 58] | metadata | could not open | none | stays unverified; C-07 and D-07 rest on C-007 and SI-3 |
| C-014 | Sakudo and Unoki, Phys. Rev. Lett. 26, 851 (1971) [refs 32, 59] | metadata | could not open | none | stays unverified; as for C-013 |
| C-015 | Zhou et al., Nanoscale 7, 8695 (2015) [ref 21] | metadata | could not open | none | stays unverified; background only, no verdict uses it |
| C-018 | Late et al., ACS Nano 6, 5635 (2012) [ref 55] | metadata | could not open | none | stays unverified; B-10 no longer says anything about its content |
| C-019 | Novoselov et al., PNAS 102, 10451 (2005) [refs 36, 53] | metadata | could not open | none | stays unverified; as for C-018 |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-016, C-017 (13 sources). Each was re-opened in this phase (arXiv full texts for C-001, C-006, C-007, C-008, C-009, C-017; Crossref abstracts for C-002, C-003, C-010, C-011, C-016; publisher abstract pages for C-004 and C-005) and the quotation in `citations.json` was found in it. `verify_citations.py` matched the record of all 19 (first author, year, title; four titles contain markup and were compared by hand). No correction or retraction was reported.

Two points on what a "confirmed" source supports:
- C-002, C-010 and C-016 give no SS or mobility value in their abstracts. They are confirmed only for the narrow statement the review attaches to them (C-002: "tens of cm2/Vs"; C-010: SS is normally linear in temperature; C-016: the devices are bilayer).
- C-003 and C-004 (the basis of the Critical finding G-02) were read at abstract level. Both abstracts state the SS values quoted (11.7 mV/decade, 66 mV/dec) and the Nature abstract states the 1e8 on/off ratio at 1 V.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03 | 407.76 - 383.04 = 24.72 cm-1 | 24.72 | subtraction | yes |
| A-02 | 42 nm is about 65 layers | 64.6 | 42 / 0.65 | yes |
| B-03 | 0.54 nF/cm2 (STO, 500 µm, eps 306); 11.5 nF/cm2 (SiO2, 300 nm); ratio 21 | 0.542; 11.51; 21.2 | 8.854e-12 x 306 / 500e-6; 8.854e-12 x 3.9 / 300e-9 | yes |
| B-09, C-01 | Cg 0.1 and 0.3 pF = 26 and 77 nF/cm2 (SiO2 equivalent 135 and 45 nm) over L x W = 3.9e-10 m2 | 25.5 and 76.6 nF/cm2; 135 and 45 nm | 25.5e-6 x 15.36e-6 = 3.917e-10 m2; C / area; 8.854e-12 x 3.9 / C | yes |
| B-09 | mobility 50 cm2/Vs (Cg 0.1 pF), 17 cm2/Vs (0.3 pF), at 7.7 nA/V, VSD = 10 mV | 50.1; 16.7 | (L/W) x slope / (Cg_areal x VSD) | yes |
| B-04 | 1.5 µA more from the back gate needs about 45 V | not reproducible as first written ("more than 30 V" from a 0.85 µA change over 60 V) | 0.7 µA at 0 V, 1.45 µA at +30 V, convex, about 0.04 µA/V near +30 V: 0.7 µA more needs about 15 V beyond +30 V | corrected in B-04; verdict unchanged |
| C-03 | 0.056/3 against 0.031/30, a factor of 18 | 18.1 | 0.01867 / 0.001033 | yes |
| D-08, D-06, D-13, SI-3 | Barrett eps: 306 (300 K), 1050 (110 K), 1754 (77 K), 23,500 (10 K), 2600 (60 K), 9100 (30 K); factors 3.4 (110 K) and 6.6 (70 K) against 300 K; 77-fold from 300 K to 10 K | 306; 1050; 1754; 23,546; 2606; 9108; 3.43; 6.65; 77.0 | eps = C / (T1/2 x coth(T1/2T) - T0), C = 8.05e4 K, T1 = 84 K, T0 = 38.6 K | yes |
| D-10 | SS / (ln10 kT/q): 10.8 (300 K), 9.8 (250), 10.4 (200), 13.8 (150), 16.7 (110), 23.8 (80), 23.5 (60), 23.9 (40), 34 (20); 43 mV/dec at 20 K if the ratio stayed 10.8 | 10.8, 9.8, 10.4, 13.8, 16.7, 23.8, 23.5, 24.6, 34.1; 42.9 mV/dec | SS values re-read from Fig. 3d at 600 dpi (0.632, 0.484, 0.413, 0.410, 0.364, 0.378, 0.280, 0.195, 0.136 V/dec) divided by 59.5 x T/300 mV/dec | yes (the 40 K ratio is 24.6, read as 23.9; no effect) |
| D-03, D-06 | Vth +0.55 V (60 K) to +0.2 V (20 K), 0.35 V; -4.3 V (250 K); -3.4 V (300 K) | +0.56, +0.22, -4.29, -3.41 | re-read from Fig. 3d at 600 dpi, +-0.15 V | yes |
| D-06, G-04, I-2 | on-current at VLG = +2 V falls about 400 times, from 9e-8 A (300 K) to 2e-10 A (20 K) | about 250 times, from 5e-8 A to 2e-10 A (500 times from the 150 K value of 1e-7 A) | Fig. 3b at 600 dpi, log axis 157 px per decade: RT trace ends at 5e-8 A, not 9e-8 A (the 9e-8 A trace is 200 K) | no; corrected everywhere (Phase 0 reading, D-06, G-04, synthesis I-2); the conclusion drawn is unchanged |
| Phase 0 Q-19, synthesis section 4 | RT current 45 nA in Fig. 2c against about 85 nA in Fig. 3b | about 45 nA and about 50 nA | same reading of Fig. 3b | no; the "disagreement" was a misread trace; withdrawn |
| D-09, B-11, I-2 | Fig. 3c: calculated 0.1 pF (300 K), 0.55 pF (100 K), 8.4 pF (10 K); simulated 0.3, 1.0, 11 pF; calculated rise about 80-fold | 0.1, 0.55, 8.4; 0.33, 1.0, 11.1; 84-fold | re-read from Fig. 3c at 600 dpi (60 px per pF) | yes (the 300 K values are at the reading limit, +-0.05 pF) |
| E-01 | 40 K mobility about 1 cm2/Vs from slope 3 nA/V and Cg 2.2 pF | 0.89 | (L/W) x 3e-9 / (2.2e-12 / 3.917e-10 x 0.01) | yes |
| E-05, I-5 | 71.44 to 3.19 cm2/Vs, 22-fold | 22.4 | division | yes |
| G-02 | SS of 641 mV/dec is 10 to 55 times 66 and 11.7 mV/dec | 9.7 and 54.8 | division | yes |

## 3. Quotations

All 57 claim texts were matched against `paper.txt` by `build_claims.py`: 42 exact, 7 matched as words only (symbols and units: A-03, B-09, B-11, C-03, C-07, E-01, E-03), 8 not found (B-02, B-04, B-08, D-03, D-04, D-05, D-06, G-09). The 15 were compared by hand with the PDF text and are verbatim apart from the typeset symbols (italic V with subscripts, the "~" sign, a line-end hyphen in "shortchannel" and the reference numbers attached to the sentence). Locations were checked mechanically against the text of each PDF page (page of the first and last words of every claim); the unmatched ones (A-01, A-02, A-03, B-03, B-04, B-06, B-08, D-03, D-04, D-05, D-11, E-01) were located by key words. Every verbatim quotation of the paper in phases 1 to 6 was matched against the paper text and the sources read; the ones that failed the match were symbol differences or the following:
- 06_synthesis, summary of I-5: "high mobility across the whole range" was a paraphrase in quotation marks; now the verbatim "high carrier mobility across the entire temperature range studied".
- 06_synthesis, section 4: "insulating MoS2" was a paraphrase; now "increasingly insulating nature of MoS2".
- 03_scrutiny/group_D, D-13: "particularly below 30 K" was a paraphrase; now "particularly below the Curie temperature Tc ~ 30".
- 05_methods, Topic 7: "increase from 300 K" was a paraphrase; now the verbatim sentence.
- 02_claims_registry, A-01: the location read "Fig. 1 caption text"; the sentence is body text that opens with "Fig 1." and is now so described.
The captions quoted for SI-2 and Fig. 3 (including the typo "woithrespect") were checked against the PDF.

## 4. Consistency

The Appendix A table of the synthesis, the claim blocks and `claims.json` (built from the registry and the blocks with `build_claims.py --write`) agree on tier, verdict, severity and confidence for all 57 claims, after the changes in section 6. The counts line (17 Supported, 28 Partially Supported, 7 Unsupported, 5 Contradicted; 1 Critical, 15 Major) agrees with `claims.json`. Each Critical or Major claim is in exactly one issue heading.

## 5. Defence pass

Re-rating on the rubric's tests alone, after reading the paper again. The headline rule fixes a headline claim at Major when a narrower form stands and at Critical when none does, so for headline claims the question is whether the claim stands in the form stated.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| G-02 (Critical) | "Rival" refers to gate efficiency, not to the benchmark devices of refs 61 and 62 | yes, in I-1: no device is tabulated, and the SS of 641 mV/dec and on/off of about 500 (Fig. 2c, 3d) are an order of magnitude or more from 66 and 11.7 mV/dec and 1e8 | none | the paper offers no passage that answers it |
| B-10 | Refs 53-55 report far lower mobility on SiO2 | partly: the review compares with multilayer flakes (C-001) and says refs 53-55 are mono- and bilayer; it had not read them | answered with evidence in the block (the authors compare a 42 nm flake with thinner ones; C-001 and C-008 give up to 50-60 cm2/Vs on SiO2); confidence High lowered to Medium because refs 53-55 were not read; verdict and severity kept | p. 7 ("by far enhanced compared to previous reports on SiO2"): a 42 nm flake is compared with other thicknesses, and G-01 (headline) must be narrowed on this ground |
| C-01 | The capacitance of a coplanar gate is proportional to the substrate permittivity, a textbook fact, shown in Fig. 3c | yes (strongest reading in the block) | none: the claim stands in the narrower, calculated form, which is Major for a headline claim | p. 7 formula and Fig. 3c support the calculated scaling; the measured coupling (SS 10.8 times the thermal value, a 45-135 nm SiO2 equivalent) is not shown to come from it |
| C-06 | SiO2/Si is the conventional substrate and the lateral gate fails on it | yes: the doped-silicon plane 300 nm below the channel screens the gates (SI-2a); flake and gap not given | none | none; the control is confounded |
| D-05 | Refs 56 and 57 and the general physics give the expected trend | yes: those refs are cited for the rise of Vth on cooling, and no low-temperature conventional device is shown | none | none |
| D-06 | The turnaround temperature coincides with the steep rise of the permittivity and the simulation reproduces the capacitance | yes: no simulated Vth, the simulation shares its input, 0.35 V in one device, back-gate turnaround at 110-120 K | none | Fig. 3b-d and SI-4 (re-read at 600 dpi) |
| D-10 | SS does fall, and the text says only that it improves with cooling | yes: the ideality factor rises from 10.8 to 34 (recomputed above) | none | Fig. 3d (re-read) |
| D-12 | The abstract contrasts the Vth turnaround, not the SS fall | partly: SS fall is ordinary; the Vth turnaround has no conventional control (D-05) | none | the abstract names both Vth and SS ("a decrease in threshold voltage and subthreshold swing"); p. 12 repeats the contrast |
| E-05 | The paper states the 3.19 cm2/Vs itself; "high" is relative | yes in I-5; the paper's own data contradict the sentence and the conclusion does not qualify it | none | Fig. 3e and p. 11 give 3.19 cm2/Vs at 40 K |
| F-02 | The gate is metal on a crystal and no dielectric is deposited | yes: F-01 is Supported; disorder is not measured | none | none; abstract 5 asserts reduced disorder with no measurement |
| F-03 | A single-crystal substrate and no deposited dielectric keep the interface clean | yes: HMDS layer, PDMS transfer, resist, the paper's own defect discussion | none | p. 4 (HMDS layer) and p. 11 (defects) |
| F-04 | "Excellent" is relative; 1.5 V moves the current by about 2 µA where the back gate needs over 40 V | yes: the coupling equals a 45-135 nm SiO2 oxide and SS is 10.8 times the thermal value | none | none; the value of "excellent" is judged against the back gate only |
| G-01 | Metrics beat typical SiO2 back-gated devices, which is what is meant | partly: yes for SS against 300 nm SiO2 (kept as the narrower form); not for STO or ferroelectric devices (C-003, C-004) and not for mobility (C-001) | none | p. 12 names "SiO2 or STO"; ref 62 is an STO-dielectric MoS2 FET at 66 mV/dec |
| G-03 | Fig. 3 and SI-4 show the same trend in the lateral and back gates, and the simulation matches | yes: one device, the SI-4 turnaround at 110-120 K, a shared input | none | SI-1 (room temperature only) and SI-4 |
| G-04 | The conclusion says "potential route" and the device does work down to 20 K | partly: the review judged it Major although it repeats E-05 | severity lowered from Major to Minor: the sentence is hedged, the device is gated to 20 K, and the mobility loss is judged in E-05 | p. 12 ("offers a potential route to high-performance, interface-preserving MoS2 field-effect transistors that operate reliably ..."), Fig. 3b and p. 11; after a caveat (one device, no repeat cool-downs) the conclusion stands as a statement about one device |
| G-05 | Future work is acknowledged at the end of the paper | yes: the title and abstract 7 present the platform as a quantum one | none | p. 12 ("for future work") acknowledges the gap, but the title, abstract and "directly extensible" do not |
| G-06 | "Promising" is a hedge | yes: no power analysis, SS of 641 mV/dec, on/off of about 500, a gate swing of several volts | none | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The room-temperature on-current at +2 V in Fig. 3b was read as 9e-8 A (that is the 200 K trace); it is about 5e-8 A, which agrees with Fig. 2c, so the "400-fold" fall is about 250-fold and the stated disagreement between Fig. 2c and 3b did not exist | numbers corrected; the Q-19 disagreement withdrawn; a note on the uneven temperature axis of Fig. 3d added to the cosmetic points | 00_extraction.md, 03_scrutiny/group_D.md, 03_scrutiny/group_G.md, 05_methods.md, 06_synthesis.md | D-06, D-10, G-04 | no |
| 2 | B-04 arithmetic ("would need more than 30 V") did not follow from the numbers given | recomputed: about 45 V, 15 V beyond the measured range, consistent with "in excess of 40 V" | 03_scrutiny/group_B.md | B-04 | no |
| 3 | Refs 53-55 were described as mono- and bilayer devices with abstracts "not reached", although the abstract of ref 54 was read and says bilayer; ref 53 is a general 2D-crystals paper | the passage in B-10 states what was read and what was not; the authors' likely reply is stated; confidence lowered High to Medium | 03_scrutiny/group_B.md, 06_synthesis.md (Appendix A) | B-10 (confidence) | no (Contradicted, Major kept) |
| 4 | G-04 repeated E-05 and was rated Major for a hedged sentence (defence pass above) | severity lowered to Minor; removed from the heading of I-5 and listed in section 4; counts now 1 Critical, 15 Major | 03_scrutiny/group_G.md, 06_synthesis.md | G-04 | severity Major to Minor, verdict unchanged |
| 5 | Four quotations were paraphrases; A-01 location mislabelled | made verbatim; location corrected | 06_synthesis.md, 03_scrutiny/group_D.md, 05_methods.md, 02_claims_registry.md | D-02 and D-03 (cited in the synthesis), D-13, A-01 | no |
| 6 | The citation status of C-016 was "unverified" although the review uses it only for "bilayer", which the abstract states; the synthesis said Phase 7 was not done | C-016 set to confirmed with that limit; the verification line, Appendix B intro and Appendix C updated; ref 46 marked as known by its title only | 06_synthesis.md, citations.json | B-10, B-07 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was) and no remaining "400 times" and no remaining 9e-8 A or 85 nA reading for the room-temperature trace (the two mentions left are the correct 200 K value and the withdrawal note).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (ref 46; the B-07 note that it is a photodetector paper rests on its title), C-013 and C-014 (refs 32, 33, 58, 59; the room-temperature and 4 K permittivity values in C-07 and D-07 are judged from SI-3 and the confirmed C-007, not from them), C-015 (background), C-018 and C-019 (refs 55 and 53; B-10 draws no conclusion from their content). No verdict of Contradicted or severity of Critical rests on an unverified source: G-02 rests on C-003, C-004 and the paper's own Fig. 2c, 3d; B-10 on C-001, C-002; D-08, E-05 and B-03 on the paper itself.
