# Verification log

Done in a fresh context: yes
Web access: yes (sources read from the copies downloaded in this run; records looked up with verify_citations.py)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Mutch, PhD thesis (2021) | none | could not open (as recorded in Phase 4; not retried) | — | stays unverified; only E-12 (Cannot Evaluate) mentions it |

Valid: C-001 to C-007 (7 sources). C-001 (Table I) and C-002 (Fig. 3, Fig. 4, torque argument) were reopened and read against the Critical and Major findings. The record lookup flags a year difference for C-001, C-002, C-003, C-004 and C-006: the record is the arXiv posting year and the reference gives the journal year. Authors and titles agree. For C-003, C-004, C-005, C-006 and C-007 the recorded statement was located by text search in the downloaded copy.

C-001 and C-002 were cited correctly, but two readings built on them were incomplete or wrong (corrections 5 and 7 below).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, I-2: fit at 29.6 T / 23.2 T | 2.04 / 1.60 m_e | 2.02 / 1.60 | least squares of A X/sinh X to points re-read from Fig. 2c, X = 14.69 (m/m_e) T/B | yes |
| D-01, I-2: predicted 8 K amplitude | 0.09 uOhm cm | 0.092 | X = 14.69×2.04×8/29.6 = 8.1; 17.4×0.005 | yes |
| D-01, I-2: 8 K amplitude in Fig. 1h | "swings by about 6" | amplitude about 6-7, about 13 peak to trough | red trace re-read, 25-31 T | wording corrected |
| D-01, I-2: mass allowed by the 8 K trace | below about 0.75 m_e, X near 2.9 | about 0.7 m_e, X near 2.6 | R(8 K)/R(0.3 K) = 0.37 at m = 0.67 | corrected |
| C-01: Fig. 1h spacings | 0.0172, 0.0129, 0.0088 1/T | 0.0172, 0.0129, 0.0087 | 1/13.65, 1/17.84, 1/23.16, 1/29.04 | yes |
| C-04: F4 points in Fig. 3d | 0.032-0.050 1/T, four of five | 0.032, 0.040, 0.045, 0.050, 0.058 | pixel positions against the axis | yes |
| C-04: Fig. 3c diamonds at 80 deg | 0.0388-0.0498 | same | pixel positions; W049 limit 18 T confirmed in Supp. Fig. 2 | yes |
| C-04: 2.1 % of the zone | 2.1 % (2.3 % ab face) | 2.13 % (2.26 %) | 2πeF/ħ = 0.0154 A^-2, divided by 0.721 (0.681) A^-2 | yes |
| E-03: mirrored angles of Fig. 4a | no marked or comparable dips at 140-170 deg | same | image inspected | yes |
| E-06: Fig. 4d, 3/10 dip | 1.1 at 2 K, 0.8 at 30 K (70 %) | 0.85 at 2 K, maximum 1.5, 0.75 at 30 K | marker centres against the right axis | corrected |
| E-04: mean distance from a tenth | 0.017 vs 0.025 | 0.0169 | seven values in Fig. 4e | yes |
| C-05: pocket fraction | about 1e-5 | 9e-6 | k_F = (3π²n)^(1/3), π k_F² / 0.72 A^-2 | yes |

## 3. Quotations

All 39 claim texts were matched against the raw text extraction: 32 exact, 2 with words only (D-05, E-06: symbols), 5 not found (B-03, C-01, C-08, E-07, F-01), attributable to line-break hyphenation and symbols. The passages for B-03, C-01, C-08 and F-01 were seen in the extracted text; E-07 is in the abstract.

## 4. Consistency

claims.json was rebuilt with `build_claims.py --write` after the corrections; 0 problems. The synthesis Appendix A was updated for B-02, B-05, D-04 and E-06.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 (Critical) | F4 comes from S74: the Fig. 3c caption says it shows the additional frequency; the W049 label is an error | partly | answered in I-1: the diamonds still do not match the fan points | — |
| D-01 (Critical) | the fit is good over 0.5-1.5 K; the 8 K high-field trace is noisier background | yes (the residual floor would then be a large part of the signal) | numbers corrected | — |
| E-07 (Critical) | both effects appear in W049, are missing in S167, and share a temperature scale | yes | text adjusted for the 2/5 dip | — |
| F-03 (Critical) | ref. 14's B-periodic series is the main oscillation already subtracted | no | answered: residue of it is not tested; wording corrected | — |
| B-01 | raw bumps fade with temperature before any polynomial | yes | none | — |
| B-02 | Fig. 1a squares follow successive maxima and minima of Fig. 1c | no | verdict lowered | Fig. 1a inset with Fig. 1c: the low-field W049 structure is visible raw; the high-field S74 part is still not secured, so Major stays |
| B-04 | two crystals show fine structure | yes | none | — |
| B-05 | second-batch data may exist but are not shown | no | verdict lowered from Contradicted | Figs. 1-4 labels and supplement show no second-batch data but nothing inconsistent with the claim |
| C-01 | low-field W049 sets are periodic | yes | none | — |
| C-06 | regions are "almost coincident" with one period | no | answered: true for three of four regions; verdict kept | — |
| D-04 | the low-field mass alone distinguishes the two series | no | verdict lowered | Fig. 2d below 10 T: 0.16-0.2 against 0.007-0.03 m_e; values above m_e still unsupported, so Major stays |
| D-05 | even low-field masses are heavy for ZrTe5 | no (the review wrongly called them within the ordinary range) | text corrected; verdict kept because the claim is about ~2 m_e | — |
| E-01 | S167 has neither effect | yes | noted its 90 deg dip | — |
| E-03 | ref. 14 argues symmetry is lower than orthorhombic, so mirror angles need not match | no | answered in E-03 and I-7 | — |
| E-04, E-08 | fractions are mostly fifths | yes | none | — |
| E-05 | features correspond to W049 in other crystals | yes (Supp. Note 4 says they are hard to identify) | none | — |
| E-06 | the 2/5 dip does vanish near 25-30 K | partly | verdict lowered, confidence Medium | Fig. 4d, 2/5 series; the 3/10 dip does not, so Major stays |
| E-09 | sub-unity dips are absent at low field | yes | none | — |
| F-02 | Weiss oscillations show neither property | yes (blocked by C-06) | strongest reading reworded | — |

No severity changed. Re-rating on the rubric's tests gave the severities listed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Said raw-curve markers miss the extracted extrema, including at troughs | Markers in Fig. 1a follow maxima and minima | group_B, synthesis | B-02 | Unsupported → Partially Supported |
| 2 | Contradicted rested only on absence of second-batch data | Unsupported | group_B, synthesis | B-05 | Contradicted → Unsupported |
| 3 | Low-field part of the claim was not credited | Narrower form stated | group_D, synthesis | D-04 | Unsupported → Partially Supported |
| 4 | 3/10 dip values misread; 2/5 behaviour not weighed | Values re-read | group_E, synthesis | E-06, E-07 | E-06 Contradicted/High → Partially Supported/Medium |
| 5 | Low-field masses called within the ordinary range; only 0.016-0.12 m_e applies to bc rotation, and 0.16-0.2 exceeds it | Reversed | group_D, synthesis | D-05 | no |
| 6 | 8 K amplitude wording and allowed mass | Corrected | group_D, synthesis | D-01 | no |
| 7 | Said the paper does not discuss ref. 14's B-periodic series; it calls it the main oscillations | Corrected | group_B, group_C, group_F, ref_14, synthesis | B-01, C-01, F-03 | no |
| 8 | Defence from ref. 14's lower symmetry not addressed | Added | group_E | E-03 | no |
| 9 | Shaded ranges said not to match main periods at all | Three of four hold about one period | group_C, synthesis | C-06 | no |
| 10 | S167 said to show no dips | It has one near 90 deg | group_E, synthesis | E-01 | no |
| 11 | C-002 listed as a basis for E-07 without bearing on it | Removed | group_E | E-07 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (Mutch thesis), on which only the Cannot Evaluate verdict of E-12 depends; refs. 44 and 45 were not read.
