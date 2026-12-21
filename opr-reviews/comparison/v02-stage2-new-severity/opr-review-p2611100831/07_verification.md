# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the review's output files but not the reasoning behind them)
Web access: yes (arXiv, Crossref and OpenAlex reachable; publisher pages such as academic.oup.com and the Elsevier and IOP sites were not)

## 1. Sources

Only sources whose result is error or could not open are listed here; `citations.json` holds all 20 entries. No source cited by the review was found to be misattributed, nonexistent or misdescribed in its record. The review's own account of two records was wrong in detail and has been corrected (rows below the table).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | [22] Marconi et al. 2013 | metadata | could not open | none (record matches) | stays unverified; A-05 stays Cannot Evaluate |
| C-015 | [34] Marini et al. | abstract | abstract does not carry the statement | none | unverified; B-09 now says so |
| C-016 | [35] Zhang et al. | abstract | abstract does not carry the statement | none | unverified; B-09 now says so |
| C-017 | [40] Singh et al. 2014 | abstract | abstract does not mention two-step ZFC | none | unverified; E-02 and E-03 text narrowed to [39] |
| C-018 | [27] Bean 1964 | abstract | formula not in abstract | none | unverified; stays a judgement |
| C-019 | [36] WHH 1966 | abstract | criterion not in abstract | none | unverified; stays a judgement |
| C-020 | [29] Bhoi et al. 2011 | metadata | could not open | none | unverified |

Valid (confirmed at the access level shown in `citations.json`): C-001, C-002, C-003 (full text of the arXiv versions, re-opened in this phase and quotations matched), C-005, C-006, C-007, C-008, C-009, C-012, C-013, C-014 (abstracts), C-010 and C-011 (full text of the arXiv versions, newly opened in this phase, 13 sources). `scripts/verify_citations.py` on `citations.json`: 20 of 20 records match (after the arXiv-year note in C-010 and C-011), no correction or retraction notice returned.

Statements about sources that were wrong and corrected: the author list given for the cited reference [28] is that of the APL paper, not the PRL paper (ref_28.md); and the expected change of c with fluorine rested on [8] alone (see section 6, item 3).

Scope note: C-012 to C-020 are the paper's own references that the review leaned on in checklist items and claim blocks (Phase 1 to 5 named them without a citation id). The other references of the paper that appear only in the Phase 1 triage table (record checks of the reading list) are not sources cited for a statement and are not in `citations.json`.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04 | a falls 0.0018 Å S1 to S5, about 3 combined error bars | 0.0018; 3.2 | 3.9764 - 3.9746 = 0.0018; sqrt(2) x 0.0004 = 0.00057; ratio 3.2 | yes |
| B-04 | range of a 0.003 Å, 0.07 % | 0.0028 Å, 0.070 % | 3.9770 - 3.9742; /3.976 | yes |
| B-04 | 7e-4 relative change gives about 0.03 deg near 45 deg | 0.033 deg | 2 tan(22.8 deg) x 7e-4 rad = 5.8e-4 rad | yes |
| B-04 | a 0.1 mm displacement gives a comparable shift | 0.044 deg (R = 240 mm assumed) | 2 x 0.1 x cos(22.8 deg)/240 = 7.7e-4 rad | yes (estimate, labelled) |
| B-05 | c range 0.013 Å, 0.15 %; a 0.07 % | 0.013; 0.151 %; 0.070 % | 8.603 - 8.590 | yes |
| B-04, B-05, F-03 | [8]: a -0.18 %, c -0.84 %, -0.05 and -0.5 Å per unit x | -0.18 %, -0.84 %, -0.048, -0.484 | 0.00716/3.977; 0.0726/8.6057; /0.15 | yes |
| F-03 | c contraction S1 to S5 would be about -0.024 Å | -0.024 on [8]; -0.013 on [6] | 0.484 x 0.05; [6] Fig. 1e: 8.605 (0.2 nominal) to 8.592 (0.3) | corrected: both values now given, and the conclusion softened (c inconclusive) |
| D-01 | onset difference 4.5 K; offsets differ by about 9 K | 4.5; 9.3 | 44.1 - 39.6; (44.1 - 2.6) - (39.6 - 7.4) = 41.5 - 32.2 | yes |
| D-05 | slope 15 T/K | 15 | 9 T / 0.6 K | yes |
| D-07 | U0 of S6 at 9 T about 260 K; S5/S6 ratio 1.5 to 2 | 320 K; 1.45 to 1.6 | log-axis pixel calibration on a 250 dpi render (1000, 800, 600, 400 K ticks): S6 at 9 T = 317 K; 500/320 = 1.6; 1 T 1500/950 = 1.6; 3 T 900/620 = 1.45 | no: corrected to 320 K and "about 1.5 to 1.6" (D-07, 00_extraction) |
| E-04 | S5 about 1.4 times S3 and 1.5 to 2 times S1, S2, S4 at 6 T | 1.4; 1.6 to 2.2 | 100/70; 100/62, 100/45 | yes |
| E-05 | peak ratio 2 to 2.8; at 6 T 1.6 to 2.2 | 2.0 to 2.8; 1.6 to 2.2 | 560/280, 560/200; 100/62, 100/45 | yes |
| F-02 | 6.4 K below S5; 87 MPa (8 %) | 6.4; 8.3 % | 44.1 - 37.7; 87/1044 | yes |
| F-04 | 5 wt % PrOF holds about 0.09 F per formula unit | 0.086 | M(PrOF) 175.9, M(Pr1111) 288.6; 5/175.9 = 0.0284 mol; 95/288.6 = 0.329 mol; ratio 0.086 | yes |
| A-06, F-05 | 48.3 K against 44.2 K: about 4 K | 4.1 | 48.3 - 44.2 | yes |
| A-06 | 200 bar = about 20 MPa | 20 MPa | 200 bar x 0.1 | yes |
| Synthesis 3.2 | Tcmag minus Tc range -0.3 to 3.5 K | -0.3 (S7); 3.5 (S3) | 37.7 - 38.0; 42.3 - 38.8 | yes |
| D-07 | fit region rho/rho55K 0.2 to 0.75 | 0.22 to about 0.64 for the straight-line fits, 0.75 for all plotted data | exp(-1.5); exp(-0.45); exp(-0.3) | adjusted to "0.2 to 0.6-0.75"; conclusion unchanged |

All figure readings quoted in the blocks were re-checked on renders of Figs. 1, 2, 5, 6, 7, 8 and 9 (pages 31 to 43); the other values agree within the stated reading uncertainty.

## 3. Quotations

All 44 claim texts were matched mechanically against `pdftotext` of the paper (`build_claims.py --paper`): 43 exact, 1 (F-06) matches except for the en dashes broken by a line end, checked by hand and verbatim. Every claim's location was also checked: the claim text was found on a PDF page named in its location for all 44. Quotations from the paper inside the blocks (for example "remains relatively well defined", "cannot be interpreted as direct evidence of stronger intrinsic vortexpinning", "may be comparable to the uncertainties in the refined structural parameters", "cannot be separated in the present study", "cannot independently establish", "consistently higher", "~1-2 K lower") were searched in the paper text and all were found. Quotations from [6] ("reaching 48.3 K for x = 0.3", "approximately 200 bars", "-6.3 T/K", "-1.3 T/K") were found in the arXiv text.

## 4. Consistency

After the corrections below, `build_claims.py --write` reported no differences between the scrutiny blocks and `claims.json`; the 44 rows of the synthesis table were compared by script with `claims.json` (tier, verdict, severity, confidence): no differences. The Phase 5 note "No verdict changed" is about Phase 5 and stays true. Two blocks listed a "Blocked by" that the registry did not support (F-03 by B-05, F-05 by A-06); both were removed (items 3 and 4 below).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-06 (was Major) | "~45 K is consistent with 46 K at x = 0.35 and the 44.5 K specific-heat Tc in [6]; the number only motivates the composition." | partly | severity lowered to Minor | Introduction p. 3 uses the number only to justify choosing PrFeAsO0.7F0.3 ("therefore provides a suitable composition"); no result, Fig. 5 discussion (pp. 15 to 17) or Conclusion (p. 29) compares with it, so every conclusion stands if "~45 K" is read as 46 to 48 K. The consequence of the lower-pressure result in [6] is carried by F-05, which stays Major. |
| B-03 | "Z1 and Table ZT2 give the fractions; Fig. 2a shows the S7 PrOF line." | yes (the review says the fractions are in the missing supplement) | none | n/a (a headline claim, F-02, depends on it) |
| B-04 | "Error bars are plotted (Fig. 2c, e) and p. 10 states the changes may be comparable to the uncertainties." | yes (B-04 block) | none | the p. 10 sentence restates the limitation; headline rule gives Major |
| B-05 (was Major) | "We only say c varies relatively little; c is less precisely determined; nothing rests on it." | partly | severity lowered to Minor | Structural Analysis p. 10 (the remark) and p. 11 and p. 26 to 28: the F-incorporation conclusion rests on S1 to S5 trends of x_act, a and Tc (Fig. 2c, 2f, 5c) and is hedged "may have contributed"; after re-reading [6] Fig. 1e, the expected c contraction (-0.013 to -0.024 Å) is comparable to the scatter of c (0.013 Å here, 0.02 Å in [6]), so c neither supports nor undermines the conclusion. The ab-plane remark needs a correction only. |
| D-07 | "The paper says U0 'cannot be interpreted as direct evidence of stronger intrinsic vortex pinning' and calls it effective." | yes (D-07 block quotes it) | none | the quoted p. 20 sentence restates the limitation; the comparison is still in the abstract |
| E-05 | "The text says 'based on the reported orders of magnitude', the abstract says only 'favorable'." | yes (E-05 block) | none | p. 24 itself calls the factor an order of magnitude; the plotted ratio is 1.6 to 2.8, so the stated magnitude of the Jc improvement must be narrowed fivefold; no passage answers this |
| F-01 | "p. 27 says S6 has the highest low-field Jc and calls S5 the most favourable overall." | yes | none | restates the limitation; no ranking rule, one sample per pressure |
| F-02 | "S7 is described as 'more pronounced' deterioration; S6 'remains relatively well defined'." | yes | none | concedes that S6 does not deteriorate on all measures |
| F-03 | "'may have contributed'; p. 26 and p. 28 say EDX cannot establish it." | yes | none | concedes the objection; headline rule |
| F-05 | "The paper claims a processing correlation within the series (p. 28), and Fig. Z8 shows reproducibility." | yes | none | Z8 not supplied; p. 28 restates the scope |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | U0 of S6 at 9 T read as 260 K; ratio "1.5 to 2" | 320 K; about 1.5 to 1.6 | 03_scrutiny/group_D.md, 00_extraction.md | D-07 | no |
| 2 | Cited author list of [28] attributed to the PRL paper | it is the APL paper's list | 04_references/ref_28.md | none (cosmetic record error in the paper) | no |
| 3 | Expected F contraction of c taken from [8] alone (-0.024 Å); [6] Fig. 1e gives about -0.013 Å and c scatter of 0.02 Å, so the c argument was overstated | both values stated; c called inconclusive; B-05 severity Major to Minor (reason in section 5); "Blocked by: B-05" removed from F-03 (F-03 does not fail only because of B-05) | group_B.md, group_F.md, 05_methods.md, 06_synthesis.md | B-05, F-03 | B-05 severity Major to Minor; F-03 unchanged (Partially Supported, Major) |
| 4 | A-06 rated Major although the benchmark number is used by no conclusion; the consequence is carried by F-05 | A-06 severity Major to Minor (section 5); "Blocked by: A-06" removed from F-05 | group_A.md, group_F.md, 06_synthesis.md | A-06, F-05 | A-06 severity Major to Minor; F-05 unchanged |
| 5 | [16] was not opened; B-10 was Cannot Evaluate | arXiv v1 opened: it reports an intermediate-pressure optimum and F-retention reading, with small impurity changes and F inferred from cell volume only | group_B.md, group_F.md, 06_synthesis.md | B-10 | B-10 Cannot Evaluate to Partially Supported (Minor, Medium) |
| 6 | [41] was not opened | arXiv version opened: Jc ~10^3 A/cm2 for x = 0.2 at 5 K | group_E.md, ref_41.md, 06_synthesis.md | E-08 | confidence Low to Medium; verdict and severity unchanged |
| 7 | B-09, E-02 and E-03 leaned on [33] to [35], [39], [40] as "records matched" | abstracts opened; text now says what each abstract does and does not carry | group_B.md, group_E.md | B-09, E-02, E-03 | no |
| 8 | Fit-window range of 0.2 to 0.75 given as the TAFF window | "0.2 to 0.6-0.75" (straight-line fits start near 0.64) | group_D.md, 00_extraction.md, 05_methods.md, 06_synthesis.md, ref_28.md | D-07 | no |
| 9 | A name-only reference (Wilkinson, Munafo) in 05_methods.md with no source | replaced by "unverified judgement; no source opened" | 05_methods.md | none | no |
| 10 | Several Supported claims and two blocks had empty or malformed Basis lines | Basis added or repaired (A-06, B-07, B-06, C-01, D-01, D-02, D-03, E-04) | group_A.md, group_B.md, group_C.md, group_D.md, group_E.md | those claims | no |
| 11 | Synthesis header, Appendix A, B and C out of date after the above; citations pending | updated; citation verification set to partial; Phase 7 recorded | 06_synthesis.md | A-06, B-05, B-10, E-08 rows | see above |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error, and no remaining statement that c "does not contract" as fluorine would, that S6 has U0 260 K, or that [16] and [41] were unread.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [22] (C-004; A-05 and the novelty framing in F-05 are limited by it; A-05 is Cannot Evaluate), [29] (C-020; background only), [34], [35] (C-015, C-016; the mode assignment in B-09 rests on [33] and [6]), [40] (C-017), [27] (C-018; the Bean formula check in E-04 and E-05 rests on judgement), [36] (C-019; the Hc2 criterion check in D-05 rests on [6] and on the paper's own figure). No Contradicted verdict and no Critical severity exists, so none rests on an unverified source. [6] and [16] were read in their arXiv v1; the published versions were not opened.
