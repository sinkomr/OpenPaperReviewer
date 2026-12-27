# Verification log

Done in a fresh context: yes (a separate agent that had the review files, the paper and the phase instructions, not the reasoning behind them)
Web access: yes

## 1. Sources

No source was found in error and none could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | — | — | — | — | — |

Valid: C-001 to C-012 (12 sources).

How checked: record lookup with `verify_citations.py` on all 12 (two lookups, C-001 and C-005, returned HTTP 429 in the batch and were found on a single retry). The recorded quotations of C-002, C-003, C-005 and C-006 were matched in the downloaded full texts, and the relevant passages of C-003, C-005 and C-006 were reread. The quotations of the other eight were matched against abstracts fetched from OpenAlex. One description of a source was imprecise (C-003 on βC, correction 7); the source itself is sound and stays confirmed.

## 2. Numbers

Values read off Fig. 4a, Fig. 6 and Fig. 5 were digitized again from the embedded images, by colour extraction with axis calibration from the tick marks, without using the review's readings.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01: 1–2 mV slopes, 1.6, 10, 20, 50 K | 5.9, 5.8, 5.5, 4.35 Ω | 5.89, 5.73, 5.43, 4.34 Ω (negative branch 5.84, 5.69, 5.52, 4.33) | least squares of I on V | yes within reading error; restated as 5.9, 5.7, 5.4, 4.34 |
| C-03: intercepts | 67, 67, 71, 5 µA | 68, 68, 68, 9 µA (negative branch 63, 62, 68, 0) | same fits | yes; restated as 68, 68, 68, about 5 |
| C-01: 1.6 K current at 1.2, 1.5, 2.0, 2.4 mV | 271, 320, 408, 483 µA | 273, 321, 409, 485 µA | direct reading | yes |
| E-09: Fig. 4a, 20 K, at 0.5 and 0.9 mV | 176, 236 µA | 178, 239 µA | direct reading | yes |
| E-09: Fig. 6 without microwaves, 0.5 and 0.9 mV; IC | 146, 172 µA; +140/−135 µA | 146, 172 µA; +141/−135 µA | direct reading | yes |
| C-04: IC R readings | 0.71, 0.93, 1.10 mV | 0.70, 0.93, 1.10 mV | (187−68)×5.89; 187×4.97; 187×5.89 | yes; 0.70 used |
| C-05: excess ratios | 8% at 35 K, 29% at 50 K | 7.8%, 28% | 5/64; 5/18 | 50 K corrected to 28% |
| E-05: ratio | 11% | 11% | 10/90 | yes |
| E-05: lowest minima | 2.5–7.5 µA | −1.66 mT: 5.6 and 2.5 µA; +1.05 mT: 7.4 and 3.2 µA | Fig. 5 marker centres | yes; these give 3–6% per polarity, not "under about 10%" |
| D-05: sheet resistance | 20, 6.7, 1.3 kΩ/sq | same | 5 Ω × 4000 nm / L | yes |
| C-06: γ at 50 and 35 K | 17, 87 | 17, 87 | ħIC/(e kB T) | yes |
| D-02: fit 20–50 K | −3.9 µA/K, zero 52.5 K | −3.92 µA/K, 52.6 K | least squares | yes |

One further check was made that the review had only in part: a curve I = sqrt((V/R)² + IC²), with the plotted R and IC and no excess term, follows the 20–50 K data to within a few µA from 1.5 mV up, and lies 22–34 µA above the 1.6 and 10 K data.

## 3. Quotations

All 34 claim texts were matched mechanically against the paper's text (`build_claims.py --paper`): 34 exact. Shorter quotations used in the Major and Critical blocks ("weak increase of R on cooling", "extrapolates through the origin", "between 1.6 K and 50 K") were checked in the text. Figure 3b was looked at again for B-02 and B-03: no upturn, dR/dT peak near 61 K.

## 4. Consistency

Before the corrections, no difference in verdict, severity or confidence was found between the scrutiny blocks, the synthesis table and `claims.json`. After them, `claims.json` was rebuilt from the registry and blocks and `validate_review.py` was run.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-04 (Critical) | It is offered as an attribution. A few-ohm barrier under 3 nm long is within a factor of two of 10 kΩ/sq; R rises on cooling (Fig. 4b); IC saturates; the IV is not hysteretic | partly | answered with evidence (in the block). Severity stays Critical: all of this is compatible with a diffusive SNS link, and no narrower statement about the mechanism or the transition is established | — |
| D-05 | The group's earlier width, under 3 nm, puts 5 Ω at 6.7–20 kΩ/sq | yes (strongest reading, I-1) | none; synthesis now says the order of magnitude is compatible. Stays Major: the placement at the transition still needs the length | — |
| D-06 | A closing parallel channel gives a rise and then saturation, as seen; 1–2 mV slopes rise more | no; the block said flatness below 15 K counted against freezing out, which does not follow | answered with evidence; faulty argument removed. Stays Major: no law is fitted and nothing discriminates | — |
| B-02 | The "upturn" is the rise in R of Fig. 4b, to which the paper returns | partly | verdict lowered, Contradicted to Unsupported. Stays Major: the insulating side still needs evidence | III-B, "The weak increase of R on cooling in Fig. 4(b), from about 4.3 Ω at 50 K to 5 Ω at 1.6 K". So an upturn exists in an IV-derived R, but a bounded 16% rise does not show an insulator |
| C-01 | Plotted R matches V/I high on the curves and an RSJ form at 20–50 K; only the description is loose | partly | answered with evidence. Stays Contradicted, Major: the stated procedure gives other values and no other is stated | — |
| C-03 | RSJ curvature explains the intercepts; true excess current is near zero | yes (alternatives) | none. The sentence describes a linear extrapolation that the figure does not give | — |
| C-04 | Under other readings IC R is as large or larger than 929 µV | partly | answered with evidence. Stays Major: the quoted value lacks a reproducible definition and an uncertainty | — |
| C-05 | Fig. 5 minima and RSJ curvature are both compatible with under 5% | partly | answered with evidence; strongest reading rewritten; blocked-by E-05 removed. Stays Partially Supported, Major: no stated analysis gives the figure | — |
| E-05 | The lowest minima of Fig. 5 still give about 5% | partly | verdict lowered (Contradicted to Partially Supported), severity lowered (Major to Minor) | Fig. 5, minima at −1.66 and +1.05 mT. A field-independent supercurrent cannot exceed them, so the number stands after the ratio is formed correctly; the finite-voltage excess current is carried by C-05 |
| E-09 | Fig. 4a supplies every number; Fig. 6 is used only for step spacing | partly | none. Stays Major: two curves of one junction differ far beyond reading error, so R needs evidence of reproducibility | — |
| F-01 | 929 µV, and every other reading, exceeds 400 µV; the baseline is the authors' own record | no | verdict raised to Supported (was Partially Supported, Major); blocked-by C-04 removed, since no reading of C-04 changes the comparison | Abstract and III-B, "typical values of IC R ranged from about 200 to 400 µV between 1.6 K and 50 K". The missing earlier data are noted but do not alter the comparison at 1.6 K |
| F-02 | The earlier range may describe mostly low-temperature values | yes | none. The paper gives the range for 1.6–50 K, and 122 and 76 µV fall below it | — |
| F-04 | "Encouraging" is modest; values at 20–30 K are well above liquid-helium operation | no | answered with evidence. Stays Major: the outlook holds to about 30 K, not at elevated temperature in general | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-02 judged Contradicted although III-B points to an upturn | Unsupported; block rewritten | group_B, synthesis, methods, D-04 block | B-02, D-04 | yes |
| 2 | E-05 rated Contradicted, Major without weighing the lowest minima | Partially Supported, Minor; moved from Major problems to minor points | group_E, synthesis, methods | E-05, C-05 | yes |
| 3 | F-01 marked down for a comparison that holds as written | Supported | group_F, synthesis | F-01 | yes |
| 4 | D-06 argued that saturation below 15 K counts against freezing out; blocked-by C-01 although the larger slopes rise more | argument and blocked-by removed | group_D | D-06 | no |
| 5 | C-05 bound given as under about 10%; 29% at 50 K | about 3–6% for a field-independent part; 28%; RSJ comparison added | group_C, synthesis | C-05 | no |
| 6 | Slopes and intercepts differed slightly from the re-digitization | values restated | group_C, synthesis | C-01, C-03, C-04 | no |
| 7 | D-07 gave βC 0.77–2.8 as if for non-hysteretic devices; the 2.8 device is hysteretic | restated from Table II of C-003 | group_D | D-07 | no |
| 8 | Defence replies missing from D-04, C-04, F-04 | added | group_C, group_D, group_F | D-04, C-04, F-04 | no |
| 9 | C-005 used in D-04 after the defence pass | added to `used_for` | citations.json | D-04 | no |

Major problems in the synthesis were renumbered I-2 to I-5.

Final sweep: after corrections, a search of the review files found no source marked as an error (none was) and no remaining use of the superseded values.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Sources read only as abstracts (C-001, C-004, C-007 to C-012) carry no Critical or Contradicted finding.
