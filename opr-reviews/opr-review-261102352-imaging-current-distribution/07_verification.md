# Verification log

Done in a fresh context: no. This session had no tool for starting sub-agents, so one agent ran every phase, Phase 7 included (SKILL.md allows this). The checks below were done by re-opening each source and recomputing each number with scripts, not from memory of the earlier phases.
Web access: yes
Run: not resumed (the output folder did not exist at the start).

## 1. Sources

All eight sources cited in the review were re-opened in full text (arXiv versions) and each quotation in `citations.json`, plus the further quotations used in the claim blocks and reference files, was string-matched against the downloaded text (all found). Records were checked with `scripts/verify_citations.py` (Phase 1) and Crossref; `verify_citations.py` was run again on `citations.json`: 8 matches after C-004's identifier was changed from the arXiv preprint (2012) to the journal DOI (2013), which removed a year mismatch (correction 7).

No source had result error or could not open.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources).

Sources mentioned but not relied on: refs. 28 (Irwin 1995, publisher page refused access) and 6 (MDPI host blocked) were not opened. Neither is cited in `citations.json`, and no statement in the review rests on them. Refs. 31–35 are named only as the paper's own citations.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03 | 5, 12–13, 44 %Rn | 5, 12, 44 % | R = Rs(Ibias/ITES − 1), Rs = 180 µΩ; ITES 0.40, 0.28, 0.22 mA at 1.4, 2.0, 5.0 mA; ÷ 8.9 mΩ | yes |
| D-04 | 10–12, 39–42, 70–71 %Rn | 11, 40, 71 % | ITES 0.38, 0.195, 0.19 mA at 1.9, 3.0, 5.0 mA; ÷ 6.4 mΩ | yes |
| B-01 | 28–36 %Rn after switching; ≈54 %Rn at 7 mA; normal-branch ITES ≈0.14 mA | 28.3–35.9 %; 54.6 %; 0.139 mA | 180×(3.75/0.25−1)/8900; 180×(3.75/0.20−1)/8900; 180×(7/0.25−1)/8900; 7×180/9080 | yes |
| F-05 table | 72, 87, 189, 104, 98, 165 pW | 72, 87, 189, 104, 98, 165 pW | P = ITES²·Rs(Ibias/ITES − 1) | yes (two entries corrected in this phase, see §6) |
| A-02 | ≈12 µT at the field-coil centre | 1.20×10⁻⁵ T | µ0 I/(2r), I = 86 µA, r = 4.5 µm (mean of 3.0 and 6.0 µm), single turn assumed | yes (assumption stated) |
| C-01 | |j| ratio 1 : 0.33 : 0.25 : 0.21 vs ITES 1 : 0.36 : 0.25 : 0.20 | 240/80/60/50; 1.1/0.40/0.28/0.22 | colour-bar maxima and ITES ratios | yes (coarse) |
| D-03 | Tb/Tc 0.79 and 0.87 | 0.790, 0.873 | 62/78.5; 86/98.5 | yes |
| F-05 | bath 13 % and 21 % below Tc | 12.7 %, 21.0 % | 1 − 0.873; 1 − 0.790 | yes |
| ref_25, Topic 3 | superconducting-branch slope ≈1 | 1.02 | (0.8−0.2)/(Ibias at 0.8 − Ibias at 0.2) from pixel positions in Fig. 1b at 300 dpi | yes |

ITES values were read from Figs. 1b and 3b at 300 dpi by locating the blue curve's pixels (reading uncertainty about ±0.01 mA).

## 3. Quotations

All 51 claim texts in `claims.json` were compared with the paper by normalized string matching against both `pdftotext` layouts. 47 matched directly. The other 4 (C-04, E-11, F-03, F-05 before correction) differ only where the PDF text layer inserts a page number, footnote or line break inside the sentence; each was checked by eye against the page and is verbatim. F-04 and F-05 initially carried an explanatory note inside the `text` field; the note was removed so that `text` holds only the quotation (the note remains in the registry). Quotations from the paper inside claim blocks (Fig. S7 caption labels, "Figs. and show the residuals", "2 mm thick superconducting sample/film", the S2 sentence on adjacent screening) were checked against the text.

## 4. Consistency

Verdict, severity and confidence for all 51 claims were generated into `claims.json` directly from the scrutiny blocks and compared with Appendix A of the synthesis: no differences. Headline claims judged Partially Supported (F-05, F-07) carry severity Major, as the rubric requires.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| F-05 (Major) | "In a TES, 'current' and bias are inseparable: the bias current sets both current density and Joule heating, and electrothermal feedback holds the device in its transition. 'Current-induced' is shorthand for 'induced by the applied bias'." | Partly. The review agrees the bias causes the changes and states that narrower reading as what is established. The objection is to the specific statements that "the applied current" suppresses superconductivity "at fixed bath temperatures", which a reader will take as excluding temperature. The paper's own hysteresis explanation shows it treats self-heating as real. | none; verdict kept |
| F-07 (Major) | "The abstract says 'highlighting the importance', not 'demonstrating an effect on performance'; the conclusion is hedged ('may')." | Yes: the review credits importance for device physics and the hedged conclusion section. The abstract nonetheless names "operation, and design", for which no link is shown. | none; verdict kept, confidence Medium |
| B-01 (Minor) | "'Normal branch' is common TES usage for the upper, resistive branch." | Yes: the strongest reading accepts the switching values and notes the usage; kept Minor because the paper's own Rn makes the label wrong. | none |
| D-03 (Minor) | "'Device area' was meant loosely; the comparison is about the surprising effect of lower Tb." | Yes: the strongest reading keeps the observation and the Tb point. | none |
| F-01 (Minor) | "'Largely' and 'aspects of' hedge the claim; refs. 15–16 are one-dimensional." | Yes: the strongest reading is exactly this narrower claim. | none |
| A-09 (Minor) | "The background is visibly small in the raw images." | Yes: the raw images do not show a zero-current reference, and a uniform or gradient background is not visible against the signal. | none |
| E-05 (Minor) | "'Relatively uniformly' compares with lower bias points." | Partly: the review accepts "spreads" and quotes the paper's next sentence; Fig. 4l still shows banded, not uniform, current. | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-05 table: square 13 %Rn row gave R = 1.16 mΩ and P ≈ 93 pW, using ITES = 0.284 mA while listing 0.28 mA; 5 %Rn and meander 68 %Rn powers off by 1 pW and R rounded | Recomputed with listed ITES: 1.11 mΩ, 87 pW; 72 pW; 4.6 mΩ, 165 pW | 03_scrutiny/group_F.md | F-05 | no |
| 2 | C-01: ITES ratio given as 1 : 0.37 : 0.26 : 0.20 | 1 : 0.36 : 0.25 : 0.20 | 03_scrutiny/group_C.md | C-01 | no |
| 3 | Citation-verification line first written as "partial" in the synthesis header and run.json | Every source relied on is confirmed with full text, so "all" | 06_synthesis.md, run.json | none | no |
| 4 | A-06 described Fig. S9 at 95.6 mK as DR "confined to the lead regions" | "confined to the leads and the bilayer next to them" | 03_scrutiny/group_A.md | A-06 | no |
| 5 | B-02 attributed device type to "the supplement of C-005" | Rewritten to cite C-006's membrane-isolated AlMn devices only | 03_scrutiny/group_B.md | B-02 | no |
| 7 | C-004 identifier was the arXiv preprint, whose year (2012) did not match the cited journal year (2013) | Identifier set to doi:10.1063/1.4804286; note records that the arXiv text was read | citations.json, 06_synthesis.md | F-02 | no |
| 6 | Early in Phase 3 an eye reading of Fig. 1b suggested a superconducting-branch slope of about 0.89, which would have conflicted with the ITES = Ibias calibration of ref. 25 | Pixel measurement gave 1.02; the point was dropped and never entered a claim block | none (not written) | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked as an error).

No tier, verdict or severity was changed to satisfy the validator.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Two of the paper's references (6, 28) could not be opened; the review does not rely on them.
