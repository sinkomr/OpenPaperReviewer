# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error. One could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Deng et al., Appl. Surf. Sci. 607, 154937 (2023), ref 44 | metadata | could not open | none | stays unverified; no Critical, Major or Contradicted finding rests on it |

Valid: C-001 to C-009 and C-011 (10 sources).

Record lookup: all 11 records match. C-008 and C-009 first showed a year mismatch only because the reference text gave no year; the year was added. Titles of C-007 and C-010 were compared by hand.

Reopened in this phase from the copies Phase 4 read: C-001, C-002, C-003, C-004, C-008, C-009. C-005, C-006, C-007 and C-011 were not reopened; their recorded quotations bear on the statements attached to them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, I-1: D_it, 10 kHz and 2 MHz | 2.6e11, scatter 13% | 2.59e11, 12.7% | new digitisation of device H in Fig. S9 (PDF page 31), eq. (1), 28 um anode, td 5 nm | yes |
| C-02, I-1: D_it, 100 kHz and 2 MHz | 1.80e11, 2.7% | 1.81e11, 2.6% | same | yes |
| C-02: Fig. 2e (PDF page 10) | 1.81e11, 2.5% | 1.81e11, 2.5% | new digitisation | yes |
| C-02: correlation with Fig. 2e | 0.88 (100 kHz), -0.11 (10 kHz) | 0.93, -0.04; point-by-point rms difference 1.0% and 47% | same | yes: the match is with 100 kHz |
| C-02: effect of td from 0.5 to 8 nm | under 10% | -5% to +4% (10 kHz) | same | yes |
| C-01: capacitance ratio | 4.8 | 4.8 | 3.03/0.628 | yes |
| C-01: n- layer capacitance and depletion voltage | 2.7e-13 F, 2.6 V | 2.70e-13 F, 2.63 V | eps A/d; q N d^2/(2 eps) | yes |
| B-03: n from the floor step | 1.48 | 1.48 | 0.04/(0.02585 ln(2.3/0.81)) | yes |
| D-02: factor against earlier device D | 4.4 | 44 | device D's rectification ratio and reverse current give 6.48e4 x 1.08e-7 = 7.0e-3, not the tabulated 6.99e-2 | no: corrected |
| D-03: consistent definitions | 13x and 29x | 112/8.86 = 12.6; 467/16.3 = 28.7 | (5 - 3.80)/1.07e-2; 5/1.07e-2 and 5/0.307 | yes |
| D-01 | 21.7 | 21.7 | 1.86e6/8.56e4 | yes |
| B-05 | 1.0e-12 A | 1.02e-12 A | 1.65e-7 x 6.16e-6 | yes |
| B-07: device J | 4.61 | 4.61 | 2.56/0.555 | yes |

Fig. S6 and Fig. S12 values behind B-03, A-05, E-03 and E-05 were looked at again and agree. Fig. S9 is on PDF page 31; page 32 holds Table S1.

## 3. Quotations

All 33 claim texts were matched against the paper's text mechanically: 30 exact, 2 as words only (A-03, B-01) and 1 not found (D-06). All three were checked by hand and are verbatim; line breaks and symbols explain the misses. The quotation from pp. 13-14 added to E-05 was checked by hand.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. The synthesis table was updated for every changed claim; no other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 | The frequency in the text is a slip; 100 kHz gives the same low value, below the earlier 3.14e11 | partly | none: stays Contradicted, Critical; neither number is shown to measure interface states | — |
| C-01 | A depleted n- layer should give flat capacitance | partly | answered with evidence: flatness is no longer offered as a fault; the five-fold dispersion carries the verdict | — |
| A-05 | Less hysteresis and lower D_it show better passivation (p. 11) | yes | none: D_it fails and hysteresis is confounded | — |
| B-03 | The claim only reports the minimum of a bias-dependent analysis | partly | severity lowered, Major to Minor | Abstract and Conclusion (p. 15) state the results without any ideality factor, so they stand without it |
| D-02 | Table 1 compares representative diodes, and the factor holds against the earlier set | no | verdict raised to Supported | p. 11 and Table 1 name the pair; ref 35's other devices give 19x to 44x |
| D-03 | Each value is as tabulated in its own work | yes | none: the definitions differ by about a factor of three | — |
| D-04 | 1.55 is the value the earlier paper itself presents | no | verdict Contradicted to Unsupported; severity Major to Minor | p. 11 cites the previous study for 1.55, which it does give; Conclusion (p. 15) does not use n |
| E-03 | The maps are shown at the same scale and the Ga and N edges are plainly sharper (Fig. S13) | yes | none: no quantified profile of the earlier sample | — |
| E-05 | "Across the interface" means diamond to GaN; intermixing is local to O and Al | no | verdict Contradicted to Partially Supported; severity Major to Minor | pp. 13-14 localise the intermixing to O and Al near the interlayer; the Conclusion's "substantially suppressed" statement is judged under E-03 |
| F-01 | p. 12 already says the contact alone may not explain the gain | yes | none: the Conclusion states the causes without that caveat, and other changes are not listed | — |
| F-02 | Two of the three listed changes are interfacial | yes | none: GaN doping, thickness and membrane release also changed | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-02 used an earlier-device current that is inconsistent with the same table's rectification ratio (4.4x) | Read as 6.99e-3; factor 44x; 4.4x removed everywhere | group_D, synthesis, methods, ref_35, citations | D-02 | yes: Partially Supported, Major to Supported |
| 2 | B-03 severity above what the rubric's test gives | Major to Minor | group_B, synthesis | B-03 | severity only |
| 3 | D-04 rated Contradicted although the cited paper gives 1.55 | Unsupported, Minor | group_D, synthesis | D-04 | yes |
| 4 | E-05 rated Contradicted without the main text's narrower reading | Partially Supported, Minor, Medium | group_E, synthesis | E-05 | yes |
| 5 | A-04 rated Contradicted: the line assignment is wrong, but nothing is inconsistent with single crystals | Unsupported, Minor | group_A, synthesis | A-04 | yes |
| 6 | Flat capacitance presented as evidence against C-01 and C-02 | Said to be expected for a depleted layer; reasoning reworded | group_C, synthesis, methods | C-01, C-02 | no |

Final sweep: after corrections, a search of the phase files found no remaining use of the 4.4x factor outside this log, and no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (ref 44). E-08 says it was not read; no verdict depends on its content.
