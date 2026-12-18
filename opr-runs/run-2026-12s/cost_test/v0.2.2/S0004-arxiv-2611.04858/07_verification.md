# Verification log

Done in a fresh context: yes
Web access: yes

Phase 7 was done by a separate agent that had the phase files (00 to 06 and the draft `claims.json`) but not the reasoning that produced them. Method: sources were looked up by identifier (Crossref, OpenAlex, Semantic Scholar, arXiv); numbers were recomputed from the paper's stated inputs and, where a Major finding rests on a value read off a figure, Figs. 1–3 were digitized again by pixel tracing of the 300–400 dpi crops (axis ticks located by pixel position, curves traced by colour); quotations were matched against `paper_plain.txt` and, for the outside sources, against the abstract or full text actually read.

Access rule used for `citations.json`: a source is `confirmed` only if every statement the review attaches to it is supported by what was read in this run; a source whose abstract is silent on the attached statement stays `unverified` (access `abstract`), with a note.

## 1. Sources

44 sources are recorded (22 from Appendix B of the draft synthesis; 22 more that the review names only by reference number, [1], [2], [3], [5], [7], [10], [12], [13], [14], [18], [20]–[22], [24]–[27], [29], [30], [38], [40], [41], now C-023 to C-044). `verify_citations.py` on `citations.json`: 43 records match (first author, year, title) and 1 has no identifier ([14], a 1968 report, not in Crossref); after fixing three reference strings (the two ASTM entries, whose Crossref author is "E37 Committee", and the correction notice, whose reference lacked its author) there are no mismatches. Notice found on the record of [16]: a correction (C-022).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Bartha et al. 2021 [32] | abstract | error | other | The review (Phase 1, 4, 6) described [32] as a study of ultra-fine-grained Ti15Mo only. The abstract shows it also studies the non-deformed solution-treated alloy ("both non-deformed and HPT-deformed materials were studied in-situ"). Description corrected in 01, 04 (ref_32) and 06 Sec. 6; the 250–300 °C ω_iso onset the paper takes from [32] is not in the abstract and stays unchecked. |
| C-021 | Cao et al. 2020 [6] | abstract | error | other | The review (G-10) said [6] concerns β stability, not kinetics. The abstract is an ab initio study of the energy barrier of the β to ω transformation in Ti1−xMox, x = 0 to 0.2, and does not state its trend with Mo. G-10 and G-02 text corrected; verdicts unchanged. |
| C-002 | Zháňal et al. 2018 [16] | metadata | could not open | — | No abstract in Crossref, OpenAlex or Semantic Scholar. Carries correction C-022 (content unknown). B-05, F-07, G-01 keep Medium and say it is unverified. |
| C-004, C-005 | Šmilauerová 2013 [35]; Hansen 1951 [36] | metadata | could not open | — | D-06 stays Cannot Evaluate; D-02 Partially Supported. |
| C-013, C-016, C-017, C-019, C-022 | [11], [33], [37], [8], correction to [16] | metadata | could not open | — | Used only as unverified support (E-02, B-05, G-01). |
| C-008, C-009 | [28], [31] | metadata | could not open | — | Benchmarks for judgement (checklist, methods). |
| C-011, C-012, C-014, C-020, C-023, C-024, C-026, C-027, C-035, C-038 | ASTM E228; [9]; [17]; [4]; [1]; [2]; [5]; [7]; [22]; [26] | abstract | could not judge | — | Abstract read but silent on the statement the review or the paper attaches (details in `citations.json` notes); left `unverified`. In particular the abstract of [17] concerns ω dissolution at 673–833 K and not the first resistance decrease for which the paper cites it, so B-05 now rests on C-015 only. |
| C-025 | Luo et al. 2019 [3] | abstract | valid, new use | — | Abstract supports the premise of G-08 (more Mo, more stable β, less ω); added to G-08. |
| the other 15 background references (C-028 to C-034, C-036, C-037, C-039 to C-044) | see `citations.json` | metadata (C-031: none) | could not open | — | The review attaches no statement to them beyond the paper's citation and the record. |

Valid (confirmed): C-001, C-006, C-007, C-010, C-015, C-018, C-025 (7 sources). Corrected: C-003, C-021 (2 sources). Notes on two confirmed sources:

- C-006 [34] (arXiv v1 of the article, read in full; the published version was not opened): confirms the superposition of a broad and a sharper DSC exotherm in Zr15Nb, which the review had left unchecked; it also states "the number of particles cannot be determined from TEM observation", whereas the paper cites [34] (with [16], [12]) for ω "coarser and less numerous". Noted in E-01, F-03 and the synthesis; no verdict changed.
- C-007 [39] (arXiv v1 of the article, read in full): contrary to the abstract-level impression, it does discuss ω/β semi-coherence and loss of coherency on coarsening in Ti and Zr alloys, so it supports the general statement the paper cites it for, though not the resistance explanation. B-11 stays Unsupported (the authors say direct evidence is not available).

## 2. Numbers

Readings off the figures were redone by pixel tracing (Fig. 1: R/R_min against T; Fig. 2: heat flow; Fig. 3: dl). Calibration used the axis ticks: Fig. 1, 1.4877 px/°C and 71.0 px per 0.01; Fig. 2, 1.9833 px/°C and 33.5 px per mW/mg; Fig. 3, 1.4877 px/°C and 4.578 px/µm.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, I-1: first resistance decrease | 0.014, 0.023, 0.013 (±0.0014) | 0.0136, 0.0231, 0.0133 | 1.0759−1.0623; 1.0527−1.0296; 0.9891−0.9758 (digitized); uncertainty √2·0.001 = 0.0014 | yes |
| B-03: differences, "more than six times" | 0.009–0.010 | 0.009, 0.010, ratio 6.4 | 0.023−0.014; 0.023−0.013; 0.009/0.0014 | yes |
| G-02, I-1: "later decrease" 0.011 / 0.025 / none | 0.011, 0.025 | 0.0108, 0.0258, but it is a rise | 1.0731−1.0623 (Ti-12Mo, first minimum to maximum); 1.0554−1.0296 (Ti-15Mo) | numbers yes, wording wrong ("decrease" → "rise"); corrected |
| (added) fall from the maximum to R_min | not given | 0.073, 0.055, ≈0.0005 | 1.0731−1.0001; 1.0554−1.0001; Ti-18Mo 1.0006−1.0001 | new; monotonic in Mo, added to G-02, I-1 |
| B-01: minima | 568, 558, 548 °C (±5) | 567, 559, 548 | trace minima | yes |
| B-02: end of first decrease | ≈178, 230, 250 °C | 176, 225, 238–250 | trace minima | yes (Ti-15Mo minimum is flat) |
| B-08, G-04: resistance interval | 392, 320, 295 K (±14) | same | 572−180, 560−240, 545−250 (quoted values); √2·10 = 14 | yes |
| B-09: post-minimum slopes | ≈1.5 × 10⁻⁴ (15Mo), ≈2.0 × 10⁻⁴ K⁻¹ (18Mo) | 1.52 × 10⁻⁴, 1.94 × 10⁻⁴ | (1.0291−1.0001)/(750−559); (1.0393−1.0001)/(750−548) | yes (2.0 → 1.9) |
| B-10: DSC exotherm 40–50 K below R maxima | 40–50 K | 50, 40 K | 285−235; 365−325 | yes |
| C-01, C-02: DSC maxima | 235, 329, 443 °C | 234.9, 328.7, 443.1 | trace maxima | yes |
| C-06: peak heights | 6.0, 8.1, 5.9; 24.6; 2.6; ≈3.5 | 6.0 (6.07 top), 8.1 (8.19 top), 5.9 (6.04 top); 24.9; 2.6; 3.3–3.9 | trace maxima | yes within ±0.3 (24.9 vs 24.6 also) |
| C-06, G-02, I-2: areas, 100–500 °C | 18.9, 12.7, 13.8 | 18.99, 12.74 (12.87 positive part), 13.88 | trapezoid over the trace; 1582.1, 1061.4, 1156.4 (K·mW/mg) ÷ β = 0.08333 K/s ÷ 1000 → J/mg | yes (±0.1) |
| C-06: endothermic part 450–565 °C | −1.56, −2.42, 0 | −1.54, −2.42, 0 | same method, negative part | yes |
| C-06, I-2: area 560–740 °C | 7.1, 2.2, 4.8 | 7.07, 2.19, 4.86 | same method, positive part | yes (4.8 vs 4.86) |
| C-03 and C-06: endotherm trough depth | "≈8 for Ti-12Mo and Ti-15Mo, ≈2.5 for Ti-18Mo" (from "≈4 at 400 °C") | 9.2, 8.2, 2.4 | level at 400 °C (5.5, 3.93, 3.75) minus minimum (−3.72, −4.28, 1.36) | partly: Ti-12Mo is 9.2 not ≈8 because its level at 400 °C is 5.5; corrected, and added to C-06 as a monotonic measure |
| 05 Topic 3: Dulong–Petit c_p | 0.52 J g⁻¹ K⁻¹ | 0.5211 | 3 × 8.3145 / 47.867 | yes |
| 05 Topic 3, I-2: heat-capacity signal | 0.043 mW/mg; 1.7 mW for 40 mg | 0.0434 mW/mg; 1.74 mW | 0.5211 J g⁻¹ K⁻¹ × 0.08333 K/s = 0.0434 W/g = 0.0434 mW/mg; × 40 mg | yes |
| 05 Topic 3, I-2: 24.6 mW/mg | 0.98 W; 570 times | 0.984 W; 566 times | 24.6 × 40 mg = 984 mW; 24.6 / 0.0434 | yes (with the digitized 24.9: 574 times) |
| 05 Topic 3: 8.1 mW/mg | 190 times | 187 times | 8.1 / 0.0434 | yes |
| 05 Topic 3: Ti heat of fusion | ≈300 J/g ("recalled, not verified") | 295.6 J/g | 14.15 kJ/mol / 47.867 g/mol, with the heat of fusion taken from memory | arithmetic yes; the input is recalled (stated in Appendix C), not checked |
| 05 Topic 3: areas in J/g | "thousands of J/g" | 18 990, 12 740, 13 880 J/g | 18.99 J/mg × 1000 | yes |
| D-01, 05 Topic 4: chord slopes | 0.246, 0.180, 0.197 µm/K | 0.2451, 0.1800, 0.1966 | (178.1−18.8)/650; (130.2−13.2)/650; (141.6−13.8)/650 (digitized end points; the review's 18, 13, 13, 178, 130, 141 give the same to ±0.003) | yes |
| D-01: expansion coefficients | 6.2, 4.5, 4.9 × 10⁻⁶ K⁻¹ | 6.13, 4.50, 4.92 (6.15 with the review's inputs) | slope ÷ 40 000 µm | yes (6.2 vs 6.13 within reading error) |
| D-01, 00 Q-6, 05 Topic 4: spread of slopes | "38 %" | 37 % | 0.246/0.180 = 1.367 (6.15/4.50) | no; corrected to 37 % |
| D-05, 06 Sec. 2: deviation at 400 °C | −60, −30, −6 µm (±5) | −37.6, −25.7, −2.4 µm | curve 54.7, 41.5, 70.5 µm minus chord 92.3, 67.2, 72.8 µm (digitized at 400 °C); the dash-dot baselines were checked to lie on the chords (clusters within 0.7 µm) | no; corrected to ≈ −38, −26, −2 µm. The largest deviations are −42.7 (462 °C), −29.3 (455 °C), −11.8 µm (494 °C). The order is monotonic either way, so D-05 stays Supported |
| D-01: onsets, "consistent to about ±10 K" | 130, 180, 170 °C | first departure >1 µm from the chord at 139, 218, 194 °C (>3 µm at 166, 249, 412 °C) | digitized deviation from the chord against reading uncertainty ±2 µm | only Ti-12Mo agrees; D-01 re-judged (see section 5/6) |
| D-01: return temperatures | 570, 570, 560 °C | 575 (+1.2 µm), 575, 560 | crossing of the chord | yes within 10 K |
| E-01: DSC against dilatometry offsets | ≈35 K, ≈45 K | 34, 43 K | 329−295; 443−400 | yes |
| G-04: dilatometric widths | 440, 390, 390 K | same | 570−130; 570−180; 560−170 | yes |
| G-04: DSC widths | 380, 310, 360 K | same | 500−120; 490−180; 520−160 (paper p. 8) | yes |
| G-04: differences between alloys | 50, 70, 72 K (Ti-15Mo against Ti-12Mo); 0, +50, −25 K (Ti-18Mo against Ti-15Mo); 50, 20, 97 K (Ti-18Mo against Ti-12Mo) | same | 440−390, 380−310, 392−320; 390−390, 360−310, 295−320; 440−390, 380−360, 392−295 | yes |
| G-04 (added): one criterion on Fig. 3 | not given | widths 431, 352, 366 K | 570−139; 570−218; 560−194 | new; same pattern, added |
| G-06, E-04: dissolution-end markers | "10–25 K"; "within about 20 K" | 10–27 K (quoted values); 18 K for Ti-12Mo and Ti-15Mo, 29 K for Ti-18Mo if the DSC dip (531 °C) is counted | 572−545; 570−560; 560−531 | partly; text qualified |
| G-09: range of marker shifts | 10–200 K | 10–208 K | 443−235 | yes |
| 02, 06: 52 claims, 6 headline, 7 Major | as stated | 52; 6; 7 (A-02, C-06, E-04, G-02, G-03, G-04, G-05) | `build_claims.py` | yes |

## 3. Quotations

- All 52 claim texts were matched against `paper_plain.txt` with `build_claims.py --paper`: 52 exact, 0 as words only, 0 not found. Page locations were checked by extracting each page separately (`pdftotext -f n -l n`) and finding each claim text: all agree with the registry except G-05, whose location "Concl. 3, p. 17–18" is p. 18 (Conclusions begin on p. 18); corrected in the registry.
- Every quoted string of 12 or more characters in files 00–04 and 06 was matched against the paper text by script; the misses were examined by hand. Not verbatim or spliced, and corrected: 00 Q-4 "shifted for clarity" (paper: "shifted vertically for clarity"); 00 Q-5 truncated quotation of the Fig. 2 caption; 00 "local minimum observed at high temperatures" (caption: "local resistance minima observed at high temperatures"); 02 evidence line for C-03/C-06 quoting "curves shifted vertically for clarity" (caption: "The curves were shifted vertically for clarity"); 01 P-28 "stable-material" (paper: "microstructurally stable material"); 01 row [32], a quotation spliced across a citation marker; F-04 heading and 06 Appendix A "dissolution close to completion" (paper: "dissolution of the ω phase is already close to completion"); 06 Sec. 1 "narrows" (abstract: "narrowed"); G-01 "partial dissolution of ω_ath" (paper: "partial dissolution of athermal ω phase"); G-03 "no distinct peak" (paper: "no distinct exothermic peak"); B-10 "coherence" (not in the paper).
- Accepted without change: subscripts written as ω_ath and ω_iso where the paper typesets ωath and ωiso; quotations broken by a page number in the text extraction (for example "superposition of broad and narrower exothermic features"); the arXiv comments line "submitted to Journal of Alloys and Compounds" (arXiv listing, not in the PDF); titles of references quoted from records.
- Quotations from outside sources (04_references, 06, 07, `citations.json`) were matched against the abstract or full text read: all found.

## 4. Consistency

Before any change, verdict, severity, confidence and tier agreed for all 52 claims between the scrutiny blocks, the Appendix A table of `06_synthesis.md` and the draft `claims.json`; the per-group verdict counts also matched. After the changes below, `claims.json` was rebuilt with `build_claims.py --write` and Appendix A was compared with it by script: 52 of 52 rows agree (tier, verdict, severity, confidence). The only changed claim is D-01 (Supported, none, Low → Partially Supported, Minor, Low), changed in its block, in Appendix A, in the Minor list of Sec. 4 and in the group summary. Totals now: 26 Partially Supported, 20 Supported, 3 Unsupported, 2 Cannot Evaluate, 1 Contradicted; 24 Minor, 20 none, 7 Major, 1 Cosmetic.

## 5. Defence pass

There are no Critical findings. The seven Major findings are A-02, C-06, E-04, G-02, G-03, G-04 and G-05. Severity was re-rated on the rubric's tests alone.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 (series not clean; Ti-15Mo made by another route) | Sec. 2.1 states the routes openly; all three alloys were solution treated and quenched to the same state, "free of detectable α phase and consisting of β matrix containing nanoscale ω_ath" (p. 3; Fig. 4, 6); the Ti-12Mo/Ti-18Mo pair shares route and heat treatment and brackets the range; grain size does not change bulk ω; the conclusions are differences that hold between those two. | Yes: "Strongest reading" in A-02 and Topic 1. The review accepts the Ti-12Mo/Ti-18Mo pair, but notes compositions are nominal and that the non-monotonic quantities all involve Ti-15Mo (first resistance decrease 0.014, 0.023, 0.013; DSC ω peak 6.0, 8.1, 5.9). | none (Major kept) | Sec. 2.1, p. 3 and Fig. 4, p. 10 state the difference; the paper's conclusions (Concl. 2–4, p. 18) nevertheless claim progressive trends across all three alloys, so they must be narrowed to the pair or given a same-route Ti-15Mo. The Minor test (every conclusion stands as written after a caveat) fails. |
| C-06 (Contradicted: caption says all DSC effects weaken with Mo) | "Intensity" is overall signal strength, not peak height; the curves are shifted, so heights against the plotted zero are not comparable; Ti-18Mo is the flattest curve and the α-related peak falls from 25 to a 2.6 maximum to no distinct peak; and measured as depth of the endothermic trough it does fall with Mo. | Partly. The review gave heights and areas but measured the endotherm only against the plotted zero. Phase 7 added the trough depth from the 400 °C level (9.2, 8.2, 2.4 mW/mg: monotonic). The ω exotherm still fails under both natural measures (peak height 6.0, 8.1, 5.9; area 19.0, 12.7, 13.9), and the 560–740 °C area is 7.1, 2.2, 4.9. Heights measured from each curve's own value at 100 °C (0 for all three) are not changed by a vertical shift, and on that measure 8.1 exceeds 6.0. | answered with evidence; verdict kept (Contradicted, Major, Medium); text of C-06, C-03, I-1, I-2 qualified | Fig. 2 and its caption, p. 7: the caption says "all thermal effects"; the figure gives a higher ω peak in Ti-15Mo than in Ti-12Mo. The narrower statement (α peak and Ti-18Mo weaker than Ti-12Mo; endotherm deepest in Ti-12Mo from the 400 °C level) stands, so Major rather than Critical. |
| E-04 (headline: "excellent agreement" overstated) | "Excellent" describes the consistency of the description: four techniques give one sequence and the same end of ω dissolution within ≈20 K (p. 6, 16, 17); Sec. 4.3 itself says each technique gives different information, so equal signal sizes were never claimed. | Yes: "Strongest reading" in E-04 grants both points; it lists the failures (DSC against dilatometry signal sizes, 35–45 K stage offsets with the sharp/broad mapping flipping, Ti-18Mo DSC dip). Phase 7 qualified the ≈20 K (≈30 K for the Ti-18Mo DSC dip). | none (Major kept: a headline claim partially supported is Major by the rubric) | Sec. 4.3, p. 17, states complementary information, but the sentence judged is "The excellent agreement … represents one of the main outcomes" (p. 17); the narrower form (agreement in sequence and ω-dissolution temperature) stands. |
| G-02 (headline: Mo progressively suppresses ω evolution) | Dilatometry (−38, −26, −2 µm), TEM (Ti-18Mo clearly lowest), the DSC endotherm depth (9.2, 8.2, 2.4) and the resistance fall above the maximum (0.073, 0.055, ≈0) all weaken with Mo; non-monotonic details are in the first resistance decrease and the DSC peak height, which are low-level effects; "progressively" is a fair summary. | Partly. The draft said resistance and DSC "rank Ti-15Mo above Ti-12Mo" without the monotonic measures. Phase 7 added them. Still not progressive: the first decrease (0.014, 0.023, 0.013), the following rise (0.011, 0.025, none), the DSC ω peak (6.0, 8.1, 5.9) and area, and TEM shows Ti-12Mo and Ti-15Mo alike. | answered with evidence; verdict kept (Partially Supported, Major); text qualified | Abstract, p. 1, and Sec. 4.2, p. 16–17: the paper itself says "In Ti-18Mo, the transformation-related signals are generally weaker" (p. 17), which supports the narrower form (Ti-18Mo weakest), not "progressively" for three alloys. |
| G-03 (headline: Mo progressively suppresses α) | Fig. 5 and 10 show far less α in Ti-15Mo and Ti-18Mo than in Ti-12Mo at 600 °C; DSC high-temperature exotherm falls from a 25 mW/mg peak to a shoulder to none; the DSC returns to zero by ≈740 °C in all three, so the reaction is complete and the amount is smaller. | Yes: the one-temperature argument is in G-03 and I-3. The completeness argument is weaker than it sounds: the 560–740 °C areas are 7.1, 2.2, 4.9 (Ti-18Mo above Ti-15Mo), and the baseline is undefined. | none (Major kept) | Sec. 3.4–3.5, p. 10–13: α is imaged only after heating to 600 °C and quenching; 600 °C is 30–55 K above the resistance minima, so delay cannot be separated from reduced extent. The supported form (far more α in Ti-12Mo at 600 °C) stands. |
| G-04 (headline: Mo narrows the ω interval) | The abstract says "narrowed", not "progressively narrowed"; every technique gives a narrower interval for both Ti-15Mo and Ti-18Mo than for Ti-12Mo (by 20–97 K), and Sec. 3.1 reports resistance narrowing progressively. | Yes: G-04 computes the widths and grants narrowing against Ti-12Mo. Phase 7 added a single-criterion check on Fig. 3 (431, 352, 366 K: same pattern), and found the quoted dilatometric onsets of Ti-15Mo and Ti-18Mo placed only to ±40 K. | none (Major kept) | Concl. 3, p. 18, and Sec. 3.1, p. 6 ("progressively narrower") assert a monotonic trend across three compositions; Ti-18Mo against Ti-15Mo is 0, +50 and −25 K in the three techniques. The narrower form (both higher-Mo alloys narrower than Ti-12Mo) stands. |
| G-05 (all in-situ signatures weaker with Mo) | Concl. 3 says "less pronounced", which holds for Ti-18Mo against Ti-12Mo in all three methods, and Sec. 4.2 (p. 17) says exactly that ("generally weaker"). | Yes: "Strongest reading" in G-05 states the Ti-18Mo against Ti-12Mo reading; Phase 7 added the monotonic measures (resistance fall above the maximum; DSC trough depth). | none (Major kept) | Concl. 3, p. 18: "the transformation signatures observed by all in-situ methods became less pronounced" with increasing Mo (a three-alloy trend); resistance and DSC are non-monotonic in at least three measures (B-03, C-06). The narrower form survives. |

No verdict or severity was lowered by the defence pass. Each of the seven Major severities passes the rubric's Major test (a headline claim or substantial conclusion must be narrowed but survives) and fails its Minor test.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Dilatometric deviations at 400 °C read as −60, −30, −6 µm | Digitized: −38, −26, −2 µm (largest −43, −29, −12 µm); the order is unchanged | 00, 03 (D-05, G-02), 06 Sec. 2, `claims.json` summary | D-05, G-02 | no |
| 2 | Chord-slope spread "38 %" | 37 % | 00, 03 (D-01), 05 Topic 4 | D-01 | no |
| 3 | D-01 said the quoted onsets agree with Fig. 3 to about ±10 K | Only the Ti-12Mo onset does; the Ti-15Mo and Ti-18Mo onsets are uncertain by about ±40 K from a chord baseline; Would settle it and Basis added | 03 (D-01), 05 Topic 4, 06 (Sec. 4, Appendix A), 03 (G-04), 06 I-4 | D-01 (G-04 text) | yes: D-01 Supported/none → Partially Supported/Minor (confidence Low unchanged) |
| 4 | "Later decrease" 0.011 / 0.025 for the resistance (it is the rise from the first minimum to the maximum); the fall from the maximum to R_min (0.073, 0.055, ≈0), which is monotonic, was not given | Wording corrected, monotonic measure added | 03 (G-02, G-05, E-04), 06 (Sec. 3 I-1) | G-02, G-05, E-04 | no |
| 5 | Endotherm described only against the plotted zero (deepest in Ti-15Mo) and "≈8 mW/mg" for Ti-12Mo and Ti-15Mo | Trough depth from the 400 °C level (9.2, 8.2, 2.4) added; the plotted-zero statement qualified; summary of C-06 reworded | 03 (C-03, C-06), 06 (Sec. 1, I-1, I-2), 00 Q-5 | C-03, C-06, G-02, G-05 | no |
| 6 | Summary said Ti-15Mo "shows the largest ω-related signals" | Reworded to the quantities for which it is largest | 06 Sec. 1 | G-02 | no |
| 7 | G-05 location "p. 17–18" | "p. 18" | 02 | G-05 | no |
| 8 | Non-verbatim quotations (section 3) | Made verbatim or unquoted | 00, 01, 02, 03 (B-10, F-04, G-01, G-03), 06 | F-04 (heading) and others | no |
| 9 | [32] described as ultra-fine-grained only | Corrected (C-003) | 01, 03 (none changed in verdicts), 04 ref_32, 06 Sec. 6 | G-01 (indirect) | no |
| 10 | [6] described as a β-stability paper (G-10) | Corrected (C-021) | 03 (G-02, G-10), 06 Sec. 6 | G-02, G-10 | no |
| 11 | Sources recorded as "metadata only" although abstracts or arXiv full texts were reachable | Access levels, quotations and notes updated for C-001, C-003, C-006, C-007, C-010, C-011, C-012, C-014, C-015, C-018, C-020, C-021, C-025 and others; B-05 basis narrowed to C-015 (the abstract of [17] does not mention the first decrease); G-08 given C-025 as basis | 01, 03 (B-05, B-07, B-11, E-01, F-03, G-01, G-02, G-08, G-10, H-03), 04 (ref_15, 16, 32, 34, 35, 36, 39), 05, 06 | B-05, B-07, B-11, E-01, F-03, G-01, G-02, G-08, H-03 | no |
| 12 | Sources named only by reference number ([1], [2], [3], [5], [7], [10], [12], [13], [14], [18], [20]–[22], [24]–[27], [29], [30], [38], [40], [41]) had no entry in the citations table | Added as C-023 to C-044 | `citations.json`, 06 Appendix B | none | no |
| 13 | E-04 and G-06 ranges ("within about 20 K"; "10–25 K") | Qualified (≈30 K counting the Ti-18Mo DSC dip; 10–27 K from the quoted values) | 03 (E-04, G-06) | E-04, G-06 | no |
| 14 | 06 header and Sec. 1 and Appendix C said that no source was opened and the verification is `none` | Set to `partial`; sections 6, Appendix B and C rewritten from `citations.json` | 06 | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them (none of these underlies a Contradicted verdict, a Critical severity or a Major finding, which rest on the paper's own figures and text):

- [16] (C-002), with its unread correction (C-022): the Ti-15Mo interpretation of the resistance curve (B-05, F-07, G-01).
- [35], [36] (C-004, C-005): the dilatometric interpretation, Mo partitioning reduces the lattice parameters (D-02, D-06 Cannot Evaluate).
- [33], [37] (C-016, C-017), and [17] (C-014; abstract silent on the first decrease): reversibility and ω_ath assignment beyond what [23] (C-015, confirmed) supports (B-05).
- [32] (C-003): the 250–300 °C ω_iso onset is not in its abstract (G-01, B-05 context).
- [8], [11] (C-019, C-013), [9] (C-012), [2] (C-024), [15]-[17] full texts: the two-stage and ω-pathway literature (E-02, G-01); C-012 also for the judgement that oxygen and route change ω and α kinetics (A-02, Topic 1) and for ω imaging practice (Topic 5).
- [4], [5], [6], [7], [40], [41] (C-020, C-026, C-021, C-027, C-043, C-044): the effect of Mo on ω and α and on driving force (G-02, G-08 beyond C-025, G-10).
- [28], [31], ASTM E228 (C-008, C-009, C-011): benchmarks for practice, stated as judgement (checklist, methods).
- The background references C-028 to C-034, C-036, C-037 and C-039 to C-044 (metadata only; [18] in H-03 context, [14] and [24] in A-01 context) and C-023, C-026, C-035, C-038 (abstract only): the paper cites them and the review only records them; no verdict rests on them.
- The Zenodo data record (not a citation): the DOI returned HTTP 404, so no raw data were checked.
