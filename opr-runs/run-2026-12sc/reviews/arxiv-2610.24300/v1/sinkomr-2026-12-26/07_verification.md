# Verification log

Done in a fresh context: yes
Web access: yes (record lookups run in this phase; sources checked in the copies saved by Phase 4)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Mates, thesis (2011), ref. 12 | none | could not open | — | D-01 stays Cannot Evaluate |
| C-003 | Jones et al. (2024), ref. 14 | none | could not open | — | B-01 rests on Fig. 3, not on this source |
| C-011 | Schuster et al. (2023), ref. 13 | full_text | could not confirm: opened, no passage fixing the optimum power checked | — | removed from the A-03 basis; kept as unverified |
| C-014 | Mates et al. (2017), ref. 17 | metadata | could not open | — | E-03 rests on C-007 |

Valid: C-002, C-005, C-006, C-007, C-009, C-010, C-012, C-013 (8 sources).

The record lookup matched all 10 entries that carry an identifier (first author and year; titles compared for arXiv entries). C-001 and C-003 carry none. Quotations of C-002, C-005, C-006 and C-010 were matched mechanically; those of C-007, C-009, C-012 and C-013, broken by the page layout, were checked by eye. For C-013 a text search again found no tone tracking with overcoupled SQUIDs. The non-contiguous ids leave no dropped source behind that the phase files still cite. D-03 cited a "recalled Irwin-Hilton form"; it is now taken from C-010, Eq. (2.35).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05 fit | 0.03 ± 0.59 fW; 95% limit 1.0 fW | 0.033 ± 0.595; 1.01 | weighted fit, offset plus term linear in tone power, on the Fig. 5 values | yes |
| D-05 end points | about 1.5 fW | 1.50 | 0.05 + 1.645 × (0.55² + 0.69²)^1/2 | yes |
| E-01 | NEP 6.5e-19 to 7.2e-19; 14-17%, 19-23%, 31-37%; four-fold | 6.54e-19 to 7.21e-19; 14-17%, 19-23%, 31-37%; 3.9-4.3 | 34 pA/√Hz × 0.197 µA × (R − R_L); quadrature with S read from Fig. 6 of ref. 16 | yes; DC responsivity, so the higher-frequency values are lower bounds (added) |
| E-04 | about 1700; about 530 | 1733; 533 | 4000/150 × 65; 4000/7.5 | yes |
| E-04 | about 170-600 for 3-10 times | 170-580 only at 18 linewidths; about 1780 at three times and 7.5 linewidths | 4000/(18 × 0.3) = 740, or 1733/3 = 578; 4000/(7.5 × 0.3) = 1778 | no: the range assumed unchanged spacing in linewidths; corrected |
| D-03 | 14% at L = 10 | 14% | 70/(10 × 50) | yes |
| C-06 | 0.4, 1.3, 2.7 µA | 0.41, 1.29, 2.69 | (P/60 mΩ)^1/2 | yes |
| B-02 | 231 pH | 231 | 3.8e-6 × 2.068e-15/34e-12 | yes |
| A-07 | 13-20 mΩ | 13-20 | 5 + (4 to 7) + (4 to 8) | yes |

The Fig. 4 and Fig. 5 images and Fig. 6 of ref. 16 were looked at again; the values read agree.

## 3. Quotations

All 35 claim texts were matched against the paper's text: 32 exact, 3 (C-04, D-03, E-03) apart from numbers and symbols, and those three agree with the text by eye. None missing.

## 4. Consistency

claims.json was built from the registry and blocks after the changes. No difference between blocks, synthesis table and claims.json.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-05 | One channel is representative, Sec. IV says which case was measured, and a linear-in-power fit gives about 1 fW | yes, D-05 block | none: the abstract does not carry the restriction to one channel and to tone-power-dependent load | — |
| E-05 | Compatibility concerns the readout, not the cryostat background; "basic" and "≳" allow an order of magnitude | now added to the block and synthesis | kept Major; confidence High to Medium | — |
| E-04 | "It" is the system as built, which scales as ref. 6 shows; wider chips are future work | now added | kept Major; confidence High to Medium; range for wider chips corrected | — |
| E-01 | The paper calls the noise high and open, and no conclusion rests on the 15% | partly | severity Major to Minor; verdict unchanged | Sec. V, p. 4 ("somewhat high", "This is an open problem", footnote 5): a stated limitation; once the band is named the paragraph's conclusion stands |
| E-07 | Three demonstrated items are "several"; the paper lists the rest as open | no | verdict Partially Supported to Supported; severity Major to none | Sec. II and Fig. 1, Sec. IV and Figs. 4-5 (demonstrations); Sec. V (open items). The claim does not say that all challenges are solved, and the limits of D-05 and E-04 are already counted there |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-07 counted items the claim does not assert and repeated D-05 and E-04 | Supported | group_E, synthesis | E-07 | yes |
| 2 | E-01 rated Major although the paper states the limitation and no conclusion rests on it | Minor; moved to the minor findings; noted that higher-frequency values are lower bounds | group_E, synthesis, ref_16 | E-01 | severity only |
| 3 | E-04 channel range 170-600 assumed fixed spacing in linewidths, against ref. 7's own design | cases for three and ten times stated separately | group_E, synthesis | E-04 | no (confidence lowered) |
| 4 | E-05 lacked the authors' reply | added | group_E, synthesis | E-05 | no (confidence lowered) |
| 5 | D-03 and limits list relied on a recalled formula | cited to C-010, Eq. (2.35) | group_D, synthesis, citations | D-03 | no |
| 6 | A-03 listed an unverified source in its basis | removed from basis; marked unverified in synthesis | group_A, synthesis | A-03 | no |

Final sweep: no source was marked as an error. A search of the phase files found no remaining use of the recalled formula as a basis.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: ref. 12 (C-001), the fW-scale leakage estimate (D-01, Cannot Evaluate); ref. 13 (C-011), part of the paper's support for the optimum probe power (A-03 rests on C-009); ref. 14 (C-003), the paper's Qi requirement (mentioned in B-01); ref. 17 (C-014), one of two citations for wider chips (E-03 rests on C-007). No Major finding rests on an unverified source.
