# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has a result of error or could not open.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | — | — | — | — | — |

Valid: C-001 to C-009 (9 sources). Records: verify_citations.py matched C-001 to C-004, C-006, C-007 and C-009. C-005 shows a year mismatch (record 2021 online, volume 5 issue 2022): not an error. C-008 returned HTTP 429 in the batch run and matched on a repeat by identifier (the title differs only in subscripts). C-001 quotation and bound, C-002 (3.6 V, ON/OFF 1e7) and C-003 (above 4 V at ±6.5 V) were re-read in the saved source texts. C-006, C-008 and C-009 abstracts were re-read through OpenAlex and support what the review attributes to them. For C-004, C-005 and C-007 the recorded quotation was checked against the statement attached to it.

Not in the citations table because no finding cites their content: paper refs 31-36 (named in F-07 as not opened), Table 1 values of refs 15 and 57 (paper-internal), the brief web search behind F-04 (Low confidence), and the recalled Raman calibration in A-01 (marked as recalled).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, Fig. 6b bars | 43 counts, median about 2e5 | 43; median bin about 2e5 | 1+1+2+1+2+2+6+1+9+3+4+1+3+1+1+2+1+1+1 = 43; the 22nd falls in the 9-count bin; two missing devices cannot move it out | yes |
| D-04, Fig. 6c bars | 70 counts | 70 | 4+5+7+4+6+9+12+6+4+3+4+3+3 | yes |
| D-04, counts below 1e3 | about 26 | 20 wholly below, 6 in the straddling bin | 4+5+7+4; then 6 | corrected |
| D-04, "no reading reconciles" | — | labels offset by 2 would give 44 | 70 − 13×2 | no; corrected |
| D-07, Fig. 6a best device | 5.1e3 S/m; 17 A/m needed | same | 4 A/m × 5e-6 m / (2 V × 1.95e-9 m); 2.2e4 × 2 × 1.95e-9 / 5e-6 = 17.2 | yes |
| D-07, typical device and rank | "more than tenfold lower"; ranking unsupported | about 1.3e3 S/m, mid-range; best device third of 12 points | 1 A/m × 5e-6 / (2 × 1.95e-9) | rank statement corrected |
| C-03, F-02, 2·Ec·t | about 4.1 V, exceeded | 4.0 to 4.1 V; window at or slightly above | woken loops: −2.1 and +1.9 V (MFM), about −2.05 and +2.0 V (MFSM); Fig. 5e 4.55 V; Fig. 6d medians about +1.35 and −2.95 V, difference 4.3 V | wording softened |
| E-06, read currents | above transfer curves | holds at −3.8 and −4 V | Fig. 7f at 100 ns: 0.02, 0.085, 0.22 µA/µm; Fig. 7a at VG = 0, ±3.8 V: 0.012; Fig. 6a at VG = 0: up to a few 0.01 | yes; −3 V read is within device spread |
| E-04 | about tenfold below 1e6 | 12 times; 4 times below 1e2 | on/off 385 (1e2), 314 (1e4), 1208 (1e6), 97 (1e7) | yes; made exact |
| E-01 | neighbours about 1.2 times apart | 1.23 | 3.7e-3 / 3.0e-3 | yes |
| D-06 | 0.22 and 0.33 V/nm | same | 4.4/20; 3.6/11 | yes |
| A-04 | MFSM Pr about 6.7 µC/cm2 | about 6.6 | zero-voltage crossings of Fig. 1f | yes |
| B-05 | ratio near 6e3 | 6e3 | 3e-2 / 5e-6 | yes |

## 3. Quotations

build_claims.py compared all 40 claim texts with the paper text: 38 exact, 2 matching as words only (A-05, D-03), none missing. In A-05 and D-03 the difference is in symbols and exponents from text extraction; both were read against the paper text and agree. The D-07 claim text was replaced (section 6).

## 4. Consistency

claims.json was built from the registry and the scrutiny blocks after the corrections, and validate_review.py checks it against them. The synthesis table was updated to match it. No other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 | p24 reports a monoclinic rise; the orthorhombic fraction can rise too, at the expense of other phases | no | verdict Contradicted to Unsupported, confidence Medium; Major kept (assertive explanation of the annealing gain, used for the polarization argument) | p24, XRD paragraph: it does not say the orthorhombic fraction fell, so no inconsistency is shown; nor any rise |
| C-01 | The attribution is hedged and the conclusion does not rest on oxygen | partly | severity lowered to Minor | p7 ("may originate"), p15 ("can be attributed"; "do not necessarily result in p-type devices"), Conclusion p23: the paper's conclusions stand with oxygen read as a candidate cause |
| C-02 | Annealing and wake-up change hysteresis as polarization predicts; Fig. 3 is a proposal | yes | none; the abstract says "We demonstrate" | — |
| C-03 | Lower VDS injects too few holes to screen (p13); wake-up raises the window; scan rate has no effect (S4) | yes | wording corrected: lower VDS is shown only at ±3 and ±4 V; 0.5 V reads of pulsed states noted; bound "at or slightly above" | — |
| C-04 | p14 and p16-17 report negligible change with scan rate and stress time, before and after wake-up (S4, S5) | partly | severity lowered to Minor; verdict stays Cannot Evaluate | p14 and p16-17: the data are reported, only not supplied to this review, and the dominance question is carried by C-03 |
| D-04 | Count labels may be offset; the zero-gate ratio is not used by the conclusions | no | severity lowered to Minor; counts and wording corrected | Abstract, Conclusion p23 and Table 1 quote the maximum ratio (Fig. 6b, about 2e5), which stands without the zero-gate figure |
| D-07 | The best device would still rank high | no | kept Major (a typical device is mid-range and the plotted point is wrong); confidence Medium; claim text changed to the conductivity comparison | — |
| E-01 | 16 ordered, non-crossing traces are shown | yes | none | — |
| E-02 | The claim says 700 s, which is measured | yes | none; abstract and conclusion say non-volatile without the duration, and p5 says no decay over a very long time | — |
| E-04 | The paper reports the degradation at 1e7 (p20) | yes | reply added; nothing beyond 1e7 is measured and the conclusion says "beyond" | — |
| E-06 | Fig. 7f shows large changes after 100 ns at three amplitudes with resets; protocol in S7-S10 | partly | wording corrected (waveform "not in the main text"); Major kept: headline claim, read level unexplained | — |
| F-01 | "Wafer-scale" describes the material (title, p23) | partly | reply added; p6 also says wafer-scale FeFETs | — |
| F-02 | VDS = 2 V is stated in Results and the Fig. 6 caption | yes | none in severity; the abstract and conclusion omit the condition | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | XRD sentence treated as contradicting the phase claim | reworded, re-rated | group_A, synthesis | A-05 | yes: Contradicted to Unsupported |
| 2 | Severity above the rubric test | Major to Minor | group_C, group_D, synthesis | C-01, C-04, D-04 | no |
| 3 | "About 26" below 1e3; "no reading reconciles" | 20 plus 6; offset reading stated | group_D, synthesis | D-04 | no |
| 4 | D-07 claim text was a method sentence; ranking called unsupported outright | claim is now the conductivity comparison; rank of best and typical device stated | registry, group_D, synthesis | D-07 | no |
| 5 | "Exceeds" the ferroelectric limit; lower-VDS sweep range not stated | "at or slightly above"; ranges stated; 0.5 V reads noted | group_C, group_D, group_F, methods, synthesis | C-03, D-05, F-02 | no |
| 6 | Pulse delivery called undocumented | "not in the main text"; S7-S10 noted | group_E, methods, synthesis | E-06 | no |
| 7 | Endurance, wafer-scale replies missing | added | group_E, group_F | E-04, F-01 | no |
| 8 | Citation line "partial" with all 9 sources confirmed | "all" | synthesis, run.json | — | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none in the citations table. Some were read as abstracts only (C-004 to C-009). Recalled items (Raman calibration in A-01, checklist items marked as unverified judgement) are not counted as sources.
