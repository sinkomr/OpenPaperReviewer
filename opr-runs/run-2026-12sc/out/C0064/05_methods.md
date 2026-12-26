# Methods deep-dive

## Topic 1: Resonator loss spectroscopy and thickness scaling

**What the paper does.** TLS-saturation fits of Q_int vs power and temperature, then Q_TLS,0 vs p_MS (pp. 13–17).

**What standard practice requires.** Stated model, participation inputs and propagated errors.

**Assessment.** Sound model and a useful re-exposure control. Gaps: participation of the evaporated layers is not listed, quoted uncertainties of the Ta2O5 tangents are smaller than their inputs allow, and two plotted values in Fig. 1c differ from the text.

**Claims affected.** A-02, A-04, A-07.

**What would close it.** Table of participations and the fit behind Fig. 1c.

## Topic 2: Coherence statistics and selection

**What the paper does.** ≥23 h per qubit, averages and maxima (Table 1); traces removed for poor fitting (Fig. 2 caption).

**What standard practice requires.** Stated rejection rule and counts; maxima labelled as such.

**Assessment.** Sound: long series, 14 devices, a second device set at other junction conditions shown openly. Gap: no rejection rule or count; T2E vs frequency is called independent without a test.

**Claims affected.** B-01, B-03, C-04, C-06.

**What would close it.** Rejection criteria and numbers per qubit.

## Topic 3: Baselines for improvement claims

**What the paper does.** Compares Q and loss with Ref. [14]; states noise is reduced.

**What standard practice requires.** A measured reference on the same quantity [C-001].

**Assessment.** Loss: resonator baseline present. Noise: no baseline. Reviewer calculation from Table 1: 1/Tφ = 1/T2E − 1/(2 T1) is 1.9×10^2 to 6.7×10^3 s^-1, median 7×10^2 s^-1.

**Claims affected.** C-01, C-05.

**What would close it.** Treated and untreated chips through one junction deposition, with Ramsey and echo series.

## Topic 4: Charge sensitivity in gates

**What the paper does.** Reports charge dispersion and parity switching for noise, not in the gate budget.

**What standard practice requires.** An error budget that includes known frequency uncertainty.

**Assessment.** Gap. Reviewer estimate (square π/2 pulse, static detuning Δ = 2πδf): average infidelity ≈ 0.135 (Δ t)^2. For Q5, δf = 26 kHz (half of 52 kHz), t = 48 ns: Δt = 7.8×10^-3, error 8×10^-6 at maximum splitting and about 4×10^-6 averaged over offset charge (cos^2). This is a third of the reported error budget. The transmon dispersion formula (recalled, not checked against a source) reproduces 52 kHz for Q5 and gives about 160 kHz for Q1, hence up to about 8×10^-5 at 48 ns. The estimate ignores pulse shape; it scales as (δf t)^2. It does not change measured errors, which already include it, but it limits the design rule of lowering E_J/E_C.

**Claims affected.** B-05, C-03, E-01.

**What would close it.** RB repeated while tracking the parity splitting.

## Topic 5: Randomized benchmarking analysis

**What the paper does.** 100 circuits × 100 averages, 3–6 repeats, depths to 7000 (p. 38); no fit function or asymptote reported.

**What standard practice requires.** F = A p^m + B with A, B absorbing preparation and measurement errors [C-004]; with leakage a second exponential may be needed [C-005]; coherence measured in the same session, as in [C-002].

**Assessment.** Gap. The decay falls only to 0.75, so B is poorly fixed. Reviewer refit (digitized points): B free 1.23×10^-5 (B = 0.25); B = 0.5: 2.0×10^-5; m ≤ 6000 with B free: 2.2×10^-5 (B = 0.54). The points at 6500 and 7000 lie about 0.02 and 0.01 below the trend of the rest. The leakage RB data could justify a B below 0.5, but no fit is shown: a steady state shared over three levels would give 1/3, hence about 1.4×10^-5. Down-weighting the deep points (reviewer) gives 1.3×10^-5 with B free, 2.0×10^-5 with B = 0.5 and 2.2×10^-5 for m ≤ 6000. Sound: repeats, purity and leakage RB, automated calibration, stated gate normalization.

**Claims affected.** E-01, E-02, E-03.

**What would close it.** Fitted A, B, p for every run; deeper sequences; the asymptote measured.

## Topic 6: Noise spectroscopy and the trajectory model

**What the paper does.** Three methods on two qubits, jump removal, joint fit, envelope prediction (pp. 29–35).

**What standard practice requires.** Stated filter assumptions, robustness to processing parameters.

**Assessment.** Largely sound and unusually complete: assumptions listed, step-threshold and window sensitivity tested, separate against joint fits (Table 8). Gaps: the line-grouping threshold uses the measured T2R; an unexplained Ramsey floor; CPMG and spin locking differ near 1 MHz.

**Claims affected.** D-02, D-07.

**What would close it.** Envelope prediction with trajectory-only parameters.

## Topic 7: Availability

**What the paper does.** Data and code on request (p. 6).

**What standard practice requires.** A repository for headline data.

**Assessment.** Gap: the RB and coherence data cannot be checked without a request.

**Claims affected.** E-01.

**What would close it.** Deposit raw RB, T1/T2 series and analysis code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 7 |
| P-2 | uncertainties and propagation | departs | A-04; Topic 1 |
| P-3 | baselines and controls | departs | Topic 3 |
| P-4 | processing described and robust | departs | Topics 5, 6 |
| P-5 | evidence for record claim | departs | E-01, E-02 |
| P-6 | internal consistency | departs | A-02, B-05, E-05, E-08, E-10 |
| P-7 | samples, exclusions, selection | departs | Topic 2 |
| P-8 | RB fit and asymptote | departs | Topic 5 |
| P-9 | decay model with leakage | not enough detail to tell | Topic 5 |
| P-10 | coherence during gate runs | departs | E-05, E-08 |
| P-11 | noise baseline | departs | Topic 3 |
| P-12 | prediction independent of data | departs | D-07 |

## Effect on verdicts

No verdict changed.
