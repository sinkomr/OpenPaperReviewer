# Verification log

Done in a fresh context: no. The run was done by a single agent with no sub-agent tool, so Phase 7 was carried out by the same agent, in the same session, that wrote Phases 0-6; the checks below were made by re-reading files and by scripts, and carry the weakness the method warns about.
Web access: yes

**Interruption.** The run was interrupted by a usage limit after the Group E scrutiny file (`03_scrutiny/group_E.md`) had been written. The coordinator then asked for the review to continue from where it stopped. On resumption the output folder was re-read (Phases 0-2 and Groups A-E done; Phases 4-7 and Groups F-H not started) and the review was finished from there. Earlier in the same session the context had also been summarized; the review was carried on from its files. Nothing already written was discarded because of either event; every Phase 3 file was re-checked in this phase for word limits, numbers, quotations and consistency.

## 1. Sources

All 25 entries in `citations.json` were checked for the record with `scripts/verify_citations.py`: 25 matches (first author, year, and title where one was given), with no correction or retraction notice reported by Crossref, and OpenAlex marks none as retracted. The table lists only sources whose result is error or could not open.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Yang, Han, Chang (2015), Sci. Rep. 5, 11504 | full text | error in the review's description, found in this phase | other | A draft of G-01 and H-04 called the fall of Tc(zero) from 89 to about 55 K at 502 mW cm-2 a heating-scale shift. The source ascribes it to fewer Cooper pairs and estimates a copper lead warms by only 0.06 K at 50 K. G-01 and H-04 were rewritten to say that; status set to corrected |
| C-001 | Cava et al. (1988) | metadata only | could not open | | stays unverified; A-02 stays Cannot Evaluate |
| C-003 | Markowitsch et al. (2004) | metadata only | could not open | | stays unverified; G-04 stays Cannot Evaluate |
| C-007 | Hu et al. (2014) | metadata only | could not open | | stays unverified; A-07 does not rest on it |
| C-025 | Arpaia et al. (2015) | metadata only | could not open | | stays unverified; background only |

Valid (record matches, quotation found in the text read, and the statement attached to it checked): C-002, C-004, C-005, C-006, C-008, C-009, C-010, C-012, C-013, C-014, C-015, C-016, C-017, C-018, C-019, C-020 (16 sources; the abstract-level ones are limited to what an abstract can settle). C-021 to C-024 have matching records and abstracts read, but the paper's use of them was not judged, so they are unverified (4 sources).

## 2. Numbers

Spot radius 5.9 mm = 0.59 cm. Photon energy E (eV) = 1239.84 / wavelength (nm). Absorbed fraction = 1 - exp(-t/delta) with delta = 75 nm.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-08, H-group preface, 05 Topic 2 | spot area 1.094 cm2 | 1.0936 cm2 | pi x 0.59^2 | yes |
| same | 833.0 mW cm-2 = 0.911 W; 417.6 = 0.457 W; 155.9 = 0.171 W | 0.9110, 0.4567, 0.1705 W | power density x 1.0936 cm2 | yes |
| C group, 05 Topic 2 | 3.10, 2.48, 2.33, 2.07, 1.77, 1.55, 1.378 eV | 3.100, 2.480, 2.331, 2.066, 1.771, 1.550, 1.378 | 1239.84 / 400, 500, 532, 600, 700, 800, 900 | yes |
| A-05 | 1.35 eV = 918 nm; 1.91 eV = 649 nm | 918.4 nm; 649.1 nm | 1239.84 / 1.35; 1239.84 / 1.91 | yes |
| E-02, F-04, 05 | 15 nm absorbs 18 %; 300 nm 98 %; ratio 5.4; top 75 nm 63 %; 1.8 % transmitted | 18.1 %; 98.2 %; 5.42; 63.2 %; 1.83 % | 1 - e^-0.2; 1 - e^-4; ratio; 1 - e^-1; e^-4 | yes |
| F-04 | one-fourth | 0.25 | 75 / 300 | yes |
| H-01, 05 Topic 7 | 2.3 mW per square micrometre = 2.3 x 10^5 W cm-2; ratio 2.8 x 10^5 | 2.3 x 10^5; 2.76 x 10^5 | 2.3 mW / 1 um2 x 10^8 um2 per cm2 = 2.3 x 10^8 mW cm-2; 2.3 x 10^5 / 0.833 | yes |
| B-04 | 0.017 A = 0.15 %; about 0.06 degrees in 2-theta at (005), 38.4 degrees | 0.145 %; 0.058 degrees; 2-theta 38.39 and 38.45 degrees | d(005) = c/5; 2 asin(1.5406 / 2d) for c = 11.714 and 11.697 | yes after correction: an earlier draft said 0.05 degrees and was changed to 0.06 in B-04, the synthesis and 05 Topic 1 |
| C-01, G-01, 05 Topic 5 | dark Tc(onset) spread 0.97 K; Tc(zero) spread about 4 K | 0.97 K; 3.96 K | 87.07 - 86.1; 85.3 - 81.34 | yes (readings of plots, about 0.3 K) |
| C-03 | Rn change 0.006 ohm (1 %), equal to about 0.3 K at 0.02 ohm per K | 0.006 ohm; 0.99 %; 0.30 K | 0.6145 - 0.6085; /0.6085; /0.02 | yes |
| E-01 | suppression 12.0 vs 5.8 K (155.9), 6.0 vs 2.6 K (241.8), 14.7 vs 6.2 K (417.6); ratio about 2 | 12.0, 5.8; 6.0, 2.6; 14.7, 6.2; ratios 2.07, 2.31, 2.37 | 86.1 - 74.1; 81.7 - 75.9; 86.1 - 80.1; 81.7 - 79.1; 86.1 - 71.4; 81.7 - 75.5 | yes |
| D-03, G-01 | recovery 7.5 K over a 16 % change in power | 7.5 K; 16.4 % | 81.6 - 74.1; (181.4 - 155.9) / 155.9 | yes |
| E-01, G-01 | 15 nm second dome 2.7, 3.6, 3.2 K above its points at 172.9, 417.6 and 155.9 | 2.7, 3.6, 3.2 | 79.1 - 76.4; 79.1 - 75.5; 79.1 - 75.9 | yes after correction: an earlier draft gave 3.2 K for the point at 172.9 |
| F-05 | 0 T Tc(zero) shift 9-13 K | 8.9 and 13.0 K | 84.2 - 75.3; 84.2 - 71.2 | yes |
| G-01, 05 Topic 3 | 300 nm Rn at 87.9 to 156 mW cm-2 gives offsets 2.5-14 K | 2.5-4.2 K at 87.9; 8.7-14.4 K at 138.9; 7.9-13.2 K at 155.9 | dRn / 0.02 and dRn / 0.012 K per ohm, with dRn = 0.051, 0.173, 0.158 ohm (Fig. 2f readings) | yes |
| G-01 | Rn +0.46 ohm at 241.8 with Tc 6 K down; +0.09 ohm at 417.6 with Tc 14.7 K down | 23-38 K and 4.5-7.5 K offsets | 0.46 / 0.02, / 0.012; 0.09 / 0.02, / 0.012 | yes, and they disagree with the Tc shifts as stated |
| G-01 | 15 nm Rn rise 1.7 ohm at 155.9 = about 10 K against Tc shift 5.8 K, ratio 1.7 | 1.7 ohm; 10.0 K; 1.72 | 39.2 - 37.5; / 0.17 ohm per K (slope read from Fig. 3b, a reading accurate to perhaps 20 %); / 5.8 | yes, within the reading error of the slope |
| 05 Topic 1 | residual intercepts about 13 % (300 nm) and 30 % (15 nm) | not recomputed | read from Fig. 1f | read from the plot only; stated as approximate |

## 3. Quotations

All 49 claim texts in `claims.json` (and the registry) were compared with the extracted paper text after removing whitespace, hyphens and case and mapping the two private-use symbols that the text extraction produces (the middle dot in "mW·cm-2" and the Greek letter in "λ=800 nm"). 40 matched outright. The other 9 (A-03, A-07, C-06, D-05, F-03, F-04, F-05, H-01, H-05) differ only by reference-number superscripts or page numbers that fall inside the sentence in the extracted text, which are not part of the sentence. The middle dot had been dropped from the texts of D-01, D-02 and D-03 and was restored. All 49 are within 60 words. Locations were checked against the page and figure numbers of the PDF. All 21 supporting quotations in `citations.json` were compared with the saved abstract or full text after normalizing dashes, case and spaces; two (C-021, C-023) had been given with changed punctuation and were replaced by exact fragments. All quotations are within 40 words.

## 4. Consistency

The verdict, severity, confidence and tier of each of the 49 claims were compared by script across its scrutiny block, `claims.json` and the Appendix A table of `06_synthesis.md`: no differences. The per-group verdict counts at the end of each scrutiny file match the blocks. Totals: 10 Supported, 14 Partially Supported, 18 Unsupported, 0 Contradicted, 7 Cannot Evaluate. The two rules of the rubric that the validator checks were also confirmed by hand: both headline claims rated Partially Supported (G-01, G-02) carry Major, and the three headline claims rated Unsupported (H-04, H-07, H-08) carry Critical; claims with a blocked-by entry (D-07, H-08, H-09) are not Supported. The Critical findings rest on locations in the paper and on C-011 and C-020, which are confirmed (C-011 corrected); none rests on an unverified source.

Claim-block length: every claim block was counted against the limit (350 words, 600 for headline claims); nine blocks were over at first (A-05, C-01, D-05, E-02, F-02, F-04, F-05, G-01, H-01) and were shortened without changing any verdict.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| H-04 (Critical) | Heating cannot raise Tc, so it cannot produce Dome I or the recovery in Dome II as power rises; the paper says dissipation is rapid and Fig. S5 checks the thermometry. | Yes. G-01 and H-04: the 15 nm film's Rn at 90 K, far above any superconducting effect, follows the same maximum and dip, so a non-monotonic offset or other non-monotonic normal-state change is present; the 300 nm Rn does not follow a uniform offset above 173 mW cm-2, which the review states, so heating is called neither shown nor excluded. Fig. S5 as described (ramp rates) tests lag and not an offset (C-02). The verdict is on the paper's assertion that artefacts are excluded, which has no evidence and which the paper itself qualifies on the next page (H-06). | none (Unsupported, not Contradicted, as written) |
| H-07 (Critical) | The abstract says "attributed to", a hypothesis stated with the hedges of the Discussion. | Yes, in the block: the hedges are noted and the verdict is on the abstract's wording; no factor is measured. | none |
| H-08 (Critical, blocked by H-04) | "Nonequilibrium" is used loosely for a light-driven steady state, as in much of the literature. | Yes: a steady-state shift from heating is an equilibrium effect; the review asks for a time-resolved probe or a thermal control. | none |
| G-01 (Major) | Dome II appears in three Tc definitions and in two films, and Dome I peaks at the same power (27.7 mW cm-2) in both films. | Yes. The review accepts the second maximum; for the first, it now notes that both films peak at the last point before 87.9 mW cm-2, which does not resolve a maximum, and that the rise equals the 0.97 K spread of the dark values. | answered with evidence (sentence added to G-01) |
| G-02 (Major) | "Phase diagram" is a common name for Tc against a control parameter in photoexcitation papers. | Yes: the review's objection is that Fig. 5 has no data points, no phases, and a curve that departs from the data. | none |
| C-02 (Major) | Fig. S5 may contain more than ramp-rate curves, such as a dark control. | Yes: the verdict follows from the design the text describes (ramp rates), which cannot detect a steady offset whatever the figure shows; the block says what would change it. | none |
| A-05 (Major) | The sentence says "can energetically induce", an energetic possibility and not a claim that it happens. | Yes: an energy match is necessary and not sufficient, a formation energy is not an optical level, and the quoted range is red to near-infrared. | none |
| E-02 (Major) | An interface or substrate effect should weigh more in the thinner film, which is suppressed less, so the similarity favours an intrinsic origin. | No, in the earlier draft. | answered with evidence (sentence added to E-02: it argues against a purely interfacial cause but not against heating or against a substrate effect common to both films); the verdict stays Partially Supported |
| F-05 (Major) | Heat from the top 75 nm conducts into the rest of the film, so the whole thickness shifts at 0 T while the top region still differs from the bulk at 9 T. | Yes: that is a thermal reading, which the review notes ("as by a temperature offset"); no dark 9 T curve is shown, and a second feature at 0 T would be expected for layers 9 K apart. | none |
| H-01, H-02 (Major) | Both are hedged hypotheses ("likely", "presumably") and not claims of fact. | Yes: the verdicts are on the support offered, not on the hedge; the rubric's Unsupported means not shown, not false. | none |
| H-09 (Major, blocked) | "Insights" is a soft claim. | Yes: the paper says the interplay "remains unclear" (H-06). | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A draft described Yang et al.'s 89 to about 55 K shift as a heating-scale shift | Rewritten: the source ascribes it to fewer Cooper pairs and estimates negligible lead heating; a statement that the shift is of the size reported "for heating" was removed from H-04 | `03_scrutiny/group_G.md`, `group_H.md`, `citations.json` | G-01, H-04 | no |
| 2 | 2-theta shift for the 0.017 A difference given as 0.05 degrees | 0.06 degrees (0.058) | `group_B.md`, `05_methods.md`, `06_synthesis.md`, `claims.json` | B-04 | no |
| 3 | 15 nm second dome "3.2 K above the point at 172.9" | 2.7 K above 172.9, 3.6 K above 417.6, 3.2 K above the minimum at 155.9 | `group_E.md`, `group_G.md` | E-01, G-01 | no |
| 4 | Quotations for C-021 and C-023 not verbatim | exact fragments | `citations.json` | none | no |
| 5 | Verbatim texts of D-01 to D-03 lacked the middle dot of the units | restored | `02_claims_registry.md`, `group_D.md`, `claims.json` | D-01, D-02, D-03 | no |
| 6 | The F-05 literature note said both refs. 22 and 23 "describe" single-photon pairs | Ref. 22 proposes the mechanism; ref. 23 is an experiment whose abstract states no result | `group_F.md` | F-05 | no |
| 7 | G-02 cited C-001 and C-002 for the doping diagram | replaced by the paper's own refs. 3-5 | `group_G.md` | G-02 | no |
| 8 | Claim blocks over the word limit | shortened | nine scrutiny blocks | see section 4 | no |
| 9 | Defence-pass answers missing for E-02 and G-01 | sentences added | `group_E.md`, `group_G.md` | E-02, G-01 | no |

Final sweep: after the corrections, a search of every phase file for the removed statements (heating-scale shift, shift "reported for heating", the 3.2 K and 0.05 degree figures) found no remaining use, and `citations.json` carries C-011 as corrected with the change in its note.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-001 (A-02, and the oxygen-dependence sentence in H-01), C-003 (G-04 and the photodoping sentence in A-06), C-007 (A-07, in part), C-021 to C-024 (cited by the paper; not used in any verdict), C-025 (background only). The 70-80 nm penetration depth (F-04) and the formation energies (A-04) could not be checked against their sources, which is stated in those claims and in Appendix C of the synthesis.
