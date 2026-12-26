# Verification log

Done in a fresh context: no (no sub-agent tool was available in this run; the whole method, including this phase, ran in one agent, so the check was made by re-reading the phase files and re-running scripts, not by an agent that had not seen the reasoning)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | Erratum to Yamauchi et al., PRL 116, 159901 | none (HTML stub returned) | could not open | none | G-01 keeps its statement that the 24 K value belongs to ref 11, marked unverified against the erratum; verification line set to partial |

Valid: C-001 to C-012 (12 sources; C-001, C-002, C-003, C-005 in full text; the others as abstracts).

Records re-checked with `scripts/verify_citations.py` on `citations.json`: 11 matched and C-013 matched once its reference text carried the word "Erratum"; C-003 returned HTTP 429 on the re-run, but its record had matched in the Phase 1 run and its full text was read. Where the script says "title not found in the reference text", the Crossref titles carry MathML; the titles were compared by hand. Four statements in the review rest on abstracts only and are worded accordingly: A-04 (C-009 lists the fluids studied; the full text was not opened), A-03 (C-008), D-01 and D-02 (C-004), G-01 (C-006).

No source was found to be an error in the review itself. Errors found in the paper's own citations (ref 9 for 24 K, ref 16 record, ref 44 for Daphne 7373, ref 22 values and technique) are findings, recorded in claims A-04, F-04, G-01, G-02, G-03.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01 | volume drop 5.1% from 0.3 to 1.5 GPa | -5.07% | (495.16 - 521.58)/521.58 | yes |
| B-01 | 4.2%/GPa versus 2.2%/GPa | 4.22 and 2.23 | 5.07/1.2; 8.92/4.0 | yes |
| B-01 | V error about 1.2 and 0.8 Å3 at 0.3 and 10 GPa | 1.22 and 0.81 | V times sqrt of the sum of squared relative errors of a, b, c | yes |
| A-03 | neutron V 468.3 and 447.8 Å3 at 5.5 and 7.7 GPa | 468.3 and 447.8 | 8.564 x 10.537 x 5.190; 8.4609 x 10.2587 x 5.1595 | yes |
| A-03 | equivalent x-ray pressures 3.9 and 6.2 GPa | 3.9 and 6.2 | linear interpolation of Table S1 volumes | yes |
| A-03 | axis equivalents b 4.5 and 8.2, c 2.4 and 3.6 | 4.5, 8.2, 2.4, 3.6 | interpolation per axis | yes |
| E-04 | 6.5 ± 1 and 9.0 ± 0.8 | same | (5.5 + 7.5)/2 = 6.5, half-spacing 1.0; (8.2 + 9.8)/2 = 9.0, half-spacing 0.8 | yes |
| E-06 | slopes 9.4 x 10^-6 and 1.2 x 10^-5 mΩ cm K^-2 | 9.4 x 10^-6 and 1.19 x 10^-5 | (0.436 - 0.421)/1600; (0.382 - 0.363)/1600 | yes |
| E-06 | change of 3.5% and 5% | 3.6% and 5.2% | 0.015/0.421; 0.019/0.363 | yes |
| E-02 | decrease of about 3% at 7.5 GPa | 3.1% | (2.27 - 2.20)/2.27, values read from Fig. 4b | yes (reading from plot) |
| E-03 | drop of about 58% at 8.2 GPa | 57.6% | (1.58 - 0.67)/1.58, values read from Fig. 4b | yes (reading from plot) |
| D-06 | local moment about 1.2 µB at 7.1 GPa | 1.2 | 0.30 x 4 µB | yes |
| F-01 | interpolated onset about 13 K at 7.7 GPa | 13.4 K | 10 + 12 x (0.2/0.7) | yes |

## 3. Quotations

All 35 claim texts were compared with `paper.txt` after removing spaces and combining marks. 30 matched exactly. Five differ only in markers or layout: A-04, F-03, F-04 (superscript reference numbers dropped), F-02 (the quoted sentence spans a page break) and E-06 (superscript and symbol rendering). Locations were checked against the PDF pages. Quotations from sources (citations.json) were compared with the texts opened; the Caron quote is shortened from the publisher's markup.

## 4. Consistency

A script compared verdict, severity and confidence for all 35 claims between the scrutiny blocks, `claims.json` and the Appendix A table of the synthesis; no differences remain after the correction in section 6. Group summaries and the totals line in the synthesis (7 Supported, 19 Partially Supported, 7 Unsupported, 1 Contradicted, 1 Cannot Evaluate) agree with `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| F-01 (Major) | Tc(P) interpolates between 10 K at 7.5 GPa and 22 K at 8.2 GPa, so the 10 K neutron pattern at 7.7 GPa is below the onset; same-batch crystals; pressure given to better than 0.3 GPa; moments show most of the sample is ordered | partly: the review had said the pattern was not below Tc | answered with evidence: the interpolation (about 13 K) was added to F-01 and to the synthesis, with the caveats (transfer across samples and scales, onset is not zero-resistance Tc); verdict unchanged |
| E-02 (Major) | The onset arrow marks the start of the transition, which is cut off by the lowest temperature reached; the DAC data of ref 9 also lack zero resistance | yes, in E-02 (the review notes this, and that ref 9 used field and current dependence) | none |
| E-03 (Major) | A 58% fall that continues at the lowest T is a superconducting transition | yes: the verdict is Partially Supported, "probably superconducting" | none |
| E-04 (Major) | The text says the midpoints are "bounds", not uncertainties | yes: the review says they are brackets and adds pressure error and E-02 dependence | none |
| A-03 (Major) | The 0.3 GPa claim is for the neutron Pb scale only | yes: the review separates the Pb scale from cross-probe comparison and gives the alternative that the offset is strain or poor lattice constants | none |
| C-01 (was Major) | (1/2 1/2 1) is the fingerprint of stripe order, its position does not depend on moment direction, and R(mag) is 9-11% at 5.5 and 7.7 GPa | no: the review rated the single reflection as Major | verdict changed to Supported on the merits (see section 6) |
| C-02 (Major) | The moments are equal within error at 2, 5.5, 7.7 GPa and the text itself calls for a finer mesh | yes: Partially Supported for the abruptness and the unsourced ambient point | none |
| D-02, D-05, D-06 (Major) | The Discussion says covalency affects IAD and calls the picture "the most natural interpretation ... rather than a direct measurement" | yes: the verdicts are Partially Supported because the title and abstract are stronger than the Discussion; alternatives are named with sources | none |
| F-03 (Major) | The claim is that the framework "can reconcile" the data, not that it excludes alternatives | partly: "without the need to invoke" is the unsupported part | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | In the first draft, F-01 said the 7.7 GPa neutron pattern (10 K) "does not show order below Tc of any measured sample" | Reworded: the interpolated onset is about 13 K at 7.7 GPa, so the pattern may lie just below an onset, only under stated assumptions | 03_scrutiny/group_F.md, 06_synthesis.md | F-01 | no |
| 2 | C-01 was rated Partially Supported / Major because the structure rests on one reflection | The persistence claim is carried by the fingerprint peak, whose position does not depend on the model; the model dependence belongs to C-02 | 03_scrutiny/group_C.md, claims.json, 06_synthesis.md | C-01 | yes: Partially Supported / Major to Supported / none (on the merits, after the defence pass) |
| 3 | The A-04 claim text carried the marker "[44]" that is not in the paper's sentence | Removed from the claim text | 02_claims_registry.md, claims.json, 03_scrutiny/group_A.md | A-04 | no |
| 4 | The synthesis header said "6 in full text, 6 as abstracts" | Corrected to 4 and 8 | 06_synthesis.md | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error, and no remaining statement that the review's own sources are wrong.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 (erratum to Yamauchi et al.), on which the statement in G-01 that 24 K is ref 11's value depends in part; the full text of the authors' ref 23 (A-01 is Cannot Evaluate for this reason) and of the Klotz paper (A-04 rests on its abstract's list of fluids).
