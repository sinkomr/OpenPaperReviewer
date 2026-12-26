# Verification log

Done in a fresh context: yes (a separate agent that had the phase files, the paper and the source copies, not the writing context)
Web access: yes (record lookups with verify_citations.py, Crossref; source texts checked against the copies saved during this run, not fetched again)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Campi et al. 2026 (ref. 47) | full text (preprint) | error | unsupported | The review named it as a source of the 0.44 and 0.50 data in Fig. 6; its temperature points and values differ. Statement withdrawn in A-04, A-05, 05 and 06; its other uses stand. |
| C-012 | Publisher's Note mentioned in 01 | metadata | could not open (no abstract) | none | Mention dropped; status removed. |

Valid: C-001 to C-006, C-008 to C-011, C-013 to C-015 (13 sources). C-010, C-011 and C-013 to C-015 are bibliography entries of the paper that the phases named without entries; they were added and their abstracts read. All 15 records match after the reference text of C-012 was completed. The C-004 quotation was made verbatim ("~" for "=").

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02 | 79, 92, 54 T | 79, 92, 54 T | 329/2.04², 329/1.89², 329/2.47² | yes |
| F-03 | kFξ0 about 4 to 13 | 4.0, 13.2 | kF = √(2πn), n = 0.1/0.378² and 1.1/0.378², times 1.9 nm | yes |
| E-03 | 5.6, 6.0, 5.6; excess 7-13% | 5.63, 6.01, 5.55; 6.8%, 13% | Tc/√Hc2; 105/93 | yes |
| B-03 | δ 0.135-0.153 | same | 0.45(1 - 0.70), 0.45(1 - 0.66) | yes |
| D-04 (Fig. 6a, 8a, 8d, read again) | 61 T at 0.75; 70-78 T at 0.80-0.83 | same | figure reading | yes |
| B-02, I-10 | Tc flat within about 1 K from 0.67 to 0.78 | 40.7 to 44.0 K, a 3.3 K span | printed values in Fig. 2 | no; corrected |
| C-06, I-5 | 4 to 14 isotherm temperatures | Fig. 3 shows more than 4 for L/d = 0.89 | figure reading | no; reworded |
| E-01 (Fig. 7b) | not monotonic | reversals of 0.15 nm or less, bars about ±0.1 nm | figure reading | values yes; conclusion overstated |

## 3. Quotations

build_claims.py matched 32 of 36 claim texts exactly and one as words only (D-01, symbols). A-04, C-11 and F-08 were not matched; checked by hand, they differ from the text file only by line-end hyphenation.

## 4. Consistency

claims.json is built from the registry and blocks. The synthesis appendix and headline table were updated to match every change below. build_claims.py first rejected C-08 and D-04 after review as headline claims judged Contradicted with severity Major; see section 6.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 | Two-band fits in earlier work | no | answered with evidence | — |
| F-01 | The dome resembles the overlays; deviations are from correlations | partly | answered; the "peaks away from 2/3" argument withdrawn, since the Fig. 8b overlay is highest near 0.75. Stays Critical: compatibility is not a form of validation | — |
| F-02 | Geometry is meant to act through the chemical potential | yes, I-1 | none | — |
| F-03 | ξ0 is shorter on the underdoped side | yes, I-3 | none | — |
| A-04 | The Fig. 6 caption discloses reused data | no | severity lowered Major to Minor | Fig. 6 caption ("data from Campi et al."): the reused series are labelled and do not set the field maximum, so no conclusion changes |
| B-02 | 0.75 has the largest printed Tc | partly | numbers corrected; stays Major | — |
| C-01 | The 0.75 curves converge at the edge of the range | yes, block | none | — |
| C-04 | Linear over most of the range | yes | none | — |
| C-05, C-07, C-10, C-11, F-06 | Eq. 1 includes the terms; prior work [44] | yes | none | — |
| C-06 | Vertical cuts of R(H), stated in Sec. 4 | yes | wording corrected | — |
| C-08 | Fig. 4b puts 0.75 on the upturn side; upturn masked at 60 T | no | answered; verdict lowered in strength (below); confidence High to Medium | Sec. 4, "the resistance minimum is uncovered only under a sufficiently large magnetic field"; lowers confidence only |
| D-03 | Extrapolation from the derivative fit | yes | none | — |
| D-04 | Large error bar at 0.80 | partly | answered with the 0.83 values | — |
| D-05 | Bulk suppression is well known | yes | YBCO minimum near p = 0.11 added | — |
| E-02 | The two figures may use different rules | yes | verdict Contradicted to Partially Supported | Fig. 7 and Sec. 4: resistive fields give ξ of a few nm whatever the rule; the specific values remain unestablished |
| E-03 | Two quantities both peak at 0.67 | yes | none | — |
| F-04 | No Tc suppression near δ = 0.11 | partly | answered (no sample at 1/8) | — |
| E-01 | Trend holds within error bars | no | verdict Contradicted to Partially Supported; severity Major to Minor | Fig. 7b plotted error bars: each reversal is within them, and the underdoped values stay shorter, so the use made of the trend survives |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ref. 47 given as source of plotted 0.44 and 0.50 data | Withdrawn | 03 A, 05, 06, 04 ref_47, citations | A-04, A-05 | no |
| 2 | A-04 severity ignored the caption's disclosure | Minor; moved to the minor list | 03 A, 06 | A-04 | no (Major to Minor) |
| 3 | "Tc flat within about 1 K from 0.67 to 0.78" false | Printed values given | 03 B, 06 | B-02 | no |
| 4 | Contradicted with Major on two headline claims whose narrower form stands | Partially Supported, per the rubric | 03 C, 03 D, 06 | C-08, D-04 | yes |
| 5 | Monotonicity called contradicted although within error bars | Partially Supported, Minor, Medium | 03 E, 06 | E-01 | yes |
| 6 | Method statement called contradicted by a figure-to-figure mismatch of unknown origin | Partially Supported, Major, Medium | 03 E, 06 | E-02 | yes |
| 7 | "Calculation peaks near 2/3, data at 0.75" ignored the Fig. 8b overlay | Argument withdrawn | 03 F, 06 | F-01, F-05 | no |
| 8 | Isotherm count; "unphysical term" overstated | Reworded | 03 C, 06 | C-06, C-07 | no |
| 9 | Missing citation entries; C-004 quotation not verbatim | Added C-010 to C-015 (C-012 then removed); fixed | citations, 04 ref_39, 06 | — | no |

Final sweep: after corrections, a search of the phase files found no remaining use of ref. 47 for the withdrawn statement.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Not opened beyond the record: the remaining entries of the paper's reference list, checked in Phase 1 for record only and not used by any finding.
