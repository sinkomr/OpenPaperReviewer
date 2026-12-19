# Verification log

Done in a fresh context: yes
Web access: yes

Phase 7 was done by a separate sub-agent that had the phase files and the review folder but not the reasoning behind the review. The checker's model is reported to it as Claude Sonnet 5.5 (`claude-sonnet-5-5`), the same model as the existing `run.json` entry. Its reasoning effort is not shown to it, so no separate `models` entry was added and the effort of Phase 7 is not recorded here; the existing entry's effort ("high") is the one reported for the main review session.

## 1. Sources

Sources whose result is error or could not open:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Hofmann et al., Appl. Phys. A 88, 147 (2007) [ref. 13] | metadata | could not open | n/a | stays unverified; D-04 stays Cannot Evaluate; D-02 notes it as unread |
| C-007 | Neves et al., Mater. Lett. 400, 139170 (2025) [ref. 11] | metadata | could not open | n/a | stays unverified; F-05 stays Cannot Evaluate; F-04 rests on C-001 and C-005 |
| C-008 | Stoll and Schweiger, J. Magn. Reson. 178, 42 (2006) [ref. 12] | metadata | could not open | n/a | stays unverified; no review statement depends on its content |

Valid: C-001 (opened in full at nature.com in this check, not only relied on from Phase 4: the quotations on "remains unclear and is still under debate", "only two EPR signals ... Zni (I2) and shallow donor center (I4)", Q = 400/1300/8000, "do not follow Curie law", "saturation behavior", "unable to critically couple the cavity" above 80 K, I3 Gaussian about 0.2 mT, I4 Lorentzian about 0.1 mT, "the same sample volume was used" and the 4 mm synthetic-quartz tube were all found in the text), C-002, C-003, C-004, C-005 (abstracts read through OpenAlex records; each recorded quotation is in the abstract and supports the specific statement the review attaches to it) (5 sources). The record lookup (`verify_citations.py`) matched all 8 records on first author and year; the title is not in the reference text, so titles were compared by hand against the OpenAlex and Crossref records and agree. No correction or retraction was reported. C-005's abstract does not give the 5-300 K range; the review already says that range is taken from C-001's description, and the entry's note says so.

Sources cited in phases 1-6: all eight appear in `citations.json`; a search of every phase file for `C-0nn` found no other id. The paper's own references [1]-[4], [6]-[8], [10] are background only, not relied on by any finding, and are not citations of the review.

## 2. Numbers

Values read from the 300 dpi crops (Fig. 4: `fig4-09.png`, Fig. 5: `fig5-10.png`, Table 1: `p8-08.png`) were read again. Reading uncertainty used: ± 0.15 in DI_corr, ± 150 in Q, as the review states. The top of the Fig. 4a crop is cut off at DI_corr = 9; the N2 297 K point (8.8) was read at its marker.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04 / I-2: V_O+ rise 5 to 50 K, N2, corrected | x3.7 | 3.68 | 5.15 / 1.4 | yes |
| same, air | x7.1 | 7.13 | 8.2 / 1.15 | yes |
| Q-correction undone, N2 | x2.3 (6160 to 13905) | 2.26 | 1.4 x 4400 = 6160; 5.15 x 2700 = 13905; 13905 / 6160 | yes |
| same, air | x5.3 (4025 to 21320) | 5.30 | 1.15 x 3500 = 4025; 8.2 x 2600 = 21320 | yes |
| C-04: uncorrected DI x T in units of Q(297 K), N2 | 12.9 (80-100 K), 8.55 (200 K), 8.8 (297 K) | 12.9, 8.55, 8.8 | DI_corr x Q(T)/Q(297): 4.65 x 3600/1300 = 12.9; 4.2 x 4000/1300 = 12.9; 5.05 x 2200/1300 = 8.55 | yes |
| C-04: raw DI 297 K against 200 K, N2 | 0.69 (0.62-0.78) | 0.69, but range 0.55-0.87 | (8.8/297) / (8.55/200) = 0.693. Varying Q(200), Q(297) by ± 150 each and the two DI_corr by ± 0.15: extremes 0.55 (Q 2350/1150) and 0.87 (Q 2050/1450) | central value yes; the stated range was too narrow. Corrected in C-04 and in I-2 (see section 6). Conclusion unchanged: the uncorrected DI x T changes by 8.8/8.55 = 1.03 (0.85-1.23) while the corrected value rises by 1.74 (8.8/5.05), so at least 70% of the apparent rise is made by the Q correction |
| C-04: Curie factor alone, 200 to 297 K | 0.67 | 0.673 | 200/297 | yes |
| C-04: N2 corrected value flat 4.1-5.3 from 40 to 200 K | yes | 4.1 (40 K), 5.15 (50), 4.3 (60), 4.2 (80), 4.65 (100), 5.3 (120), 5.25 (150), 5.05 (200) | read from Fig. 4a | yes |
| D-02: N2 donor loss, Zn_i gain, V_O+ gain, 5 to 50 K | 0.5, 0.8, 3.75 | 0.5, 0.8, 3.75 | 0.5 to 0; 0.3 to 1.1; 1.4 to 5.15 | yes |
| D-02: N2 total | 2.2 to 6.25, x2.8 | 2.2 to 6.25, x2.84 | 0.5 + 0.3 + 1.4; 0 + 1.1 + 5.15 | yes |
| D-02: air total | 4.45 to 10.4, x2.3 | 4.45 to 10.4, x2.34 | 1.2 + 2.1 + 1.15; 0 + 2.2 + 8.2 | yes |
| D-02: V_O+ gain over donor loss | "about 7" (N2), "about 6" (air) | 7.5 (N2), 5.9 (air) | 3.75/0.5; 7.05/1.2. N2 range with ± 0.15 readings: (3.75 ± 0.21)/(0.5 ± 0.15) = 5.4 to 11 | air yes; N2 stated "about 7", recomputed 7.5. Changed to "about 7.5" in D-02 and the synthesis. Order of magnitude and conclusion unchanged: the gain is several times the loss across the whole range |
| D-02: air window 15-60 K | Zn_i loss 3.1, H_i loss 0.45, V_O+ gain 5.4, total up 28% | 3.1, 0.45, 5.35, total 6.55 to 8.35 (+27%) | 4.35 - 1.25; 0.45 - 0; 7.1 - 1.75; (1.25 + 0 + 7.1)/(4.35 + 0.45 + 1.75) | yes |
| Residual-oxygen estimate | the review makes none; A-01 notes that gas purity and residual oxygen are not given | not applicable | A search of the review for a residual-oxygen figure (10 Pa, ppm) found only the stated 10 Pa evacuation, which is the paper's value | n/a |
| Table 1: V_O+ g spread | 3.7 times the combined uncertainty (2.6e-3) | 3.7 | (1.9623 - 1.9597) / (sqrt(2) x 5e-4) = 2.6e-3 / 7.07e-4 | yes |
| Table 1: Zn_i g_par spread | 1.0 to 1.7e-3 | 1.0 (N2), 1.7 (air) | 1.9591 - 1.9581; 1.9598 - 1.9581 | yes |
| Table 1: g_par difference H_i against shallow donor | 2.6e-3 = 0.46 mT | 2.6e-3 = 0.456 mT | 1.9566 - 1.9540; 2.6e-3/1.955 x 343 mT | yes |
| B-06: g_av recomputation | agrees within 1e-4; two rows differ | Zn_i air 1.95793 (table 1.9580), H_i H2 1.95597 (table 1.9559); the other nine rows agree | (2 g_perp + g_par)/3 | yes |
| B-01: amplitude ratios | 17-19 | 17.3 (N2), 18.7 (air) | 329/19; 329/17.6 | yes |
| C-01: Q fall, T span | 3.4 (N2), 59 | 3.38, 59.4 | 4400/1300; 297/5 | yes |
| E-03: N2 against air Q | "Q_N2 exceeds Q_air by 20%, 29%, 28%, 23%, 23%" | air is lower than N2 by 20%, 29%, 28%, 23%, 23%; N2 is higher than air by 26%, 41%, 38%, 30%, 29% | 1 - 3500/4400 etc. (5, 30, 100, 150, 200 K); under 10% at 40-60 K (7%, 4%, 9%) | percentages were right for "air lower than N2" but the sentence said the reverse base; wording fixed |
| E-01 / E-03: empty-tube scatter | "about 7%" | SD 4.7% (25 points read from Fig. 5), full range 9000-10400 = ± 8% | stdev 453 on mean 9624 | stated value was between the two; now "about 5% (SD; ±8% full range)" everywhere |
| B-04: Fig. 1 scale factors and [5] ratios | "equal those in [5]" (I-1, B-05) | 1/329 = 0.003 against 0.003; 1/19 = 0.053 against 0.06 | | "close to", not "equal"; wording fixed. The Q(295 K) values 1300 and 8000 do equal [5]'s |
| Synthesis sec. 2: g-values "within about 1e-3" of [5] | 1e-3 | V_O+ differs by 1.8e-3 (N2) and 2.6e-3 (air); Zn_i g_par by 1.0-1.7e-3 | Table 1 | no; the sentence contradicted B-04. Corrected to "within about 3e-3" with the breakdown |

## 3. Quotations

All 29 claim texts were matched against `paper_raw.txt` by `build_claims.py`: 25 exact. The four it could not find (B-05, B-08, D-01, F-05) were checked by hand against `paper.txt` and the PDF page images and are verbatim: B-05 and D-01 contain "shallow-donor" and "shallow-/donor" broken across a line (the raw extraction drops the hyphen: "shallowdonor"); B-08 is a Table 2 cell split over two lines ("... individual" / "components not reliably resolved", p. 11); F-05 is split at "atmosphere-" / "dependent" (p. 3). Locations (page, section, figure, table) were spot-checked for B-03/B-05 (Sec. 3 p. 6, Abstract), C-02 (Abstract; Sec. 3 p. 6), D-01 (p. 7), D-03 (p. 9), E-03 (Abstract, p. 10), F-01/F-02 (Abstract; Conclusions p. 11) and are correct. Quotations from [5] used in the review (C-001) were checked against the full text, as in section 1. One imprecision fixed: the review said the paper gives no lineshape for any component; Sec. 2 says Lorentzian and Voigt components were used, without saying which component has which, so the text now says "no lineshape type per component". No quotation was mislocated.

## 4. Consistency

Verdict, severity, confidence and tier of each of the 29 claims were compared between the scrutiny blocks (via `claims.json`, built from the registry and blocks), the synthesis Appendix A table (parsed and compared by program) and the headline table in section 9: no drift. The three issue headings in section 3.2 name B-03, B-04, B-05, C-01, C-04, D-02, F-01, F-02, E-03 and D-03, each once; these are the ten Major claims. No Critical findings. The headline set (10 claims) agrees between registry, blocks and the synthesis section 9 table, and `build_claims.py` reports no headline-rule violation.

## 5. Defence pass

Re-rated on the rubric's tests alone. No verdict or severity changed.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 (headline, Partially Supported, Major) | Fig. 3 shows visibly different third components at 5 K, and Table 1 gives different anisotropy (g_par 1.9566 against 1.9540, 2.6e-3, about 3.7 times the combined uncertainty). The atmospheres differ, the components differ. | yes, in the block: the g_par difference is stated and counted, the narrower statement (a third component exists in both, g_av the same within uncertainty, identity as different centers not shown) is what is held | none; wording of the lineshape point made precise | Table 1, p. 8 and Fig. 3, p. 7 give the g_par difference but g_av and g_perp agree within the stated uncertainty and no linewidth is given; Sec. 2 gives no per-component lineshape. The conclusion survives narrowed, so Major is right (headline claim narrowed, not failed) |
| B-04 (Partially Supported, Major) | Assignment by comparison with an earlier study is standard practice, and the paper says that is what it did; the g-values match within about 1e-3 for most centers. | yes | none | The paper states the method (p. 6) but its Conclusions (p. 11) say the centers "were identified" without hedging, and [5] (full text opened) calls the assignment "still under debate" and I4 "tentative". The limitation is not carried into the conclusions, so the "at most Minor" rule for a limitation the paper itself states does not apply. Major stands (the headline B-05 must be narrowed). The reply is partly right about the g-values: V_O+ differs by 2.6e-3, which the synthesis wrongly called 1e-3 (fixed) |
| B-05 (headline, Partially Supported, Major) | The simulations fit well at 5 and 50 K; [5] used low-sensitivity N2 data and the present data are better, so three components are justified. | partly: the block says a good three-component fit does not show uniqueness and that [5] found two components; it does not claim the data are the same | none | Fig. 3, p. 7 shows the fits but no residuals, parameters' uncertainties or comparison with a two-component fit. Reuse of data is flagged only as possible ("may be the same"); the wording "equal" for scale factors was softened to "close". Headline narrowed, so Major |
| C-01 (Partially Supported, Major) | Dividing by Q and multiplying by T is standard; the 5-50 K behaviour, where Q changes by under 2, is insensitive to the Q correction. | yes, in the block and I-2: the 5-50 K rise is stated to survive removal of the Q correction | none | Sec. 2, p. 4 has no power or coupling test; [5] (opened) reports non-Curie behaviour and saturation for these centers on the same spectrometer and power range. The consequence is that C-04 above 50 K and D-02 rest on an untested normalisation. The 5-50 K observations (C-02, C-03) are Supported and are unaffected, so the finding does not touch the headline observation claims and is Major only through C-04 and D-02 |
| C-04 (headline, Partially Supported, Major) | The abstract speaks of the V_O+ signal; for N2 it is observed at 297 K (8.8) and the text itself says air "tends to saturate". | yes | numbers re-derived; the raw-DI range corrected from 0.62-0.78 to 0.55-0.87; conclusion unchanged | Fig. 4a (N2: 8.8 at 297 K) and Fig. 4b (air: data end at 200 K, x axis 0-200 K, read at 300 dpi). The uncorrected DI x T changes by 1.03 (0.85-1.23) between 200 and 297 K against a corrected rise of 1.74, so the 297 K value is mainly the Q correction; "increases with temperature" is established only for 5-50 K. Headline narrowed, so Major |
| D-02 (headline, Partially Supported, Major) | The text says "one possible explanation"; the abstract says "consistent with". Neutral donors are not the only source of electrons, and V_O2+ is EPR-silent, so a V_O+ gain larger than the visible donor loss is no contradiction. | partly (the block says an EPR-silent reservoir would be needed) | answered with evidence: sentence added to the block that the wording is hedged and an unmeasured reservoir is not excluded, which is why the verdict is Partially Supported and not Unsupported | p. 8 "One possible explanation ..." and Fig. 4 values (V_O+ gain 3.75 and 7.05 against donor loss 0.5 and 1.2). The hedged mechanism survives as a hypothesis; as a demonstrated charge transfer it does not balance among the observed centers. Headline narrowed, Major |
| D-03 (Unsupported, Major) | "Redistributes" means different relative weights, and Fig. 4 shows these (N2 23/14/64%, air 27/47/26% at 5 K); Fig. 1 scale factors x19 and x17.6 suggest similar totals. | no (the block read "redistributes" as a conserved total) | answered with evidence in the block: the weaker reading is supported as far as the fits are, but "not simply change the concentration" is not; the Fig. 4 totals differ by 2 and the Fig. 1 caption forbids quantitative comparison. Verdict kept; severity re-rated and kept | Sec. 3 p. 9 sentence; Fig. 1 caption, p. 5; Fig. 4, p. 9. The sentence is the paper's stated link between atmosphere and charge states (repeated in Conclusions, p. 11, "charge-state population"), so its failure narrows a substantial conclusion: Major. If the reader takes only the weaker reading, the claim reduces to B-03/B-05 and is not new |
| E-03 (headline, Partially Supported, Major) | Fig. 5 shows N2, air and H2 as separate Q curves in one figure; H2 is lower by a factor 3 than N2, and air is 20-29% below N2, well above the 5% scatter of the empty tube. | partly | answered with evidence in the block (reply stated and accepted for the narrower statement); percentages and scatter corrected | Fig. 5, p. 10. N2 against air differ by more than the empty-tube scatter, which supports "the annealed powders differ in Q". The causal "atmosphere-dependent" still has one packing per powder, unstated air-anneal conditions (Sec. 2, p. 4) and H2 data from another study, and the inference in the abstract is made from the fall of Q common to both samples. Narrowed, Major |
| F-01 (headline, Partially Supported, Major) | The N2, air and H2 samples (same temperature, same time) give different spectra: [5] and this paper together show an atmosphere effect. | yes | none | Sec. 2, p. 4 (air-anneal conditions absent, one sample per atmosphere). "Controls" is causal; the data show that the powders differ. Narrowed, Major |
| F-02 (headline, Partially Supported, Major) | The V_O+, Zn_i and donor curves differ in detail between N2 and air (Zn_i peak at 40-50 K against 15-30 K). | yes | none | Fig. 4a, b, p. 9: the types of dependence are the same in both samples, the differences are shown without uncertainties on an unvalidated normalisation. Narrowed, Major |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-04 raw-DI range 0.62-0.78 too narrow | 0.55-0.87, with the uncorrected DI x T ratio 1.03 (0.85-1.23) against the corrected 1.74 | 03_scrutiny/group_C.md, 06_synthesis.md | C-04, I-2 | no |
| 2 | D-02 ratio of V_O+ gain to donor loss stated as "about 7" (N2) | "about 7.5" with the range, "six to seven and a half" in the summary | 03_scrutiny/group_D.md, 06_synthesis.md | D-02 | no |
| 3 | E-03: "Q_N2 exceeds Q_air by 20%..." had the wrong base; empty-tube scatter "about 7%" | "air is lower than N2 by 20%..., N2 is 26-41% higher"; scatter 5% SD (± 8% full range) | 03_scrutiny/group_E.md, 05_methods.md, 06_synthesis.md | E-01, E-03, I-3 | no |
| 4 | Synthesis sec. 2: Table 1 g-values "within about 1e-3" of [5], contradicted by B-04 (V_O+ 2.6e-3) | "within about 3e-3", with the breakdown | 06_synthesis.md | B-04, B-06 | no |
| 5 | "The Fig. 1 scale factors ... equal those in [5]" (1/19 = 0.053 against 0.06) | "close to" | 06_synthesis.md | I-1, B-05 | no |
| 6 | "No linewidth or lineshape for any component": Sec. 2 says Lorentzian and Voigt components were used | "no linewidth, no lineshape type per component" | 03_scrutiny/group_B.md, 06_synthesis.md | B-03 | no |
| 7 | Defence replies not answered in the review for D-02, D-03, E-03 | answers added to the blocks | 03_scrutiny/group_D.md, group_E.md | D-02, D-03, E-03 | no |

Final sweep: after corrections, a search of every phase file for each citation id and for the paper's reference numbers found no remaining use of a source marked as an error (no source was marked as an error; C-006, C-007, C-008 are unverified and every statement resting on them is marked so, D-04 and F-05 being Cannot Evaluate). No Contradicted verdict and no Critical severity exists, so none rests on an unverified source.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-006 (ref. 13, Hofmann et al. 2007): the PL numbers (green band 2.45 eV, V_O level 530 meV, V_O2+ level 140 meV); D-04 Cannot Evaluate; D-02 mentions it as unread.
- C-007 (ref. 11, Neves et al. 2025): the statement that atmosphere-dependent EPR defect populations are reported in ZnO nanoparticles; F-05 Cannot Evaluate; the premise of F-04.
- C-008 (ref. 12, EasySpin): only its existence as the simulation tool; no finding depends on its content.

Final counts: 29 claims; verdicts 9 Supported, 13 Partially Supported, 5 Unsupported, 0 Contradicted, 2 Cannot Evaluate; severities 0 Critical, 10 Major, 10 Minor, 0 Cosmetic, 9 none (Supported). No verdict, severity or confidence was changed in this phase.
