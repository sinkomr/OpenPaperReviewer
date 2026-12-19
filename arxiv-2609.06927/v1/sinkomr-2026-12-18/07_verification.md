# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the output folder but not the reasoning behind Phases 0 to 6)
Web access: yes

## 1. Sources

Every entry of the draft `citations.json` was re-checked. The record lookup (`verify_citations.py`) matched all 19 entries in its final run (one lookup had failed with HTTP 429 in the first run and matched when repeated). Each recorded quotation was searched for in the source opened in this run: C-001 (full text of the open-access article, re-opened), C-003 (arXiv v2 PDF text), C-002 and C-007 (publisher pages: abstract and Extended Data legends) and C-004 to C-006, C-008 to C-010, C-012 (abstracts from Semantic Scholar, fetched again). All quotations are verbatim and within 40 words. No source was found misattributed, unsupported or nonexistent, so no entry has status `corrected` and none was `removed`.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Rudin et al. 1990 (ref. cited as a judgement benchmark) | metadata | could not open | none | stays unverified; marked so in the synthesis |
| C-013 | Mohamed et al. 2018 (paper's ref. 22) | metadata | could not open | none | stays unverified; B-01 rests on C-006 and Fig. 2c/2f |
| C-015 | Li et al. 2021 (paper's ref. 37) | metadata | could not open | none | stays unverified; D-09 is Minor, Low confidence |
| C-016 | Jin et al. 2019 and its Author Correction (paper's ref. 11) | metadata | could not open | none | added in Phase 7 (the review cited the correction but had no entry); unverified, background only |
| C-017 to C-019 | FAIR principles; reproducibility manifesto; JCGM guide | none | could not open | none | added in Phase 7 (named in 05_methods.md from the method's checklists); not opened, no finding rests on them |

Valid: C-001 to C-010, C-012, C-014 (12 sources). Of these, C-001 and C-003 at full text; the others at abstract level (C-002 and C-007 publisher abstract with Extended Data legends; C-004 to C-006, C-008, C-009, C-010, C-012, C-014 abstract). C-014 (paper's ref. 31) was upgraded from `metadata`/`unverified` to `abstract`/`confirmed`: the Crossref record carries the abstract, which the reviewer had not found.

The two sources behind the one Contradicted verdict (D-08):

- C-001 (ref. 36), full text re-opened. The quotation is in the Results: "The estimation of Huang-Rhys factors greater than one for both samples is indicative of strong e-p coupling, supporting our identification of IX-polarons as determining the underlying photophysics." The values are S = 3.1 ± 0.4 (3R) and 1.6 ± 0.2 (2H), from a multipeak fit of discrete phonon replicas at 4.2 to 7 K in hBN-encapsulated MoSe2/WSe2 stacks with twist angles of about 4.5°, 57° and 58.9°; the source adds that the lineshape varies across the sample, so the values depend on the local environment. The paper's own S-values come from a single-mode linewidth model fitted at 80 to 220 K: S = 0.4 (ħω = 29.4 meV) for WSe2/MoSe2 and S = 18.1 (ħω = 11.3 meV) for MoSe2/PEA; in that model the T → 0 width is 2.36 √S ħω = 44 meV for S = 0.4, which is the whole observed linewidth, so S = 0.4 is a statement about total width and slight temperature dependence, not a replica-based coupling. The two S-values are therefore not strictly comparable, but [36] calls its own S > 1 "strong", whereas the paper cites [36] for "weak exciton–phonon coupling". The Contradicted verdict stands; confidence lowered to Medium and severity to Minor (section 5).
- C-002 (ref. 35), publisher page re-read. Extended Data Fig. 2 legend, panel b: "a Huang-Rhys factor smaller than 1 for the interlayer HX in the bilayer and of approx. 4 for the intralayer HX in the monolayer". This is a high-lying exciton in bilayer WSe2 (ultraviolet emission), not the band-edge MoSe2/WSe2 IX. The citation verdict "Supports in part" stands; the full text is behind a paywall and was not obtained.

## 2. Numbers

Spectra and markers were re-extracted from the vector layer of the PDF (page 13 and page 15 paths, calibrated on the axis ticks); Fig. 3 is a 150 ppi raster, so its points were digitized from the crops (digitized points reproduce the paper's fit, see rows 13 to 15).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04, I-1: IX : X_A raw integrated counts, Fig. 2a | ≈ 10 (7 to 15) | 11.4 (10.2 by peak × FWHM) | vector curves: IX 1.17 to 1.56 eV 283.9, X⁻ + X⁰ 24.9 count·eV; peaks 1880 / 328 / 802, IX FWHM 149 meV | yes, text now "10 to 11" |
| B-04: PLQY ratio at 4.47 µW, Fig. 2c | ≈ 36 | 35.9 | markers: IX 23.1%, X_A 0.643% | yes |
| B-04, B-05: factor between the two | ≈ 3.6 | 3.1 (3.1 to 3.6) | 35.9 / 11.4 and 35.9 / 10.2 | corrected to "about 3" |
| B-04, E-02: same factor in Fig. 4 | 3.5 to 4.3 "common" | 3 to 6, not common | Fig. 4a vector curves, areas: WSe2/PEA 137 vs WSe2 5.7 to 8.4 (16 to 24; PLQY ratio 43.4/0.5 = 87); WS2/PEA 119 to 129 vs WS2 16 to 22 (5 to 8; 10.3/0.3 = 34) | corrected |
| B-05: 35.2/0.6 and 35.2/0.5 | 59 and 70 | 58.7 and 70.4 (1.85 orders) | arithmetic; Fig. 2f markers: means 35.2 (34 devices), 0.60 (15 devices), 0.49 (9 devices) | yes |
| B-05: same-device PLQY ratio | 36 (4.47 µW), 44 (1 µW) | 36, 43 (1.07 µW), 52 (0.63 µW) | Fig. 2c markers, 23.1/0.64, 30.4/0.71, 37.8/0.72 | partly: lowest power added (52) |
| B-06: devices above 40%, maximum | 13; 65.3% | 13; 65.6% | Fig. 2f markers | yes |
| C-02, C-03, C-04: area ratio of bilayer IX bands, Fig. 2d | ≈ 77 (50 to 110) | ≈ 40 (30 to 55) | peaks 2000 / 80 = 25; FWHM 119 and 70 meV in the spectrum itself (the review used 140 and 45 meV, the latter from Fig. 3e at 80 K): 25 × 120/70 = 39; direct integration ≈ 265 / 6.5 = 41 | no: corrected everywhere |
| C-03: Fig. 2e at 12.5 µW vs raw area ratio | ≈ 250; 3.3 (2.3 to 5) times | 251; ≈ 6 (4.5 to 8) times | markers: 288 at 4.47 µW, 251 at 12.5 µW, 116 at 140 µW; 251/40 | no: corrected; "common origin" remark dropped |
| C-04, I-2, D-03: k_r = η/τ and rate-ratio range | k_r ≈ 8 × 10⁶ s⁻¹; 3 to 65 | k_r = 0.352/43 ns = 8.2 × 10⁶ s⁻¹ (τ_r = 122 ns); 70.4 × 1.8/43 = 2.95; 70.4 × 40/43 = 65.5 | arithmetic | yes; caveat added: 43 ns is the longer of two components (4.2 and 43 ns, amplitudes not stated) and η is a device mean |
| D-07: classical-limit slope and S·ħω | 189.8 meV² K⁻¹; S·ħω ≈ 198 meV | end points 186 to 190; regression through 11 points 181 meV² K⁻¹ → 190 meV; fit S ħω = 204 meV | FWHM² = 5.55 S ħω² coth → 11.09 S ħω k_B per kelvin; k_B = 0.08617 meV/K | roughly; text now "190 to 200 meV" |
| D-07: FWHM(80 K), FWHM(180 K) | 138, 195 meV | 138.4, 194.4 (data); 137.8, 191.7 (paper's S, ħω) | digitized Fig. 3e points; model with S = 18.1, ħω = 11.3 | yes |
| D-07, D-09: range of ħω and S | ħω 6 to 13 meV, S 15 to 33 | refit (σ = 2.4 meV): ħω = 11.25 (S = 18.11); 10 to 12.5 meV at 1σ, 8.5 to 13.75 at 2σ; S 16 to 21 (1σ), 14.3 to 24.8 (2σ); with a free inhomogeneous term ħω ≤ 11 at 1σ, S ≥ 18.6 | least squares, profile over ħω | no: range was too wide; corrected in D-07, D-09, I-5, Topic 4 |
| D-06: ħω from the curvature of the ground-state curve, Fig. 3d | ≈ 18 meV (17 to 19.5); S = 22 or ħω = 21.9 | 17.95 meV (Q = 3.15, E = 0.40 eV); 17.6 meV from the point at Q = 6.3; 401/17.95 = 22.3; 401/18.3 = 21.9 | E = ½ω²Q², ω = √(2E)/Q, Q in Å·√amu, ħω = 1.0546 × 10⁻³⁴ × ω | yes |
| D-05, D-10, D-11: emission energy read from Fig. 3d | ≈ 1.00 eV | 0.99 to 1.00 eV (excited minimum 1.39 to 1.40 eV at Q ≈ 3.15, ground curve 0.40 eV); Q = 0 excited 1.478 eV | pixel analysis of the crop | yes |
| D-05: "harmonic Stokes shift 2E_d ≈ 0.8 eV" | 0.8 eV | 0.47 eV (1.478 − 1.00 = E_d + E_st) | plotted curves are far from equal curvature | no: corrected |
| D-07, D-10, D-11: linewidth from the calculated parameters | ≈ 230 meV at 80 K | 230.0 meV (S = 18.3, ħω = 21.9); 196 meV for ħω = 18; rms against data 58 to 90 meV | FWHM = 2.355 √S ħω √coth(ħω/2k_BT), x = 1.59 | yes |
| D-03, I-4: momentum-envelope weight | ≈ 10⁻³⁵ for σ_x = 5 Å, "cannot bridge" | Gaussian: 2.4 × 10⁻³⁵ (5 Å), 2.9 × 10⁻⁶ (2 Å), 0.04 (1 Å); exponential envelope (1 + Δk²a²)⁻³: 1.5 × 10⁻⁵ (5 Å), 2.5 × 10⁻³ (2 Å); with momentum modulo the perovskite lattice (G = 0.73, 0.74 Å⁻¹) the residual mismatch is 0.20 to 0.45 Å⁻¹ and the Gaussian weight at 5 Å is 10⁻⁵ to 10⁻² | Δk = 4π/3a = 1.263 Å⁻¹ (a = 3.317 Å); σ_k = 1/2σ_x; weight exp(−Δk²/2σ_k²) | arithmetic yes, conclusion no: the estimate depends on envelope shape and umklapp and cannot refute the mechanism; text corrected |
| A-09: 0.28 ps against combined uncertainty | "about five times" | 0.28/0.064 = 4.4 | √(0.05² + 0.04²) = 0.064 | corrected to 4.4 |
| B-03: slope of PLQY with power; spot irradiance | −0.27; ≈ 90 W cm⁻² per µW | −0.272 (30.4 % at 1.07 µW, 8.09 % at 139 µW); 1 µW / π(0.6 µm)² = 88 W cm⁻² | arithmetic | yes |
| A-08: sub-gap pump | 633 nm, 2 × = 3.9 eV, 400 meV below the PEA gap | 1239.84/633 = 1.959 eV; 3.92 eV; 2.40 − 1.96 = 0.44 eV | arithmetic | yes |
| D-09: unit conversion | 91 and 237 cm⁻¹ | 11.3 × 8.0655 = 91.1; 29.4 × 8.0655 = 237.1 | 1 meV = 8.0655 cm⁻¹ | yes |

Other readings off figures behind Major findings were checked again on the crops or the vector data: Fig. 2a (IX peak 1.88k at 1.43 eV, FWHM 149 meV), Fig. 2c, Fig. 2d, Fig. 2e, Fig. 2f, Fig. 3d (f3d.png), Fig. 3e (f3e.png) and Fig. 4a/b (f4a.png and the page crop). Fig. 4a: the vector layer holds traces for all six combinations (peaks 0.28k to 0.89k counts, FWHM 127 to 163 meV); the WSe2/BA and WSe2/HA traces are hidden under the shading of other curves, which explains why they cannot be seen on the page (E-01 text corrected).

## 3. Quotations

`build_claims.py --paper` found 46 of 48 registry claim texts exactly and two as words only (D-03, D-09). Both were checked by hand: D-03 ends the first part at "momentum-" and resumes at "enabling" with an ellipsis, eliding the superscript citation and the page break (the elision is acknowledged in the registry); D-09's "(91 cm-1)" is split by a line break in the extracted text. Both are correct and correctly located. A second mechanical search of every quoted string of 25 or more characters in phases 2 to 6 against the paper text found no misquotation of the paper; the strings not found were quotations from outside sources (checked against those sources, section 1), a few citation-bracket additions in the reference files (for example "[31]" for the superscript "31") and fragments cut by the search pattern. The quotations added in Phase 7 ("an enhancement of approximately two orders of magnitude compared to IXs in WSe2/MoSe2 (~0.5%)", "Although it is impractical to explore all possible material combinations…", "we demonstrate a new material platform and radiative mechanism for IXs", "diverse combinations", "plausible explanation") were checked verbatim against the paper text. Word limits: claim texts at most 44 words (limit 60), summaries at most 28 words (limit 40), citation quotations at most 27 words (limit 40); the validator reports no block over its limit.

## 4. Consistency

Verdicts, severities and confidences were compared between the scrutiny blocks, Appendix A of the synthesis and `claims.json` (built with `build_claims.py --write` after all edits): 48 rows, 0 differences. Before Phase 7 the three agreed as well; the differences that exist now are the Phase 7 changes listed in section 6. Each of the 12 Major findings appears under exactly one issue heading of 06_synthesis.md (I-1: B-02, B-04, B-05; I-2: C-04; I-3: D-04, D-06, D-10, D-11; I-4: D-03, F-03; I-5: D-07; I-6: E-03); C-03, D-08 and E-04 are now Minor and stay in the headings of their issues. Headline claims A-02, B-04, B-05, C-04, D-07, D-10 satisfy the headline rule (Partially Supported → Major; B-04 Cannot Evaluate → Major; A-02 Supported).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 (Major) | The procedure is given in Supplementary Note 2 and the collection efficiency of the set-up was measured (Author contributions, p. 11); the same-device raw ratio already shows a large brightening | yes (Cannot Evaluate; Topic 1; the factor of 3 is stated) | none; Major kept: if the calibration is off by a factor of a few, the headline PLQY must be weakened, and the paper's own 10× brightening survives | — |
| B-04 (Major, headline) | As B-02; "all fabricated devices" are shown (Fig. 2f) and the monolayer reference is in the same device | yes | none | — |
| B-05 (Major, headline) | 35.2/0.6 = 59 in Fig. 2f and 52 at the lowest power of the same device, so "over 50" is the paper's own number | yes (59 given; 52 added in Phase 7) | none; the narrower form (10× in counts) stands | — |
| C-03 (Major) | The ≈ 300 is one supporting number; the abstract's two orders also follow from the 34-device PLQY comparison | partly (C-04 listed the PLQY route, C-03 did not say the headline survives without it) | severity lowered to Minor | p. 5: "an enhancement of approximately two orders of magnitude compared to IXs in WSe2/MoSe2 (~0.5%)" (Fig. 2f); the headline is narrowed in C-04 |
| C-04 (Major, headline) | The paper compares efficiency, measured as PLQY over all devices, and names hBN encapsulation, annealing and twist alignment as what makes ordinary IX visible (p. 2) | yes (C-04, I-2) | none; Partially Supported fixes Major | — |
| D-03 (Major) | The principle is standard and is the paper's cited [31]; the p. 6 wording is hedged ("plausible explanation") | no: [31] had been called unread and the envelope estimate overstated | verdict lowered from Unsupported to Partially Supported (principle has a precedent in the abstract of [31]; its application here is shown only as a schematic); severity kept: the Discussion (p. 7) "demonstrate[s] a new material platform and radiative mechanism for IXs", ignoring the hedge | p. 6 and the abstract of [31] (C-014); estimate corrected (section 2) |
| D-04 (Major) | E_st = 70.9 meV is positive, so relaxation gains energy; the cell is stated in the Methods | yes (cell-size convergence, E_st unverified) | none | — |
| D-06 (Major) | S = E_d/ħω is the standard route and agrees with the fitted 18.1 | yes (the mode energies differ: 18 against 11.3 meV, rechecked) | none | — |
| D-07 (Major, headline) | The fit is the standard single-mode form of the cited source and gives S = 18.1 ± 2.6; strong broadening is plain in Fig. 3e | yes, but the statistical range was too wide | none for the verdict; numbers corrected (ħω 8.5 to 14 meV, S 14 to 25 at 2σ) | — |
| D-08 (Major) | [35] reports S < 1; [36] uses another method, temperature and sample; the contrast uses one model for both stacks | partly (method difference acknowledged, consequence for the conclusion not) | severity lowered to Minor; verdict kept Contradicted, confidence High → Medium | p. 6: "This consistency indicates that the strong exciton–phonon coupling of the IXT/P originates from the rich phonon modes of the 2D perovskite" and Fig. 3e: the same-model contrast and the mode energies (11.3 against 29.4 meV) survive; only the agreement with the literature fails |
| D-10 (Major, headline) | The abstract says "We suggest" and p. 6 calls it "a plausible explanation"; S agrees with calculation and the band is broad | yes (hedge noted; two quantitative disagreements) | none; Partially Supported fixes Major | — |
| D-11 (Major) | ROKS absolute energies are uncertain by a few tenths of an eV and the S values agree | yes (caution stated in D-11) | none: the mode energy and width disagree independently of absolute energies | — |
| E-03 (Major) | The bands are similar and broad, and PLQY is high in all six | yes | none; the section is titled "Universality of self-trapped IXs" with no combination-specific test | — |
| E-04 (Major) | The sentence is hedged and states its own limit | no | severity lowered to Minor | p. 7: "Although it is impractical to explore all possible material combinations, our results nevertheless suggest that high PLQY IX emission … is universal"; p. 3: "can be achieved in diverse combinations", which Fig. 4b supports |
| F-03 (Major) | "New" refers to the high PLQY; the mechanism is proposed throughout | yes (platform is earlier work [14], [15]) | none | — |

All severities were re-rated on the rubric's tests alone. The rule "a limitation the paper itself states is at most Minor unless the conclusions go on to ignore it" was applied to E-04 (lowered) and to D-03, D-10 and F-03 (not lowered, because the Discussion and title go on without the hedge).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Area ratio of the two bilayer IX bands (Fig. 2d) was 77, from a width of 45 meV taken from Fig. 3e instead of the ≈ 70 meV of the spectrum itself (and 140 instead of ≈ 120 meV) | ≈ 40 (30 to 55); plotted ratio 6 (4.5 to 8) times the area ratio | group_C, 06_synthesis | C-01, C-02, C-03, C-04 | no |
| 2 | "A common factor of ≈ 3.6 (3.5 to 4.3)" between raw and PLQY ratios in three heterostructures, and a possible common origin with the Fig. 2e correction | ≈ 3 in Fig. 2 (3.1 to 3.6); 3 to 6 in Fig. 4; not common | group_B, group_C, group_E, 05_methods, 06_synthesis | B-02, B-04, B-05, C-03, E-02 | no |
| 3 | C-03 severity Major although the headline stands on Fig. 2f | Minor, with the passage | group_C, 06_synthesis | C-03 | no (severity Major → Minor) |
| 4 | D-03 called [31] unread and said an envelope estimate shows localization "cannot bridge" Δk | [31] abstract read (C-014 confirmed); estimate shown to depend on envelope shape and umklapp (10⁻³⁵ to 10⁻²); verdict and text rewritten | group_D, 04_references/ref_31, 01_checklist, 06_synthesis, citations.json | D-03, F-03 (text), I-4 | yes: D-03 Unsupported → Partially Supported (Major kept) |
| 5 | D-08 severity Major, confidence High although the S-values are not strictly comparable and the paper's conclusion survives | Minor, Medium, defence paragraph and details of [36]'s samples | group_D, ref_36, 06_synthesis | D-08 | no (Contradicted kept); severity and confidence lowered |
| 6 | E-04 severity Major although the sentence states its own limit | Minor, with the passage | group_E, 06_synthesis | E-04 | no (severity Major → Minor) |
| 7 | Range of ħω (6 to 13 meV) and S (15 to 33) too wide for the data; S·ħω quoted as a single 198 meV | refit: ħω 8.5 to 14 meV, S 14 to 25 (2σ); S·ħω 190 to 200 meV | group_D (D-07, D-09), 05_methods, 06_synthesis | D-07, D-09 | no |
| 8 | D-05 gave the Stokes shift as 2E_d ≈ 0.8 eV | 0.47 eV from the plotted curves | group_D | D-05, D-11 | no |
| 9 | E-01: WSe2/BA and WSe2/HA "no trace" | traces are in the vector layer, hidden under shading; display issue only | group_E, 06_synthesis | E-01 | no |
| 10 | B-01 wording of what [21] reports ("about 1% (maximum 0.6%)") | 1% as prepared, an earlier maximum of 0.6%, over 95% after treatment | group_B | B-01 | no |
| 11 | A-09 "about five times" | 4.4 times | group_A | A-09 | no |
| 12 | k_r and rate ratio presented without the bi-exponential caveat | caveat added | group_C, group_D, 05_methods, 06_synthesis | C-04, D-03 | no |
| 13 | C-06 width (45 meV) | ≈ 70 meV in the spectrum shown | group_C | C-06 | no |
| 14 | citations.json: C-014 unverified; sources cited in the review without an entry (Jin 2019 correction, FAIR, manifesto, JCGM) | C-014 → abstract/confirmed; C-016 to C-019 added as unverified; notes updated for C-001 to C-003, C-011, C-013, C-015 | citations.json, 06_synthesis (Appendix B, section 6, Appendix C, first lines) | — | no |
| 15 | Synthesis text and Appendix A after the above | all places updated; `claims.json` written by `build_claims.py --write` | 06_synthesis.md, claims.json | C-03, D-03, D-08, E-04 | see rows 3 to 6 |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (the review's own citations had no error; the Phase 3 statement that [31] was unread and the values 77, 3.6, 3.5 to 4.3, 6 to 13 meV, 15 to 33, 2E_d ≈ 0.8 eV and "cannot bridge" no longer appear in any phase file).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:

- C-011 (Rudin et al. 1990): the checklist item P-26 (what a complete linewidth analysis includes) is a judgement benchmark; no verdict rests on it.
- C-013 (Mohamed et al. 2018, paper's ref. 22): B-01 (monolayer PLQY "consistent with the previous reports"); B-01 is Minor and rests on C-006 and the paper's own Fig. 2c/2f.
- C-015 (Li et al. 2021, paper's ref. 37): D-09 (assignment of 91 cm⁻¹ to a Pb–I mode); Minor, Low confidence.
- C-016 (Jin et al. 2019 with correction): the remark that ref. 11 carries a publisher correction; background only.
- C-017 to C-019 (FAIR, manifesto, JCGM): named in 05_methods.md; no finding rests on them.

Partly verified: C-002 (abstract and legends only), C-007 (abstract only; the linewidth equation attributed to ref. 29 was not seen), C-014 (abstract only), and the sources read at abstract level for the statements they support. The Contradicted verdict (D-08) rests on C-001, opened in full text, and C-002; no Critical severity exists.
