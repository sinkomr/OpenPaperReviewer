# Verification log

Done in a fresh context: no (no sub-agent tool was available; the whole method, including this phase, was run by one agent, so this check is not independent)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Yamauchi et al. | metadata | could not open full text | none found | marked unverified; statements resting on it are flagged |
| C-010 | Strassle et al. | metadata | could not open full text | none found | marked unverified |
| C-011 | Vanko et al. | metadata | could not open full text | none found | marked unverified |

Valid: C-001, C-002, C-003 (full text), C-004, C-005, C-006, C-007, C-009 (abstract) (8 sources).

Two problems lie in the paper's own reference list, not in the review's citations: ref 16 carries a record that is a different paper, and ref 18 has no record. Both are reported as findings.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02 neutron cell volumes | 493.3 / 468.3 / 447.8 / 429.8 A^3 | same | a*b*c from the stated lattice parameters | yes |
| A-02 XRD volumes | tabulated V | same at all six pressures | product of cell edges | yes |
| A-02 inferred pressures | 3.9 / 6.2 / 10.3 GPa | 3.93 / 6.21 / 10.28 | interpolation of XRD V(P) | yes |
| A-02 chord V at 7.7 GPa | 441.3 | 441.3 | linear chord | yes |
| E-03 midpoints | 6.5 +/- 1.0, 9.0 +/- 0.8 GPa | same | midpoints of bracketing pressures | yes |
| D-04 S suppression | 47 / 70 / 56 / 76 / 86 / 85 % | same | 1 - S/S0 | yes |
| E-01 resistivity drop | 3.1 % at 7.5 GPa, 59 % at 8.2 GPa | same | from the curves read off Fig. 4 | yes |
| D-04 S at 4 muB scale | 1.2 / 1.76 / 0.96 / 0.8 / 0.56 / 0.6 muB | same | 4 muB x S/S0 | yes |
| F-01 moment difference | 0.357 muB = 1.77 sigma | same | difference over quadrature esd | yes |

## 3. Quotations

All 31 claim texts were compared with the paper text and are verbatim after one fix (F-03 superscripts). Every other paper quotation used in the review was also found verbatim. Citation quotations were compared with the source texts; all matched except C-002, where pdftotext interleaves the two columns. The sentence "the ordered moment jumped to 1.24(5) muB" is in the paper and was kept.

## 4. Consistency

Verdict, severity, confidence and blocked_by of all 31 claims match between the scrutiny blocks, the synthesis and `claims.json` (31 of 31).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| F-01 | pressure uncertainties of the neutron and transport runs overlap | yes, A-02 and F-01 | none |
| F-02 | zero resistance is not needed to show bulk-type onset | yes, E-01 | none |
| E-01 | earlier DAC work also lacked zero resistance | yes, noted as a limit shared with the literature | none |
| E-02 | onset criterion is conventional | yes | none |
| E-03 | overlap is defined from midpoints with their stated spread | yes, with the 7.85 GPa lower bound | none |
| C-02 | non-monotonic S/S0 reflects noise | yes, D-04 | none |
| D-03, D-04 | IAD calibration is standard | yes, Vanko basis unverified | none |
| A-01 | SI limits are normal | yes, Cannot Evaluate retained | none |
| A-02 | XRD and neutron media differ; the chord is crude | yes, 7.7 GPa figure given as an upper bound | none, verdict kept |
| F-03 | phase separation is only one reading | yes | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-03 quote lacked superscripts | restored | registry, group_F, claims.json | F-03 | no |
| 2 | A-02 sigma figure wrong | restated as 2.8 to 4.7 sigma | group_A | A-02 | no |
| 3 | C-02 text mentioned "same group" | removed | group_C | C-02 | no |
| 4 | F-01 misdescribed Zheng 2022 | now says no order detected at 11.7 GPa, weak stripe phase not excluded | group_F | F-01 | no |
| 5 | G-01 unsupported sentence on Materne | removed | group_G | G-01 | no |
| 6 | Rint range | corrected to 0.06 to 0.13 | 05_methods | none | no |
| 7 | synthesis counts | now "six headline claims" and "three in full text and five at abstract level" | 06_synthesis | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008, C-010, C-011. These support G-01's 24 K attribution, A-02's Pb equation-of-state range and D-03's Vanko basis.
