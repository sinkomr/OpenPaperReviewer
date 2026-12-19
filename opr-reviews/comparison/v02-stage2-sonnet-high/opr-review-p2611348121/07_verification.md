# Verification log

Done in a fresh context: yes. A separate agent (Sonnet 5.5, claude-sonnet-5-5, effort high) that had the skill files and the review files (00 to 06, `run.json`, `prompt.md`) and the paper, but not the reasoning that produced them.
Web access: yes. Sources were re-fetched in this phase (arXiv PDFs, Crossref, the arXiv landing page, the publisher pages of two notices) and not taken from the earlier phases' downloads.

## 1. Sources

No source was found to be an error and none could not be opened. `citations.json` holds all nine.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| (none) | | | | | |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009 (9 sources). Each was opened; the passage the review attaches to it was found and the supporting quotation was matched against the text; the records were also checked with `verify_citations.py` (all 9 match first author, year and title).

Points the check turned up, none of which changes a source's status:

- C-001 (ref. [15]): Table I and every number the review takes from it match (lever arms and bounds; "approximately 200 µV"; stack and gate description). No numerical value for the plunger-gate lever arm alpha was found in the arXiv text, as B-01 says. One wording error was found in the review and corrected (see section 6, item 2): the lever arms (-5.4, 1.2, 0, -0.8, 1.5) in the full-rate fit are fixed inputs "to better control the optimization", not fitted outputs.
- C-003 (ref. [18]): amorphous AlOx p_z "0.5 to 16 D", mean 4.6 +/- 0.5 D, and "very large pz, > 8.6 D (1.8 eÅ)" are as the review states; 1 eÅ = 4.80 D.
- C-007 (ref. [2]): the erratum Phys. Rev. B 102, 039902 (16 Jul 2020) exists but its content could not be retrieved from the publisher page. The arXiv version the review read is v3 of 24 Jul 2020, which post-dates it. Not known whether the erratum touches the oxide-thickness result.
- C-008 (ref. [9]): the Author Correction (doi:10.1038/s41467-023-37548-z) was opened in this phase; it adds an author omitted from the original list and does not touch the results. Access to the source itself stays at abstract level.
- C-009 (ref. [8]) was added: the review's synthesis says it was checked at abstract level, so it needs an entry. The abstract supports the paper's "stabilization of an individual charge fluctuator"; the paper's other use of [8] (the flank-biased sensor method) was not checked. No verdict rests on it.
- The Phase 1 record check of the paper's 36 references (all match first author and year) was not repeated for the 27 references that no verdict rests on. The two Crossref notices named in the review for [31] and [33] were not opened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-04 | 1 to 10 eÅ = 4.8 to 48 D; 3 to 4 eÅ = 14 to 19 D; 16 D = 3.3 eÅ | 4.80 to 48.0 D; 14.4 to 19.2 D; 3.33 eÅ | 1 eÅ = 4.8032 D | yes |
| B-01, Topic 7 | 0.053 eV/V x 200 µV = 10.6 µeV | 10.6 µeV | 0.053 x 200e-6 eV | yes |
| C-08 | 2.4 mV / 0.2 mV = 12 | 12.0 | | yes |
| C-01 point 1, M-1 | 31, 1, 4 nm are 32, 2 and 5 grid values | 32, 2, 5 | y 230 to 261 inclusive = 32; x -157, -156 = 2; z 6 to 10 = 5 | yes |
| C-01 recomputation | plane-capacitor estimate: 56.6 nm; p = 3.2 eÅ | 56.6 nm; 3.17 eÅ | L = 15 + 10 x 52/12.5 = 56.6 nm; p = 5.6e-3 eV/V x 56.6 nm = 0.317 e nm | yes (eps of SiGe about 12.5 is the review's assumption) |
| E-01, E-02, synthesis | 0.95^6 = about 0.74 | 0.735 | | yes |
| E-02 | slope of Fig. 6b about 0.14 µeV/mV per nm; about 0.05 for 3 to 4 eÅ; interval 0.5 gives about 10 nm | 0.142; 0.050; 10.1 nm | (24.5 - 22.8)/12 = 0.142; x 3.5/10 = 0.050; 0.5/0.050 = 10 | yes (readings from the figure; the plotted dipole size of 10 eÅ is an assumption the review marks) |
| D-05 | about 1.9 x 10^7 configurations per orientation; 5 %, 25 %, 31 % below threshold; ratio about 1.3 | 1.83 to 1.86 x 10^7; 5.4 %, 25.3 %, 30.7 %; ratio 1.27 to 1.37 | 191 x 141 x (68 or 69) x 10; counts 1.0, 4.7, 5.7 x 10^6 read from Fig. 4d (checked on a 170 dpi render) | yes. The review assumed that Fig. 4 is drawn over the search domain; that assumption is now stated in D-05 |
| D-03, Q-8 | 22 nm in z for Fig. 3c | 38 - 16 = 22 nm | | yes |
| B-02 | five lever arms with asymmetric bounds equal Table I | P +0.6/-0.4 from -5.6 [-6.0, -5.0]; T2 +0.27/-0.18; T1 +0.85/-0.60; S +0.75/-0.43; SS2 +0.048/-0.052 | interval end minus value | yes |

## 3. Quotations

All 36 claim texts were matched against `paper.txt` mechanically with `build_claims.py --paper`: 32 exact, 2 as words only (B-03, F-07), 2 not found (A-03, B-02). The four were checked by hand against the text and the rendered pages: B-03 has an inline derivative formula between two of its words, F-07 runs across the page break between pp. 4 and 5, A-03 has figure text interleaved in the extraction, B-02 has the sub- and superscripts of the bounds. All four are verbatim. Locations were checked against the pages (for example A-05 and E-04 on pp. 7 and 8, D-03 and D-05 on p. 4, F-03 on p. 2).

Every other passage in double quotation marks in phases 0 to 6 was tested mechanically against the paper's text and the texts of the sources. Four were not verbatim and were fixed: the "candidate locations for defect formation" quotation in file 01 (the paper says "in these devices"), a paraphrase in quotation marks in C-01 point 5 (the overlap rule, now unquoted), "change in a quantum dot's chemical potential induced by" in F-03 (the paper has "changes ... induced by the TLF"), and a phrase in Q-9 of file 00 that was put in quotation marks but is not in the paper (now unquoted). The remaining unmatched strings are the review's own wording in quotation marks (for example "the set of compatible configurations") or are cut by the tester at a quotation boundary and were read by hand.

Figure readings were checked on renders at 170 to 450 dpi: Fig. 2d (gate edges at x = -160 and y = 195, 265; arrow at x about -157 nm), Fig. 4d (bars about 1.0, 4.7, 5.7 x 10^6), Fig. 5 (2.42 to 2.46, 2.6 to 3.1, 10 to 50 mV), Fig. 6 (about 40 µeV; P lever arm -24.5 to -22.8 over 0 to 12 nm), Fig. 7 (cross inside the region in 7a and 7b; at the edge in 7c and 7d; the second green cluster in 7b at about z = 60 nm), Fig. 8 (rows as described, final row z, 3 and 4 eÅ). One reading was wrong: Fig. 3 (see section 6, item 1).

## 4. Consistency

`claims.json` was built from the registry and the blocks with `build_claims.py --write` after the corrections. Before the corrections the blocks and the synthesis table agreed for all 36 claims (verdict, severity, confidence); the synthesis table and summary text were then updated for the two re-judged claims (D-02, D-07). Remaining dependency fields: D-04, D-07 and F-06 no longer list a blocking claim (see section 6, item 5). Counts after this phase: 18 Supported, 16 Partially Supported, 1 Cannot Evaluate, 1 Unsupported; severities 4 Major, 14 Minor, 18 none, no Critical.

## 5. Defence pass

Each finding rated Major (C-01, C-02, D-02, D-04, D-07, E-02) was re-rated on the rubric's tests alone, after writing the strongest reply the authors could make from the paper.

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| C-01 (localization precision, Major) | The paper states the model, the grid, the overlap rule and the uncertainty sources (App. B), says the device is the "exact device", and ends by calling for further validation; a nm-scale region is the output of the stated procedure. | yes: C-01 and M-1 separate precision under the model from accuracy; geometry source, unvaried inputs and absent fit are named | none. If the finding is right the headline is narrowed and survives: Major stands (headline, Partially Supported) |
| C-02 (host material, Major) | The final cluster is at z = 6 to 10 nm, at least 5 nm from any interface, and the sensor shift and five lever arms agree there; interfaces are excluded from the grid because the point charge is not defined on them, and the cluster is not near them. | yes, in part: C-02 states that the cluster is in the oxide interior within the model and that the choice over the SiGe spacer rests on the sensor shift (interval unstated) | none. Major stands for the same reason as C-01 |
| D-02 (validation, was Major) | The caption claims a same-model known-answer test and a sensitivity to measurement uncertainty, and the figures show both; the conclusion says further validation is needed; model error is addressed separately in App. B. | no | verdict lowered to Supported, severity none (section 6, item 3) |
| D-04 ("generally more effective", Major) | There is a physical reason (a vertical dipole couples to the vertical field; the capacitor estimate agrees), Fig. 3 and Fig. 7 show it, and Fig. 4 shows the same direction for detectability. | yes: the block grants the physical plausibility and the capacitor estimate and rests the finding on two vertical against three horizontal cases at different positions, and on D-06 having no data | none. Narrowing "generally" to the cases tested is needed; Major stands for a headline claim judged Partially Supported |
| D-07 ("applicability", was Major) | The same sentence continues "finding that localization is more effective for vertically oriented fluctuators", and App. D says the horizontal cases give large regions; the paper discloses the orientation dependence. | no (the registry text stops before that clause) | verdict lowered to Supported, severity none (section 6, item 4) |
| E-02 (uncertainty budget, Major) | App. B names the two inputs that are not precisely known and propagates them with the mesh error; the geometry is that of the real device, so it needs no uncertainty. | yes: A-01 shows that the source of the gate edges is not stated and that the cluster lies 3 to 4 nm from a gate edge | none. Major stands (a nm-scale headline cannot be accepted without the geometry sensitivity) |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The review said the true location "is not marked in Fig. 3". Panel (a) draws the circled fluctuator as an arrow; what is missing is coordinates and an overlay on panels (b) and (c). | Wording corrected everywhere it appeared | 00_extraction, 03_scrutiny/group_C, group_D, 05_methods, 06_synthesis | C-01, D-02 | no |
| 2 | The review said a "second fit" in [15] "gives" S = 1.2 and T1 = -0.8 outside the Table I intervals. In [15] these are fixed inputs of the full-rate fit ("to better control the optimization"), called "consistent with" the detailed-balance fits, not fitted outputs. The discrepancy with the Table I intervals remains and is stated as such. | Wording corrected | group_B (B-03, B-05), 04_references/ref_15, 05_methods, 06_synthesis | B-03, B-05 | no |
| 3 | D-02 was rated Partially Supported, Major, for lacking a model-mismatch test. The claim is a caption-level claim that the figures meet; the paper states the need for further validation; a missing optional control is a note (rubric); and the substance is already in C-01 and E-02 (Major). | D-02 set to Supported, none, Medium; the limit is kept in the strongest reading and in the synthesis (M-2, minor points); the Blocked-by of D-04 was removed | group_D, 06_synthesis, claims.json | D-02, D-04 | yes: Partially Supported, Major to Supported, none |
| 4 | D-07 was rated Partially Supported, Major, because horizontal cases are not localized to the nm scale. The sentence the claim comes from states the orientation dependence and the registry text stopped before that clause. | D-07 set to Supported, none, Medium; Blocked-by removed from D-07 and from F-06 (which no longer depends on a failing claim) | group_D, group_F, 06_synthesis, claims.json | D-07, F-06 | yes: Partially Supported, Major to Supported, none |
| 5 | Blocked-by entries made no sense once D-02 and D-07 were re-judged | Removed from D-04, D-07, F-06 | group_D, group_F | D-04, D-07, F-06 | no |
| 6 | D-05 assumed, without saying so, that Fig. 4 covers the search domain | Assumption stated and the product 191 x 141 x 69 x 10 = 1.86 x 10^7 shown | group_D | D-05 | no |
| 7 | Four quotations in phases 0 to 3 were not verbatim (section 3) | Made verbatim, or unquoted where they were paraphrases | 00_extraction, 01_checklist_and_references, group_C, group_F | A-03 context, C-01, F-03 | no |
| 8 | The synthesis was a draft: verification line "pending", status "set in Phase 7", an unread-correction statement for [9], a Major finding M-2 built on the re-judged claims, and no entry for [8] | Header set to Citation verification: all; Appendix B statuses and C-009 added; M-2 rewritten around D-04; tables, headline assessment, references and limits updated; 04_references/ref_9 and 01 updated for the read correction; 05_methods "Effect on verdicts" and checklist row P-14 updated | 06_synthesis, 04_references/ref_9, 01_checklist_and_references, 05_methods | D-02, D-04, D-07 | no further change |
| 9 | `claims.json`, `citations.json` and the completion of `run.json` were missing | Written (claims.json by `build_claims.py --write`) | claims.json, citations.json, run.json | all | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked), and no remaining statement that the true location is not marked in Fig. 3, that a "second fit" gives S and T1, or that D-02 or D-07 is Major.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Two caveats that do not change a status: the erratum on [2] (C-007) could not be retrieved, so it is not known whether it concerns the oxide-thickness trend that F-05 cites (F-05 is Supported at Medium confidence); [9] (C-008) and [8] (C-009) were read at abstract level only, and F-05 and the introduction's "stabilization" statement rest on those abstracts.
