# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Vidal-Dasilva et al. 2010 | abstract | error | unsupported | The abstract reports measured Mg constants, not that they differ from tabulated ones. C-02 and E-05 reworded; verdicts unchanged; status corrected |

Valid: C-001 (Henke tables in periodictable 2.1.0, used again here), C-002, C-003, C-004, C-006 (abstracts and titles re-read from Crossref) (5 sources).

Records: the record lookup gave 10 matches and no mismatch; C-001 has no DOI or arXiv identifier. C-007 to C-011 stay unverified (record only); no Critical or Major finding and no Contradicted verdict rests on them. The paper's other reference records, listed in Phase 1, were not looked up again.

## 2. Numbers

Recomputed with new scripts from the PDF vector paths (Figs. 2b, 3, 5) and the .nff tables.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01, I-1 | Fig. 5a ratios 0.017, 0.025, 0.036, 0.046, 0.060 (H33-H41) | 0.0169, 0.0252, 0.0364, 0.0465, 0.0603 | blue on its own axis zero over red, linear baseline removed, peak height | yes |
| E-01, I-1 | 1.3-1.6 times the Fig. 5b points | 1.33-1.56 (peak-centred 1.33-1.54) | ratios over 0.0123, 0.0191, 0.0263, 0.0331, 0.0388 | yes |
| E-01 | area ratios all >= 1.17 below 49 eV | >= 1.17 for 34.7-46.8 eV; 0.87 possible at 32.3 eV | peak-centred windows, half-width 0.2-1.2 eV, with and without baseline | range narrowed |
| E-01, C-01 | Fig. 3 control within about 5% | 0.91-0.99 (30-49 eV), baseline removed | same method on Fig. 3a | changed to 10% |
| C-02 | 41.2 nm, RMSE 0.026; +/-0.9 | 41.20, 0.0263; 0.95 | fit of 14 points, density 3.44 | yes |
| C-02 | 49.7 nm + 0.059, RMSE 0.021 | 49.73, 0.0594, 0.0206; at 50 nm c = 0.061, 0.0206 | T(E,d) + c | yes |
| C-02, C-03 | ratio 1.84, 0.92, 1.13; point-wise 33-45 nm | 1.85, 0.92, 1.13; 33.1-44.7 | data over curve; d from each point | yes |
| C-02 | clipping would give about 35 nm | 35.3 | fit of T/0.84; 0.84 = erf(250/(sqrt2 x 144 um))^2 | yes |
| A-04 | strongest peak at 31.47 eV | heights 2.10, 2.43, 2.26 x 10^5 at 29.21, 31.46, 33.93 eV; H41 label at 49.23 fixes 31.46 as H27 | vector path | yes |
| A-04 | area ranking agrees with height | window dependent; H29 first in none tried | valley-to-valley and fixed windows | wording changed |
| E-05 | further 37-70 nm, 5-9 times | 36-71 nm over 32-61 eV; 4.5-9 times 8 nm | ln(T_8nm/T_exp)/mu of Mg(OH)2 | changed |
| I-3, F-01, E-07 | Mg 5-12 times from every model | 3.4-11 times below (5-11 for the ideal and 8 nm models below the edge) | plotted curves over plotted points | no, corrected |
| A-03 | Al 300 nm: 0.63 at 72 eV, 0.004 at 74 eV | 0.629, 0.0040 | tables | yes |
| D-04, D-05, E-03, E-04 | 5.0, 7.6 nm; 0.061, 0.662, 0.277; 0.269, 0.234, 0.204; 13-24% | same | Eq. S13, S14, S15 | yes |

C-05 addition: fits without the points below 36 or 39 eV give 42.0 and 42.1 nm; 27-38 eV alone gives 37.6 nm.

## 3. Quotations

The 28 claim texts were matched mechanically: 26 exact. D-04 (a line-break hyphen) and D-06 (split by a figure) were checked by hand and are verbatim. The five abstract quotations used for C-002 to C-006 match the Crossref abstracts; the new C-005 quotation is from the same abstract.

## 4. Consistency

No disagreement between blocks, synthesis table and claims.json before the changes. claims.json was rebuilt from the registry and blocks. In the synthesis, Section 2 cited C-01 (the Si3N4 claim) for both films, and Appendix C counted six abstract-level sources where there are five.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 | d_eff is an effective fit parameter; its error is said to be residual-based and to exclude systematics; p. 4 names experimental uncertainty | partly | kept Major; one-parameter offset and window fits added | none answers the structured residuals; the conclusion repeats the value |
| C-03 | p. 4 claims only the overall energy dependence | yes (narrower form stated) | kept Major; confidence High to Medium, as "well reproduced" is a judgement | — |
| E-01 | Ratios use integrated CCD counts with a window the plot cannot show; normalization is listed as a possible factor | yes (windows, baseline, Fig. 3 control) | kept Major | p. 5 concerns the gap to the model, not the two panels |
| E-02 | The value only illustrates a gap that remains at 0.06-0.07 | no | severity lowered, Major to Minor | Conclusion, "the calculated transmittance remained substantially higher than the experimental values": true with either value (0.20 at least); the measurement problem itself stays Major under E-01 |
| F-01 | The paper claims applicability and feasibility, not accuracy | partly | kept Major; confidence High to Medium; reply added | the conclusion's feasibility wording does not address E-01 |
| F-02 | The layered model is offered as a sensitivity analysis of the surface chemistry, and that procedure is shown | partly (the block already stated this narrower form) | verdict Unsupported to Partially Supported; confidence High to Medium; kept Major | p. 5, "should be regarded as a sensitivity analysis"; this narrower form is shown, but validation is not |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Mg gap given as 5-12 times | 3-11 times below the models | group_E, group_F, synthesis | E-07, F-01 | no |
| 2 | Added thickness 37-70 nm, 5-9 times | 36-71 nm, 4.5-9 times 8 nm | group_E | E-05 | no |
| 3 | Window statement covered 32 eV; Fig. 3 control "within 5%" | 34.7-46.8 eV; within 10% | group_C, group_E, synthesis | C-01, E-01 | no |
| 4 | A-04 area ranking stated as agreeing | window dependence stated | group_A | A-04 | no |
| 5 | C-005 cited for a difference it does not report | reworded | group_C, group_E, citations, synthesis | C-02, E-05 | no |
| 6 | Window and offset fits not reported | added | group_C, synthesis | C-02, C-05 | no |
| 7 | Confidence too high for judgements | High to Medium | group_C, group_F, synthesis | C-03, F-01, F-02 | no |
| 8 | E-02 rated Major | Minor | group_E, synthesis | E-02 | severity |
| 9 | F-02 judged Unsupported although a narrower form holds | Partially Supported | group_F, synthesis | F-02 | yes |
| 10 | Wrong claim id and source count in synthesis | fixed | synthesis | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the unsupported statement.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (Henke article; the tables themselves were checked as C-001), C-008 (MgO optics, cited by the paper), C-009 (thin-film constants, cited by the paper), C-010 (attenuation lengths behind D-04), C-011 (existence of an erratum to [23]).
