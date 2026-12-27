# Verification log

Done in a fresh context: no (no sub-agent tool). The phase was done by the same agent that wrote phases 1 to 6, so it is not independent; it was done after a context summary (see the interruption note), which gave some distance from the earlier reasoning but not a fresh context. Every check below was run on the files on disk, not from memory.
Web access: yes

Interruption note: the run was interrupted once by a usage limit late in the work, before this log was written. It was resumed from the output folder and the work folder, under the same brief and the same isolation rules. After the resume I re-read the output files, rebuilt every generated file from its sources, and ran the checks below. During the resume I also re-measured two figure-derived quantities (see corrections 1 and 2 in section 6). One further event, unrelated to the review's content: the output of one earlier command ended with agent-proxy connection-failure lines for www.dora.lib4ri.ch and linkinghub.elsevier.com that this review did not initiate and cannot explain; they changed no result.

## 1. Sources

Sources whose result is error or could not open. The first block is about the review's own sources; the second block lists reference-list problems in the paper itself, which are findings of the review (E-07 and Phase 1), not errors of the review.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-019 | A. Madsen et al., New J. Phys. 12, 055001 (2010) | abstract; the publisher page refused the full text (access block); authors, title, volume and year confirmed from the Crossref record in this phase | could not open (full text) | none found | kept at abstract level; the checklist item P-25 that rests on it is a partly unverified judgement; D-01 (Partially Supported) lists it with other, opened sources; no negative verdict rests on it alone |
| C-028 | D. Afanasiev et al., Phys. Rev. X 9, 021020 (2019) (paper's [64]) | metadata | could not open | none found | removed from the basis of F-06; the statement stays marked unverified |
| C-033 | M. K. Crawford et al., Phys. Rev. B 49, 9198 (1994) (paper's [39]) | metadata | could not open | none found | removed from the basis of C-02; the claim states that it was not opened |
| C-034 | G. Cao and P. Schlottmann, Rep. Prog. Phys. 81, 042502 (2018) (paper's [44]) | metadata | could not open | none found | no verdict rests on it; C-11 states that it was not opened |
| C-032 | W. Gotze and M. Sperl, Phys. Rev. E 66, 011405 (2002) | metadata (Crossref record at the locator the paper gives for [62]) | could not open | paper's reference does not match its locator | used only to report the mismatch (E-07, Phase 1 Part B); not used as support |
| C-014 | R. Kukreja et al., Phys. Rev. Lett. 121, 177601 (2018) (paper's [49]) | abstract | valid for [49] | paper's [63] (El Shawish et al.) carries this locator, so [63] does not resolve | [49] used; [63] reported as unresolved in E-07 |

Reference-list problems in the paper that the review reports and does not use as support: [62] and [63] (above); [13] and [40] are the same article (C-010 counts once); [10] (C-025, Tumbleson et al.) concerns magnetic helices, not Sr2IrO4; the books [28], [30] and [57] were not opened and have no citation id; two correction notices exist for [36] and [43] and do not bear on the paper's use of them.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-014, C-015, C-016, C-017, C-018, C-020, C-021, C-022, C-023, C-024, C-025, C-026, C-027, C-029, C-030, C-031, C-035 (30 sources). Ten of the confirmed sources were opened in full text (C-001 to C-010); the other confirmed sources, including C-019, were confirmed at abstract level, and C-031 was read only as a short record summary.

## 2. Numbers

Every number the review derived was recomputed with a script (`verify_numbers.py` in the work folder). Values read from figures are estimates and are marked as such in the review.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-08, C-07, synthesis 3.2.2: rotation exponent | 0.372 +/- 0.044 | 0.372 +/- 0.044 | 2 x (0.186 +/- 0.022) | yes |
| C-08: distance from quadratic prediction 2 x beta1 | 1.0 sigma (0.50 +/- 0.12) | 1.00 sigma | (0.50 - 0.372) / sqrt(0.12^2 + 0.044^2) | yes |
| C-08: distance from linear prediction beta1 | 1.6 sigma | 1.64 sigma | (0.372 - 0.25) / sqrt(0.06^2 + 0.044^2) | yes |
| C-08: quadratic prediction from the (3 2 -4) exponent | 0.668 +/- 0.014, 6.4 sigma | 0.668 +/- 0.014, 6.41 sigma | (0.668 - 0.372) / sqrt(0.014^2 + 0.044^2) | yes |
| C-08: linear prediction from the (3 2 -4) exponent | 0.9 sigma | 0.85 sigma | (0.372 - 0.334) / sqrt(0.007^2 + 0.044^2) | yes (rounded) |
| C-08: linear coupling to a published exponent near 0.19 | about 4 sigma | 4.14 sigma | (0.372 - 0.19) / 0.044 | yes |
| C-07: plain 2D XY value against the fitted 0.186 | 3.4 sigma | 3.36 sigma | (0.26 - 0.186) / 0.022 | yes |
| B-02: beta1 = 0.25 +/- 0.06 against 2D Ising 0.125, 3D XY 0.345, Vale 0.195(4) | 2.1, 1.6, 0.9 sigma | 2.08, 1.58, 0.91 sigma | |0.25 - x| / sqrt(0.06^2 + dx^2) | yes |
| B-05: 0.334 +/- 0.007 against 3D XY 0.345 and 3D Heisenberg 0.365 | 1.6 and 4.4 sigma | 1.57 and 4.43 sigma | (0.345 - 0.334) / 0.007; (0.365 - 0.334) / 0.007 (literature values taken as exact) | yes |
| B-04: T3D = 225 K against 227 K, each +/- 0.03 K | about 47 combined sigma | 47.1 sigma | 2 / (0.03 x sqrt 2) | yes |
| B-05: reduced temperature at 100 K for T3D = 227 K | 0.56 | 0.559 | (227 - 100) / 227 | yes |
| C-10: Delta-c exponent 0.258 +/- 0.11 against 0.26, 0.15, 0.36 | within about 1 sigma of each | 0.02, 0.98, 0.93 sigma | |0.258 - x| / 0.11 | yes |
| C-03, synthesis 3.2.3: rotation change | about 0.9 degrees | 0.94 degrees | 9.24 - 8.30 | yes |
| C-03: Ir-O1 change | about 0.002 A | 0.0020 A | 1.9645 - 1.9625 | yes |
| C-03: X-ray against neutron rotation | 9.2 against 11.8 degrees | 2.6 degrees apart | 11.8 - 9.2 | yes |
| E-06: strain of the basal bond | about 1 per mille | 1.0 x 10^-3 | 0.0020 / 1.9625 | yes |
| D-04: baseline offset over contrast, SM Fig. 9, 200 and 210 K | 9.5 and 6.2 | 9.56 and 6.19 | (1.0847 - 1) / 0.00886; (1.0728 - 1) / 0.01177 | yes |
| D-04: internal check of the SM numbers | g2(1) - g2(inf) = contrast | 0.00890, 0.01180, 0.00260, 0.00540 against 0.00886, 0.01177, 0.00263, 0.0054 | difference of the printed values | yes |
| D-08: mean exponent | 1.81 (sum 18.13) | 1.81 (18.13) | sum of the ten values / 10 | yes |
| D-05: rise of tau | factor 3 | 3.03 | 658 / 217.5 | yes |
| D-05: largest plotted lag at 200, 210, 215, 220 K (figure estimate, about 10 %) | first version 0.42, 0.70, 0.79, 1.07 x 10^3 s | 0.48, 0.80, 0.92, 1.45 x 10^3 s | Fig. 4(h): decade = 251.5 px (ticks at 409, 660, 912 px in the 3000 px image), 10^0 at 157.5 px; last-marker centres at 831, 888, 903, 953 px; lag = 10^((x - 157.5) / 251.5) | no: first version 10 to 30 % low; corrected (section 6, item 1) |
| D-05: tau divided by the largest lag | first version 0.52, 0.52, 0.51, 0.62 | 0.455, 0.450, 0.433, 0.454 (about 0.43 to 0.45) | 217.5 / 478; 361 / 803; 400 / 923; 658 / 1449 | no: corrected (section 6, item 1) |
| D-01: slow times against the series | 1 to 3 x 10^3 s against 30 min | 1.8 x 10^3 s | 30 x 60 | yes |
| A-03: energy scan, (1 2 0), 11.219-11.239 keV | maximum about 1.4-1.5 times the values 10 eV away | 1.5 | 3.3 / 2.2 (figure reading) | yes |
| Synthesis 4 (open question): scale bar of Fig. 4(d) | about 4.8 pixels against about 14 expected | 4.9 pixels against 14.1 expected | bar 180 px / 36.7 px per detector pixel in the enlarged image; lambda = 12.3984 / 11.215 = 1.1055 A, k = 5.6835 per A, pixel step in Q = k x 75e-6 / 1.5 = 2.84e-4 per A, 0.004 / 2.84e-4 = 14.1 | yes (an open question, not a finding) |
| D-09, F-06, D-03: how much faster the cited recoveries are | D-03 said 10 orders; D-09 said about 12; F-06 and the synthesis said 9 to 12 | Dean: few ps against 10 s and few hundred ps against 10^3 s, 12.5 orders each; extremes 10.5 to 14.5. Li: 8.5 to 12.3 | log10 of the ratio of the paper's 10 s and 10^3 s to 3 ps, 300 ps, 0.5 ns, 10 ns, 30 ns | no: made consistent (section 6, item 2) |
| D-09: ratio of the two times in each study | about 100 in both | 100 and 100 | 3e-10 / 3e-12; 1e3 / 10 | yes |
| Synthesis 6: reference count | 59 match, 2 mismatch, 3 books out of 64 | 64 | 59 + 2 + 3 | yes |
| Synthesis 1: claim tally | 10 Supported, 28 Partially Supported, 13 Unsupported | 10, 28, 13 (sum 51) | count of claims.json | yes |

## 3. Quotations

All 51 claim texts were compared with the paper text (whitespace, hyphenation and dash differences ignored). 46 are contiguous matches. Five (A-03, A-04, A-06, E-04, F-01) are interrupted in the PDF text by a figure caption (A-03, F-01), a page number (A-04), a footnote (A-06) or a page break (E-04); each part on either side of the interruption matches verbatim, and the registry says that interruptions are joined. The longest claim text has 51 words (limit 60; headline and tier-3 claims may have more). The same texts as printed in the 51 scrutiny blocks and in the registry match the claims.json texts.

Locations: the page given for each claim was checked against the page that carries the claim text. Seven were wrong by a page and were corrected (B-08, C-05, C-08, D-01, F-02, F-03, F-04); after correction no claim has a location whose pages differ from the pages carrying its text.

Other quotations from the paper (148 quoted strings in phases 0 to 5 were extracted and compared with the paper, the SM and the stored source texts): 121 match exactly. The other 27 are four titles of cited sources and one figure legend, two claim texts split by an interruption (see above), and condensed or transliterated passages (symbols such as beta or the tilde written in plain text, or an ellipsis over a gap). For every one that carries meaning ("g_inf is taken to be unity", "precisely 240 K", the sentences cited for [14], [24], [33], [37], [43-45], [48], [49]) I looked up the paper's wording and it says what the review says. The one that was my own wording inside quotation marks ("within the 5 K grid", C-04) was unquoted.

Quotations from sources: every quotation in citations.json (31 confirmed sources) is at most 40 words and was found verbatim in the stored full text or abstract of the source, ignoring whitespace, hyphenation and Unicode composition. Four unverified sources have no quotation.

## 4. Consistency

All 51 claims have the same verdict, severity, confidence and tier in the scrutiny block, in Appendix A of the synthesis and in claims.json; no difference was found. The ten headline claims in the registry are the ten headline claims in claims.json; none is Unsupported or Contradicted with a severity other than Critical, and none is Partially Supported with a severity other than Major. The only Critical findings (F-02, F-03) rest on opened sources and on the paper itself; no verdict or severity rests on one of the four unverified sources. Every source id used in any phase file exists in citations.json and every id in citations.json is used. The header table, the line under Appendix B, run.json and the value computed from citations.json all say partial.

## 5. Defence pass

For each Critical and Major finding, the strongest reply the authors could make from their own paper.

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| F-03 | The conclusion says "static and time-resolved": XPCS is the time-resolved part, and Fig. 3 shows the lattice locked to the magnetism, so together they show dynamics imprinted on the lattice. | yes, 3.1.1: the XPCS follows magnetic speckle only, no lattice quantity is measured in time, and the rotation is already 8.3 degrees above TN | none |
| F-02 | The wording is hedged ("suggest", "possible mechanism") and the data are consistent with the proposal. | yes, 3.1.2: hedging lowers the claim but supplies no test; domain-wall jamming and drift give the same data | none |
| A-03 | The sensitivities of (1 2 0) and (3 2 -4) are established in the cited work [18, 31]. | yes, A-03 and Topic 2: C-003 follows the (1,0,2) reflection and does not assign in-plane or three-dimensional sensitivity to these two reflections, C-031 is a synopsis of a theory paper, and the (1 2 0) energy scan changes only by about 1.5 times | none |
| B-02 | 0.25 +/- 0.06 is stated only as close to 2D XY, within the h4 variants. | yes, 3.2.1: the same value lies within about 2 sigma of 2D Ising and 3D XY | none |
| B-03 | The two peaks of the (1 2 0) rocking curve differ clearly in width (Fig. 1(g), 2(b)), so two components are in the data. | yes, the review accepts the two components (B-03 narrower form, section 2 of the synthesis) and doubts only their assignment and the fit | none |
| B-05 | 0.334 is within 1.6 sigma of 3D XY, and the 3D component exists only below 227 K, so the fit must use that range. | yes, 3.2.2: the 1.6 sigma is stated; the problems are a reduced temperature up to 0.56 and published order-parameter exponents of 0.18 and 0.195 for the same compound | none |
| B-07 | The XY character follows from the exponent and from the literature on XY anisotropy [14, 25]. | yes, B-07 and B-10: the cited literature disagrees (C-002) and a single exponent is not diagnostic | none |
| C-03 | The rotation change is clear in Fig. 3(a) and the Rietveld fits are standard; differences from neutron values come from temperature and from X-ray sensitivity. | yes, 3.2.3: the smooth change is accepted; the lack of error bars and the unexplained 2.6 degree offset are the findings | none |
| C-07 | The fit gives 0.186 +/- 0.022, in line with the h4 class and with 0.195 from the literature. | yes, 3.2.2: the h4 label spans 0.231 to 0.125 and the plain 2D XY value lies 3.4 sigma away | none |
| C-08 | Quadratic coupling follows from Eq. 1 and the fitted exponents agree with 2 x beta. | yes, 3.2.2: the algebra is accepted (E-01); the fit form assumes it, and linear coupling to a 3D-like exponent fits equally | none |
| C-09 | The lattice couples to the 2D component only, so the rotation should follow 2 x beta1, and it does (1.0 sigma). | yes, 3.2.2 gives this comparison and also the 6.4 sigma against the paper's own (3 2 -4) exponent; the class itself is not identified | none |
| C-10 | The ordinate is the slope relative to the high-temperature slope, so the unit label is a typing slip. | yes, C-10: treated as a dimensionless ratio; the fit still constrains nothing (0.258 +/- 0.11) and the baseline is extrapolated about 140 K | none |
| D-01 | Two steps are visible in all three ROIs (Fig. 4(e-g)) and the fits describe them. | yes, 3.2.4 and D-01 narrower form: the steps are accepted; the slow time is set by the series length and there is no static reference | none |
| D-03 | The Q dependence shows the expected trend and the paper calls the assignment "highly suggestive rather than definitive". | yes, D-03 and section 2 of the synthesis: the trend is accepted and the hedge credited; the critical character is untested | none |
| D-04 | All ten exponents exceed 1 with error bars shown. | yes, 3.2.4: the baseline is by convention, SM Fig. 9 shows offsets 6 to 10 times the contrast, and no sensitivity test is shown | none |
| D-05 | The ISF curves shift visibly to longer lags from 200 to 220 K (Fig. 4(h)), so tau rises whatever the fitting window. | yes, in part: D-05 now says that the curves do shift and that the verdict rests on four points, no divergence fit, tau slower than 10^3 s at 170-190 K, and a fitted time that is a near-constant fraction of the plotted window | wording tightened (section 6, item 1); verdict unchanged |
| D-07 | Compressed exponents are the signature of jammed or stress-driven dynamics [48, 59-63]. | yes, 3.2.4: compatible, but the diagnostics used in those works are not applied here | none |
| E-04 | Through the Siegert relation the ISF is the spin autocorrelation, which follows from the spin response contained in Eq. 4 by the fluctuation-dissipation theorem. | no, not in this form: the first version of E-04 called g2 a "four-point function", which is the wrong way to put it | answered with evidence: E-04 rewritten (Siegert relation; Eq. 4 is the spin-displacement cross-correlation and the spin autocorrelation with its order g^2 correction is not derived); verdict unchanged, because no response function, coupling value, timescale or ISF is calculated or compared with Fig. 4 |
| E-05 | In the uncoupled limit linear response gives an exponential decay, and independent channels give stretched forms [56, 58]. | yes, E-05: Eq. 4 says nothing about the uncoupled form, and the paper's own two-channel fit has exponents above 1 in each channel | none |
| E-06 | Elastic dipoles in a jammed network are the standard reading of gamma above 1 [59-63]. | yes, E-06: the model of C-006 has no magnetic coupling, and no estimate of g or of the stress scale is given | none |
| F-04 | The corner-sharing network is described in the cited work [Zafar et al.] as hosting local distortions in coupled layers. | yes, F-04: the cited abstract reports distortions, not collective magnetic fluctuations mediated by the network | none |
| F-05 | Discrete rearrangements are the natural reading of compressed exponents and of the fast and slow channels. | yes, F-05: that reading needs two-time maps, which are not shown, and a compressed exponent alone does not separate it | none |

No verdict was lowered or raised as a result of the defence pass.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Largest plotted lag windows in Fig. 4(h) were estimated as 0.42, 0.70, 0.79 and 1.07 x 10^3 s, giving tau/window of 0.52, 0.52, 0.51, 0.62. Re-measured against the calibrated axis they are 0.48, 0.80, 0.92 and 1.45 x 10^3 s, giving 0.43 to 0.45. The sentence "the fitted time follows the window" was also stronger than the evidence | Values replaced; the sentence now says the time is a near-constant fraction of the plotted window, which a window chosen from the decay would produce, and that the curves do shift to longer lags | 03_scrutiny/group_D.md, 05_methods.md (Topic 7), 06_synthesis.md (3.2.5), 02_claims_registry.md and claims.json (through the build) | D-05 | no (Partially Supported, Major, Medium) |
| 2 | Orders-of-magnitude comparison with the time-resolved work was given inconsistently (10 in D-03, 12 in D-09, 9 to 12 in F-06 and the synthesis, 9 in the reference note for [23]) | D-03 now says about 12; F-06 and the synthesis say roughly 9 to 14, depending on the pair compared; the note for [23] says roughly 9 to 12 | 03_scrutiny/group_D.md, group_F.md, 04_references/ref_23.md, 06_synthesis.md | D-03, D-09, F-06 | no |
| 3 | "Zero by subtraction" at the last plotted (1 2 0) point was inaccurate: the paper subtracts the intensity at the highest measured temperature, which it does not state; the last plotted points lie at about 0.03 to 0.04 | Reworded in B-01, B-03, B-04, B-05, Topic 3 and 3.2.1: near-zero values are partly a result of the processing, the reference temperature is not stated | 03_scrutiny/group_B.md, 05_methods.md, 06_synthesis.md | B-01, B-03, B-04, B-05 | no |
| 4 | E-04 described g2 as a four-point function, which is not the right way to say what XPCS measures | Rewritten with the Siegert relation; the finding (Eq. 4 is not connected to the measured ISF) is unchanged | 03_scrutiny/group_E.md | E-04 | no |
| 5 | Page locations wrong by one page for seven claims | Corrected to the pages carrying the text | 02_claims_registry.md, 03_scrutiny, claims.json | B-08, C-05, C-08, D-01, F-02, F-03, F-04 | no |
| 6 | Quotation marks around my own wording ("within the 5 K grid") | Removed | 03_scrutiny/group_C.md | C-04 | no |
| 7 | Quotations interrupted by captions, page numbers or footnotes did not match as one string | Interruptions marked in the build script; claims.json carries the joined text | scripts (work folder), claims.json | A-03, A-04, A-06, E-04, F-01 | no |
| 8 | Six summaries were longer than 40 words | Shortened | claims.json, 02_claims_registry.md | C-08, D-01, D-03, D-04, D-05, D-07 | no |
| 9 | Negative or partial verdicts listed unverified sources in their basis (C-033 for C-02, C-032 for E-07, C-028 for F-06) | The unverified sources were removed from the basis and replaced with paper locations or opened sources (C-014 for E-07); the text says that they were not opened | claims.json, 03_scrutiny | C-02, E-07, F-06 | no |
| 10 | Content errors found in the scrutiny text: B-08 internal evidence (the paper itself calls the Pk2 width rise "critical disorder" and shows Pk2 correlation lengths falling above about 180 K); B-03 text (one integrated intensity of the whole rocking curve, not the summed areas of both peaks); an "eight points" count in B-02; C-015 described as Sr3Ir2O7 only through its record title (basis of B-05); the literature paragraph of A-03 on the (1,0,2) reflection of [18]; D-06 internal evidence (SM Fig. 6 shows 200 K and 205 K, and no (1 2 0) time above 100 K is plotted) with the checklist reference reduced to P-16 | Corrected in the claim blocks | 03_scrutiny, claims.json, 04_references, 02_claims_registry.md | A-03, B-02, B-03, B-05, B-08, D-06 | no |
| 11 | 00_extraction.md: the Pk2 width series was called "6 points" (it has seven, 210 to 237 K); items 9 and 10 of the headline list were not marked as non-headline in the registry | Corrected and annotated | 00_extraction.md | none | no |
| 12 | Madsen et al. (C-019) note said the authors were "as recalled" | Authors, title, volume and year confirmed from the Crossref record; the note was updated | citations.json, 06_synthesis.md | none | no |

Final sweep: after the corrections, a search of every phase file found no remaining use of a source marked as an error, no use of the first lag-window values, no remaining "10 orders" or "9 to 12 orders" statement, and no remaining "four-point function".

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them:
- C-028 (paper's [64], Afanasiev et al. 2019, metadata only): the part of F-06 that says the paper's dynamics align with magneto-optical and reflectivity measurements; F-06 is Unsupported (Minor) on the basis of opened sources and of the paper itself.
- C-032 (record at the locator of [62], metadata only): the statement in E-07 that [62] does not resolve as cited.
- C-033 (paper's [39], Crawford et al. 1994, metadata only): the mention in C-02 that this source was not opened; the verdict of C-02 rests on the paper's own figure and on other opened sources.
- C-034 (paper's [44], Cao and Schlottmann 2018, metadata only): the mention in C-11 that this source was not opened; the verdict of C-11 rests on the full text of C-007 and on the abstract of C-023.
- Abstract-only sources carry statements limited to what the abstracts say; the Madsen et al. (2010) full text could not be opened, so the checklist item P-25 is a partly unverified judgement.
