# Verification log

Done in a fresh context: yes (a separate agent with the phase files and the review files, not the reasoning that produced them)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002, C-003 (as used together in I-2, D-07, Topic 5) | Muttalib and Woelfle; Hazra et al. 2017 | full text; abstract | error | unsupported | The two were cited as both saying the correction to the anomalous Hall conductivity vanishes. C-003 says it vanishes for the anomalous Hall resistivity, which is a different statement and supports correcting rho_xx only. Statements rewritten; D-07 re-judged |
| C-011 | Mahat et al. 2021 | metadata | could not open | — | Kept as unverified; only its title is relied on (D-09, references) |
| C-012 | Kao et al. 2011 | none | could not open | — | Kept as unverified; values known only through C-005 |

Added in this phase: C-016 (Kitagawa 2022, arXiv copy), to test the paper's own support for its resistivity.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-013, C-014, C-015, C-016 (14 sources; C-002 and C-003 for the statements as corrected). Record lookup on `citations.json`: 15 match, 1 has no identifier (C-010, a software table read locally). Record lookup on the paper's 55 references repeated: 53 match, 2 mismatch, as recorded. Quotations from full-text sources were matched mechanically against the PDFs (the C-001 quotation was corrected to match). Abstract quotations (C-003, C-006) re-fetched from OpenAlex.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-07 | Eq. 1 reproduces 5 and 300 K | rho0 29.82 (0 kOe), 27.65 (90 kOe); 5 K 29.36, 27.29 | numerical Bloch-Grueneisen integral, rho0 fixed at 300 K | yes |
| C-08 | +0.46 at 5 K, +3.5 at 300 K; 29.8 | same | 0.204 sqrt(T) | yes; but the sign of the correction relative to the data depends on where it is set to zero: zero at 300 K gives 26.3 at 5 K, 27.1 at 100 K, 29.4 at 200 K, close to Fig. 3c |
| D-07 | 979, 790 S/cm | 978, 791; 1017 with zero at 300 K | 0.703e-6 / rho^2 | yes |
| D-06, D-08 | 819 S/cm, 2.40 %, 2.62 % | 818, 2.40 %, 2.62 % | Eq. 4 and ratio | yes |
| C-02 | six times; 25 S/cm at 170 uOhm cm | 5.5-6.5; 24 S/cm; 141 S/cm if the error is in thickness | 819 (29.3/170)^2 and 819 (29.3/170) | partly: 25 holds only for a spacing or width error; corrected |
| C-02, literature | about 170 (room temperature), 160-190 (low temperature), 110-130 calculated | 172; 163 and 186; 109 and 130 | read from Fig. 3 of arXiv:1907.09731 | yes |
| C-06 | 230 S cm^-1 K^-1/2; 50-150 times | 229; 47-149 | gamma/rho0^2; estimate 1.5-4.9 for D = 0.3-3 cm^2/s | yes (the prefactor remains recalled) |
| C-06 | Co2FeSi upturn at most about 0.05 uOhm cm | about 0.02 | inset of Fig. 2(d) of arXiv:1803.05590 | yes |
| E-02 | R = 7.2 + 0.29 rho; 11.4 + 0.0049 rho^2 | 7.4 + 0.283 rho; 11.5 + 0.0049 rho^2 | least squares on points read from Fig. 4e | yes |
| E-03 | 0.063 sigma_xx - 1370; exponent 2.8 | 0.0633, -1379, 2.77 | least squares on points read from Fig. 4f | yes |
| E-04 (added) | c term 60-75 % at 5 K; R^2 0.83, 0.97; exponent of sigma_AH/Msp about 1.5 | 62 %, 76 %; 0.83, 0.97; 1.47 | fit of R_AHE/rho^2 against 1/rho^2, values from Figs. 3 and 4 | new |
| F-04 | F(100) 1.21 fm, F(110) 11.7 fm | 1.208, 11.73 | scattering lengths of C-010 | yes; stated occupancies are consistent with the composition |
| F-02 | (100) at 29.8 degrees | 29.8 | 2 asin(1.48 / (2 x 2.877)) | yes |
| D-04 (sampled) | 2.4 uOhm cm | 2.4 | 6e-5 x 4e4 | yes |
| D-05 (sampled) | (1.0-1.3)e-4 | 0.99-1.32e-4 at 6-8 g/cm^3 | 0.703 / (4 pi M) | yes |
| E-06 (sampled) | 3.4e4, 3.1e4 | 3.41e4, 3.14e4 | 1/rho | yes |

## 3. Quotations

All 44 claim texts were matched against the paper's text: 41 exact, 3 as words only (A-03, C-08, E-06: symbols and superscripts lost in text extraction; checked by eye against the paper's text), none missing.

## 4. Consistency

No differences between the scrutiny blocks and the synthesis table were found before the corrections. `claims.json` was built from the registry and blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-04 | The paper notes M(T) matters; rho_AH/Msp rises with rho, and a Tian-Ye-Jin form gives a large term tied to static disorder | no | answered with evidence; confidence High to Medium, severity kept Critical: one residual resistivity cannot isolate skew scattering or antisite disorder | — |
| F-01 | Neutron data show partial B2 order, so antisite disorder is present | partly | verdict to Partially Supported, severity Critical to Major | Sec. 2.3 (neutron), Fig. 6a: the (100) line and the partially ordered B2 structure. Presence of site disorder survives; only its inference from the upturn fails |
| C-08 | The correction is set to zero at 300 K, as in refs. [16] and [35]; a constant is absorbed in rho0 | no | verdict Contradicted to Unsupported, confidence High to Medium, severity kept Major | Fig. 3c (curves meet at 300 K); Eq. 1. The reply explains the curve but not the level of 27 uOhm cm, which rests on the unstated reference |
| D-07 | Same; and ref. [16] finds no correction to rho_AH | no | verdict Contradicted to Unsupported, confidence to Medium, severity kept Major | Fig. 3c; Sec. 2.3 citing [16] |
| D-08 | 920 is a typing slip for another value | yes | none | — |
| C-02 | Similar values are reported for other alloys [4, 8]; the anneal changed the microstructure | partly | answered with evidence (C-016; [8] unread) | — |
| C-06 | Field independence and T^1/2 form are the usual test | yes, compatible but size unexplained | none | — |
| C-10 | "Spin disorder" may be static, not thermal | partly | answered with the paper's own fit; severity kept | — |
| A-01 | The conclusion says "BCC phase dominated" | yes | none; the abstract's "single-phase" still has to be narrowed | — |
| D-10 | Large compared with the HEAs in Fig. 5 | yes | none | — |
| G-02 | "Promising" claims only a prospect | partly | severity kept Major: rubric rule for a headline claim that stands only in narrower form | — |
| E-02, E-03, E-05, F-06 | Linear plots support skew scattering | yes, after the E-04 addition | E-05 confidence High to Medium | — |
| F-03 | Fractions are refinement results; no conclusion uses the numbers | no | severity Major to Minor | Sec. 3: "BCC phase dominated" and "partial B2 ordering" hold without the 77/19 split |
| F-04 | Partial order is shown by the superlattice line whatever the exact occupancies | no | severity Major to Minor | Fig. 6a and Sec. 3: "antisite disorder originates from the partial B2 ordering" rests on the existence of order, not on the five values |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The corrected resistivity was said to contradict Eq. 1; a zero of the correction at 300 K reproduces it approximately | Rewritten; figure redrawn with the third curve | group_C, group_D, 05, 06, figure, ref_35 | C-08, D-07, D-08 (text only) | C-08, D-07: Contradicted to Unsupported |
| 2 | C-003 cited for a vanishing correction to the conductivity; it concerns the resistivity | Statements separated | group_D, 05, 06 | D-07 | see 1 |
| 3 | Skew test applied to sigma_AH without normalizing by magnetization; the favourable re-fit was not reported | Added to E-03, E-04, E-02 and synthesis | group_E, 06 | E-02 to E-05 | no; confidence of E-04, E-05 lowered |
| 4 | F-01 rated as failing although site disorder is shown | Re-rated | group_F, 06 | F-01 | Unsupported to Partially Supported |
| 5 | F-03, F-04 rated above the rubric's test | Major to Minor | group_F, 06 | F-03, F-04 | no |
| 6 | "Same Hall resistivity" estimate of 25 S/cm did not say which geometry error it assumes | Both cases given | group_C, group_D, 06 | C-02, D-10 | no |
| 7 | An unsourced remark on the homogenization temperature used in the literature; a garbled sentence in C-02 | Removed and rewritten | group_C | C-02 | no |
| 8 | The paper's support for its resistivity ([4, 8]) was not addressed | Added with C-016 | group_C, 01, 06, citations | C-02 | no |
| 9 | C-10 lacked the check against the paper's own fit | Added | group_C | C-10 | no |
| 10 | The C-001 quotation was not verbatim (a subscript dropped) | Restored | citations | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source for a statement marked above as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (the reading of ref. [6] as a Heusler-alloy study, from its title; D-09 and the references section) and C-012 (the literature resistivity values of C-02 are read from a secondary plot in C-005). No Critical finding or Contradicted verdict rests on either. Recollections not checked in a source and marked as such: the Altshuler-Aronov prefactor (C-06) and the statement that the interaction cutoff is set by elastic scattering (C-08). The original work on the Tian-Ye-Jin form was not opened.
