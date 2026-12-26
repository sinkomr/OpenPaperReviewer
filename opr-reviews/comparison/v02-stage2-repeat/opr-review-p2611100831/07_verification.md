# Verification log

Done in a fresh context: yes (a separate agent that had the skill files and the review's files 00 to 06, but not the reasoning behind them)
Web access: yes

## 1. Sources

Every source named in phases 1 to 6 was collected and given an entry in `citations.json` (21 entries; four were missing from the table and were added: C-017, C-019, C-020, C-021, plus C-018 for Ref. [41]). Sources were re-opened in this phase: the arXiv full texts of Refs [6], [7], [8], [31], [16], [29] and the abstracts or records of the others, through arXiv, OpenAlex and Crossref. Only results that are an error or could not be opened are listed here.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Zhao et al. 2008 (Ref. [8]) | full_text | error | other | The undoped PrFeAsO lattice parameter (3.97716 A) is a 175 K value (Table 1a), not a 5 K value; the 0.0072 A difference with the 5 K doped sample mixes temperatures and overstates the F effect. Patched in B-04, C-04 and ref_8; no verdict changed. |
| C-008 | Azam et al. 2025 (Ref. [16]) | full_text | error | other | Phase 4 attached a "suggested loss of fluorine" to direct use of pellets at 1 GPa; the source suggests F loss only for long heating times, and finds the lattice parameters of the direct-pellet samples unchanged. Patched in ref_16; citation verdict (Supports in part) and G-05 unchanged. |
| C-009 | Marconi et al. 2013 (Ref. [22]) | metadata | could not open | | Stays unverified; no verdict rests on it. |
| C-015 | Bean 1964 (Ref. [27]) | metadata | could not open | | Stays unverified; the Jc findings rest on Fig. 8b and the paper's own statements. |
| C-018 | Meena et al. 2014 (Ref. [41]) | metadata | could not open | | Stays unverified; F-05 and F-06 already say that the comparison with it is not checked. |
| C-012 | Fujioka et al. 2014 (Ref. [37]) | abstract | not relied on | | Removed: listed in Phase 6 as "not deep-dived" but no claim uses it. |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-010, C-011, C-013, C-014, C-016, C-017, C-019, C-020, C-021 (15 sources). Content checks that passed: Ref. [6] gives Tc,onset 48.3 K, Hc2 slope -6.3 T/K, Hirr slope -1.3 T/K, RRR about 6 and width about 3.5 K at nominal x = 0.30, pellets pressed at about 200 bars with a 10-15 min mix, optimal doping 0.3 to 0.4, excess F in PrOF at high x; Ref. [7] gives optimum x about 0.15 at 47 K, a solubility limit near 0.22 and a nominal 0.35 giving 0.225 by WDS; Ref. [31] uses density only for a shielding fraction (65 %, 23 % with 6.96 g/cm3), lattice a = 3.9711 against 3.984 A; Ref. [38] is on Pauli-limited Hc2 theory (abstract); Ref. [19] says "The present results do not establish an intrinsic pressure-induced modification of superconductivity at fixed fluorine concentration".

Two points on the sources of the paper itself. Ref. [28] as printed matches no single record (title and five authors of Appl. Phys. Lett. 54, 763; journal and page of Phys. Rev. Lett. 61, 1662): confirmed from both abstracts, and the abstracts support the use of the Arrhenius form, so the Phase 4 entry (metadata only, "could not access") was upgraded. The Phase 5 summary of Newbury and Ritchie (C-013) said that "overlaps require care"; the abstract says that with standards SEM/EDS can match WDS even with severe overlaps, and that rough topography can give errors of a factor of ten or more. The wording was corrected; the conclusion for C-01 is unchanged (the paper uses no standards that it states).

## 2. Numbers

Values read from figures were re-read from renders of pp. 31, 32-33, 36-37, 39, 41-43 and agree with `00_extraction.md` within the stated reading uncertainty.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, summary | Tc gain 4.6 K | 4.6 K | 44.2 - 39.6 | yes |
| B-05 | density rise 17 points; S3 to S5 13.6; S5 minus S6 3.5 | 16.7; 13.6; 3.5 | 54.3 - 37.6; 54.3 - 40.7; 54.3 - 50.8 | yes |
| D-02, G-04 | Tc,onset spread 6.5 K | 6.5 K | 44.2 - 37.7 | yes |
| B-04 | a change S1 to S5 about 2.8 esd; to S6 3.7; S7 rise 4.9 | 2.8; 3.7; 4.9 | esd of a difference = sqrt(2) x 0.0004 = 0.00057 A; 0.0016, 0.0021, 0.0028 divided by it | yes |
| B-04 | S5 vs S6 in a (added in Phase 7) | 0.9 esd | 0.0005 / 0.00057 | new |
| B-04 | V zigzag about five times esd | 5.5-7 | esd of V from a and c about 0.031-0.04 A^3; 0.22 / 0.04 = 5.5, 0.22 / 0.031 = 7 | yes ("five times or more") |
| B-04, C-04 | slope of a against xact -0.017 (S1-S5 fit), -0.032 (endpoints) | -0.0169; -0.032 | least squares on S1-S5; (3.9747 - 3.9763) / (0.178 - 0.128) | yes |
| B-04 | Ref. [8] slope about -0.048 / -0.05 per unit x | -0.048 | (3.9700 - 3.97716) / 0.15 (but temperature mismatch, see section 1) | yes, caveat added |
| C-04 | Ref. [31] slope about -0.11 | -0.107 | (3.9711 - 3.984) / 0.12 | yes |
| C-01, C-04, G-01 | r(xact, density) 0.96 (S1-S5); r(xact, Tc) 0.06 (S1-S7); r(a, xact) -0.65 (S1-S5), -0.82 (S1-S6); r(V, xact) -0.28; density-Tc 0.8 | 0.957; 0.058; -0.654; -0.815; -0.279; 0.793 | Pearson r on the values read from Figs 1, 2c-f, 5c | yes |
| F-05 | 6 T ratios 1.4, 1.7, 2.1; density-scaled 186, 172, 175, 103-117 A/cm^2 | 1.36, 1.73, 2.11; 186, 172, 175, 103-117 | 95/70, 95/55, 95/45; 70/0.376, 70/0.407, 95/0.543, 45/0.383, 50/0.487, 55/0.508, 55/0.485 | yes |
| F-06 | ratios 2.3-3.1 at 0.5 T | 2.3, 3.1 | 370/160, 370/120 | yes |
| E-04 | U0 ratio 1.6-1.9 | 1.58, 1.85 | 1500/950, 500/270 | yes |
| E-01, 05_methods | WHH Hc2(0) about 456 T, "about five times" Pauli limit (81 T) | 456 T; 81 T; ratio 5.6 | 0.693 x 44.2 K x 14.9 T/K; 1.84 x 44.2 K | yes ("about five to six times" would be closer) |
| E-02, G-03 | factor 2.4 | 2.37 | 14.9 / 6.3 | yes |
| E-01 | S5/S6 slope difference 5 %; Hirr 27 % | 4.9 %; 27 % | 14.9/14.2; 1.78/1.40 | yes |
| C-01 | F K-alpha within the 127 eV resolution of Fe L-alpha | 0.677 and 0.705 keV, 28 eV apart | | yes |

## 3. Quotations

All 42 claim texts were matched mechanically against the paper text (`build_claims.py --paper`): 41 exact, 1 only when symbols are ignored. The one, G-02, differs only by a line break after "processing–" in the text extraction; it was read in the paper (p. 28) and is verbatim. Every quotation inside the scrutiny blocks and the synthesis was searched in the paper text and its page checked: "may be comparable to the uncertainties" (p. 10), "cannot be separated in the present study" (p. 26), "cannot distinguish" (p. 11), "cannot independently establish" (p. 28), "cannot be interpreted as direct evidence of stronger intrinsic vortex pinning" (p. 20), "should not be interpreted as evidence of a corresponding increase" (p. 24), "based on the reported orders of magnitude" (p. 24), "most favourable sample overall" (p. 28), "more clearly defined macroscopic magnetic response" (p. 23), "no quantitative bulk superconducting volume fraction" (p. 8), "reground and re-pelletized ... at the same pelletization pressure" (p. 6), "~44-45 K" and "about 5-6 K" (p. 15): all verbatim and correctly located. Quotations from sources (citations.json) were matched against the abstracts or texts opened.

## 4. Consistency

Verdict, severity and confidence were compared between the scrutiny blocks, the synthesis tables and `claims.json` (built from the registry and the blocks). No difference was found before the changes below; after them the Appendix A table, the counts and the assessment table in the synthesis were updated by hand and agree with `claims.json` (19 Supported, 19 Partially Supported, 2 Unsupported, 2 Cannot Evaluate; 4 Major, 19 Minor, 0 Critical). Small inconsistencies fixed: the synthesis called S7 "the lowest" Jc (S2 is lower at 6 T; F-07 now says "near the bottom") and pointed to section 3.2 for a point that sits in 3.3.

## 5. Defence pass

Each Critical or Major finding was re-rated on the rubric's tests alone. The rubric has no Critical finding. Where the paper states a limitation, the passage that states it is named.

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| B-04 (Major) | "We say on p. 10 that the changes 'may be comparable to the uncertainties' in the refined parameters, and on p. 25 that the structural changes are 'relatively small' and the minimum is 'around samples S5-S6', which is the ~900 MPa of the abstract." | Partly. The review quoted p. 10 and noted that the Abstract and Conclusion (p. 29) state the trend without it; it did not cite the p. 25 passage and over-stated "the minimum is at 1044 MPa". | Text corrected (S5 and S6 are not separated; the Discussion's S5-S6 minimum is cited). Severity stays Major: the p. 10 caveat does not reach the Abstract, whose conclusion that V also falls to ~900 MPa has to be narrowed, since V does not stand out from its 0.2 A^3 zigzag (the paper's rule that a stated limitation is Minor does not apply where the conclusions go on without it). Verdict and severity unchanged. |
| B-07 (Major) | "'Higher pressures' means above about 1000 MPa, and p. 26 says the changes are 'more prominent' for S7." | Yes (block B-07: S6 has the smallest a, an unchanged PrOF fraction per p. 9). | Added that pp. 11 and 26 say a and V increase for S6 too, which Fig. 2c-e does not show. Unchanged: the paper's own words for S6 are contradicted by its figure, and the full coincidence holds for S7 alone, so a narrower form stands. |
| D-06 (Major) | "p. 28 says S6 has the highest low-field Jc and still weighs S5 as 'the most favourable sample overall among the investigated conditions'." | Yes: the block cites pp. 27-28 and the weighting. | None. The passage answers the Jc point but not the missing resolution between S5 and S6 (0.8 K in Tc,onset, one pellet each); the Conclusion (p. 29) goes further and names 870 MPa as the most favourable pressure. Major stays. |
| G-03 (Major) | "Fig. Z8 tests reproducibility; the effects (17 density points, 6.5 K in Tc) are far above neighbour scatter; the paper claims a relevant parameter, not an improvement over Ref. [6], whose mixing and die differ." | Mostly; Z8 is noted as not supplied. The Ref. [6] comparison was presented as isolating pressure or batch variation. | Block G-03 and M1 now say that the comparison is confounded by mixing time (10-15 min against about 45 min), die size and the RRR definition, so it shows what the route can reach and not the cause. Major stays: Z8 (normalised resistance curves of S5 and S7) cannot be seen, there are no replicate pellets or batches in the main text, and "establish" needs them. |
| G-01 (was Major, Partially Supported) | "The Conclusion only says correlations 'suggest' that F 'may have contributed', and we state on p. 11 that EDX 'cannot distinguish' the phases and 'do[es] not establish the absolute fluorine occupancy', on p. 26 that the contributions 'cannot be separated', and on p. 28 that EDX 'cannot independently establish this contribution'." | No: the block acknowledged the hedge but still rated a Major finding. Every limitation in it (EDX not phase-specific, porosity and surface effects on xact, density tracking, departure of S6 and S7 from the trend) is conceded in those passages. | Verdict lowered to Supported (severity none, confidence Medium): the claim as written is a hedged possibility that the correlations and the F-doping literature (C-001, C-002) support; the caveats stay in the block and in section 3.3 of the synthesis. The Blocked by line (C-01, which is Supported) was dropped. This is a change on the merits, not on the validator's account; `build_claims.py` had flagged the Minor severity because a headline claim that is Partially Supported must be Major, which is why the verdict and not only the severity changed. |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Undoped lattice parameter of Ref. [8] given as a 5 K value (it is 175 K) | Temperatures stated; the F-contraction slope marked as an overestimate | 03_scrutiny/group_B.md, group_C.md; 04_references/ref_8.md | B-04, C-04 | no |
| 2 | B-04 and M3 said the minimum of a is at 1044 MPa, "not near 900 MPa" | S5 and S6 differ by 0.9 esd; the Discussion (p. 25) puts the minimum at S5-S6; summary line rewritten | group_B.md, 06_synthesis.md | B-04 | no |
| 3 | B-07 did not note that pp. 11 and 26 say a and V increase for S6 | Added, with Fig. 2c-e as the contrary evidence | group_B.md | B-07 | no |
| 4 | Ref. [16] described as suggesting fluorine loss for direct use of pellets at 1 GPa | Corrected to the source (loss only for long heating times; lattice unchanged for direct pellets) | 04_references/ref_16.md | G-05 | no |
| 5 | Ref. [28] recorded as "could not access" (metadata only) | Abstracts of both records opened; verdict Supports at abstract level; mismatch of the printed citation kept as Cosmetic | 04_references/ref_28.md, group_E.md, 06_synthesis.md | E-07 | no |
| 6 | C-013 abstract described as "overlaps require care" | Wording corrected to the abstract | 05_methods.md | none | no |
| 7 | Ref. [6] comparison treated as isolating pressure or batch variation, with RRR taken as the same quantity | Mixing time, die size and RRR definition named as confounders | group_G.md (G-03), 05_methods.md, 06_synthesis.md (M1) | G-03, D-06 | no |
| 8 | G-01: Major finding about limitations the paper itself states, on a hedged claim | Verdict Supported, severity none; Blocked by removed; synthesis moved the caveat to section 3.3 and updated counts and tables | group_G.md, 06_synthesis.md | G-01 | yes: Partially Supported / Major to Supported / none |
| 9 | S7 called "the lowest" in Jc | "Near the bottom of the series" | group_F.md, 06_synthesis.md | F-07 | no |
| 10 | Four sources cited but absent from the table; Ref. [37] listed without being used | C-017, C-018, C-019, C-020, C-021 added; C-012 removed; synthesis Appendix B rewritten with the Phase 7 statuses and header line set to partial; Ref. [37] dropped from the Phase 1 benchmark list of item P-30 | 06_synthesis.md, 01_checklist_and_references.md, citations.json | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the superseded descriptions (the 5 K value for undoped Ref. [8], the fluorine loss for direct pellets in Ref. [16], "metadata only" for Ref. [28], the Major rating of G-01, "minimum ... not near 900 MPa"), and no use of Ref. [37] as a source.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (Marconi, Ref. [22], metadata only: the precedent role of pelletization studies, used for no verdict); C-015 (Bean, Ref. [27], metadata only: the basis of the Jc method, with the Jc findings resting on Fig. 8b and the paper's own statements); C-018 (Meena, Ref. [41], metadata only: the comparison of Jc with earlier values in F-06, already marked as unchecked). No Contradicted verdict or Critical severity exists, so none rests on an unverified source.

Final counts: 42 claims; 19 Supported, 19 Partially Supported, 2 Unsupported, 0 Contradicted, 2 Cannot Evaluate; severities 4 Major (B-04, B-07, D-06, G-03), 19 Minor, 0 Critical. The skill folder as given holds the severity rules of commit 90b5089; they were applied as written (a limitation that the paper itself states is at most Minor unless its conclusions go on to ignore it).
