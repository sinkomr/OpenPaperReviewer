# Verification log

Done in a fresh context: yes (a separate agent that had the skill files, the paper and the review's files, not the reasoning that produced them)
Web access: yes (Crossref, OpenAlex and arXiv were reachable; the publisher hosts for AIP, Wiley/Hindawi, Elsevier and APS were blocked, so no full text of those sources could be opened)

## 1. Sources

`citations.json` holds all 17 outside sources. Listed here are those whose result is error or could not open. No source was found to be misattributed, unsupported by what the review says of it, or nonexistent: the first-pass record check was repeated on all 17 entries with `scripts/verify_citations.py` (17 matches), and the quotations in the confirmed entries were found in the texts read.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Anders 2010 (ref 23) | metadata | could not open | | stays unverified; A-10 rests on the paper's own evidence; the 2024 corrigendum record was confirmed in Crossref, its content not read |
| C-008 | Helfand and Werthamer II (ref 27) | metadata | could not open | | stays unverified; no statement rests on it |
| C-009 | Bardeen, Cooper, Schrieffer (ref 24) | abstract | could not open in full | | stays unverified; the abstract does not mention a critical-field curve; B-06 and B-07 rest on the paper's own equations |
| C-010 | Gorter and Casimir (ref 25) | metadata | could not open | | stays unverified; no statement rests on it |
| C-012 | Clogston 1962 | abstract | could not open in full | | stays unverified; the abstract supports a paramagnetic limit but not the number 1.84 Tc; marked as unverified judgement in B-06 and B-09, and not the sole basis of a verdict |
| C-013 | Mayadas and Shatzkes 1970 | metadata | could not open | | stays unverified; A-09 (Minor) marks the scaling as unverified judgement |
| C-014 | Lee and Ramakrishnan 1985 | metadata | could not open | | stays unverified; C-02 marks the weak-localisation and interaction statements as unverified judgement; its verdict also rests on the paper's own Figs. 5 and 7 and on C-011 |
| C-015 | Liang and Dai 2023 (refs 19, 20) | abstract | could not open in full | | stays unverified; E-06 stays Cannot Evaluate |
| C-016 | Patsalas and Logothetidis 2001 (ref 21) | abstract | could not open in full | | stays unverified; E-06 stays Cannot Evaluate |
| C-017 | Pilloud et al. 2003 (refs 1, 22) | metadata | could not open | | stays unverified; E-06 stays Cannot Evaluate |

Valid (confirmed): C-001, C-002, C-003, C-004, C-005, C-007, C-011 (7 sources). C-004 and C-005 were unverified in the draft; their publisher abstracts were read in this phase (see section 6, corrections 5 and 6). C-007 was confirmed at abstract level.

Checks on the statements attached to the sources that were opened:
- C-001 (Draher et al.): the 10 % higher Tc with IBAS and the statement that 100 eV and 0.5 A "do no sufficiently promote any predominant orientation outside of TiN (111)" were found in the arXiv text; the E-04 and E-05 findings stand.
- C-002 (Polakovic et al.): the abstract sentence on the higher Tc was found. Its introduction says that ion bombardment "leads to development of texture" (citing earlier work) and its XRD shows textured films, with no conventional-sputtering comparison; E-05 (Unsupported, Minor) stands and its text was sharpened to say so.
- C-003 (Chen et al.): the maximum onset Tc of 10 K "consistent with that of the bulk ZrNx", the (00l) orientation on MgO, the interstitial N seen by STEM and the absence of any deposition-temperature result were confirmed in the preprint text.
- C-011 (Beloborodov et al.): the sentence on strong Josephson coupling and the passages on stretched-exponential conductivity in granular films were found.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-10, synthesis I-1 | xi = 7.2, 6.1, 5.5, 5.0 nm for 6.4, 8.8, 10.9, 13.0 T | 7.17, 6.12, 5.49, 5.03 nm | xi = [Phi0 / (2 pi mu0 Hc2)]^(1/2), Phi0 = 2.0678e-15 Wb | yes |
| B-06, B-09 | Eq. 1 through the plotted points gives 8.3 to 8.8 T | 8.27 and 8.77 T | H(0) = 50 kOe / (1 - (2.0/Tc)^2) with Tc = 3.18 and 3.05 K | yes |
| B-06 | "BCS" curve matches (1-t^2)/(1+t^2), Tc about 3.2 K, 130 kOe | 130 kOe at 0.2 K, 107 at 1.0, 83 at 1.5, 57 at 2.0 K against the curve's 129, 108, 84, 54 read from Fig. 4b | t = T/3.2 K | yes within the 2 to 3 kOe stated (the 2.0 K value differs by 3) |
| B-06, B-09 | Pauli limit 5.6 T for Tc = 3.05 K | 5.61 T | 1.84 x 3.05 | yes (the 1.84 factor is the unverified judgement of C-012) |
| B-09 | free-exponent curve extrapolated 1.1 K beyond the data | 1.6 K | lowest plotted point 2.0 K, curve ends at 0.4 K | no: corrected to 1.6 K |
| B-05 | 50 % crossings 2.69 +- 0.03 K (0.25 T) and 1.85 +- 0.03 K (5 T) | 2.72 K and 1.85 K; at 3.0 K the 0.25 T curve is at 0.79 and at 2.0 K the 5 T curve is at 0.66 | pixel read of the 600 dpi panel, axes calibrated on the tick marks | yes (the 0.25 T crossing differs by 0.03 K); the offset to the plotted points is 0.15 to 0.3 K as stated |
| A-08 | correlation -0.94, slope -0.010 nm per Ohm/sq | -0.944, -0.0102 | least squares on the nine values given | yes |
| A-09 | factor 1.6 in width, factor 25 in R_s | 33.8/20.8 = 1.63; 1300/52.8 = 24.6 | | yes |
| A-04, synthesis I-5 | 52.8 Ohm/sq about 1000 microOhm cm; 740 about 15 mOhm cm; 15 about 300 microOhm cm | 1056, 14800, 300 microOhm cm | R_s x 200 nm | yes |
| A-07 | 0.1 degree shift is about 0.3 % in d | 0.29 % for 0.05 degree at theta = 16.9 degrees (the 0.1 degree shift of 2theta is a 0.05 degree shift of theta) | delta d / d = cot(theta) delta theta | yes |
| C-02 | slope 0.48 K^(1/4), T0 about 0.05 K | 0.48^4 = 0.053 K; slope 0.14 / 0.29 = 0.48 | ln R from 6.345 to 6.485 over T^(-1/4) from 0.38 to 0.67 (re-read from Fig. 5) | yes |
| C-02 | localisation length 75 nm (T0 = 0.05 K) and 600 nm (1e-4 K) | 75 nm and 590 nm | xi^3 = 18 / (k_B T0 N), N = 1e22 per eV per cm^3 (assumed) | yes |
| C-02 | (T0/T)^(1/4) between 0.05 and 0.6 | 0.033 to 0.60 | (6e-5/50)^(1/4) and (0.65/5)^(1/4) | approximately: the lower end is 0.03 to 0.05 depending on the window; the conclusion (never order one) is unchanged |
| C-04 | exponent about 2.5 from the end points | 2.4 | log10(0.65/6e-5) / log10(740/15) = 4.03 / 1.69 | yes |
| D-01 | T0 in Fig. 8 spans a factor of about 7 | 7.3 (0.017 to 0.125 K) | read from the log axis with the decade width measured on the ticks | yes |
| C-04, C-02 | R_s from 15 to 740 Ohm/sq in Fig. 7 | 15 and 750 Ohm/sq | log axis calibrated on the 10^2 tick and the minor ticks at 20, 200 and 300 | yes |

## 3. Quotations

All 42 claim texts were matched mechanically against `paper.txt` by `scripts/build_claims.py --paper` (42 exact, none missing). Every quoted string of 20 characters or more in the other review files was then screened against the paper text, with hyphenation, dashes and symbols normalised, and the misses were read by hand. Findings:
- Four locations were wrong. The sentence behind C-05, "the monotonic scaling ... confirms disorder-driven localization", is on p6, not p5; the Conclusion sentences behind E-02 and E-03 ("These findings position ...", "without chemical substitution or post-growth processing") are on p6; D-02's Conclusion reference is p6. Corrected in the registry (and in the extraction and the P-13 item).
- Three quotations in the synthesis were not verbatim ("not well described by the standard BCS model nor the dirty type-II WHH model", twice, and "well described by 3D Mott VRH"), and two paraphrases were inside quotation marks ("highest Tc with (111) phase" and "no change in long range order" in 05_methods.md). Replaced by the verbatim wording or taken out of quotation marks.
- A garbled phrase in 00_extraction.md ("the text calls the highest "1500"-free") was replaced by "the highest label reads 1300"; the paper does not mention 1500.
- Quotations from the sources (C-001, C-002, C-003, C-011) were found in the texts of the sources as read, apart from line-break hyphenation.
- Figure-caption and symbol quotations (the Fig. 2 caption, "~25 nm", "~1e-5 to ~1e-1 K") differ from the printed text only in symbol rendering or in the form of numbers; they are paraphrases marked as readings in 00_extraction.md and are not used as claim texts.

Figure readings re-done in this phase from the paper PDF at 300 to 600 dpi: Fig. 1 (3 sccm curve flat at about 1.38), Fig. 2 (peak positions and (200) intensity trend), Fig. 4a and 4b (crossings, plotted points, curve ends and the curve values quoted in B-06), Fig. 5 (ln R window and slope), Fig. 7 (axis calibration, R_s range, five circles with T0 up to about 0.65 K) and Fig. 8 (16 points, T0 range, counts per power density). All agreed with the readings in the review within the stated uncertainties, except the corrected value in section 2.

## 4. Consistency

Compared the verdict, severity, confidence and tier of all 42 claims between the scrutiny blocks, `claims.json` (built by `scripts/build_claims.py --write` from the registry and the blocks) and the synthesis table (Appendix A, read by a script): no differences after the corrections below. The headline table (section 9 of the synthesis) was compared by hand with the same values. Group summary counts were recomputed from the blocks and corrected where a verdict changed. `build_claims.py` reports 0 problems.

Counts after Phase 7: 9 Supported, 19 Partially Supported, 10 Unsupported, 3 Contradicted, 1 Cannot Evaluate; severities 12 Major, 21 Minor, 9 none, 0 Critical; 13 headline claims.

## 5. Defence pass

Each Critical or Major finding was reviewed with the strongest reply the authors could give from the paper, and severity re-rated on the rubric's tests alone. The headline rule (a headline claim judged Partially Supported is Major, one judged Unsupported or Contradicted is Critical) was applied as written.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-06 (draft Critical) | The text states R^2 of 0.968, 0.983 and 0.999 for the parabolic, WHH and free-exponent forms, and the "BCS" curve visibly overshoots the point at 2.0 K; so the forms are distinguished, with the free-exponent form the best description | Partly: the review said no narrower form stands, although its own B-08 block affirms the lowest residual of the free-exponent form | verdict lowered (Unsupported to Partially Supported) and severity lowered (Critical to Major) | Sec. III p4 ("The parabolic form (Eq. 1) is the poorest description (R2 = 0.968) ... The WHH model performs better (R2 = 0.983) ... the free-exponent form gives the closest description of the data (R2 = 0.999)") and Fig. 4b. The narrower form that stands is that the free-exponent form describes the 2.0 to 3.05 K points better than the WHH and parabolic forms; the abstract's wider claim of failure of the WHH and BCS models is not shown, because the data stop at T/Tc of 0.65 and the text itself calls WHH "consistent with dirty-limit orbital pair breaking". |
| D-02 (draft Critical) | Fig. 8 shows no dependence of Tc on T0 over the films that are superconducting, which is what "decoupling" says within the sampled range | Partly: the draft's summary named D-01 as the narrower observation, which by the rubric's rule 4 makes the claim Major, not Critical | verdict lowered (Unsupported to Partially Supported) and severity lowered (Critical to Major) | Sec. III p5 and Fig. 8: "No clear dependence of Tc on T0 is observe" among 16 films, T0 about 0.017 to 0.125 K. The narrower form that stands is that observation; that T0 measures localisation, that the sampled range covers where localisation changes, and that Tc is the pairing energy scale are not shown (the review's D-02 block), so the physical conclusion of decoupling remains unestablished. |
| B-05 (Major) | The midpoint may be taken against a different normal-state resistance or a different cooldown, and the offset (0.15 to 0.3 K) is small compared with the 1.2 K range of the data | No in the paper; yes in the review (alternatives listed) | none; evidence added: at 5 T the plotted point (2.0 K) lies at about 0.66 of R(4.5 K) on the Fig. 4a curve and at 0.25 T the point (about 3.0 K) at about 0.79, so no single fraction of the resistance reproduces the points; the Hc2 values shift by about 1 to 2 T at fixed temperature (slope about 5.7 T per K), which bears on Hc2(0) and xi | Fig. 4 caption ("extracted from the midpoint of the resistive transition at each field") against Fig. 4a; the conclusions survive in a changed form, so Major and not Critical |
| B-08 (Major, headline) | "We treat Eq. 3 only empirically as it carries an additional free parameter relative to Eq. 2" (p4): the extra parameter is disclosed | Yes (B-08 quotes it) | none; the objection about the parameter count is answered by that sentence, the remaining gap is the missing uncertainty on n and the narrow window, and the headline rule makes a Partially Supported headline claim Major | Sec. III p4, as quoted |
| B-09 (Major, headline) | p4 says none of the fits is anchored near T = 0 and that the extrapolations "differ substantially"; the Fig. 4 caption says this illustrates "the model-dependence of the zero-temperature extrapolation" | Yes (B-09 quotes it) | none; the abstract and conclusion state 6.4 T without that range, so the conclusions go on to ignore the stated limitation | Sec. III p4; Fig. 4 caption |
| B-10 (Major, headline) | p4 gives 5.5 and 5.0 nm as alternatives | Yes | none; the abstract gives only 7 nm | Sec. III p4 |
| C-02 (Major, headline) | Fig. 5 shows ln R linear in T^(-1/4) over the window and the paper states "the most extended linear regime" only as a comparison | Yes (C-02 and C-03 are separate) | none | Sec. III p4; the claim in the abstract is of a mechanism ("well described by 3D Mott variable-range hopping"), which Fig. 5 and Fig. 7 do not establish |
| C-05 (Major, headline) | The T0 trend over four decades of T0 is an observation | Yes (C-04 is Supported) | none | Conclusion, p6; the word "confirms" needs the independent tests the review lists |
| D-01 (Major, headline) | "No clear dependence" is a cautious wording | Yes | none; the stated "nearly two orders of magnitude" is 0.9 decade in Fig. 8 (re-read) | Sec. III p5; Fig. 8 |
| D-03 (Major, headline) | The paper presents the column picture as an explanation ("indicating that ...", "consistent with") | Yes | none | Sec. III p5; the paper offers no local measurement |
| E-02 (Major, headline) | The tunability is shown (Fig. 1) and the title and abstract speak of a "platform" | Yes (E-01 is Supported) | none | Conclusion p6 and Abstract 10; no non-IBAS reference film and no composition are shown |
| A-04 (Major, not headline) | The sentence is a stated choice of ordering variable, and the SEM trend of Fig. 3d shows that R_s orders the microstructure | Yes (the block's strongest reading grants it) | none; re-rated on the rubric's test: the finding narrows the "disorder-driven" conclusions (C-05, E-02, the title), so it is Major and not Minor | Sec. III p2; Fig. 3d |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-06 was rated Unsupported and Critical on the ground that no narrower form stands, although the block's own text and B-08 affirm that the free-exponent form fits best | Partially Supported, Major; the narrower form is stated | 03_scrutiny/group_B.md, 06_synthesis.md (3.1 and 3.2, section 9, Appendix A), claims.json | B-06 | yes (Unsupported to Partially Supported; Critical to Major) |
| 2 | D-02 was rated Critical although its own summary named a narrower observation (D-01) that stands | Partially Supported, Major; the narrower form is stated | 03_scrutiny/group_D.md, 06_synthesis.md, claims.json | D-02 | yes (Unsupported to Partially Supported; Critical to Major) |
| 3 | The synthesis had a Critical section; with 1 and 2 none remains | Section 3.1 now says none after Phase 7 and carries a pointer; I-1 and I-2 sit under Major | 06_synthesis.md | | no |
| 4 | B-05 said the two panels "are said to show the same film", which the paper does not say | Reworded to "presented as the same data"; the criterion check of section 5 added | 03_scrutiny/group_B.md | B-05 | no |
| 5 | C-004 (ref 8) was listed as not opened and B-11 as Cannot Evaluate; its publisher abstract (read through the Crossref record) reports a ZrN coherence length of 7 nm, Tc up to 7.32 K and a critical field of 6.40 T | B-11 raised to Supported (Medium confidence, abstract level); C-004 confirmed at abstract level; the equal critical field of 6.40 T and the different Tc are recorded in B-09, in ref_8.md and in the synthesis | 03_scrutiny/group_B.md, 04_references/ref_8.md, 06_synthesis.md, citations.json, claims.json | B-11, B-09 (text only), B-10 (text only) | yes for B-11 (Cannot Evaluate to Supported; Minor to none; Low to Medium) |
| 6 | C-005 (ref 28) was listed as not opened; its publisher abstract reports a lower Tc and a metallic-to-dielectric change at lower deposition temperature (MBE ZrN on GaN) | E-07 raised to Partially Supported (Minor, Medium): ref 28 supports the direction, ref 29 does not address it | 03_scrutiny/group_E.md, 04_references/ref_28.md, ref_29.md, 06_synthesis.md, citations.json, claims.json | E-07 | yes (Cannot Evaluate to Partially Supported; confidence Low to Medium) |
| 7 | E-06 text said refs 19 to 22 were not opened | The abstracts of refs 19 and 21 were read; they concern structure, mechanics and TiN and do not address Tc or insulating transport in ZrNx; E-06 stays Cannot Evaluate (Low) | 03_scrutiny/group_E.md, citations.json | E-06 | no |
| 8 | B-09 gave the extrapolation of the free-exponent curve as 1.1 K beyond the data | 1.6 K below the lowest plotted point (2.0 K) | 03_scrutiny/group_B.md | B-09 | no |
| 9 | E-05 said neither source reports texture promotion; ref 18 states in its introduction, from earlier work, that ion bombardment leads to texture | The block says so; the verdict (Unsupported, Minor) stands because neither source demonstrates an enhancement | 03_scrutiny/group_E.md, 04_references/ref_18.md, 06_synthesis.md | E-05 | no |
| 10 | Four locations given as "Conclusion, p5" are on p6 (C-05, D-02, E-02, E-03) | Corrected to p6 | 02_claims_registry.md, 00_extraction.md, 01_checklist_and_references.md | C-05, D-02, E-02, E-03 | no |
| 11 | Quotations that were not verbatim (three in the synthesis, two paraphrases in quotation marks) and a garbled phrase in the extraction | Replaced or unquoted (section 3) | 06_synthesis.md, 05_methods.md, 00_extraction.md | none | no |
| 12 | Basis lines that put a citation id inside a parenthesis or a clause were read by the build script as paper locations | Rewritten to plain "C-0xx" entries | 03_scrutiny/group_A.md, group_B.md, group_E.md | A-10, B-06, B-11, E-05, E-06, E-07 | no |
| 13 | One summary exceeded the 40-word limit | Shortened | 03_scrutiny/group_D.md | D-02 | no |
| 14 | Appendix B, section 6 and Appendix C of the synthesis, the group summaries and the reference files carried draft statuses | Updated to the final statuses and counts | 06_synthesis.md, 03_scrutiny/*.md, 04_references/ref_8.md, ref_24.md, ref_26.md, ref_28.md, ref_29.md | | no |

Final sweep: after corrections, a search of every phase file for statements that web-search summaries or unopened sources support a finding, for "could not be opened" and for "record only" found no remaining use of a source whose entry is outdated, and no source is marked as an error. The sources that stay unverified are listed in section 1.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them:
- C-012 Clogston (abstract only): the Pauli limit of 1.84 Tc, 5.6 T, in B-06 and B-09. Marked as unverified judgement and not the sole basis of any verdict.
- C-013 Mayadas and Shatzkes (record only): the statement in A-09 (Minor) that boundary scattering at fixed transparency scales as the boundary density.
- C-014 Lee and Ramakrishnan (record only): the statements on weak localisation and interaction corrections in C-02 (Major); the verdict also rests on the paper's Figs. 5 and 7 and on C-011 (confirmed).
- C-006 Anders (record only) and its corrigendum (content not read): A-10 (Minor) rests on the paper's own evidence.
- C-015, C-016, C-017 (abstract or record only): E-06 stays Cannot Evaluate.
- C-008, C-009, C-010 (record or abstract only): no statement of the review rests on them.

No Contradicted verdict and no Critical severity rests on an unverified source: the three Contradicted claims (A-01, A-02, B-05) rest on locations in the paper, and no Critical severity remains. Confirmed at abstract level only (Medium confidence): B-11 and E-07.
