# Verification log

Done in a fresh context: no. The agent running this review has no sub-agent tool, so Phase 7 was done in the same context that produced phases 0 to 6. Quotation and source checks were made mechanically (scripts) where possible, but the defence pass in section 5 is weaker than a fresh-context check would be.
Web access: yes

## 1. Sources

Sources whose result is error or could not open. All others are in `citations.json` as confirmed.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Chen et al., paper ref. [29] (nitrogen dome in sputtered films) | metadata (DOI record found, abstract not returned; Crossref rate limit) | could not open | n/a | status unverified; used only for a Minor remark about refs. [29]; no verdict rests on it |
| C-011 | Shklovskii and Efros, Electronic Properties of Doped Semiconductors (book) | none | could not open | n/a | status unverified; cited as standard background for the prefactor and VRH validity condition, marked unverified in D-04 and 05_methods.md |
| C-012 | Werthamer, Helfand, Hohenberg 1966 (paper ref. [26]) | metadata | could not open | n/a | status unverified; the WHH formula and its limits are quoted from the standard form, flagged as unverified in 05_methods.md; C-01 and C-04 verdicts (Partially Supported) do not depend on it |
| C-013 | Erratum record for Anders, paper ref. [23] | metadata | could not open | n/a | status unverified; only used to note that an erratum exists |

Reference checks by script (`verify_citations.py`): paper refs 1 to 34 all matched by DOI/title on Crossref (titles of refs. 14, 26 and 27 compared by hand); `citations.json`: 12 matches, 1 with no identifier (C-011); the titles of C-008 and C-012 were compared by hand.

Valid: C-001, C-002, C-003, C-004, C-005, C-007, C-008, C-009, C-010 (9 sources). Unverified: C-006, C-011, C-012, C-013 (4 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-08, synthesis s.2 | xi = 7.17, 5.49, 5.03 nm | 7.17, 5.49, 5.03 nm | sqrt(Phi0 / (2 pi mu0Hc2)), Phi0 = 2.0678e-15 Wb, for 6.4, 10.9, 13.0 T | yes; paper rounds to 7, 5.5, 5.0 |
| E-08, F-02 | column width / xi about 3.6 | 3.57 | 25 / 7 | yes |
| A-04, B-06, E-01 | R range 53 to 1300 Ω/□, factor about 25 (1.39 decades) | 24.6, 1.39 decades | 1300 / 52.8; log10 | yes |
| E-01 | R□ in Fig. 7 about 1.5 decades (about 20 to 700) | 1.54 decades | log10(700/20) | yes (read from axis) |
| D-04 | T0 spans 5e-5 to 0.65 K, 4.1 decades | 4.11 | log10(0.65 / 5e-5) | yes |
| D-04 | Fig. 5 slope gives T0 about 0.05 K | 0.0498 K | slope (6.485 - 6.348)/(0.67 - 0.38) = 0.472 = (T0)^(1/4); T0 = 0.472^4 | yes |
| D-04 | ln R changes by 0.14, R by 15 % | factor 1.15 | exp(0.14) | yes |
| D-04 | (T0/T)^(1/4) between about 0.03 and 0.6 for T = 5 to 50 K and T0 = 5e-5 to 0.65 K | 0.032 (T0 = 5e-5, T = 50 K) and 0.60 (T0 = 0.65, T = 5 K) | (T0/T)^0.25 at the two extremes | yes |
| D-04, D-05 | axis T^-1/4 = 0.38 to 0.67 means 48 to 5 K | 48.0 K and 4.96 K | T = x^-4 | yes |
| D-04 | Spearman of digitised Fig. 8 about -0.06 (n = 17) | -0.057 | rank correlation of digitised points | yes (digitisation error not propagated) |
| C-04 | WHH-implied slope 4.9 T/K vs free-exponent slope 7.3 T/K | 4.9 and 7.3 T/K | 10.9 / (0.693 x 3.2); 3.47 x 6.4 / 3.05 | yes (6.9 with Tc 3.2) |
| C-04 | fit window 2.0 to 3.05 K covers 77 % of Tc-referenced range | 0.77 | 1 - (2/3.05)^3.47 | yes |
| A-04 | rho = 1.06 mΩ cm at 52.8 Ω/□, 26 mΩ cm at 1300 Ω/□ | 1.06 and 26.0 mΩ cm | R□ x 200 nm | yes |
| A-07 | ion-beam power 50 W vs 0.07 W cm^-2 implies about 700 cm^2 | 714 cm^2 | 0.5 A x 100 V = 50 W; 50/0.07 | yes |
| E-08 (estimate, not paper's) | xi_loc 600 nm at T0 = 1e-4 K, 33 nm at 0.6 K | 600, 279, 75.7, 33 nm at 1e-4, 1e-3, 0.05, 0.6 K | xi = (18.1 / (kB T0 N(EF)))^(1/3), N(EF) = 6e46 J^-1 m^-3 (assumed) | yes, conditional on the assumed N(EF) |

For the representative film of Fig. 5 (T0 = 0.05 K) the same ratio is 0.32 at 5 K and 0.18 at 50 K, which gives the small ln R change the review reports.

## 3. Quotations

Every claim text (51) was matched mechanically against `papers/2609.13568v1/paper.txt` using `build_claims.py --paper`: 0 problems and 4 warnings. A-07 and F-06 matched only as words (superscript and symbol differences; compared by hand against the page images and correct). B-03 and D-03 were not found as strings because the sentences are split across a page break (compared by hand, verbatim). Quotations from outside sources (C-001 to C-010) were matched against the downloaded text (whitespace and hyphen normalised); all matched after one correction (C-010, see section 6).
The paper-quote scan of the scrutiny, reference and synthesis files found a few paraphrases written inside quotation marks and one misquote; all were corrected (section 6). Remaining quoted strings are either verbatim or are labelled as the paper's own typo (Draher: "do no sufficiently promote").

## 4. Consistency

`claims.json` was built from the registry and the scrutiny blocks with `build_claims.py --write` (not retyped). Verdict, severity and confidence were compared between the blocks, claims.json and Appendix A of the synthesis (the appendix was generated from claims.json). Counts: 51 claims; 10 Supported, 24 Partially Supported, 14 Unsupported, 3 Contradicted; 2 Critical, 12 Major, 24 Minor, 3 Cosmetic, 10 with no severity; 10 headline claims. One group summary count (group D) had stated three Unsupported and was corrected to 2 Unsupported and 1 Contradicted (section 6). No other differences.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| D-04 (Critical) | The Mott law is a fit to data, linear over a decade in T, and T0 only needs to be a fit parameter; small T0 simply means weak localization at these films, and the 3D Mott form is the standard test. | yes: Topic 2 of 05_methods.md and the D-04 block show ln R changes by 0.14 over the window and T0 is far below T, so a linear plot cannot distinguish the form; the Mott validity condition (T0 >> T) is violated for every fit | none |
| E-07 (Critical) | Even if T0 is small, Fig. 8 shows no correlation over 17 films and a coherence length smaller than the grain is a reasonable explanation. | yes: the plotted set is Tc-selected (films without Tc above about 1.7 K are absent) and T0 is not validated (D-04); the claim is a tier-3 interpretation | none |
| A-01 (Major) | Fig. 1 plainly shows the films going from superconducting to a resistance upturn. | yes: the review grants this in "Narrower forms"; the "controlled" and "insulating" wording is what is lowered | none |
| C-01 (Major) | The free-exponent fit has the best R2 (0.999 vs 0.983) and the text itself says WHH is consistent with dirty-limit orbital pair breaking. | yes: R2 of 0.983 is not a poor description, the window is T/Tc >= 0.65 where the forms differ least, and the abstract's "not well described" is stronger than the text's own wording | none |
| C-04 (Major) | The authors say clearly the 6.4 T is an extrapolation. | yes: the verdict is Partially Supported for exactly that reason; the abstract still states 6.4 T | none |
| C-08 (Major) | xi = 7 nm matches the published ZrN value (Potjan). | yes: the arithmetic is right (section 2); the verdict reflects model-dependence of 5 to 7 nm | none |
| D-03 (Major) | The Arrhenius comparison is a fair test and Mott fits best. | yes: Arrhenius is worse, but Mott and ES are not separated by a 15 % change in R | none |
| E-01 (Major) | T0 does increase with R□ over four decades of T0. | yes: the trend is granted; scatter of up to a decade and the 1.5-decade R□ range are given | none |
| E-04 (Major) | A correlation between T0 and R□ is what Mott theory predicts, so it is a consistency check. | yes: both are derived from the same R(T), so the correlation is partly built in | none |
| E-05 (Major) | In the plotted set Tc is independent of T0. | yes: granted in the narrower form; selection of the set is the issue | none |
| E-08 (Major) | Xi smaller than column width is exactly the condition for grain-interior superconductivity. | yes: stated as "allows but does not show"; no column-interior probe | none |
| F-01 (Major) | R□ is a standard proxy for disorder. | yes: a proxy not an independent measurement, no composition given | none |
| F-02 (Major) | 25 films with Tc from below 0.1 K to 3.8 K show a wide range. | yes: the range is granted; the IBAS contribution is not isolated by matched films without the beam | none |
| B-06 (Major) | The authors say the width change correlates with R□. | yes: 1.6 in width against 25 in R□ | none |

No verdict was lowered or raised on the defence pass.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Draher quote misquoted (the source has the typo "do no sufficiently promote") | quoted only "sufficiently promote any predominant orientation outside of TiN (111)", with a note on the typo; ref_4 quotes it verbatim | 01_checklist_and_references.md, 03_scrutiny/group_B.md, group_F.md, 04_references/ref_4.md | B-07, F-04 | no |
| 2 | Group D summary count wrong | corrected to 2 Unsupported and 1 Contradicted | 03_scrutiny/group_D.md | D-group summary | no |
| 3 | D-04 block 659 words (headline limit 600), B-01 block 353 (limit 350) | trimmed to 591 and 342 | 03_scrutiny/group_D.md, group_B.md | D-04, B-01 | no |
| 4 | Early reading that there was no data above 50 K was wrong; Fig. 6 shows three films up to about 300 K | D-01 and D-02 re-read from Fig. 6 panels and reworked to Partially Supported; Q-13 in the extraction rewritten, Fig. 6 top-panel note added | 03_scrutiny/group_D.md, 00_extraction.md, 05_methods.md | D-01, D-02 | yes, on the merits (more data than first thought) |
| 5 | C-010 quote did not match the source text | quote changed to "are the grain boundaries and the Ti vacancies" | citations.json, 04_references/ref_21.md | none | no |
| 6 | Paraphrases inside quotation marks in the checklist and synthesis, and two misquotes in D-06 and F-04 | de-quoted or made verbatim: "agreement with 3D Mott VRH down to ∼ 15 K", "deviate from VRH behavior below ∼ 8 K", "without noticeable variation in the lattice structure" | 01_checklist_and_references.md, 03_scrutiny/group_D.md, group_F.md, 06_synthesis.md | D-06, F-04 | no |
| 7 | A-01 wording and E-07 basis (Fig. 6 given instead of Fig. 7) | wording fixed; basis changed to Fig. 7 | 03_scrutiny/group_A.md, group_E.md | A-01, E-07 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error, because no source was marked as an error; the four unverified sources are marked as such where they are used.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-006 (paper ref. [29], nitrogen dome): the statement in D-07 that ref. [29] could not be read, and the remark in F-02 that reactive sputtering of ZrNx has already been used to tune from superconductor to insulator (refs. [19], [29]); neither is used for a verdict stronger than Partially Supported or Minor.
- C-011 (Shklovskii-Efros): the standard Mott validity condition (T0 well above T, hop longer than the localization length) and the T0 proportional to 1/(N(EF) xi^3) relation used in D-03, D-04 and E-04 (as written in those blocks, recollection, flagged unverified). D-04 is Critical, but its main argument is internal: the paper's own T0 and the 15 % change in R in Fig. 5, which need no outside source.
- C-012 (WHH 1966): the remark in C-01 that the paper's WHH form is orbital-only and that the cited paper treats spin and spin-orbit effects (title only). The slope check itself uses the formula as given in C-001 (Draher).
- C-013 (Anders erratum): a note only.
No Critical or Contradicted verdict rests on any unverified source.
