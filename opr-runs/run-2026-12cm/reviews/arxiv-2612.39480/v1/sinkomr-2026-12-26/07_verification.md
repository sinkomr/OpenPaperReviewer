# Verification log

Done in a fresh context: yes (a separate agent with the phase files, the review folder, the paper and the opened source copies; same model)
Web access: yes (several publisher hosts blocked; they were not retried)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Delgado and Vilá, J. Nucl. Mater. 419, 32 (2011) | metadata | could not open | — | stays unverified; no verdict rests on it |
| C-005 | Kollarics et al., Carbon 188, 393 (2022) | full text (arXiv v2) | error | unsupported (fluence range and "ppm-level" wording in D-05) | patched D-05 in place; D-05 verdict unaffected |

Valid: C-001, C-003, C-004, C-006 to C-015 (13 sources).

Method: the record lookup gave 14 matches and 1 mismatch (C-015: record year 2021, volume dated 2022; noted, not an error). Every recorded quotation was matched mechanically against the opened copy or, for C-001, C-003, C-014 and C-015, the OpenAlex abstract; all were found. The statements resting on C-005, C-007 and C-008 were also read against the source text. The co-author remark on reference [3] was checked by identifier lookup (eight authors, four listed).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-06 expected rate at 1e9 | about 2 CPS | 1.9 CPS | 3.4e6/0.0766 = 4.4e7 per ppm; × 4.30e-8 | yes |
| B-06 excess/expected, 1e9 | 9,000 | 9,100 | (2.2e4 − 4.7e3)/1.9 | yes |
| B-06 same, 1e11 | 300 | 320–370 | (6.5e4 to 7.4e4 − 4.7e3)/189 | rounded low; now 340 |
| B-06 same, 1e13 | 15 | 16 | 3.05e5/1.89e4 | now 16 |
| B-06 same, 1e15 | 0.9 | 0.87 | 1.635e6/1.89e6 | yes |
| B-06 summary "below 1e13 ... 10 to 10,000" | range | 16–9,000 at 1e9–1e13 | as above | no; rewritten |
| B-06 yield headroom | factor of a few | 1.4–5 | EPR 0.14–0.394 ppm against arc 0.550 or NRT 0.766 ppm at 1e16 | yes |
| D-04 ratios | 2.8, 3.6, 3.7 (2.9, 3.6, 3.6) | same | 0.394/0.14, 1.35/0.38, 2.90/0.79; direct = I × 2/139 | yes |
| D-04 spread | about 25%; RSD 12% | 25%; 12% | 3.61/2.88; sd 0.41 / mean 3.36 | yes |
| D-06 rise and exponent | 5.9, 7.4; 0.77, 0.87 | same | 0.804/0.137, 2.90/0.394; log10 of each | yes |
| D-06 R² | 0.993, 0.995 | 0.993, 0.995 | linear fit, free intercept | yes |
| I-4, D-08 PL rise 1e16–1e17 | 10.5 | 10.5 | 4.4e8/4.2e7 | yes |
| B-04 refit | 0.314 (0.33 subtracted) | 0.316 (0.332) | log-log fit, five points | yes |
| A-04 | 1.780 | 1.780 | 76.58/43.02 | yes |
| B-07 | 2.06 | 2.06 | 3.4e6/1.64e6 (read values) | yes |
| D-02 | about 0.1 mT | 0.076–0.096 mT | 2.14, 2.70 MHz / 28 MHz mT⁻¹ | yes |

Fig. 8a was looked at again at 300 dpi; the values read in the extraction agree.

## 3. Quotations

All 37 claim texts were matched mechanically against the paper's text: 35 exactly. D-01 and E-02 were checked by hand; each is verbatim and runs across a page break. Quotations inside blocks of Critical and Major findings match the registry texts.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks with `build_claims.py --write` (0 problems). The synthesis appendix was updated for B-09 and D-08 and the source table for C-005.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-06 (Critical) | Controls in every anneal batch spread only ±260 CPS; five points rise in order; the paper already says PL does not quantify NV and native NV is unmeasured | partly | answered with evidence; kept Contradicted, Critical. These argue against random scatter but supply no vacancies, and the abstract ignores the caveats. Counting the abstract's two-site sentence as one claim would give Major, since the AIF half stands; the registry judges the Rabbit result separately, and no narrower Rabbit fluence response survives | — |
| B-08 | Text hedges ("may be partially associated"); two diamonds per group; direction matches DPA | yes | none; the §4 sentence says "substantiate" and rests on one plotted pair | — |
| B-09 | The recommendation is hedged and follows from the damage calculation whatever the slopes show | partly | severity lowered Major → Minor; verdict stays Unsupported | §3.1 p.9 and Table 1: 1.78 times more displacements per neutron at the AIF, so the recommendation of energy-dependent calibration stands after the slope argument is removed |
| D-04 | A different P1 formula, mass correction or meaning of the 0.72% may be in use | yes, in the block | none; no such step is described in §2.6 or §3.5 | — |
| D-05 | The abstract says "estimated" and "depending on the calibration method"; p.15 states the P1 assumption | partly | answered with evidence; neither says the assumption appears to fail, and no value has an uncertainty | — |
| D-06 | "Approximately linear" allows an offset; R² is 0.99 | no | answered with evidence: one degree of freedom, no errors, so "confirmed" is too strong; kept Major | — |
| D-08 | The statement is hedged ("suggests", "largely") and the spectra show the growing emission is NV- | no | verdict changed: Partially Supported, Major → Supported (no severity) | Fig. 8b and §3.2 p.11 |
| E-02 | "Potential application"; §4 lists energy calibration and further spectra as future work | partly | answered in the block; kept Major, since the 1e9–1e17 range is offered in the abstract and §1 | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-08 judged Partially Supported, Major, although Fig. 8b directly shows NV- emission growing and the claim is hedged | Supported, no severity; scaling difference kept as a note | group_D, 06, claims.json | D-08 | yes: verdict and severity |
| 2 | B-09 rated Major although no conclusion changes | Minor; moved to minor points | group_B, 06, claims.json | B-09 | severity only |
| 3 | EPR reference said to have no dimensions or geometry; §3.5 gives 3 × 3 mm | thickness and mass missing | group_D, 00, 05, 06 | D-05 | no |
| 4 | Kollarics neutron fluences given as 1e16–1e17, concentration as "ppm-level" | yields of a few percent of N (of order 1 ppm) at 1e17 and 2e17 total | group_D, citations.json, 06 | D-05 | no |
| 5 | B-06 summary range wrong (10–10,000 "below 1e13"); 1e11 and 1e13 ratios rounded low; "what the created vacancies could give" overstated a scaled estimate | 16–9,000 at 1e9–1e13; 340, 16; wording changed | group_B, 06, claims.json | B-06 | no |
| 6 | B-06 said there is one unirradiated baseline and omitted the control spread | authors' reply added and answered; gamma sentence qualified | group_B, 06 | B-06 | no |
| 7 | "Cannot be a spectrum effect" stated without its condition | limited to the paper's damage model | group_B, 06 | B-08, B-09 | no |
| 8 | D-06 did not answer the linear-with-offset reading; E-02 did not mention the hedge and future work | added | group_D, group_E, 06 | D-06, E-02 | no |
| 9 | "Fast" symbols: position is identifiable | note added; figure caption explains the dotted line | 06 | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-002 (Delgado and Vilá), cited only for the paper's ~70 eV average threshold context under A-02; A-02's verdict rests on kinematics, not on it. The 14N(n,p) cross section in the A-05 estimate is a recalled value, stated as unverified in the block.

Counts after verification: 21 Supported, 6 Partially Supported, 5 Unsupported, 3 Contradicted, 2 Cannot Evaluate; severities 1 Critical, 5 Major, 10 Minor, 0 Cosmetic, 21 none.
