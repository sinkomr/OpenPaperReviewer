# Verification log

Done in a fresh context: yes. Phase 7 was done by a separate agent (Sonnet 5.5, claude-sonnet-5-5, effort high) that had the skill files and the review's files 00 to 06, `run.json` and `prompt.md`, but not the reasoning that produced them. It re-read the paper, re-rendered the figures and re-opened the sources.
Web access: yes (some hosts were blocked: publisher PDFs, osti.gov, escholarship.org, europepmc; sources reached through them are marked at the access level actually reached).

## 1. Sources

All 26 entries of `citations.json` were looked up with `scripts/verify_citations.py`: 25 records match the reference text (first author, year, title), 1 has no identifier (C-026). The only notice found is the 2024 corrigendum on C-007 (its content was not read). Abstracts were re-opened for C-001, C-005, C-006, C-008, C-010 to C-018 (OpenAlex index); full text for C-002 (arXiv preprint), C-004 (Nature PDF), C-027 and C-028 (arXiv PDFs, new). No source was found to be misattributed or nonexistent. Findings:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-017 | Mott 1969 | abstract | the abstract does not state the T^(-1/4) law or its validity condition, which D-01 attributed to it from recall | unsupported (as used in the review) | The criterion was confirmed in another opened source (new C-027: R_M/a = (3/8)(T0/T)^(1/4) > 1) and D-01 now rests on it and on the paper's own numbers; C-017 stays `unverified` |
| C-007 | Anders 2010 | abstract (text returned by a web search) | the axes statement is confirmed; the quoted phrase "can only provide an approximate and simplified illustration" and the "limitations" line could not be reproduced | other | Both statements removed from `04_references/ref_23.md`, `05_methods.md`, `06_synthesis.md`; status `confirmed` for the axes statement only |
| C-003, C-009, C-019, C-022 to C-026 | see `citations.json` | metadata or none | could not open beyond the record | none | stay `unverified`; no Contradicted verdict and no Critical severity rests on them |

Valid (statement as the review makes it matches the source at the access level stated): C-001, C-002, C-004, C-005, C-006, C-008, C-010, C-011, C-012, C-013, C-014, C-015, C-016, C-018, C-027, C-028 (16 sources, plus C-007 for the axes statement). Quotations in `citations.json` were compared with the abstract or full-text strings returned.

Detail on two checks: C-002 was read as the arXiv preprint (cond-mat/0407325, a different title from the Nature version): its text contains no occurrence of titanium, nitride or CMOS, and the Fig. 1 caption says the resonator is niobium. C-004 full text contains "ion beam characteristics (100 eV ion energy and 0.5 A current) do no sufficiently promote any predominant orientation outside of TiN (111)" and, in the abstract, "a 10% increase in nominal critical temperature without noticeable variation in the lattice structure"; the TiN films were grown at room temperature by both methods.

## 2. Numbers

Figure readings were redone from the embedded figure images (Figs. 1, 2, 3a to d, 4, 5, 6, 7, 8).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, 05_methods Topic 3, G-01 | fitted T0 "5 to 11 orders of magnitude below the sample temperatures" | about 1 to 6 orders | T/T0 = 5 K / 0.65 K = 7.7 (smallest); 50 K / 6e-5 K = 8.3e5 (largest); 5 K and 50 K are the ends of the window | no; corrected in D-01 and Topic 3 |
| D-01 (b) | (T0/T)^(1/4) between 0.03 and 0.6 | 0.033 to 0.60 | (6e-5/50)^(1/4) = 0.033; (0.65/5)^(1/4) = 0.60 | yes |
| D-01 (b) | T0 about 0.05 K for Fig. 5 | 0.053 K | slope 0.14 / (0.67 - 0.38) = 0.48 K^(1/4); 0.48^4 = 0.053 K | yes (0.46^4 = 0.045 also within the reading) |
| D-01, D-08 | ln R rises 15% | 15% | exp(6.485 - 6.345) - 1 = 0.150 | yes |
| D-01 (c) | xi of 30 to 140 nm for T0 = 0.05 K, N(E_F) 1e46 to 1e48 | 31 to 145 nm | a^3 = 21.2/(k_B T0 N): N = 1e46 gives 3.07e-21 m^3 (145 nm); N = 1e48 gives 3.07e-23 m^3 (31 nm); coefficient 18 gives 137 and 29 nm | yes (the coefficient now cites C-027: 21.2) |
| D-01 | at most (3/8)(T0/T)^(1/4) = 0.23 (new) | 0.225 | 0.375 x 0.60 | new statement, agrees |
| D-03, B-02, G-01, Phase 0 | Fig. 7 R range "about 30 to 700 Ohm/sq", 1.4 decades | about 15 to 750 Ohm/sq, 1.7 decades | log axis: 10^2 at x = 1125 px, 20 at 483 px give 918 px per decade; leftmost point at 355 px gives 14.5 Ohm/sq; rightmost at about 1930 px gives about 750; log10(750/14.5) = 1.71 | no; corrected |
| B-02 | R range "about 1.5 decades" | 1.4 (Figs. 2, 3d), 1.7 (Fig. 7), 1.9 pooled | log10(1300/52.8) = 1.39; log10(1300/14.5) = 1.95 | rounded; restated as a range; still not "almost three" |
| D-03 | slope of the guide about 2.8 decades of T0 per decade of R; slope of ln R vs T^(-1/4) rises as R^0.7 | 2.4 and R^0.6 | log10(0.65/6e-5) = 4.03 over 1.71 decades of R = 2.4; 2.4 / 4 = 0.6 | no; corrected |
| B-05 and registry, Phase 0 | Fig. 3d has 11 points | 9 points | counted on the image | no; corrected. Correlation of the nine points: r = -0.94 (-0.89 without the point at 1300 Ohm/sq); the "about 0.9 or better" statement holds |
| B-04 | shift of 0.10 deg in 2 theta gives 0.3% in d | 0.29% | -cot(16.86 deg) x 8.7e-4 rad = 3.30 x 8.7e-4 | yes |
| B-06 | R changes by 25, width by 1.6 | 24.6 and 1.6 | 1300/52.8; 33.6/20.8 | yes |
| F-05 | Hc2 = 5.0 T at 2.0 K from n = 3.47, Hc2(0) = 6.4 T, Tc = 3.1 K | 5.00 T | 6.4 x (1 - (2.0/3.1)^3.47) | yes |
| F-07 | xi = 7.2, 5.5, 5.0 nm | 7.17, 5.49, 5.03 nm | sqrt(2.0678e-15 / (2 pi x Hc2)) for 6.4, 10.9, 13.0 T | yes |
| F-04, F-05 | Pauli estimate 1.84 x 3.05 K = 5.6 T | 5.61 T | 1.84 x 3.05 | yes (coefficient now confirmed in C-028) |
| D-05 | four decades of T0 give about 20 in xi | 21.5 | 10^(4/3) | yes |
| E-01 | 17 films; rank correlation about -0.07 | 17 films; -0.06 | marker positions read from Fig. 8 (3 + 11 + 3); Spearman rank correlation of Tc with log T0 | yes |
| Fig. 7 counts | 25 films (5 + 5 + 15) | 25 | markers counted: 5 circles, 5 squares, 15 triangles | yes |
| F-04 | "about 15" Hc2 points in Fig. 4b | about 18 | counted on the image | minor; changed to about 18 |
| Close-out table | 31 departs, 1 complies, 4 not answerable | 31, 1, 4 | counted in the table | yes |
| Appendix A | 51 claims; 26 PS, 11 U, 10 S, 3 C, 1 CE | same | `build_claims.py` | yes; severities now 1 Critical, 12 Major, 28 Minor, 10 none (see section 6, item 6) |

Also corrected after viewing the images: `05_methods.md` Topic 2 said Fig. 6 shows "four films in two panels"; it shows three films in three panels. F-01 said the lowest-field curve reaches zero "near 2 K"; Fig. 4a shows the low-field curves at about zero at the 1.8 K floor and the 5 T curve at about 0.4 of R(4.5 K) there.

Figure readings that were confirmed: Fig. 1 (the 4 and 6 sccm traces coincide above about 1.4 K; the 3 sccm trace is flat at about 1.37 to 1.34 with no downturn to 1.68 K), Fig. 2 ((111) at about 33.7 deg in all four traces with at most about 0.1 deg shift at 1300 Ohm/sq; (200)/(111) of about 5% at 52.8 Ohm/sq, weaker in the 266 and 788 traces, absent at 1300; narrow spikes near 56.3 deg), Fig. 5, Fig. 6 (three panels as read in C-05), Fig. 8 (T0 1.8e-3 to 0.12 K; Tc 2.1 to 3.8 K).

## 3. Quotations

All 51 claim texts in the registry were compared with `paper.txt` with whitespace, hyphenation, dash and symbol differences ignored. 42 match exactly; A-02, A-04 and A-07 differ from the text only by superscript reference numbers and unit symbols; B-03, B-07, D-02, D-04, E-05 and G-01 are interrupted in the PDF by a page break, a figure caption or an end-of-line hyphen and were checked by hand against the page text (all verbatim; the locations given are right). Quotations from the paper inside the scrutiny files ("none of them is anchored near T = 0", "relatively little information to describe the change in R", "the intrinsic hopping behavior is obscured by resistance saturation or the onset of superconductivity", "ZrN15 data was smoothed to improve fitting accuracy", the Fig. 1 caption) were matched in the same way. No claim text needed changing.

Inventory difference: Phase 0 listed H9 (the 7 nm coherence length, abstract) as a headline claim and the registry marked F-07 as not headline; see section 6, item 6.

## 4. Consistency

The verdict, severity, confidence and tier of every claim agree between the scrutiny block, the Appendix A table of `06_synthesis.md` and `claims.json` (51 rows compared by script; 0 differences after the changes below). The headline table in section 9 of the synthesis lacked F-07 and was brought into line with the registry. Group summaries (verdict counts) are unchanged.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| D-01 (Critical) | T0 is only a fit parameter for the curve shape; the weak insulator close to the transition has small T0; Fig. 5 shows T^(-1/4) is the straightest of three forms | Partly: D-02 grants the curve-shape statement, D-01 says it does not establish hopping. The review rested the validity condition on recall | answered with evidence: the criterion R_M/a = (3/8)(T0/T)^(1/4) > 1 was confirmed in an opened source (C-027) and the T0 values come from the paper's own text and Fig. 7 (T0 of 1e-5 to 1e-1 K against a 5 to 50 K window, so (3/8)(T0/T)^(1/4) at most 0.23). Severity re-rated: the question was whether the curve-shape statement is "a narrower form" of the claim that would make it Major; it is a different claim (an empirical line, already judged Supported in D-02), not a weaker form of the mechanism claim, whose only physical content (hopping with T0 as the energy scale) fails on the paper's numbers. Kept Unsupported, Critical |
| B-01 (Major) | "no measurable change" means within resolution; the 0.1 deg shift is at the edge of the plot | yes, in the block (shift at the edge of the reading; widths constant; the text itself reports the shift) | none |
| C-07 (Major) | R is the disorder measure the paper defines and R is what is tuned | yes (disorder never measured independently of R; composition and carrier density not shown) | none |
| C-09 (Major) | normalised curves from nearby growth conditions may overlap above 1.4 K and differ below | partly: the review says the coincidence to 1 to 2% over 3 K is unexplained and makes no statement about the cause | none; Major kept because the 6 sccm trace is the only clearly insulating film in the paper's own series (C-02 leans on it) and the coincidence is checked on the image |
| D-04 (Major) | T0 does span four decades as a fit parameter | yes (the span is granted; "demonstrating tunability of localization strength" is what is not shown) | none |
| D-06 (Major) | the paper says "confirms", the correlation is strong and monotonic | yes (correlation with a fitted slope confirms no mechanism; R is also the disorder measure) | none |
| D-08 (Major) | window of 15 to 50 K is stated; curve shape is the usual test | yes (inherits D-01; the paper's own statement that below 15 K hopping is obscured sits against fits that use data to 5 K) | none |
| E-02 (Major, tier 3) | Fig. 8 shows no trend over 17 films and 1.8 decades of T0 | yes (granted as E-01; the film range stops at Tc of 2.1 K; Fig. 1 shows Tc falling with nitrogen; Tc depends on power density) | none |
| E-04 (Major) | the picture is offered as consistent, not proven | yes (no measurement; conflicts with the paper's own E-05 account) | none |
| F-04 (Major, headline) | WHH is also fitted and called "consistent with dirty-limit orbital pair breaking"; the free-exponent form is called empirical | yes (the abstract and conclusion state that WHH does not describe the data while p. 3 to 4 say it does; the spin terms of the cited WHH III are omitted) | none |
| F-05 (Major, headline) | the paper states the model dependence of the extrapolation in the text and the Fig. 4 caption, so the rule capping a self-stated limitation at Minor applies | no, not explicitly | answered with evidence: added to the F-05 block that the abstract and conclusion quote 6.4 T and 7 nm without the caveat, so the cap does not apply. Kept Major |
| F-07 (headline, now Major) | 7 nm agrees with the 7 nm of [8]; the 5.5 and 5.0 nm alternatives are printed | yes (value is the upper end of a model-dependent range, quoted in the abstract without it) | severity raised from Minor to Major because the claim is in the abstract and so headline (section 6, item 6) |
| G-01 (Major, headline) | the series does span superconducting to insulating-like transport | yes (granted in "strongest reading"; breadth, IBAS specificity and the localization crossover are not shown) | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "5 to 11 orders of magnitude" between fitted T0 and sample temperature | about 1 to 6 orders (T/T0 from about 8 to about 8e5) | `03_scrutiny/group_D.md`, `05_methods.md`, `06_synthesis.md` | D-01 | no |
| 2 | The Mott validity condition and the T0 to xi relation rested on recall (C-017 does not state them); the Critical severity of D-01 therefore leaned on an unverified source | Added C-027 (opened in full), cited the criterion and coefficient from it, rewrote the text of D-01, Topic 3, synthesis 3.1 and Appendix C; basis of D-01 now lists paper locations and C-027 | `03_scrutiny/group_D.md`, `05_methods.md`, `06_synthesis.md`, `01_checklist_and_references.md`, `citations.json` | D-01, D-05, D-08 | no |
| 3 | Pauli coefficient 1.84 Tc was from recall | Added C-028 (opened in full), cited in F-04, F-05, Topic 4, synthesis | `03_scrutiny/group_F.md`, `05_methods.md`, `06_synthesis.md`, `citations.json` | F-04, F-05 | no |
| 4 | Unreproduced statements about [23]: "can only provide an approximate and simplified illustration" and "the number of parameters exceeds the number of axes" | Removed; C-007 confirmed for the axes statement only | `04_references/ref_23.md`, `05_methods.md`, `06_synthesis.md` | B-07 | no |
| 5 | Figure readings: Fig. 3d has 9 points (not 11); Fig. 7 R spans about 15 to 750 Ohm/sq (not 30 to 700); slope of the T0 guide 2.4 decades per decade (not 2.8) and R^0.6 (not R^0.7); about 18 (not 15) Hc2 points in Fig. 4b; Fig. 6 has three panels (not "four films in two panels"); the low-field curves of Fig. 4a | Corrected in place with the recomputations of section 2 | `00_extraction.md`, `02_claims_registry.md`, `01_checklist_and_references.md`, `03_scrutiny/group_B.md`, `group_C.md`, `group_D.md`, `group_F.md`, `group_G.md`, `05_methods.md`, `06_synthesis.md` | B-02, B-05, D-03, F-01, F-04, G-01 | no |
| 6 | F-07 ("The films have an extracted coherence length of 7 nm", abstract) was listed as headline H9 in Phase 0 but not marked headline in the registry; the registry rule is that claims the title and abstract depend on are headline | Marked headline in the registry and its block; as a Partially Supported headline claim it is Major (the abstract's single value must be narrowed to a model-dependent 5 to 7 nm range) | `02_claims_registry.md`, `03_scrutiny/group_F.md`, `06_synthesis.md` (Appendix A, section 9, counts), `claims.json` | F-07 | severity Minor to Major; verdict unchanged |
| 7 | A-04 said the conductive uses "[7] to [10]" were supported, but [9] was checked at record level only; A-04 basis omitted [7] and [8] | Reworded; basis now C-010, C-011, C-014, C-015, C-016, C-001 | `03_scrutiny/group_A.md` | A-04 | no |
| 8 | B-06 named a model "recalled" as if it were a source | Reworded to say it is a recalled-model judgement with no listed source | `03_scrutiny/group_B.md` | B-06 | no |
| 9 | Synthesis header and Appendices B and C still marked sources "to be verified in Phase 7" and the synthesis a draft | Rewritten from `citations.json`; dates, model and verification line updated | `06_synthesis.md` | none | no |
| 10 | F-05 block did not say why the self-stated-limitation cap does not apply | Sentence added (section 5) | `03_scrutiny/group_F.md` | F-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the removed statements about [23] ("approximate and simplified"), no "5 to 11 orders", no "11 points" for Fig. 3d, no "recalled" Mott validity condition or Pauli coefficient presented as a basis, and no use of a source marked as an error. C-017 is still named for Mott's record and in the checklist; it is not used as support.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-003 [6] and C-009 [29] (metadata only; A-03 in part, C-06, C-01, C-07, G-01 context); C-017 Mott (abstract does not state the criterion; carried by C-027); C-019 (checklist P-32); C-022 [13] (A-04); C-023 to C-025 [15] to [17] (A-01, which is Cannot Evaluate for that reason); C-026 (checklist P-25). None carries a Contradicted verdict or a Critical severity. The Critical finding D-01 rests on the paper's own text and Fig. 5 and 7 and on C-027, which was opened in full. C-007 was confirmed for the axes statement only (a corrigendum is attached to the record and was not read). Verdict counts after this pass: 26 Partially Supported, 11 Unsupported, 10 Supported, 3 Contradicted, 1 Cannot Evaluate; severities 1 Critical, 12 Major, 28 Minor, 10 none; 11 headline claims.
