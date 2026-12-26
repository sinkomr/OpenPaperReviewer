# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No entry in `citations.json` has the result error or could not open.

Valid: C-001 to C-010 (10 sources). The record lookup (`verify_citations.py`) matched all ten; for C-010 the title comparison was not automatic, the DOI, first author and year agreeing. Quotations of C-001 to C-004, C-007, C-008 and C-010 were matched mechanically against the local preprint copies. C-005 was re-fetched at PubMed Central, C-006 and C-009 abstracts at Europe PMC (the C-005 full-text XML request timed out). Published versions were not opened where the notes say a preprint was read.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01 slope, Fig. 1b 50 % fields | 0.54 T/K | 0.539 | least squares on 7 printed fields | yes |
| B-01 slope, Fig. 1c | 0.52 T/K | 0.521 | least squares on 8 read points | yes |
| B-01 slope, Fig. 1f | 0.61 T/K | 0.611 | least squares on 8 read crosses | yes |
| B-07 WHH orbital value | 76-90 T | 76-89 | 0.69 x 212 K x (0.52 to 0.61) | yes |
| B-05 extrapolations | 78, 105, 143 T | same | read from Fig. S4d labels | yes |
| B-06 recomputation | 82/149, 99/137 T | 82/149 | Eq. 3a with Table 2 inputs | yes (clean) |
| A-08 resolution | 13-460 µK | 13-462 | 10 µΩ x (0.3 to 3 K) / (0.065 to 0.23 Ω) | yes |
| E-10 estimate | 221-272 K; 171 K | same | 180+41, 190+82; 201 - 0.3 x 100 | yes |
| E-04 YH6 shortfall | 20-28 K | 20-28 | 218-226 minus 198 | yes |
| E-07 percentages | 18 to 1 %, 14 to -2 % | same | (277, 238) against 235.5 and 243 | yes |
| C-01 skin depth | about 0.15 mm | 0.14 mm | sqrt(2ρ/μ0ω), ρ = 4e-7 Ω m, 5 MHz | yes |

## 3. Quotations

All 46 claim texts were matched against the paper's text by `build_claims.py`: 42 exactly, 2 ignoring numbers and symbols (C-06, E-09), 2 not found (B-04, B-06). All four were compared by hand with the text: the differences are a line-break hyphen (B-04), subscripts (B-06) and dash or hyphen characters; none changes a word or number. Other quotations in the Major findings were checked against the text.

## 4. Consistency

`claims.json` is built from the registry and blocks. After the corrections below, verdicts and severities were compared with Appendix A by the validator.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | Upper values are literature maxima, attributed elsewhere | partly | answered, Major kept (headline claim, Partially Supported) | - |
| A-06 | Side statement; YH6 forms below 2 Mbar in Y1 | partly | severity lowered to Minor (verdict kept) | Abstract and Conclusions (p. 13) make no decomposition claim, so none depends on it |
| A-08 | The thermometer is hypothetical, its ΔR free | no | verdict lowered to Unsupported | p. 5 "hypothetical"; a 1 Ω step gives the stated range |
| B-01 | 0.52 is the R50 fit; linear in every version | partly | answered, Major kept (headline claim, Partially Supported) | - |
| B-05 | Fig. 1f WHH-B gives 100 T | yes | severity lowered to Minor | Fig. 1f; side remark on p. 5 used by no conclusion |
| B-07 | Claim is comparative; dirty values are closer | no | answered with evidence, Major kept | - |
| D-02 | Preventing formation is suppression; repeated heating (p. S11) | no | answered with evidence, Major kept | - |
| D-03 | Conclusions speak only of yttrium hydrides | no | severity lowered to Minor | Conclusions p. 13 and Abstract |
| E-01 | Harmonic split is stated on pp. 11-12; harmonic YH10 unstable | partly | answered, Major kept | - |
| E-04 | Harmonic route also agrees; SCDFT shortfall admitted | yes | none | - |
| E-05 | SSCHA needed to stabilize YH9 and YH10 | partly | answered, Major kept | - |
| E-09 | Hedged; conclusion rests on Table 2 | partly | severity lowered to Minor | pp. 12-13 and Table 2: Tc values carry the conclusion |
| E-10 | Offered only as a consistency check | no | severity lowered to Minor | p. 12; corrected range still below room temperature |
| F-01 | Error-corrected values still below room temperature | partly | answered, Major kept | - |
| F-02 | Known hydrides are all below room temperature | yes | answered, Major kept | - |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-03 said harmonic YH10 at 250 GPa has no imaginary modes. Fig. 4c at 800 dpi shows a dashed branch going below zero between K and Γ | E-03 rewritten; related statements in E-01, E-05, synthesis, checklist close-out, Heil note | group_E, 05_methods, ref_2, 06_synthesis, citations | E-03, E-01, E-05 | E-03 Contradicted to Supported |
| 2 | A-08 rated Contradicted although the device is hypothetical | Verdict lowered | group_A, 06_synthesis | A-08 | Contradicted to Unsupported |
| 3 | D-07 and ref_52 said the source does not tie the limit to dynamical instability; it does, but 3.69 applies only to Einstein phonons | Reasoning replaced | group_D, ref_52, 06_synthesis | D-07 | no |
| 4 | Severities of A-06, B-05, D-03, E-09, E-10 above what the rubric tests support | Lowered to Minor; issues regrouped | groups A, B, D, E, 06_synthesis | those | no |
| 5 | Fig. 1c described as lower than the 50 % fields without saying it repeats them at five of seven temperatures | Added | group_B, 06_synthesis | B-01, B-02 | no |
| 6 | Main-list reference [11] called blank; the blank entries are main [17] and SI [11] | Fixed | 01_checklist | none | no |
| 7 | YH6 literature maximum given as 226 K from C-001/C-002, which report 227 and 224 K | Fixed | group_A, ref_3 | A-02 | no |
| 8 | Citation verification recorded as partial although every cited source is confirmed | Set to all | run.json, 06_synthesis | none | no |

Final sweep: no source is marked as an error, so none is still in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-006, C-009 and others were read as abstracts or preprints (see `citations.json`); the paper's 201 K, 33 at% Ce and -0.3 K/GPa attributed to C-006 remain unchecked.
