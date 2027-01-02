# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Listed here: sources with an error or that could not be opened, and sources whose entry changed in this phase. `citations.json` holds all of them.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Han et al., Nature 2022 | abstract (was metadata) | valid | - | opened on the publisher's page; H-01 unchanged |
| C-013 | Das et al., Nature 2019 | abstract (was metadata) | valid | - | opened on the publisher's page; H-01 unchanged |
| C-016 to C-019 | refs. 44, 48, 53, 54 of the paper | abstract | valid | - | added: Phase 3 described them without a table entry |

Valid: C-001 to C-019 (19 sources). The record lookup (`verify_citations.py`) returned 19 matches out of 19.

Notes. Quotations for C-001 to C-007 were matched against the saved copies; C-003 does not match mechanically because sub- and superscripts break the line, and was read by eye. C-001 to C-006 are arXiv preprints; the published versions were not opened. C-003 is confirmed only for what the review now cites it for (a resistivity-tied sign change, and the absence of the fitted relation). The 8 K value that the paper takes from its ref. 59 is not in the abstract (C-010) and remains unchecked.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02 | -0.64 % | -0.64 % | (3.905 - 3.93)/3.93 = -0.636 %; /3.905 = -0.640 % | yes |
| E-04, I-4 | pristine σxy ≈ -0.07 Ω⁻¹cm⁻¹ | -0.072 | -7.2e-8/(1.0e-3)² | yes |
| E-04 | B is 100 to more than 1000 times σxy | 100 to 1600 | 7/0.072 = 97; 44/0.105 = 420; 93/0.058 = 1600 (ρxx of hydrogenated films taken as at least pristine, as the paper says) | yes |
| E-04 | straight-line intercept of order 0.1 | 0.11 | x = σxx^1.6: 6.3e4 at 50 K (σxy -0.072), 3.9e4 at 110 K (σxy ≈ 0) | yes |
| E-02, I-5 | Hc ratio 1.2 for hydrogen at 50 K | 1.19 | 1.6/1.35 | yes |
| E-02, E-03 | vacancy ratios 1.3 to 2.2 (1 h), 2.9 (6 h) | same within reading error | Fig. 4j half-widths over 1.3 kOe | yes |
| C-02 | 63 % recovery | 63 % | (100 - 83)/(110 - 83) | yes |
| A-04 | Tc 126 K, Tkink 151 K | 126.6, 150.8 | pixel positions against both axes of Fig. 4d | yes |
| D-01 | Tc differ by 14 K | 14 | 116 - 102 | yes |

Figure values behind Critical and Major findings were re-read on the images of Figs. 2, 3 and 4 (Fig. 4i has a logarithmic resistivity axis; the values used are consistent with it).

## 3. Quotations

All 39 claim texts compared with the paper's text by `build_claims.py`: 35 exact, 1 as words only (F-08), 3 not found (E-04, F-05, F-12). E-04 (equation), F-08 (reference marks) and F-05 and F-12 (elision, and "hump-like" broken over a line) were read by hand on pp. 3, 6 and 8 and are verbatim.

## 4. Consistency

No difference between blocks and the synthesis table before the corrections. `claims.json` was built from the blocks. The extraction listed the Hc and intrinsic-term statements as headline claims while the registry did not; the extraction now says why. D-01 cited [52] and Fig. 4f in a way that has been made precise.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 (Critical) | Two independent electron donors both lower Trev; DFT ties hydrogenation to Fermi-level shifts [C-008] | no | answered with evidence: both treatments also change Tc, resistivity and lattice; the DFT result concerns magnetisation | — |
| F-06 (Critical) | Humps at 50 K occur where both pristine and hydrogenated films have negative AHE, so that mixture cannot give them | no | answered with evidence: a minority region with positive AHE would; the paper's deficient films keep positive AHE to 50 K | — |
| F-07 (Critical) | p. 6 hedges; [46] measured a second-harmonic signal in protonated SrRuO3 | partly | answered with evidence: the conclusion drops the hedge, and [46] measured other films | — |
| E-02 (Major) | Fig. S6 may show a larger Hc ratio below 50 K | no | confidence lowered to Medium; severity kept | — |
| E-04 (Major) | The fit data are in unsupplied figures; an axis unit slip could keep the trend | no | verdict changed from Contradicted to Unsupported; severity kept (the enlarged intrinsic term is stated as a result on p. 4) | — |
| F-04 (Major) | The conclusion speaks of recovery "through dehydrogenation" only | yes | none: the abstract says "ionic doping" | — |
| F-05 (Major) | Fig. 4j shows anomalies with both signs of AHE; only the temperature range is thin | no | claim split; F-05 (polarity) now Supported, F-12 (range) Partially Supported, Minor | Figs. 4j and 2a, with Fig. 4h: anomalies appear with either sign, so the abstract's statement stands. The range (p. 8 only) supports no conclusion that is not already judged under F-06 |
| F-10 (Major) | Fig. 4j shows humps with vacancies | yes | none | — |
| F-11 (Major) | Hx3 humps lie well below Trev | yes (a broad range is expected with inhomogeneity) | none | — |
| G-01 (Major) | Thermal spillover plus vacancy annealing and Trev control are new | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-02 "Contradicted" rested on the absence of the statement in a preprint and on one side of a disputed attribution | Unsupported; the resistivity account [C-003] added | group_D, synthesis | D-02 | yes: Contradicted to Unsupported |
| 2 | E-04 "Contradicted" although which figure is wrong is unknown and the fit data are unsupplied | Unsupported | group_E, synthesis | E-04 | yes: Contradicted to Unsupported |
| 3 | F-05 held two statements with different standing | Split into F-05 and F-12 | registry, group_F, synthesis | F-05, F-11, F-12 | yes: F-05 Partially Supported, Major to Supported |
| 4 | E-02 High confidence despite an unsupplied low-temperature figure | Medium | group_E, synthesis | E-02 | no |
| 5 | D-01 did not answer the two-donor argument and omitted the DFT statement in [45]; [C-008] was cited for band changes it does not state | Added and reworded | group_D, synthesis | D-01 | no |
| 6 | F-06 did not answer the point that pristine and Hx3 phases are both negative at 50 K | Added | group_F, synthesis | F-06 | no |
| 7 | [52] preprint described as not containing the σxx^1.6 behaviour at all | It mentions the general behaviour, not the relation with a constant B | ref_52, group_E, synthesis | E-04 | no |
| 8 | Refs. 18 and 20 judged by title; refs. 44, 48, 53, 54 described without an entry | Abstracts opened; entries added | ref_18, ref_20, group_A, B, F, H, synthesis | H-01, F-08, A-04, B-05 | no |
| 9 | Empty summaries and informal basis lines in F-01, F-03 | Filled | group_F | F-01, F-03 | no |
| 10 | Small wording in F-07, F-09, F-11; headline list and checklist note | Clarified | group_F, 00_extraction, 05_methods, registry | F-07, F-09, F-11 | no |

The per-reference files for refs. 36 and Fang et al. were updated to D-02's new verdict, and the Fang citation verdict from Contradicts to Does not support.

Final sweep: no source was marked as an error, so none remains in use as one.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Read as abstract or preprint only, as listed in `citations.json`.
