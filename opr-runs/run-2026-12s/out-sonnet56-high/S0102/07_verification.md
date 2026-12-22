# Verification log

Done in a fresh context: yes (a separate agent that had the phase files, not the reasoning that produced them; same model as Phases 0 to 6)
Web access: yes (arXiv, Crossref, OpenAlex; publisher pages not reachable)

## 1. Sources

Records: `verify_citations.py` on `citations.json`, 11 of 11 match. For arXiv versions the year of the arXiv posting can differ from the journal year; C-009 carries both.

Only the source with an error is listed; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Pandey et al., MEOWN preprint, arXiv:2609.17063 [35] | full text (v2 and v1) | error: statements about the 6H perovskites hold for v2 (9 December 2026) only; v1 (15 September 2026), current when the paper was posted, does not treat them | other | patched: version stated in F-01, G-07, the methods, the deep-dive, the checklist and the synthesis; verdicts unchanged |

Valid: C-001, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011 (10 sources). Each quotation was found in the opened text.

Access raised in this phase: C-005 (abstract to full text, arXiv:2512.24758v2) and C-010 (abstract to full text, arXiv:cond-mat/0610467). C-004 and C-007 remain abstract only. A repository copy of the C-007 paper was refused by the network proxy. No Critical finding rests on either; the Contradicted verdict E-05 lists C-007 but rests on the paper's own figures, and C-007 is cited only for what its abstract says.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-08, D-09, G-06, I-1 | Hloc 57, 73, 75, 66, 55 G; τc 0.013, 0.011, 0.0048, 0.0049, 0.0063 µs at 5 to 60 K | 57.1, 72.8, 74.8, 66.3, 55.1 G; 0.0128, 0.0109, 0.0048, 0.0049, 0.0063 µs | new digitisation of the blue curves in the Fig. 7 image, fit of λ0/(1+(γµHτ)²); λ0 = 0.607, 0.835, 0.387, 0.313, 0.276 µs⁻¹; Hloc = sqrt(λ0/2τc)/γµ | yes |
| D-08 | Table I implies λ(0) of 690 (5 K), "50–700" µs⁻¹ | 690, 362, 107, 57, 47 µs⁻¹ | 2 (0.085137 H)² τc | yes |
| I-1 | factor 13 to 26 | 26.0, 19.4, 14.7, 12.7, 14.2 | Table I Hloc / curve Hloc | yes |
| D-09 | half height 910 G (curve), 546 G (table) at 5 K | 917 G, 546 G | 1/(γµ τc) | yes |
| 05 Topic 5 | fit residual "at most 0.0002 µs⁻¹" | rms 0.0003 to 0.0006 µs⁻¹ | as above | no: changed to "rms below 0.001" |
| G-08, C-03, F-04 | σ = 0.133 µs⁻¹ is 1.6 G (1.25 to 3.1 G) | 1.56 G; 1.25 to 3.07 G | σ/γµ | yes |
| B-07, F-04 | 10.5–22.7 MHz; 44 and 69 MHz; about 2000 times σ | 10.5, 22.7; 44.0, 69.0; 2079 | 135.5 MHz/T × B; γµ × 3248 G / 0.133 | yes |
| C-03, C-07 | about 5 % of 17 % | 5.05 of 16.9 (0.30) | Fig. 3c, 5 K over 50 K | yes |
| E-05, B-11 | curve differences 0.26, 0.18, 0.15 %; A1/A2 0.35/0.15, 1.00/0.13, 1.70/0.17 | the same | model curves, 0.16 to 8 µs, parameters re-read from Figs. 3, 6, 7 | yes |
| E-03, I-6 | 2000 G rates 5 to 9 times the field-scan curves | 8.2 to 9 (5 K), 5.2 (10 K), 1.6 (30 K) | Fig. 8c over Redfield curve at 2000 G (0.106, 0.188, 0.232 µs⁻¹) | yes |
| F-01, 05 Topic 6 | two Ho sites "about 1.0 Å apart" | 1.00 Å between listed coordinates; 0.37 Å between nearest symmetry equivalents. Site 1 to own image 0.73 Å, Gd site 1 0.29 Å | P63/mmc operations, assumed a = 5.87, c = 14.5 Å | no: corrected |
| 05 Topic 4 | powder averages 0.37, 0.50, 0.81, 0.84, 0.93 | 0.37, 0.50, 0.81, 0.84, 0.93 | numerical average over cos θ | yes |
| F-02 | 1.5 K moments about 18 % higher | 1.18 (K1), 1.19 (K2) | 5.856/4.952; 4.920/4.127 | yes |

Figure values behind Major findings (Figs. 3, 4, 6, 7, 8) were checked against the embedded images and agree within the stated reading error.

## 3. Quotations

All 63 claim texts were matched mechanically against the paper's text (`build_claims.py --paper`, then a match ignoring spaces and punctuation). One was not verbatim: B-07 omitted the opening word "The", which the column break separates from the rest of the sentence; checked on the p. 3 image and corrected in the registry and the block, together with the block's statement that the sentence has no leading article. `build_claims.py` still reports A-02, B-07, D-06, G-05 and G-07 as not found because of line breaks and symbols; all but the separated "The" match when spaces are ignored. One quotation in the synthesis (C-05 point) was shortened inside its quotation marks and is now verbatim.

Source quotations in `citations.json` were matched against the opened texts or abstracts.

## 4. Consistency

After the changes, verdict, severity, confidence and tier agree between the scrutiny blocks, the synthesis Appendix A and `claims.json` for all 63 claims. Every Major or Critical claim appears under an issue heading and no Minor claim does (D-02 was removed from the I-7 heading). The synthesis summary said that the abstract uses 781 to 1488 G; the abstract gives no numbers, and the sentence was corrected.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-08 | Table I uses another convention, or Fig. 7 draws other curves | yes: ratio not constant; data points also fix λ(0) near 0.6 µs⁻¹ | none | — |
| G-06 | The λ2(H) fall still shows fluctuating fields | yes: that does not give strong fields or a distribution of timescales | none | — |
| G-07 | The calculation shows that K1 and K2 muons would see different fields | yes: it assumes both structures and is not validated | answered with evidence (preprint versions) | — |
| G-08 | σ describes the powder tail; the ordered field is what is lost | partly | answered with evidence: a static field does not broaden the tail, and σ is the same above TN; basis extended (C-009, C-011). Verdict kept | — |
| G-09 | "Comparatively" homogeneous; [20] finds two phases only in Ho (p. 10) | partly | answered with evidence: bulk ordering temperatures do not test homogeneity | — |
| G-11 | Ho and Gd relax differently, and only Ho has two phases | yes (G-02, G-09) | none | — |
| B-02 | p. 3 itself names multiple muon sites as a possible cause | yes; the conclusion (p. 11) drops it | none | — |
| B-03 | p. 9 attributes the two channels to geometry | no | answered: the passage concedes the point, and p. 11 ignores it | — |
| B-07 | p. 3 states the time-resolution limit | yes | none | — |
| B-10 | Multiplicity is a first approximation to occupation | yes | none | — |
| B-11 | Neutrons independently show coexistence below TN2 | yes | none | — |
| C-03, C-08 | Line shape differences are real | yes | none | — |
| C-07 | "1:2" means the powder split of static signal, not site multiplicity | no | answered with evidence; verdict kept | — |
| D-02 | Recovery of asymmetry does show static fields, with neutron order behind it | partly: the block granted it but rated Major | severity lowered, Major to Minor | pp. 5 and 7, Figs. 5a and 6a: the recovered asymmetry, not the λ2 fall, carries the conclusion that static fields form, which stands as written |
| D-04 | Neutrons report two coexisting phases | yes: two orderings, not static and fluctuating regions | none | — |
| D-09 | Fluctuations are still faster at 30–60 K | yes; the monotonic trend and values fail | none | — |
| D-10, D-11 | Neutron and bulk data show correlations above TN2 | yes (D-06): the µSR fields do not show it | none | — |
| E-03 | The maxima are what the sentence claims | yes; the 2000 G values still conflict with the field scans | none | — |
| E-05 | p. 9: conclusions rest on rates and field distributions | yes | none | — |
| F-01 | The preprint describes and benchmarks the method | yes | answered with evidence (v1 and v2) | — |
| F-04 | Agreement was meant qualitatively | yes | none | — |
| F-06 | Orders of magnitude agree with Table I | yes (D-08) | none | — |
| F-07 | The abstract of [18] places K2 below TN1 | yes: body and refinements place it below TN2, as does p. 9 | none | — |
| G-02 to G-05 | Narrower statements hold | yes: rated Partially Supported, Major | none | — |
| G-12, G-13 | Offered as interpretation; [18] also proposes competing exchange | yes | none | — |
| G-15 | "Not reported" means in other d-f systems | no | answered with evidence: the universal negative is still not shown; severity kept | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-02 severity overstated | Major to Minor | group_D, synthesis, claims.json | D-02 | severity only |
| 2 | F-02 omitted that [18] calls the Ho moment nearly saturated at 8.1 K | narrower statement given; Contradicted to Partially Supported (Minor), confidence High to Medium | group_F, synthesis, ref_18, claims.json | F-02 | yes |
| 3 | B-07 quotation lacked "The" | restored; false remark removed | registry, group_B, claims.json | B-07 | no |
| 4 | Ho site separation given as about 1.0 Å | nearest equivalents 0.37 Å | group_F, methods | F-01 | no |
| 5 | Preprint version not stated | v2 named; v1 noted | group_F, group_G, methods, ref_35, checklist, synthesis, citations.json | F-01, G-07 | no |
| 6 | Replies not addressed | answers added (section 5) | group_B, group_C, group_G, synthesis | B-03, C-07, G-08, G-09, G-15 | no |
| 7 | Fit residual understated | "rms below 0.001 µs⁻¹" | methods, synthesis | D-08 | no |
| 8 | [22] and [43] recorded as abstract only | read in full | ref_22, ref_43, README, group_G, synthesis, citations.json | G-11, G-13, G-15, G-16 | no |
| 9 | Synthesis wording: abstract said to use the Table I numbers; a shortened quotation; Table I 10 K value rounded to 1413 | corrected | synthesis, methods | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error without its version stated.

## 7. Outcome

Citation verification: all. Every outside source the review relies on was opened in this run and is confirmed or corrected.

Sources read in abstract only: C-004 (Doi and Hinatsu 2002) and C-007 (Gill et al. 2022). Not relied on and not checked for content: the textbook [36], and the paper's references [39], [40] and [44] to [46].

Not checked: no muon sites or dipolar fields were recomputed; raw data and fit files do not exist in public; figure readings for Minor findings (Fig. 9 among them) were not all repeated.

Verdicts after verification: 15 Supported, 14 Partially Supported, 18 Unsupported, 15 Contradicted, 1 Cannot Evaluate. Severities: 6 Critical, 25 Major, 17 Minor, none for the 15 Supported.
