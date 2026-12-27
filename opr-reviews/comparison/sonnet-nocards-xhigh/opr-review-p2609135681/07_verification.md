# Verification log

Date written: 2026-12-15.

Done in a fresh context: no (single agent, no sub-agent tool). The same agent that wrote phases 0 to 6 did this phase, in the same context, so it may see what it expects; the defence pass in section 5 was written to counter that, and the numbers were recomputed by running code, not by recall.
Web access: yes

## 1. Sources

Sources whose result is "could not open" (full text or abstract not reached) or error. `citations.json` holds all 18 sources.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | ref. 29, Chen et al., Sci. Bull. (2023), Tc dome against nitrogen concentration in ZrNx | metadata | could not open | publisher host blocked, no open copy found | A-07 and D-07 literature statements marked unverified; no verdict rests on it |
| C-012 | ref. 26, Werthamer, Helfand, Hohenberg, Phys. Rev. 147, 295 (1966) | metadata | could not open | paywalled | C-03, C-04, C-06: the statement that Eq. 2 is the alpha = 0 limit of the full WHH form is taken from Wang et al. (C-008, full text), not from this record; marked unverified |
| C-016 | ref. 27, Helfand and Werthamer, Phys. Rev. 147, 288 (1966) | metadata | could not open | paywalled | as C-012 |
| C-013 | ref. 23, Anders, Thin Solid Films (2010) (record shows an erratum) | metadata | could not open | publisher host blocked | B-08 stays Low confidence; the corrigendum was not read |
| C-014 | refs. 1 and 22, Pilloud et al., Surf. Coat. Technol. (2003) | metadata | could not open | publisher host blocked | A-09 stays Low confidence |
| C-017 | ref. 24, Bardeen, Cooper, Schrieffer, Phys. Rev. 108, 1175 (1957) | metadata | could not open | paywalled | C-02 (the "BCS" label for Eq. 1) rests on the standard literature and on Eq. 1 as printed; marked unverified |
| C-018 | ref. 25, Gorter and Casimir, Physica 1, 306 (1934) | metadata | could not open | paywalled | as C-017 |

Reached at abstract level only (the full text was not read; the access field says abstract): C-003 (ref. 19), C-004 (ref. 8), C-005 (ref. 28), C-011 (ref. 30, Mei et al.), C-015 (ref. 21). Each is confirmed for what its abstract says; statements about how the full texts derive their numbers are not made.

Valid (record matches and the specific statement checked against the source): C-001, C-002, C-007, C-008, C-009, C-010 (full text), and C-003, C-004, C-005, C-011, C-015 (abstract) (11 sources). The record check of `citations.json` with `verify_citations.py` returned 18 matches, 0 mismatches (output kept in the work folder). One mismatch at the first run (C-009, year 2006 for the arXiv record against 2007 for the journal) was a form-of-reference issue and was corrected (section 6, item 1). Record matches say nothing about whether a source supports its statement; that was judged by reading, for the 11 sources above.

## 2. Numbers

Every figure the review derived was recomputed by `work/2609.13568v1/calc.py` (run with `python3 -I`, standard library plus numpy and scipy). Values read from plots are approximate; the table gives the stated value, the recomputed one, and the calculation.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01, 06 | R□ span 52.8 to 1300 Ω/sq: factor 24.6, 1.39 decades; Fig. 7 axis 14 to 770 Ω/sq: 1.74 decades; union 1.97 decades | 24.62; 1.391; 1.740; 1.968 | log10 of the ratios | yes |
| A-05 | Powers 110, 145, 150, 200, 220 W on a 3 in target give 2.41, 3.18, 3.29, 4.39, 4.82 W cm-2 | 2.412, 3.180, 3.289, 4.386, 4.824 | P / (π (3 in × 2.54 / 2)²), area 45.60 cm² | yes |
| Methods topic 7 | ion power area 714 cm² | 714.3 cm² | 0.5 A × 100 V = 50 W; 50 W / 0.070 W cm-2 | yes |
| C-10 | ξ(0) = 7.17, 5.49, 5.03 nm for 6.4, 10.9, 13.0 T | 7.171, 5.495, 5.031 nm | ξ = [Φ0/(2π μ0Hc2)]^(1/2) | yes (paper: 7, 5.5, 5.0) |
| C-06, C-07 | Pauli field 1.86 Tc = 5.7 T for Tc = 3.05 K | 5.673 T | 1.86 × 3.05 | yes |
| C-07 | Hc2(2.0 K) = 4.9 T from n = 3.47, Hc2(0) = 6.4 T, Tc = 3.05 K | 4.920 T | 6.4 (1 − (2/3.05)^3.47) | yes (plotted about 5.0 T) |
| C-07, C-09 | maximum of the free-exponent Hc2 is 6.4 T; 5.37 T at 1.8 K; 6.27 T at 1 K; 9.8 T exceeds it at all T | 5.373, 6.266 T | same formula | yes |
| C-04 | near-Tc slope 7.3 T/K (free-exponent fit), 7.1 T/K read from Fig. 4(b) | 7.281; 7.143 T/K | n Hc2(0)/Tc; (13 − 3) kOe over 0.1 K | yes |
| C-04 | WHH slope-anchored Hc2(0) = 15.4 T, 7.2 T at 2.0 K; 10.9 T curve has slope 5.2 T/K; the 13.0 T parabola 8.5 T/K | 15.39 T; 7.167 T; 5.157; 8.525 T/K | Hc2(0) = 0.693 Tc |dHc2/dT| and a numerical solution of Eq. 2 (digamma form; h(t→0) = 0.2807 against 4(0.693)/π² = 0.2809) | yes |
| C-04 | Hc2(2.0 K) of the 10.9 T WHH curve is 5.1 T | 5.080 T | numerical WHH solution | yes |
| C-04 | Maki parameter about 3.8 | 3.84 | √2 × 15.4 T / 5.67 T | yes (illustrative only) |
| C-10 | ξ(0) about 3.9 nm from the near-Tc slope | 3.85 (fit slope); 3.89 nm (read slope) | ξ² = Φ0/(2π Tc |dHc2/dT|) | yes |
| C-12 | t of the lowest Hc2 point 0.66 | 0.656 | 2.0 / 3.05 | yes |
| C-13 | κ of order 50 | 54 to 68 | λ 378 to 473 nm (Saritas, full text) over ξ = 7 nm | yes |
| D-04 | Fig. 5 slope 0.475 gives T0 = 0.051 K | 0.0507 K | 0.4746^4 | yes (Fig. 7: 0.06 to 0.07 K for similar films) |
| D-04 | Fig. 5 abscissa 0.375 to 0.67 corresponds to 50.6 K to 5.0 K | 50.57 K; 4.96 K | T = x^-4 | yes |
| D-04 | T^-1/4 of 0.508 at 15 K | 0.508 | 15^-0.25 | yes |
| D-04 | ln R changes by 0.14, R by 15 percent | 0.150 | exp(0.14) − 1 | yes |
| D-04 | Mott's condition needs T0/T > 50.6 | 50.57 | (8/3)^4 | yes |
| D-04 | R_M/a between 0.01 and 0.23 (0.07 to 0.12 for T0 = 0.05 K) | 0.0124 to 0.2252; 0.0667 to 0.1186 | (3/8)(T0/T)^(1/4) over T0 6×10-5 to 0.65 K, T 5 to 50 K | yes |
| D-04 | T0 needed at 5 K is about 250 K, 400 times the largest T0; about 760 K at 15 K | 252.8 K, ratio 389; 758.5 K | 50.57 × T | yes |
| D-04 (defence) | for T0 = 0.65 K the condition holds only below 0.013 K; for 0.125 K below 0.0025 K | 0.01285 K; 0.00247 K | T0 / 50.57 | yes |
| D-04 | hopping energy 4 to 8 percent of k_BT (Fig. 5 film) | 4.4 to 7.9 percent | (1/4)(T0/T)^(1/4) with T0 = 0.05 K, T 5 to 50 K | yes |
| D-10 | localisation lengths 27, 57, 600 nm at T0 = 0.65, 0.07, 6×10-5 K for N(EF) = 10^47 J-1 m-3; 6, 12, 130 nm at 10^49 | 27.2, 57.1, 601; 5.9, 12.3, 130 nm | a = (18/(k_B T0 N))^(1/3) | yes |
| D-10 | a exceeds 200 nm for T0 below 1.6×10-3 K | 1.63×10-3 K | same formula, a = 200 nm | yes (about 9 of 25 films by reading Fig. 7) |
| D-10 (defence) | N(EF) of 10^47 is the right order for a metal | 1.9×10^47 J-1 m-3 | 3n/(2E_F), n = 10^29 m-3, E_F = 5 eV (assumed inputs, order of magnitude only) | yes; the verdict does not rest on this |
| E-01, E-02 | Spearman −0.08 (p = 0.75), 17 points; +0.25 (p = 0.46), 11 squares | −0.085, 0.748; 0.248, 0.462 | scipy.stats.spearmanr on values read from Fig. 8 | yes |
| E-01 | T0 range of Fig. 8 spans 1.87 decades; Tc 2.1 to 3.8 K | 1.866 | log10 of the T0 ratio | yes |
| B-06, B-07 | Fig. 3(d): slope −0.0102 nm per Ω/sq, R² about 0.89 (0.79 without 1300 Ω/sq) | −0.01025, 0.890; −0.00953, 0.793 | least squares on nine values read from the figure | yes |
| B-02, B-04 | (111) shift 33.75° to 33.60° is 0.43 percent in d | 0.433 percent | Bragg's law, Cu Kα 1.5406 Å | yes |
| B-02 | Si (311) at 56.1° for Cu Kα | 56.12° | Bragg's law, a = 5.431 Å | yes |
| B-02 | ZrN (111), (200), (220) at 33.9°, 39.4°, 56.9° for a = 4.575 Å | 33.91°, 39.36°, 56.88° | Bragg's law | yes (consistent with the dashed lines) |
| F-01 | 14 and 52.8 Ω/sq × 200 nm = 280 and 1056 μΩ cm | 280.0; 1056.0 | R□ × t | yes |
| F-01 | Saritas films 87 to 113 μΩ cm; ratio 2.5 to 12; epitaxial 12.0 μΩ cm gives more than 20 | 87.4 to 113.5; 2.47 and 12.08; 23.3 | R□ × thickness from Saritas Table I (four films) | yes |
| A-07, Methods | N2 fraction 3.5 to 17 percent | 3.5 to 16.7 percent | flow / (30 + flow) | yes |

The Mott condition and the formula for T0 were taken from Lu et al. (full text, C-007) and checked against the standard form; the Pauli field 1.86 Tc is the free-electron value quoted in Wang et al. (C-008). No value in the review was stated from memory without a calculation behind it.

## 3. Quotations

- Claim texts: all 51 claim texts of `02_claims_registry.md` (and so of `claims.json`) were compared with the text extracted from the PDF by script. 48 matched directly after normalising hyphens, ligatures and spaces; three (A-09, B-03, D-03) run across a column break and matched piece by piece. All are 60 words or fewer (longest 39).
- Quotations in the phase files: a script extracted every double-quoted string of three words or more in files 00 to 06 (270 quotations, split at ellipses) and searched the paper text and the texts of the sources opened. In a first run, 14 quoted pieces in files 03, 04 and 06 were inexact (a bracketed "enhance[s]", "delta" for the Greek letter, "about" for the paper's "∼", paraphrases placed inside quotation marks, "no measurable change in crystallinity" for the abstract's "no measurable change in long range crystallinity or order"), and a second run over files 00 to 02 found two more in file 01; all 16 were replaced by the exact words or by a paraphrase without quotation marks (section 6, item 2). After that, 23 pieces remain unmatched, each read by hand and none a misquotation: 7 are unit or exponent notation (the PDF text prints "cm−2" and "10−5", the review files print "cm^-2" and "10^-5"; six of them are in the open-questions list of file 00 and one in group D), 1 is the comment line of the arXiv listing (not in the PDF), 7 are quotation marks around my own labels or bold-text artifacts of the search (for example a quoted label "Could not access"), 6 are passages that run across a column break in the PDF text (the three claim texts above, repeated in files 02, group A, group D and ref. 19), and 2 are abstract quotations whose special characters are escaped in the stored abstracts file (refs. 19 and 21; each also verified by `check_cit_quotes.py`).
- Citation quotations (40 words or fewer): all 12 quotations in `citations.json` were found verbatim in the source texts or abstracts stored in the work folder.
- Locations: page and figure locations were re-checked against the page renders for the claims whose location a reader would use (Fig. 2 to 8, Table I, the text on pp. 4 to 5).

## 4. Consistency

Verdict, severity and confidence (and the tier and the blocked-by list) of each of the 51 claims were compared by script across three places: its block in `03_scrutiny/group_*.md`, `claims.json`, and the table in Appendix A of `06_synthesis.md`. Differences: none. The prose of the synthesis (sections 3, 4 and 9) was read against the same table; no mismatch found. Counts in the group summaries agree with `claims.json` (A 2/3/1/3/0, B 3/5/1/0/0, C 6/5/2/0/0, D 3/3/4/2/0, E 0/1/4/0/0, F 0/1/2/0/0 for Supported, Partially Supported, Unsupported, Contradicted, Cannot Evaluate). Headline claims are marked the same way in the registry, in `claims.json` and in the synthesis (13 claims: the 12 abstract and conclusion claims and the title claim D-08). Every headline claim that is Unsupported or Contradicted is Critical, and every Partially Supported headline claim is Major, as the method requires. Contradicted verdicts and Critical severities rest on the paper's own figures, tables and text, and on sources opened in full text (C-007, C-009, C-002), never on an unverified source.

## 5. Defence pass

For each Critical or Major finding, the strongest reply the authors could make from the paper itself.

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| D-04 (Critical, Contradicted) | The 1/4 exponent was chosen because it gave the straightest line, which is the standard way to identify VRH; T0 is small because the films are only weakly localised; Mott's condition applies to the temperature at which hopping dominates, which is below the 15 K window, where the data are obscured by saturation or superconductivity. | Yes. The sentence is a statement of mechanism ("identify 3D Mott VRH as the dominant conduction mechanism"), and the condition is part of Mott's derivation, not an optional check. For the largest T0 (0.65 K) the condition would only hold below 0.013 K, where the paper reports saturation or superconductivity, so no temperature range supports it; the 15 percent change of R over the window is what a weakly temperature-dependent resistance gives for many forms. The narrower reading, "the T^-1/4 form is the best of three empirical forms for one film", is kept as D-03 (Partially Supported). The T0 values are not a units slip (T0 = 0.0507 K reproduced from the Fig. 5 slope against 0.06 to 0.07 K in Fig. 7). | none (Contradicted and High confidence retained) |
| D-12 (Critical) | The conclusion is stated within the VRH framework and refers to the trend in Fig. 7, which is shown. | Yes: the trend is Supported (D-09). "Confirms" and "governing mechanism" need independent evidence; a fit parameter and the resistance of the same film are not independent. Blocked by D-04. | none (Unsupported; not Contradicted, because the trend is real) |
| E-02 (Critical) | Fig. 8 is about superconducting films, and the nitrogen suppression of Tc (Fig. 1) is a different variable from T0; within Fig. 8, Tc is flat against T0 over two decades. | Yes. The abstract states the claim for Tc in general, and R□, T0 and Tc all move with nitrogen flow; Fig. 8 is a selected subset (Tc of 2.1 to 3.8 K, T0 of 1.7×10-3 to 0.125 K) of Fig. 7's range; the null is untested statistically (17 points; rank correlation −0.08). Left as Unsupported, not Contradicted, because Fig. 8 itself is consistent with the narrow reading (E-01). | none |
| E-04 (Critical) | The ratio of ξ to column width is a simple physical argument for why Tc depends on the column interior and T0 on the boundaries. | Yes: that is E-03, and the review notes that the ratio is one number for one film, is not shown to vary, is the ordinary situation of polycrystalline films (ref. 18 has a similar ratio, with Tc up to 14.5 K) and that the paper's own next sentence makes Tc a property of the whole array. | none |
| A-08 (Major) | "Insulating transport" in the abstract is the rising R on cooling, and the tuning is plain from Figs. 1, 6 and 7. | Yes: Partially Supported; the range of R□ and Tc is accepted, the divergence criterion, repeats and film table are missing. | none |
| B-02 (Major) | The abstract is shorthand for the "little change in crystallinity" of the text; the shift of 0.15° is small. | Yes: even so, the text reports a shift and a (200) change, there are no widths or lattice parameters, and the paper's own statements differ in strength. | none |
| C-06 (Major) | The abstract names the models that fit worse, and the full WHH model has parameters the 2.0 to 3.05 K data cannot constrain. | Yes: that is a reason not to say the full model fails; the verdict is Partially Supported, not Unsupported. | none |
| C-07 (Major) | The paper states in the text that 6.4 T is a model-dependent extrapolation and shows the other two values. | Yes: that is why this is Partially Supported, not Unsupported (an earlier plan had Unsupported; see section 6, item 4). The abstract does not carry the caveat, and the 6.4 T exceeds the Pauli field. | none |
| C-10 (Major) | ξ = 7 nm is stated with its method, and agrees with ref. 8. | Yes: the near-Tc slope gives 3.9 nm; ref. 8's abstract does not say how its 7 nm was obtained; the film is not identified. | none |
| C-12 (Major) | The text says "indicating", not "proving", that superconductivity develops within columns. | Yes: the ratio is correct (3 to 8), but the inference is not discriminating (Partially Supported). | none |
| D-03 (Major) | The T^-1/4 plot is visibly straighter than the other two for the film shown. | Yes: accepted (Partially Supported); the difference is about 0.01 in ln R of a 0.14 range, with one film and no residuals. | none |
| D-08 (Major) | The statement is an interpretation, introduced as such ("emerges as"). | Yes: Partially Supported; what is shown is that R□ and R(T) change, not that disorder rather than composition or phase is the cause. | none |
| D-10 (Major) | The sentence is conditional ("within the Mott VRH framework"), and the formula T0 ∝ 1/(a³ N(EF)) is correct. | Yes. The conditional is true, and the verdict rests on the second half and on the framework not applying (the condition R_M/a > 1 does not depend on N(EF)). The lengths from an assumed N(EF) (10^47, the free-electron order of magnitude) are illustrative and the verdict does not depend on them. | none (Unsupported, blocked by D-04, High) |
| E-01 (Major) | The claim is limited to the 17 plotted films ("samples spanning nearly two orders of magnitude in T0"). | Yes: Partially Supported; the sentence is true of those films and the selection is the finding. | none |
| E-03 (Major) | A plausible physical picture, consistent with ξ ≪ column width. | Yes: untested (no Tc against width) and in tension with the paper's next sentence; Unsupported, blocked by D-04. | none |
| F-01 (Major) | Tunability of R□ and Tc is shown over a wide range, which is what "platform" means. | Yes: Partially Supported; the localised regime, the composition control and the decoupling are the parts that are not shown, and the films are far from the best reported ZrN. | none |

No reply was found that the review did not already answer. No verdict was lowered in this phase.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The first record check of `citations.json` reported C-009 with year 2007 against the arXiv record of 2006 | The reference text now gives the arXiv year and the journal year ("arXiv:cond-mat/0603522 (2006); published as Rev. Mod. Phys. 79, 469 (2007)"); the record check then matched | `cit_defs.py` (work), `citations.json`, `06_synthesis.md` (Appendix B) | D-03, D-04, D-12, E-02 to E-04 (basis C-009) | no |
| 2 | Sixteen quotations in the phase files were inexact (a bracketed "enhance[s]", "delta" for δ, "about" for the paper's "∼", paraphrases placed in quotation marks, "no measurable change in crystallinity" for the abstract's "no measurable change in long range crystallinity or order") | Each was replaced by the exact words, or by a paraphrase without quotation marks | `01_checklist_and_references.md`, `03_scrutiny/group_A.md`, `group_B.md`, `group_D.md`, `group_E.md`, `04_references/ref_18.md`, `06_synthesis.md` | A-01, A-02, B-02, D-05, D-11, E-02, A-08, C-06, C-07, C-09 (wording only) | no |
| 3 | The synthesis had not said that the paper itself restricts the hopping regime to 15 to 50 K and says that hopping is "obscured by resistance saturation or the onset of superconductivity" below 15 K | Added to the D-04 paragraph with the figure for 15 K (about 760 K) | `06_synthesis.md`, `calc.py` | D-04 | no |
| 4 | Verdict revisions on the merits during Phase 3, logged here as the method requires: C-07 changed from Unsupported to Partially Supported (the 6.4 T is what the stated fit returns, and the paper states its model dependence; what is wrong is the unanchored extrapolation and the missing caveat in the abstract; under the method's rule a headline claim whose narrower form stands is Major); D-07 from Partially Supported to Supported (it is a reading of three R(T) curves, supported by the opened abstract of ref. 28); C-04 from Supported to Partially Supported (orbital WHH anchored to the near-Tc slope overshoots the 2 K field by about 40 percent); B-09 from Partially Supported to Supported (the (111) dominance is as stated) | The scrutiny blocks, `claims.json` and the synthesis carry the final values | `03_scrutiny/*`, `claims.json`, `06_synthesis.md` | C-07, D-07, C-04, B-09 | yes, as listed (before this phase, on the merits; none was changed to satisfy the validator) |
| 5 | A journal DOI proposed for Wang et al. (Nature Physics 2021) in an early search did not match the record | Not used; the arXiv version only is cited (C-008) | `citations.json` | none | no |
| 6 | The resistivity range of the Saritas films was first stated as 111 to 113 μΩ cm (two of four films) | Corrected to 87 to 113 μΩ cm, ratio 2.5 to 12 | `group_F.md`, `05_methods.md`, `06_synthesis.md` | F-01 | no (severity and verdict unchanged) |
| 7 | A wording in `05_methods.md` (Topic 7) drew an inference about how the text was prepared | Replaced by a neutral statement of the unresolved inconsistencies | `05_methods.md` | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error, no use of the discarded Wang et al. journal DOI, and no source cited in a claim block that is not in `citations.json` (every C-0nn id in the phase files appears in the table).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (ref. 29: the A-07 caveat that a non-monotonic Tc at lower nitrogen flow cannot be excluded, and the D-07 literature context); C-012 and C-016 (refs. 26 and 27: the WHH form used in C-03, C-04 and C-06; the content was taken from Wang et al., C-008); C-013 (ref. 23: B-08); C-014 (refs. 1 and 22: A-09); C-017 and C-018 (refs. 24 and 25: C-02). No Contradicted verdict and no Critical severity rests on any of them. Five further sources were read at abstract level only (C-003, C-004, C-005, C-011, C-015), and the statements about them are limited to what the abstracts say. The review's other findings rest on the paper's own figures, tables and text, read from the PDF and its figure images; figure readings are approximate.
