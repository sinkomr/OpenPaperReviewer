# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the paper, not the reasoning that produced them)
Web access: yes

Mechanical checks run first: `verify_citations.py` on `citations.json` (14 matches, 1 mismatch: C-005, whose reference text had no year; fixed), then `build_claims.py --write` (31 of 33 claim texts exact; A-05 and C-02 not matched only because the paper's line breaks split "T-YIG" and "Pt-nanoparticles"; both matched by hand after joining the hyphenated line breaks). The list of outside sources was collected by searching all phase files for [n] and C-0nn: 17 sources that were mentioned only in the Phase 1 reference triage ([1]-[4], [6], [7], [9]-[15], [20]-[22], [29]) had no entry and were added as C-016 to C-032 (record check of all 30 references with a DOI: 30 matches; [29] is a thesis without identifier).

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | [8] Guo et al., PRB 98, 134426 (arXiv:1810.00380v1) | full text | error (two statements wrong, source otherwise supports its uses) | unsupported | The Fig. 6c ratio range was given as +50% to −150% (MJR 33% to >100%); an enlarged panel shows data from about +65% (20 nm NiO) to about −97% (6 nm, 10 K); −150% is the axis limit. Corrected to MJR about 21% to >100% (25-49% at 300 K) in D-05, F-03, I-2 and ref_8. The conclusion that 43% lies inside the range reported for NiO junctions survives (and the paper's 21-29% at 300 K sit at the low end). "Names as controlling its ratio" was too strong: [8] says the temperature dependences of the SSE coefficients and thermal conductivities "will eventually affect the magnon valve effect" and that the dominant layer changes with temperature; reworded in I-1, E-02, E-03. Status: corrected |
| C-003 | [25] Zhu et al., Adv. Phys. Res. 3, 2300073 (Crossref abstract) | abstract | error (cited for more than it says) | unsupported | Cited in E-02, E-03 and I-1 for strong temperature dependence of spin transport in GGG; the abstract is room temperature only (7 nm). Statement rewritten to use only the two abstracts' transport lengths (C-003: 7 nm at room temperature; C-005: micrometres at 5 K, persisting to 100 K), flagged as an inference from two abstracts; C-003 added to the E-02 and E-03 basis lines. Its other uses (7 nm length, A-06, B-04) are supported. Status: corrected |
| C-005 | Oyanagi et al., arXiv:1811.11972 | abstract | record error only | other | Reference text lacked year and journal; set to "(2018); Nat. Commun. 10, 4710 (2019)" (arXiv API record). The abstract supports transport over several microns, 1.8 µm at 5 K and persistence to 100 K, not a temperature series; ref_oyanagi.md and E-02 reworded accordingly. Status stays confirmed |

Valid, quotation re-read in Phase 7 against the source: C-002 [16] (full text, p. 5: 6.53×10⁻⁴ and 4.79×10⁻⁷ eV, MJR definition; the claim "near 100%" reproduces: 99.85%), C-004 (Crossref abstract), C-009 (publisher page text), C-010 (Semantic Scholar abstract; it does not say how the AP state is obtained, as the review states). Also confirmed in [8] by opening the full text: the T-YIG orientation sentence, "Epitaxial growth and larger thickness endow the bottom YIG with lower coercivity", the exact-cancellation sentence, the superposition model J_P/AP = J_T ± a_NiO a_YIG J_B, exchange bias below about 100 K.
Unverified, as recorded (metadata only, no quotation): C-006, C-007, C-008, C-011, C-012, C-013, C-014, C-015 and the background references C-016 to C-031; C-032 not reached. Crossref gave abstracts for [23] and [24] (C-013, C-014), but neither states the lattice constants, so A-07 still rests on recalled constants and stays marked as such. Records of all 30 DOI references match.
Valid: C-001 (after correction), C-002, C-003 (after correction), C-004, C-005, C-009, C-010 (7 sources confirmed or corrected; 25 unverified).

## 2. Numbers

Every figure value below was re-read from an enlarged crop of the panel (300-500 dpi) unless marked "arithmetic".

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, I-2 | ratio 22.5 | 22.5 | 5.4×10⁻² / 2.4×10⁻³ = 22.5 (arithmetic) | yes |
| C-02 | uncertainty 22.5 ± 6.8, range 16-29 | 22.5 ± 6.8 | rel. errors 0.7/2.4 = 0.292 and 0.4/5.4 = 0.074; √(0.0851 + 0.0055) = 0.301; 0.301 × 22.5 = 6.8; 22.5 − 6.8 = 15.7, 22.5 + 6.8 = 29.3 | yes |
| C-02 | "comparable": 0.4 ± 0.73 | 0.4 ± 0.73 | √(0.7² + 0.2²) = 0.728; 0.4/0.728 = 0.55 σ | yes |
| C-01, Fig. 3c (YIG) | α = 2.0×10⁻³ | 2.1×10⁻³ | fit line 0.62 mT (2 GHz) to 1.65 mT (16 GHz): slope 0.0736 mT/GHz × 28.13/1000 | yes (read) |
| C-01, Fig. 3c (Pt-NP) | α = 2.4×10⁻³ | 2.4×10⁻³ | line 5.93 to 7.15 mT: slope 0.0871 × 27.81/1000 = 2.42×10⁻³ | yes |
| C-01, Fig. 3d (NiO) | review: line 9.5 to 35 mT, α ≈ 5.0×10⁻², "8% apart" | 5.4×10⁻² | the fitted line runs from 7.0 mT (2 GHz) to 34.5 mT (16 GHz), not from 9.5 (that is the data point): slope 27.5/14 = 1.96 mT/GHz × 27.7/1000 = 5.44×10⁻² | **no, review misread; corrected in group C; the paper's value reproduces exactly** |
| C-02 | 10 GHz linewidth ratio 6.2; intercept ratio 11 | 6.25; 10.9 | 6.50/1.04; 5.8/0.53 (arithmetic) | yes |
| C-04 | 0.32 MHz/mT is 7 times the combined fit error | 7.2 | 28.13 − 27.81 = 0.32; √(0.04² + 0.02²) = 0.0447; 0.32/0.0447 = 7.2 | yes |
| D-05 | 43% → V_AP/V_P = 0.40 | 0.399 | (1 − 0.43)/(1 + 0.43) = 0.57/1.43 | yes |
| D-05, Fig. 6a | V_P 13.8 µV; V_AP +5.7 and −6.0 µV | V_P 14.0; V_AP +5.7, −6.0 | read on the 500 dpi crop; markers at (−0.75 mT, +5.7) and (+0.75 mT, −6.0); plateau 14.0 µV at +6 mT | yes (±0.5) |
| D-05 | 41.5% and 39.4% | 42.1% and 40.0% with V_P = 14.0 | (14.0 − 5.7)/(14.0 + 5.7) = 8.3/19.7; (14.0 − 6.0)/(14.0 + 6.0) = 8/20. With V_P = 13.8: 41.5 and 39.4 as stated | yes; the printed 43% is 1-3 points above the reading |
| D-05 | range with ±0.5 µV on each reading: 36-45% | 35-47% | extremes: V_P 13.5, V_AP 6.5 → 7/20 = 35%; V_P 14.3, V_AP 5.2 → 9.1/19.5 = 46.7% | close; block changed to 35-47% (no effect on the finding) |
| D-05 | dV/dH at the V_AP point 0.5-0.6 of the peak | 0.5-0.6 | red curve on the 0-2 scale: dips about 0.9 and 0.7 beside peaks 1.45 and 1.4 | yes |
| D-05, E-03, Fig. 6b | 43% (5 nm, 225 K), 23% (250 K); 6 nm 29, 17, 34% (300, 225, 150 K); 7 nm 28.5-12% | 43.1; 23.5; 28.9, 16.6, 34.0; 7 nm 28.9 (325 K) to 12 (50 K) | right axis calibrated on the 10-50% ticks (193 px per 10 points) | yes (±1.5; 6 nm at 275 K reads 23 against 22 stated) |
| E-01, Fig. 6b | Hc 5 nm 1.85 (250 K) → 1.5 (225 K) → 0.35 (175 K); 6 nm 1.75 → 1.05 → 0.5; 7 nm 4.5 (50 K) | same within 0.1 mT | left axis | yes |
| E-02 | rigid coupling (30 × 6.8 + 40 × 0.16)/70 = 3.0 mT | 3.006 mT | (204 + 6.4)/70 | yes. The 6.8 and 0.16 mT are read in Fig. S4d and S4c (the review wrote S4d,a: panels a, b are the loops; fixed). A thickness-weighted mean of two coercivities is a crude stand-in for a coupled bilayer, which the block already calls a flag, not a proof |
| F-02 | MJR 99.85% | 99.85% | (6.53×10⁻⁴ − 4.79×10⁻⁷)/(6.53×10⁻⁴ + 4.79×10⁻⁷) = 6.52521/6.53479 = 0.99853 | yes |
| I-2, D-05, F-03 ([8] Fig. 6c) | V_AP/V_P from +50% to −150%; MJR 33% to >100% | +65% to −97%; MJR 21% to >100% | enlarged panel: 20 nm +65% (100-150 K), 15 nm up to +45%, 10 nm +58% (300 K), 8 nm +50% (300 K), 6 nm +34% (300 K) and −97% (10 K); MJR = (1 − r)/(1 + r): r = 0.65 → 0.212; r = 0.50 → 0.333; r = 0.34 → 0.493; r = 0.58 → 0.266; r → −1 diverges | **no; corrected (see section 1)** |
| B-02 | AP level (30 − 40)/70 = −0.14; reading −0.25 ± 0.1 | −0.14; reading −0.2 | Fig. 4b top panel, shoulder at the AP window about −0.2 to −0.25 | yes |
| A-02 | 30 V / 41.6 GΩ = 0.72 nA | 0.721 nA | arithmetic | yes |
| A-07 | 0.057% | 0.057% | (12.383 − 12.376)/12.376 = 5.66×10⁻⁴ (constants recalled, as stated) | yes |
| D-02 | 13/20 = 0.65 against (7/9)² = 0.60 | 0.65; 0.605 | arithmetic | yes |
| D-03 | 16/11.5 = 1.3-1.4 | 1.39 | Fig. 4d amplitude about 16 µV, Fig. 4b saturation 11.5-12 µV | yes |

## 3. Quotations

All 33 claim texts were compared with the paper text by `build_claims.py` (31 exact) and, for A-05 and C-02, by hand after joining the hyphenated line breaks "T-YIG" and "Pt-nanoparticles" (verbatim). Every other string in quotation marks in all phase files was matched mechanically against the paper's text with whitespace and line-break hyphens normalised; the strings the match could not find were checked by hand:
- Quotations from outside sources (C-001, C-002, C-003, C-004, C-005, C-009, C-010) were found in the sources (see section 1).
- Not verbatim, rewritten without quotation marks or with the paper's words: "the two layers switch together" / "the layers switch together" (the paper says "switch together", p. 13; E-02, 00_extraction Q-13, synthesis I-1), "the maximum value among all fabricated samples" (the paper: "Among all fabricated samples, the MJR reaches a maximum value of 43% at 225 K", p. 15; synthesis I-3, 00_extraction Q-4), "weak coupling" (E-07, synthesis), "near 100% MJR" and "degraded quality increases damping, hindering magnon transport" (01_checklist), "near-100% MJR" (ref_16), "disrupted epitaxy" (ref_8). None belonged to a claim text.
- Locations: the page numbers of 18 claims were wrong by one in the Introduction (p. 3 → 4), the first page of Sec. 2 (p. 6 → 5), B-01/B-04 (p. 7 → 6-7), D-02/D-03 (p. 10 → 11), D-06 (p. 15 → 14), E-08 (p. 13 → 12), the Conclusion (p. 17 → 16) and the Methods anneal sentence (p. 17 → 16); checked on the PDF page text and corrected in the registry, the claim blocks and `claims.json`. Page numbers elsewhere in 00_extraction, 01_checklist, 04_references and 05_methods that follow the same offset (for example "p. 3" for text on p. 4) were not all renumbered; they refer to the same passages and no finding depends on them.
- Quotations from the paper's Fig. S2 caption ("noticeable elemental interdiffusion between the GGG spacer and the T-YIG layer") and from p. 15 ("Among all fabricated samples ...") checked against the text.

## 4. Consistency

Appendix A of the synthesis (33 rows: tier, verdict, severity, confidence) was compared with `claims.json` built from the registry and the blocks: no difference. The scrutiny blocks and the registry agree on headline flags (8). The only inconsistency found was in 04_references/ref_8.md, which listed D-06 as "Partially Supported (Major)" while the block, Appendix A and `claims.json` have Minor; fixed. The synthesis headline table agrees with the verdicts. After the corrections `claims.json` was rebuilt, not retyped.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-03 (Major) | The FMR samples are introduced on p. 8 as made "to evaluate the crystalline quality and magnetic damping of the coercivity-tuned T-YIG layer", grown and annealed together with the same spacer; Fig. 1d,e shows the T-YIG lattice-continuous; [8] shows that T-YIG on NiO has another orientation, so a lower damping on the spacer than on NiO is the expected sign of better quality; FMR of a full stack is hard because both YIG layers absorb. | yes, in I-2 and the C-03 block (stand-in films, no structural data for the NiO film, own NiO film, not a NiO junction) | none; severity stays Major | The abstract and Conclusion (p. 2, p. 16) state the comparison for the top layer of "nickel oxide-based magnon junctions" without the stand-in caveat that p. 8 only implies, so the exception in the rubric's rule on stated limitations applies; the headline narrows to a stand-in film against the authors' own NiO film and survives in that form (Major) |
| D-05 (Major) | The text on p. 15 says the 43% is the maximum, at 225 K, for the 5 nm sample; Fig. 6a prints T and the value; Fig. 6b shows every temperature and device (21-29% at 300 K); V_AP follows the stated rule (differential minimum); my reading of Fig. 6a gives 40-42%, inside the reading error of 43%; error bars are customary but not essential for a first demonstration. | yes, in I-3 and the D-05 block | none; severity stays Major (a Minor rating was considered and rejected) | The conditions are stated on p. 15 and in Fig. 6, but the abstract (p. 2) and Conclusion (p. 16) give "43% MJR" with no temperature, device count or uncertainty, and 21-29% at 300 K is half of it; the rubric's rule that a stated limitation is at most Minor does not apply where the conclusions go on to ignore it, and a headline that survives only in a narrower form is Major |
| E-02 (Major) | The sentence says only that the behaviour "suggests" stronger coupling, and p. 13 gives a mechanism (the soft B-YIG layer switches first and exerts a coupling field on T-YIG); it fits both the dip in Hc and the closing of the AP window in the same temperature range; the 7 nm device and the single films (Fig. S4) show the expected monotonic behaviour without it. | yes, in I-1 and the E-02 block (no coupling measurement; the evidence and the conclusion are the same observation; alternatives not excluded, rigid-coupling flag) | none; severity stays Major | The hedge "suggests" (p. 13) is in the sentence, but the Abstract (p. 2) and Conclusion (p. 16) restate it as "found to enhance the MJR", so it is not a limitation the conclusions respect; if the finding is right, the mechanism section and E-03 must be weakened to a correlation, which is a substantial conclusion. The verdict Unsupported was kept: the review's strongest reading (switching fields merge on cooling, cause not identified) is what the data show |
| E-03 (Major) | Fig. 6b shows the MJR rising where Hc falls in two devices (6 nm over four points; 5 nm at one step) and not in the 7 nm device where Hc keeps rising; p. 15 uses "suggests a possible correlation" and "This correlation indicates"; the correlation was the question the authors set out in the Introduction. | yes, in I-1 and the E-03 block | none; severity stays Major | The Abstract and Conclusion state "found to enhance" (p. 2, p. 16) while the evidence on p. 15 is the correlation of one device and one step of another with no coupling measurement; the headline must be narrowed to a correlation and survives in that form (Major) |
| F-03 (Major) | The sentence follows from the damping result (low damping of the top layer lowers magnon loss) and from Fig. 6, where a measurable MJR is seen; the Introduction states it as a hope ("Hopefully ... low-loss magnon junctions", p. 4). | yes, in I-2 and the F-03 block (no loss or transmission measured; 43% inside the range [8] reports; T-YIG's own SSE enters the ratio) | none; severity stays Major | The Conclusion (p. 16) states it as a result ("thereby reducing magnon current loss"), not as the hope of p. 4; no measurement of magnon loss in a junction is shown, so a substantial conclusion of the Conclusion lacks its evidence (Major, the damping and MJR results themselves stand) |

No severity or verdict was lowered by the defence pass. The three statements the objections leaned on were checked in the paper: p. 8 for the purpose of the stand-in films, p. 15 for the maximum, p. 13 for "suggests".

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | [8] Fig. 6c range given as +50% to −150% (MJR 33% to >100%) | about +65% to −97% (MJR 21% to >100%, 25-49% at 300 K) | group_D, group_F, ref_8, 06_synthesis (I-2), citations.json C-001 | D-05, F-03, C-03 | no |
| 2 | [8] said to "name as controlling" the ratio the temperature dependences | "states will affect" / dominant layer changes with temperature | group_E, 06_synthesis (I-1) | E-02, E-03 | no |
| 3 | C-003 (Zhu) cited for temperature dependence of GGG transport; its abstract is room temperature only | rewritten from the two abstracts' transport lengths; C-003 status corrected; ref_25, ref_oyanagi, 05_methods wording | group_E, 06_synthesis, ref_25, ref_oyanagi, citations.json | E-02, E-03 | no |
| 4 | NiO line of Fig. 3d misread (data point for line), "8% apart" | line 7.0 to 34.5 mT, α = 5.4×10⁻², exact agreement | group_C | C-01 | no |
| 5 | Fig. S4 panels cited as "S4d,a" and "S4a" for Hc values | S4d, S4c | group_E | E-02 | no |
| 6 | D-05 uncertainty range 36-45% | 35-47% | group_D | D-05 | no |
| 7 | ref_8 listed D-06 as Major | Minor | ref_8 | D-06 | no |
| 8 | Page numbers of 18 claims | corrected against the PDF | 02_claims_registry, group_A, B, C, D, E, F (claim lines), 05_methods, claims.json | A-01 to A-07, B-01, B-03, B-04, C-03, D-02, D-03, D-05, D-06, E-03, E-08, F-03 | no |
| 9 | Paraphrases in quotation marks presented as the paper's words | rewritten (section 3) | 00_extraction, 01_checklist, group_E, ref_8, ref_16, 06_synthesis | none | no |
| 10 | 17 cited sources without a citations.json entry; C-005 reference without year | C-016 to C-032 added (unverified, metadata); C-005 reference completed; Appendix B and Appendix C extended | citations.json, 06_synthesis | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error: no "+50%", "−150%" or "33% to more than 100%" for [8] remains, C-003 is no longer cited for a temperature dependence, and the paraphrases listed in section 3 are gone.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 and C-007 ([18], [19]: F-01 in part), C-008 ([31]: E-08, which also rests on Fig. S4), C-011 and C-012 ([26], [27]: A-03, which rests on Fig. 1b,c), C-013 and C-014 ([23], [24]: A-07, recalled lattice constants), C-015 ([30]: C-04), the background references C-016 to C-031 and C-032 (no finding rests on them). No Critical severity or Contradicted verdict exists; the five Major severities (C-03, D-05, E-02, E-03, F-03) rest on the paper's own figures and on C-001, C-002, C-003 and C-005, all opened in this run.
Run record: `citation_verification` stays "partial" and `verification_context` stays "separate" (both correct); `models` unchanged: the effort level of this Phase 7 agent could not be read from the tool, so it was not added or guessed.
