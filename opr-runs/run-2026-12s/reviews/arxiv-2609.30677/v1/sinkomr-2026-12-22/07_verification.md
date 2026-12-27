# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error or could not be opened beyond what is listed here.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Mosley et al. 1993 (ref. 21) | metadata | could not open (record only) | none | kept as unverified; A-04 stays Cannot Evaluate |
| C-009 | Kim et al. 2003 (ref. 15) | metadata | could not open (record only) | none | kept as unverified; A-04 stays Cannot Evaluate |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). Records of all nine matched in the DOI lookup. C-004 to C-007 were checked against the downloaded full texts; C-001 to C-003 abstracts were fetched again (OSTI, OpenAlex). The C-007 quotation was extended by one word ("zero") so that it reads as in the source.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-06, extraction: widths M1/M2/M3, 10–90 % | 8.9, 11.3, 3.8 K | 9.3, 11.4, 3.7 K | pixel digitization of Fig. 1 | yes (±0.5 K) |
| same, 20–80 % | 5.6, 8.4, 2.2 K | 6.7, 8.4, 2.3 K | same | no for Method 1: corrected to 6.7 K (ratio 3.0) |
| same, 25–75 % and 40–60 % | 4.5, 6.8, 1.6; 1.6, 2.6, 0.5 K | 4.6, 6.8, 1.7; 1.5, 2.6, 0.5 K | same | yes |
| I-2: gain over four criteria | 2.4–5.3 | 2.5–5.5 | ratios of the above | yes |
| I-1: signal above normal level | 1.13 | 1.13 | 1.080 + 0.049 (7–12 K median) | yes |
| I-1: N for full screening | 0.12 | 0.115 | 1 − 1/1.13 | yes |
| I-1: cube fraction | about 70 % | 69 % | 1.13 / 1.64 | yes |
| C-08: density from mass and volume | 7.49 g/cm^3 | 7.49 | 1.37 mg / 1.83e-4 cm^3 | yes |
| E-09: αn | 6.6 | 6.6 | 2.303·kT/e at 498 K = 98.8 mV; 98.8 / 15 | yes, but it assumes the Tafel regime: caveat added |
| E-04: Qdl ratios | about 9 and 70 | 9.25 and 74 | 3.7e-3 / 4e-4; 3.7e-3 / 5e-5 (Fig. 6c re-read) | yes |
| Q-7: expected spectra | 720–750 | 720–750 | 6 per hour × 120–125 h | yes |

## 3. Quotations

All 34 claim texts were matched by script against a non-layout text extraction: 31 exact, 2 (B-01, C-11) as words only, 1 (B-05, an equation) not found. B-01 and C-11 were read in the text and B-05 on the rendered p. 3; all are verbatim. Locations corrected: C-06 and D-01 quote the abstract (p. 1), not p. 9; C-11 runs over pp. 9–10.

## 4. Consistency

No verdict, severity or confidence differed between the blocks and the synthesis table. `claims.json` was built from the registry and the blocks after the corrections.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-08 (Critical) | the signal exceeds full screening, and "Meissner phase" is used loosely for diamagnetic screening | partly | answered with evidence: "full" still depends on N, which is not given | — |
| C-06 (Major) | a steepest-slope measure could give ten | no | answered with evidence: slope ratios of about 2–4.5 from Fig. 1 | — |
| C-07 (Major) | the dominant step is narrow | yes | none | — |
| C-09 (Major) | the apparent signal rises monotonically | yes (volume fraction needs N and protocol) | none | — |
| D-01 (Major) | the body attributes potential control to ref. 22 and states that Tc does not fix x | no | answered: the abstract states it without the attribution; severity kept | — |
| E-02 (Major) | the growth history is also seen in the measured current, and no conclusion rests on a unique physical assignment | no | severity lowered to Minor | Fig. 6a, 6e and Conclusions, p. 15: they speak of rate, fitted-parameter changes and monitoring, which stand with a caveat on physical meaning |
| E-07 (Major) | worded as an opportunity and "can be a strategy" | yes | none: the conclusion still says it would ensure high-quality crystals | — |
| E-09 (Major) | the data are in the SI; a large ratio is possible near equilibrium | SI yes, equilibrium no | calculation qualified; verdict and severity kept (one run each, data not available) | — |
| F-01 (Major) | faceted crystals with sharp transitions were grown | yes | none | — |
| F-02 (Major) | Method 3 is best of the three shown | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Method 1 20–80 % width 5.6 K | 6.7 K, ratio 3.0 | 00_extraction, group_C | C-06 | no |
| 2 | αn argument stated without its regime | Tafel-regime condition added | group_E, synthesis I-5 | E-09 | no |
| 3 | E-02 severity Major | Minor; moved from I-5 to section 4 | group_E, synthesis | E-02 | severity only: Major to Minor |
| 4 | D-01 did not say that the body attributes the statement | added | group_D | D-01 | no |
| 5 | Loose sense of "Meissner" not addressed; slope measure not addressed | added | synthesis I-1, group_C | C-08, C-06 | no |
| 6 | Claim locations | corrected | registry, group_C, group_D | C-06, C-11, D-01 | no |
| 7 | C-007 quotation started mid-phrase | extended | citations.json | A-02 | no |
| 8 | Ref. 7 note referred to the text layer only | checked on the rendered page | synthesis | none | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 and C-009 (refs. 21 and 15), only in A-04 (Cannot Evaluate) and the reference notes, where they are stated as not read.
