# Verification log

Done in a fresh context: yes (a separate agent that had the skill files and the review files but not the reasoning behind them; it read the paper, its supplement and the sources itself).
Web access: yes

## 1. Sources

Sources whose result is error or could not open. All other sources are in `citations.json`.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | Crawford et al. 1994, paper's [39] | abstract | could not open beyond the abstract, which does not say whether a c-axis anomaly was measured | none | stays unverified; C-02 also rests on C-012, which was read in full |
| C-014 | Crossref record for PRL 121, 177601, paper's [63] | metadata | record is Kukreja et al., not the authors given for [63] (an error in the paper's reference list, not in the review) | none in the review | confirmed at record level; status unverified because no content was read |
| C-015 | Crossref record for PRE 66, 011405, paper's [62] | metadata | record is Gotze and Sperl, not Falcao et al. (same) | none in the review | as C-014 |
| C-016 | Chen et al., PRL 110, 217201, paper's [47] | metadata | title confirmed ("Jamming Behavior of Domains in a Spiral Antiferromagnetic System"); content not reached | none | stays unverified; E-07 and E-08 now say only the record was reached |
| C-017 to C-020 | McCusker 1999; Shpyrko 2014; Madsen 2010; Hohenberg and Halperin 1977 | metadata | named as benchmarks in Phase 1, never opened; records match | none | added to `citations.json` as unverified; no verdict rests on them |

Valid (opened, record matches, and the source reports what the review says): C-001 to C-012 (12 sources). Quotations were re-checked against freshly downloaded arXiv text for C-001 to C-011 and against the saved open-access PDF text for C-012. Record checks run with `scripts/verify_citations.py` on all 20 entries: 17 match; the 3 mismatches are C-014 and C-015 (the intended finding) and C-010 (arXiv year 2009 against journal year 2010, fixed in the reference text).

Points about sources that needed a correction in the review: (a) C-007 (Ye et al.) is the paper's own [18], not "not cited by the paper" as Appendix B said; B-05 said "Neither is cited in the paper" about C-001 and C-007, which is wrong for both (the paper cites [25] and [18]; what it does not do is compare its exponent with their values). (b) For [47] the scrutiny files said "read as abstract only"; only the record was reached. (c) A-06 said the cited sources were not opened; [18] was (C-007), and it does not use the (1 2 0) label, so A-06 stays Low confidence.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04, synthesis | TN 244 against 240 K is 5 sigma | 5.0 | (244-240)/0.8 | yes |
| B-04, Topic 1 | T3D 225 against 227 K is about 50 sigma | 47 | 2 / (0.03 x sqrt 2) | yes (about) |
| B-05, B-06 | beta1 = 0.25 +/- 0.06 is 1.65 sigma below 3D XY (0.3485) | 1.64 | (0.3485-0.25)/0.06 | yes |
| B-05 | 2 beta1 = 0.50 +/- 0.12, a 24% uncertainty | 0.50 +/- 0.12, 24% | 2 x 0.25; 0.12/0.50 | yes |
| D-05, synthesis | beta = 0.186 +/- 0.022 is 7 sigma below 3D XY | 7.4 | (0.3485-0.186)/0.022 | yes |
| D-04 | angle exponent 0.372 +/- 0.044 against 0.668 +/- 0.014 is 6.4 sigma | 6.4 | 0.296 / sqrt(0.044^2+0.014^2) | yes |
| D-04 | against 0.50 +/- 0.12 is one sigma | 1.0 | 0.128 / sqrt(0.044^2+0.12^2) | yes |
| B-08 | beta2 = 0.334 +/- 0.007 is 2 sigma from 3D XY, 1 sigma from 3D Ising (0.3265) | 2.07; 1.07 | (0.3485-0.334)/0.007; (0.334-0.3265)/0.007 | yes (3D Ising 0.32653 read in C-009) |
| D-03 | 0.258 +/- 0.11 is 43%, 0.8 sigma from 3D XY | 43%; 0.83 | 0.11/0.258; (0.349-0.258)/0.11 | yes |
| F-05, Fig. 4(j) | mean gamma 1.81 | 1.81 | (2.45+1.3+1.3+1.5+1.65+2.15+1.95+1.97+1.72+2.09)/10 = 18.08/10, values read from the figure | yes |
| Fig. 2(b), B-12 | 7 Pk2 widths between 210 and 237 K | 7 | counted on a 700 dpi render | yes |
| B-03, Topic 6 | 0.09 deg is about thirty pixels | 31 | 0.09 / (75e-6 / 1.5 rad = 0.0029 deg) | yes (the pixel is an angle on the detector, the 0.09 deg an omega offset: an order-of-magnitude comparison only) |
| D-01, Topic 2 | rotation 8.3 deg at 255 K derived from d(Ir-O1) and a | 8.34 deg | a(255 K) = 5.49242 A (interpolated, SM Table I); arccos[(a / 2 sqrt 2) / 1.9625] | yes; the paper does not state its formula, so "derived" is the review's inference, and the relation reproduces Fig. 3(a) to about 0.1 deg (9.1 deg against 9.2 deg at 150 K) |
| D-01 | 2.5-3.5 deg below the neutron 11.8 deg; Delta theta 0.9 deg against 0.36 deg | 3.5 to 2.6; 0.9; 2.5 times | 11.8-8.3, 11.8-9.2; 9.2-8.3; 11.72-11.36 = 0.36 | yes |
| C-04 | 1.9645 A is 0.017 A below 1.981 A | 0.0165 | 1.981-1.9645 | yes |
| D-06, C-01 | a shrinks by about 0.3% from 375 to 15 K | 0.34% | (5.5004-5.4815)/5.5004 | yes |
| E-11 | tau rises 3 times from 200 to 220 K | 3.03 | 658.5 / 217.5 | yes |
| E-01, Topic 5, synthesis, Phase 0 | SM Fig. 9 plateaus g2(inf) of 1.0847, 1.0728, 1.0059, 1.0021 | 1.084712, 1.07283, **1.003855**, 1.002135 | read from the text boxes of SM Fig. 9(d-g) at 400 dpi | **no for 215 K**: 1.0059 should be 1.0039; corrected everywhere |
| E-01 | speckle contrast 0.003-0.012 | 0.0026-0.0118 | SM Fig. 9 text boxes (0.008862, 0.011768, 0.002628, 0.005380) | yes |
| E-10, E-11 | tau 217.5 +/- 1.1, 361.3 +/- 1.3, 399.7 +/- 1.8, 658.5 +/- 2.3 s; gamma 1.946, 1.967, 1.716, 2.090 | same | SM Fig. 11 text boxes | yes |
| Phase 0 | Eq. 3 has seven free parameters, about 21 points | 7; 21-22 | C, A, TN, beta1, B, T3D, beta2; points counted in Fig. 2(a) | yes |
| Summary | 57 claims: 19 Supported, 27 Partially Supported, 11 Unsupported | same | `build_claims.py` | yes |

## 3. Quotations

All 57 claim texts were matched mechanically against `paper.txt` by `build_claims.py` (57 exact, none missing). Every other double-quoted passage in files 00 to 06 was then matched against the paper and the supplement text. Mismatches found and corrected, all paraphrases placed in quotation marks: "dynamically imprinted" (synthesis; the paper has "dynamically imprinting critical magnetic fluctuations onto the lattice framework"); "total scattering on single crystals" (synthesis, now "total scattering measurements on single crystals"); "mathematically restricting ... gamma = 1" and "mathematically forcing" (synthesis); "rigorous foundation" (F-02 block, paper has "rigorous theoretical foundation"); "ballistic motion of domain boundaries" and "under elastic relaxation" (E-08; the paper has "ballistic-like motion of magnetic domain boundaries" and "under the influence of elastic relaxation"); "scale-invariant critical disorder due to the collapse of the 3D stacking order" (B-13; the paper has "...collapse of the 3D interlayer staggered AFM stacking order"); "collapse of bulk 3D order", "consistent with 3D XY", "predominantly d = 2 with XY pseudospins" (B-01, B-08, B-07). The label quoted for Fig. 3(c) ("dc/dT minus the high-T slope") was replaced by the legend as printed, "dc(T)/dT - High-T slope". Locations of the claims were spot-checked against the page images (Figs. 2, 3, 4; SM Figs. 6, 7, 9, 11) and agree. Quotations from outside sources were matched against the downloaded text (see section 1).

## 4. Consistency

`build_claims.py --write` built `claims.json` from the registry and the blocks; the verdict, severity, confidence and tier of all 57 claims in the Appendix A table of the synthesis were then compared with it: no differences after the two severity changes in section 5 were applied to both. The headline list in section 9 of the synthesis matches the twelve headline claims of the registry. Inconsistencies found outside the claim values: the synthesis and Phase 5 treated the SM Fig. 11 baseline of 0 as a fixed, unreached baseline (see section 6, item 1); the Phase 0 count "about 22 points" and the Phase 3 count "about 21" are the same figure counted two ways and both stay as "about".

## 5. Defence pass

Re-rated on the rubric's tests alone, before looking at the stated ratings.

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| G-05 Critical | "Imprinting" means the lattice inherits the critical scaling of the magnetic order, which Fig. 3 shows statically; the conclusion is hedged in the abstract ("suggest ... possible mechanism"). | Yes: the static part is judged separately in G-01 and D-05; the dynamic part has no measurement behind it (XPCS used magnetic Bragg peaks at the Ir L3 edge only). | none; stays Critical, since the dynamic part does not stand in any form |
| B-03 Major (headline) | Two peaks are resolved with different temperature dependences, and the paper itself cites [25] for the extrinsic reading. | Yes (alternatives: grains, defects, extinction; no structural-peak scan). | none |
| B-04 Major | The uncertainties are statistical fit errors and the 244 K comes from the same fit that gives the exponents. | Yes (pinned TN, 7 parameters, 0.03 K errors, 5 and 50 sigma differences). | none |
| B-05 Major (headline) | The fit is as reported; 0.25 +/- 0.06 is what it returns. | Yes: the issue is discrimination between 2D and 3D XY, not the fit value. | none |
| B-07 Major (headline) | The exponent agrees with the published 2D XY-h4 window and [25] supports XY anisotropy. | Yes (one exponent; [24] argues against strong XY). | none |
| D-03 Major | The caption calls Delta(dc/dT) the "spontaneous magnetoelastic strain", so a derivative was intended. | Yes: a derivative would scale as (TN - T)^(2 beta - 1), not as the length change fitted; the baseline is 1.0 on an axis in A/K. | none |
| D-04 Major (headline) | The angle exponent agrees with one magnetic exponent, and the Landau form is standard. | Yes (no direct plot; 6.4 sigma against the 3D reflection). | none |
| D-05 Major (headline) | The rotation exponent 0.186 is 7 sigma from 3D XY and in the XY-h4 window. | Yes (inheritance not shown beyond one exponent from a derived angle). | none |
| E-01 Major | The unit baseline is stated only for curves with no plateau; the (3 2 -4) curves use the measured plateaus of SM Fig. 9. | **Not in the review as written**: it argued from those plateaus against the unit baseline for all curves. | evidence rewritten (section 6, item 1); severity kept: for the 100 K curves the baseline, set at 1 while the data end at 1.001-1.003 on a 0.003-0.01 decay, fixes the slow component |
| E-03 Major | The paper states in the same section that the assignment is "highly suggestive rather than definitive", and Fig. 4(c,d) shows the two components and the ROI split. | Partly. What remains is a missing quantification (pixel-to-Q, fractions per region), and E-04 carries the substantive finding. | **severity lowered Major to Minor** (the paper states the limitation itself; the gap is a clarification); verdict unchanged |
| E-04 Major (headline) | The channel assignment is hedged ("likely", "suggestive"). | Yes, and the introduction states the slow-channel assignment without that hedge; the slow time is unbounded and the one source is picosecond RIXS. | none (headline rule: narrower form stands, so Major) |
| E-05 Major (headline) | The decays are clear and well sampled, the flat 170-190 K curves are a stability control. | Yes (acknowledged in E-09); the remaining gaps are the assumed 100 K baseline, four temperatures and no repeat run. | none; evidence text corrected as in E-01 |
| E-07 Major (headline) | gamma > 1 as collective dynamics is the usual reading [47-49]. | Yes (no tau(q) test, drift not excluded). | none |
| E-11 Major (headline) | The abstract says "signatures", and the text says "consistent with". | Yes (four points, no divergence fit, tau at 190 K above the window). | none |
| F-02 Major | Eq. 4 is the standard linear-response result and "foundation" does not mean it predicts the decay shape. | Yes (no link from the cross-spectrum to the spin-spin decay). | **severity lowered Major to Minor**: the finding is an overstated word; no experimental conclusion rests on it, and a rewording leaves every conclusion standing; verdict Unsupported unchanged |
| F-03 Major | Uncoupled fluctuations are Debye by definition in linear response. | Yes (single-medium stress relaxation gives gamma > 1 without coupling; nothing derived). | none: the statement is used to read gamma > 1 as evidence of coupling, which bears on G-02 |
| G-01 Major (headline) | The rotation tracks the order parameter, and [38] documents local distortions. | Yes ("local", "canting" and "time-resolved" are not shown). | none |
| G-02 Major (headline) | The sentence is hedged ("suggest", "possible"). | Yes (nothing ties the dynamics to SOC or to the lattice). | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The review read the SM Fig. 9 plateaus (1.0847 ...) as contradicting a unit baseline for the 200-220 K (3 2 -4) curves, and read the baseline of 0 in SM Fig. 11 as a fixed baseline the data do not reach. The SM Fig. 9 caption says those plateaus were used to build the ISFs, so SM Fig. 11 fits baseline-subtracted curves. The unit baseline applies to the 100 K (1 2 0) curves without a plateau. | E-01 evidence, strongest reading and summary rewritten around the 100 K curves (SM Fig. 7 ends at 1.001-1.003; decay only 0.003-0.01); E-05, E-07, E-10, E-11 and Phase 5 Topic 5 and the synthesis paragraph and summary adjusted; E-10 no longer depends on E-01. | 03_scrutiny/group_E.md, 05_methods.md, 06_synthesis.md | E-01, E-05, E-07, E-10, E-11 | no |
| 2 | The 215 K plateau was given as 1.0059; SM Fig. 9(f) prints g2(infinity) = 1.003855. (The last plotted point is near 1.0057, so this printed value appears to sit below the data; the SM does not explain it.) | corrected to 1.0039 | 00_extraction.md, group_E.md, 05_methods.md, 06_synthesis.md | E-01 | no |
| 3 | Severity of E-03 and F-02 (see section 5). | Major to Minor; moved from the Major list to the Minor list in the synthesis; counts now 15 Major, 22 Minor | 03_scrutiny/group_E.md, group_F.md, 06_synthesis.md | E-03, F-02 | severity only |
| 4 | C-007 described as not cited by the paper; B-05 said neither source is cited; [47] described as read as an abstract. | corrected (see section 1) | 06_synthesis.md, group_B.md, group_E.md, group_A.md | A-06, B-05, E-07, E-08 | no |
| 5 | Stale reading-list notes in the registry ("abstract only reachable" for [27] and [38], which were read in full). | updated | 02_claims_registry.md | none | no |
| 6 | Paraphrases in quotation marks (section 3). | made verbatim or unquoted | 06_synthesis.md, group_B.md, group_D.md, group_E.md, group_F.md | none | no |
| 7 | Appendix C called McCusker et al. a source "for the neutron structure"; it is the Rietveld guidelines. Synthesis said Phase 7 had not been run. | corrected; the Citation verification section, header value (partial), Appendix B and Appendix C rewritten from `citations.json` | 06_synthesis.md | none | no |
| 8 | Four checklist benchmarks (McCusker, Shpyrko 2014, Madsen, Hohenberg and Halperin) had no citation id. | entries C-017 to C-020 added | citations.json, 06_synthesis.md | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was marked as an error; the two reference records [62] and [63] are errors in the paper, described as such), and no remaining use of the figure 1.0059 other than the correction note in 00_extraction.md, of a "fixed baseline" for the 200-220 K curves, or of "abstract only" for [47].

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 (Crawford, abstract only) on the c-axis anomaly in C-02, which also rests on the confirmed C-012; C-016 (Chen, record only) on the reading of E-07 and E-08, carried by the confirmed C-004 and C-005; C-014 and C-015 (record-level checks of two defective reference entries) on F-04; C-017 to C-020 (benchmarks not opened) on the checklist items P-25 and P-27 to P-31. No Contradicted verdict exists. The one Critical finding (G-05) rests on the paper's own text and on the confirmed C-012.
