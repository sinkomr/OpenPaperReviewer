# Phase 5: Methods deep-dive

## Topic 1: FFA-SWAP sequence and flux control

**What the paper does.** DC flux sets the spectroscopy frequency; short net-zero, predistorted fast pulses move the qubit to the sweet spot for preparation and readout (p. 2, Fig. 2a).

**What standard practice requires.** Distortion characterised on the time scales used [C-006].

**Assessment.** Sound in design: the delay no longer depends on long-pulse calibration, and data are shown in 0.1 MHz steps to 1 ms. Gap: no drift or stability record over a sweep, which is what limits a 0.1 MHz axis, and no comparison with the long-pulse sequence.

**Claims affected.** A-04, A-05, B-05.

**What would close it.** Time-stamped repeats of one chevron; a side-by-side run.

## Topic 2: Fitting, acceptance and selection

**What the paper does.** Seven-parameter fit per slice, seeded from a periodogram or by hand; accepted when each standard error is below its value; refit with one time constant when Γv/σ < 1 (S1).

**What standard practice requires.** A stated significance or false-alarm criterion for a detected oscillation [C-010], and a count of candidates rejected.

**Assessment.** Weighted fits, a BIC check and a residual plot are good practice. Gap: a 1σ-level filter, no non-oscillatory null, unstated candidate selection, manual seeding without a count.

**Claims affected.** B-03, C-04.

**What would close it.** ΔBIC against a non-oscillatory model for every chevron, and the same pipeline run on off-resonant windows to measure the false-positive rate.

## Topic 3: Dressed-state analysis across detuning

**What the paper does.** Resonance slice picked from ωosc, Γrelax or Γosc; T1TLS from that slice alone (S1, S2).

**What standard practice requires.** A global fit of the detuning dependence [C-008].

**Assessment.** The resonance relations are correct. Gap: eq. S2 is drawn through one point rather than fitted and misses several others; which criterion picked each resonance is chosen case by case.

**Claims affected.** B-05, B-06, C-01.

**What would close it.** Global fit of fTLS and 2g per chevron, with χ².

## Topic 4: Reference dephasing rate

**What the paper does.** 1/T2* from 1/f flux noise anchored to one Ramsey value (S3); three anchors compared.

**What standard practice requires.** Measured T2* at the same qubit and bias [C-009 for the linear and quadratic regimes].

**Assessment.** Showing three anchors and calling the truncated estimate an upper bound are sound. Gap: the anchoring data are absent.

**Claims affected.** D-01, D-02, D-03, D-05.

**What would close it.** Per-qubit T2* table.

## Topic 5: Uncertainties and scatter

**What the paper does.** Per-point error bars, fit standard errors, propagation into T1TLS and Γv.

**What standard practice requires.** Stated error model (shots, readout correction) and complete propagation.

**Assessment.** Mostly sound. Gaps: the error-bar definition and shot number are not stated; the long-delay residuals in Fig. 3(a) are identical near −0.2σ for about nine points, less scatter than the bars imply; the Fig. 4 caption and S1 differ on whether T1Q uncertainty is propagated; the quoted ± 3 µs on 16 µs does not follow from the quoted inputs.

**Claims affected.** B-04, C-02.

**What would close it.** Shot number, readout processing, error formula.

## Topic 6: Availability

**What the paper does.** No data or code statement. A related patent application is mentioned.

**What standard practice requires.** Data and analysis code, or a reason.

**Assessment.** Gap: the headline statistics can only be checked by digitising figures, as this review did.

**Claims affected.** B-03, D-01.

**What would close it.** A per-chevron table (frequency, 2g, Trelax, Tosc, T1Q, T2*) and the traces.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | Topic 6 |
| P-2 | uncertainties and calibration | departs | C-02, D-03; Topic 5 |
| P-3 | nulls and measured alternatives | departs | A-05, B-03; Topic 2 |
| P-4 | processing described, raw shown | not enough detail to tell | Topic 2 |
| P-5 | conclusions matched to results | departs | A-01, B-02, D-01 |
| P-6 | internal consistency | departs | B-06, C-02, C-05 |
| P-7 | selection rules and scatter | departs | B-03; Topics 2, 5 |
| P-8 | false-alarm test | departs | B-03 |
| P-9 | detuning dependence | departs | B-05, D-08 |
| P-10 | measured reference dephasing | departs | D-01, D-03 |
| P-11 | flux distortion characterised | not enough detail to tell | Topic 1 |

## Effect on verdicts

No verdict changed.
