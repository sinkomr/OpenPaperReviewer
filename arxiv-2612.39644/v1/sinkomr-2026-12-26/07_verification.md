# Verification log

Done in a fresh context: yes
Web access: yes (NIST, HAL, NSF PAR, university repositories, publisher pages and encyclopedia pages were refused)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Rock 1966 | metadata | could not open | — | unverified; F-06 stays Cannot Evaluate |
| C-008 | Murray and Rock 1968 | metadata | could not open | — | unverified; F-06 stays Cannot Evaluate |
| C-009 | Yin et al. 2012 | metadata | could not open | — | unverified; nothing rests on it |
| C-010 | Inzelt et al. handbook | none | could not open | — | unverified; A-01 stays Cannot Evaluate |
| C-012 | Hamer and Wu 1972 | metadata | could not open | — | unverified; labelled as recalled; no verdict rests on it |
| C-013 | Bard and Faulkner | none | could not open | — | unverified; B-04 verdict lowered (section 6) |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-011 (7 sources). C-001 was read in full text, the others as abstracts. The record lookup matched every identified record it could compare, apart from three entries that lacked an author name (C-002 to C-004; added).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, I-1 | 0.155 V; 0.180 V with log10; 0.191 V ideal | 0.1552; 0.1800; 0.1909 V | 0.199 − 0.025693 × ln 5.49; same with log10; 0.199 − 0.025693 × ln(5.49/4) | yes |
| D-02, I-3 | 0.151 V | 0.1514 V | 0.175 − 0.02362 | yes |
| D-02, D-03, I-3 | pH 1 gives 0.164 V, 13 mV higher | 0.169 V, 18 mV higher | 0.256 − 0.0592 − 0.02752 = 0.1693; minus 0.1514 = 0.018 | no, corrected |
| E-01, I-4 | 60.6 mV/pH; 80 mV step, about 63 expected | 60.7; 80; 63.1 mV | fit to 0.176, 0.256, 0.433, 0.607 V (Fig. 5 viewed again); 59.2 + 27.52 − 23.62 | yes |
| B-06, I-5 | about 1450-1600-fold; 116 mV at −20 °C | 1450-1600; 116 mV | 182.6 d / (20-22 s per cycle) / 495; 0.08 × 1450 | yes |
| A-02 | about −49 °C at 5 M | about −50 °C | −44 − 16 × (0.3/0.79), points read from Fig. 1a (viewed again) | no, corrected |
| B-04 | 149 mV; 45 mV reversible at 233 K | 148.7; 44.6 mV | 571.52 − 422.83; 2.218 RT/F (the formula itself is recalled) | yes |
| D-05 | −23.63; −23.18 (5.29 M) mV | −23.63; −23.18 mV | Henderson, Table S1 conductivities | yes |
| D-08 | −18.5 mV with 25 °C ratios at −40 °C | −18.5 mV | −23.63 × 233.15/298.15 | yes |

## 3. Quotations

All 36 claim texts were matched mechanically against the paper's text: 36 exact. Quoted strings in the synthesis, methods, scrutiny and reference files were also searched. Four short quotations in the synthesis were not verbatim ("Operates", "New standard", "<−60 °C above 5 M", "lowest of all salts") and were reworded. Quotations from outside sources are compared under section 1.

## 4. Consistency

`claims.json` was built from the registry and the blocks. After the changes below, the synthesis table carries the same verdict, severity and confidence.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | The number is about right once activities are used; only the write-up is loose | yes, in D-01: the paper states ideal conditions (p10), which give 0.191 V from its own inputs; no activity data are given | none | — |
| D-03 | 0.152 V and 0.155 V agree within 3 mV | yes: neither side is established | none | — |
| D-02 | The junction correction is stated and the value matches theory | yes; the pH 1 figure was wrong | number corrected, verdict and severity kept | — |
| A-05 | Voltammetry works at all eight temperatures | yes: no potential calibration off 25 °C | none | — |
| B-01 | 500 cycles at each temperature overlay | yes: one run, no replicate electrode | none | — |
| B-06 | The text calls the values extrapolated and predicted (p8) | yes: the method is not stated and B-07, B-08 draw conclusions from them | none | — |
| B-07 | Conventional electrode stability is common knowledge | yes: no benchmark is given or measured | none | — |
| C-03 | The top section has less Cl than the immersed ones, and the potential shows Ag/AgCl behaviour | partly | severity lowered, Major to Minor | Fig. S1b-d and Fig. 5 (p13): no headline claim uses this control; Ag/AgCl behaviour at 25 °C stands on the immersed-section Cl and the measured potential |
| D-08 | The calculation is labelled a model and reproduces | partly | severity lowered, Major to Minor | Eq. 7 (p11) and the conclusion (p13) use only the 25 °C value, so no conclusion changes; verdict unchanged |
| E-01 | The fitted slope is 60.6 mV/pH and the series is stated as uncorrected (p12) | yes: "ideal" is not met point by point (80 mV step) and the slope mainly reflects the RHE | none; a judgement experts might weigh as Minor | — |
| E-03 | A linear Nernstian slope is what a saturated-KCl electrode would give | yes: no side-by-side data, though p5 announces them | none | — |
| F-01 | Repeatable CVs across the range | yes | none | — |
| F-02 | No freezing and steady E1/2 at low temperature | yes: the potential's value is unmeasured | none | — |
| F-03 | A first LiCl design with a calibrated 25 °C value | yes | none | — |
| F-04 | Liquid and working down to −40 °C | yes: no space-specific test | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | pH 1 corrected potential given as 0.164 V, 13 mV above the pH 0 value | 0.169 V, 18 mV | group_D, synthesis | D-02, D-03 | no |
| 2 | Freezing point at 5 M read as −49 °C | −50 °C | group_A, synthesis | A-02 | no |
| 3 | B-04 Contradicted rested on a recalled reversible peak separation | Unsupported, confidence Medium; recall labelled | group_B, synthesis | B-04 | yes: Contradicted to Unsupported |
| 4 | C-03 rated Major | Minor (defence pass) | group_C, synthesis | C-03 | severity only |
| 5 | D-08 rated Major | Minor (defence pass) | group_D, synthesis | D-08 | severity only |
| 6 | C-005 cited without saying it detects Li in LiCl with special detectors | wording and quotation made precise | group_C, citations.json | C-02 | no |
| 7 | Author names missing for C-002 to C-004; C-012 access understated | added; access set to metadata | citations.json, synthesis | — | no |
| 8 | Four non-verbatim quotations | reworded | synthesis | — | no |

Final sweep: no source was marked as an error. A search of the phase files found no remaining use of the replaced values (0.164 V, 13 mV, −49 °C) outside this log.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007, C-008 (F-06 Cannot Evaluate); C-009 (prior-work description only); C-010 (A-01 Cannot Evaluate); C-012 (the activity-based estimate near 0.150 V in D-01, D-03 and I-1, labelled recalled); C-013 (the AgCl/Ag standard potential in D-01 and the 45 mV reversible separation in B-04, labelled recalled). No Contradicted verdict or Critical severity rests on any of them.
