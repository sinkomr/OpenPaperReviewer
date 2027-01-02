# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had the result error or could not open; `citations.json` holds all eleven.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001 to C-011 (11 sources). Records: `verify_citations.py` matched C-001 to C-010; C-011 differed only in year (preprint 2008), and the entry now gives the preprint and its year. Titles were compared by hand with the records. Quotations were searched in the saved copies of C-004, C-005, C-006, C-008 and C-011, read in context for C-001, C-002, C-003 and C-007 (two-column layout or symbols defeat the match), and taken from the abstract for C-009 (fetched again in this phase) and C-010. The C-002 phase diagram was viewed. C-010 is confirmed only for the statement that it is a paper on an exchange potential. Reference-list entries that the review does not use for any statement (paper refs. 1-5, 13, 15, 17, 18, 20-24) have no citation entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02 | true WHH leaves at most 0.025 T residual | 0.48 T against 0.63 T measured at 1.95 K | WHH with Tc 3.81 K and slope 0.28 T/K: h*(0.515) = 0.439; 0.439 x 0.28 x 3.81 = 0.48. The old fit had moved Tc to 3.59 K, below the measured onset, and raised the slope to 0.41 T/K | no |
| B-04 | quoted values 25-50% low; 0.693 relation gives 1.0, 0.5, 0.2 T | quoted values follow from slopes next to Tc | 0.75/(0.693 x 3.81) = 0.284; 0.42/(0.693 x 2.87) = 0.211; 0.096/(0.693 x 1.94) = 0.071 T/K, each matching the points next to Tc | no |
| B-02 curvature | not stated | 0.31 to 0.43 T/K (2.17 GPa) | (0.634 - 0.434)/(2.41 - 1.95) = 0.43; (0.284 - 0.025)/(3.66 - 2.85) = 0.32 | new |
| B-03 | parabola has slope factor 0.5 | 0.5 | -dHc2/dT at Tc = 2 Hc2(0)/Tc | yes |
| B-06 | plotted curve needs alpha 1.22 | 0.815 T at 1.5 K, as drawn (0.816) | 1.5 x (1 - 1.5/3.81)^1.22; alpha 1.1 gives 0.865 | yes |
| B-07 | 0.46 T at 1.48 K; curve about 0.9 T | 0.461 T; 0.885 x 0.572 = 0.506 T at 1.0 K as drawn | 1.21 x (1 - 1.48/2.97)^1.4 | yes |
| B-08 | 19-fold extrapolation | 19.0 | 1.14/0.06 | yes |
| D-02 | 0.021 MHz; abs(Kax) about 0.12% | 0.0206 MHz; 0.112% | 3 x 0.0005 x 13.71; 0.046/13.71/3 | yes |
| D-09 | factor 2.4; under 10% | 2.41; 7.5% | 0.147/0.061; 1 - 1.60/1.73 | yes |
| E-06, E-12 | a = 11, Tc(0) = 0.02 K; 6.3 with Tc(0) = 0.1 K | 11.0, 0.017; 6.29 | least squares of ln Tc on 1 - N0/N for the squares from 0.24 GPa; ambient square located near 0.01-0.02 K on a 600 dpi render | yes |
| E-06 | error bar changes Tc by about 2.7 | 2.66 | exp(11 x 0.2/1.5^2) | yes |
| E-09 | N/N0 = 1.96 needed | 1.97 | 1/(1 - ln(3.86/0.017)/11) | yes |
| F-01 | drop of about 18% | 16-17% | (1.47 - 1.23)/1.47; (1.49 - 1.23)/1.49 | no, synthesis now says 17% |
| F-05 | 2.2 K point 0.045 low | 0.04 | 1.42 - 1.38 | yes |
| C-01, A-03 | 9.28, 11.69; 9.44, 10.52; 9.13, 10.09 MHz | same | diagonalisation, I = 5/2 | yes |
| C-05 | 0.545 MHz | 0.545 | 0.086 x 6.34 | yes |

## 3. Quotations

All 54 claim texts were matched against the paper text. After removing spaces, all but B-03, B-05 and E-04 matched; these three differ only in the transcription of symbols and agree with the layout text by eye. No Critical or Major claim was unmatched. Supporting quotations from sources are covered in section 1.

## 4. Consistency

`claims.json` was built from the registry and the blocks; `build_claims.py` reports no problems. The synthesis table was updated to match every changed verdict, severity and confidence.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | The data curve upward whatever curve is drawn | no | verdict raised to Supported | Fig. 4(c) points; WHH built on the slope next to Tc lies below them |
| B-03 | The formula is a slip; the deviation survives a correct curve | no | severity lowered to Minor | Fig. 4(c): a correct curve lies further below the data, so the abstract's statement stands |
| B-04 | The values use the initial slope at Tc | no | verdict Partially Supported, Minor | Sec. 4.1, p.7 with Fig. 4(c): the values equal 0.693 Tc times the slopes next to Tc |
| B-06 | These are stated as fit results | in part | none; text updated | — |
| B-07 | One table row; the trend holds from the data | no | severity lowered to Minor | Fig. 4(c) and Sec. 4.1, p.7: Hc2 and the orbital values rise with pressure without that row |
| B-08 | The trend does not need the 0.68 GPa value | no | severity lowered to Minor | Fig. 4(c) and Sec. 4.1, p.7 (0.096, 0.42, 0.75 T) |
| B-09 | Fields, slopes and orbital values all rise | no | verdict raised to Supported, confidence Medium | Sec. 4.1, p.7 and Fig. 4(c): the increase does not depend on Table II |
| B-11 | Only "suggesting"; point contact agrees | yes | none | — |
| D-02 | No conclusion uses the size of Kax | no | severity lowered to Minor | Sec. 4.3, p.12 and Figs. 8(a), 9(a): the trends are visible in the spectra; Sec. 5 uses no Kax value |
| D-09 | Both rise then do not rise; "overall" resemblance | no | verdict Partially Supported, severity lowered to Minor | Figs. 9(b), 11(a): shared rise; Sec. 5 bullets do not use the shift |
| E-03 | Sec. 4.4.1 says the comparison is at two pressures | yes | none: Sec. 5 generalises to the pressure dependence | — |
| E-06 | "Consistent with" is modest; a is declared a constant | yes | none: its value and Tc(0) decide the agreement | — |
| E-07 | Fig. 11(b) shows a slight decrease | yes | none | — |
| E-09 | The assumption of fixed Debye temperature and coupling is stated | yes | none: the conclusions drop the condition | — |
| E-10 | Hedged with "likely" | yes | none: Sec. 5 still names an origin with no evidence | — |
| E-12 | Invisible on the axis; a caption detail | yes | none: with 0.1 K the curve misses the low-pressure points | — |
| F-01 | Sec. 4.4.2 says more fields are needed | yes | none: Sec. 5 goes on to claim a multi-gap observation | — |
| F-05 | The dip is drawn from several points; data called inconclusive in Sec. 4.4.2 | yes | none: abstract and Sec. 5 state it as observed | — |
| F-06 | muSR found two gaps | yes | none | — |
| F-07 | Hedged with "may be" | yes | none: neither feature discriminates | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | WHH curve fitted with a free Tc below the measured one, hiding the deviation | recomputed with measured Tc and initial slope; C-005 added as basis | group_B, synthesis, methods, ref_6, ref_7 | B-02 | yes: Partially Supported (Major) to Supported |
| 2 | B-04 used a slope averaged over curved data and called the quoted values wrong | values shown to follow from slopes next to Tc | group_B, synthesis | B-04, B-06, B-08 | yes: B-04 Contradicted (Major) to Partially Supported (Minor) |
| 3 | Table II and formula errors rated as if conclusions rested on them | severity lowered | group_B, synthesis | B-03, B-07, B-08 | no; Major to Minor |
| 4 | Hc2(0) trend judged on Table II alone | judged on all the paper's evidence | group_B, synthesis | B-09 | yes: to Supported |
| 5 | Kax finding rated Major | Minor | group_D, synthesis | D-02 | no |
| 6 | Resemblance claim judged Contradicted although the rise is shared | Partially Supported, Minor | group_D, synthesis | D-09 | yes |
| 7 | Drop of "about 18%" | "about 17%" | synthesis | F-01 | no |
| 8 | P-11 close-out pointed to B-04 | B-07 | methods | none | no |
| 9 | C-009 quotation did not cover the strong-coupling statement; C-010 marked unverified although its stated use is covered by the abstract | second quotation added; C-010 confirmed with that limit | ref_11, citations, synthesis | B-11 | no |
| 10 | Synthesis main problems and summary | rewritten and renumbered I-1 to I-7 | synthesis | all above | — |

Final sweep: no source was marked as an error. A search of the phase files found no remaining use of the withdrawn WHH numbers.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Published versions of preprint-read sources and the full texts of C-009 and C-010 were not opened.
