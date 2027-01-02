# Methods deep-dive

## Topic 1: Spectroscopy of the pumped cavity

**What the paper does.** Two-tone maps against pump power (Fig. 2), single-tone and locked fast traces (Fig. 3), Lorentzian fits with polynomial background and Fano rotation (SM VIII).

**What standard practice requires.** Above bifurcation the signal and idler share the cavity linewidth where the Eq. 9 root is real [C-001]; a fit to a mode with gain normally uses the complex response.

**Assessment.** Sound for identifying the branch; gap for linewidth and gain. Fig. 2a and the fitted curve of Fig. 11 show the mode structure clearly. Probe power, pump power for Fig. 3b and the normalization of |Delta S21| are not given; the locked fit values sit about 7 MHz above the Fig. 3b colour maximum; 7.6 MHz and 15 MHz linewidths are not reconciled.

**Claims affected.** B-03, B-04, C-02.

**What would close it.** Complex two-mode fits overlaid on raw traces, with all powers stated.

## Topic 2: Allan deviation

**What the paper does.** Overlapping Allan deviation of fitted frequencies (Eq. 14), 500 unlocked and 100 locked samples.

**What standard practice requires.** Measure the instrumental contribution and record long enough for the longest tau [C-002].

**Assessment.** Sound computation, gap in interpretation. This review recomputed the Allan points from the plotted frequencies and they agree with Fig. 3c, so the estimator used is the standard one; Eq. 14 as printed puts the square inside the inner sum (typographical). Gaps: no error bars, no floor measurement, unequal record lengths, locked curve stopped at 6 s although 100 samples allow about 10 s (0.196 MHz there, very uncertain).

**Claims affected.** C-04, C-05, C-06, C-07.

**What would close it.** Longer matched records, error bars, a reference resonator measured the same way.

## Topic 3: Power-law noise model

**What the paper does.** Fits white, 1/f and Brownian frequency noise and a phase-like 1/tau term (Eqs. 16-27, Fig. 13, Table I).

**What standard practice requires.** Independent processes add in power spectral density, hence in Allan variance (Eq. 18 of the paper is linear in S).

**Assessment.** Gap. The fitted total is the linear sum of the component deviations (C-10). Table I's Brownian ratio is wrong (C-11). Eqs. 19, 20 and the pink plateau of Eq. 22 are each sqrt(2) larger than Eq. 18 gives (white: C/sqrt(2 tau); Brownian: C sqrt(tau/6); pink plateau 0.47 C); this is a common factor and does not change ratios. Eq. 23 defines the function usually written Cin, not Ci. Eq. 8 has Delta_p where Delta_p^2 is needed. A periodic band near 1.6 Hz is not considered (C-07).

**Claims affected.** C-07, C-08, C-09, C-10, C-11.

**What would close it.** Refit in variance, after looking at the spectrum of the frequency series.

## Topic 4: Controls and baseline

**What the paper does.** Compares an unlocked single-tone record with a locked two-tone record.

**What standard practice requires.** A comparison in which feedback is absent but the drive is present.

**Assessment.** Gap. The reduction is large enough to be visible, but the baseline conditions are not fully stated, its mean (6.725 GHz) differs from the stated 6.759-6.76 GHz, and no pumped, unlocked control or repeat exists. The flux-insensitive reference resonator (SM X) was available as a measurement-noise control.

**Claims affected.** B-05, C-04, C-06.

**What would close it.** Interleaved pump-on/pump-off records at matched probe power, repeated, plus the reference resonator.

## Topic 5: Calibration, model and simulation

**What the paper does.** Fits K_c from branch frequencies; simulates sinusoidal modulation at one operating point (SM XI, XII).

**What standard practice requires.** Independent power calibration; simulation at the measured operating point.

**Assessment.** Gap. K_c is degenerate with line attenuation (A-01); Eq. 1 with g = 1 MHz does not give it (A-02); the simulation is at 6.668 GHz, not the measured locked frequency (D-01); the adiabatic formula is used beyond its range (D-03). Sound: this review reproduced the Fig. 12e roll-off from the linearized equations.

**Claims affected.** A-01, A-02, D-01, D-03, D-04, D-07.

**What would close it.** Power calibration; simulation and data compared across pump powers.

## Topic 6: Availability

**What the paper does.** No data or code statement. SM gives fabrication and set-up detail.

**What standard practice requires.** Data and analysis code in a repository (checklist cards C-AVAILABILITY).

**Assessment.** Gap for data and code; sound for device description.

**Claims affected.** None.

**What would close it.** Deposit the traces and fit and Allan scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | code or repeatable analysis | departs | Topic 6 |
| P-3 | consistent values across paper | departs | B-03; Topic 4 |
| P-4 | recomputable numbers | departs | C-11, A-02, D-07 |
| P-5 | figures match text | departs | C-08, C-09 |
| P-6 | separate data in panels | complies | Fig. 11 states reuse of Fig. 2 |
| P-7 | pumped unlocked control | departs | Topic 4; B-05 |
| P-8 | alternatives measured | departs | B-05, C-07 |
| P-9 | independent support | complies | B-01 (maps and time records) |
| P-10 | conclusions matched to results | departs | D-04, C-06 |
| P-11 | processing described | not enough detail to tell | Topic 1 |
| P-12 | raw data shown | complies | Fig. 3a,b |
| P-13 | robust to processing | not enough detail to tell | Topic 1 |
| P-14 | record count and length | departs | Topic 2 |
| P-15 | uncertainties on effects | departs | C-04, C-10 |
| P-16 | choices disclosed | departs | Topic 2 |
| P-17 | scatter plausible | complies | recomputation, Topic 2 |
| P-18 | uncertainty propagation | departs | A-01, C-10 |
| P-19 | power calibration | departs | A-01 |
| P-20 | floor measured separately | departs | C-05, C-06 |
| P-21 | variances added | departs | C-10 |
| P-22 | periodic lines checked | departs | C-07, C-03 |
| P-23 | linewidth against theory | departs | B-03 |
| P-24 | simulation at measured point | departs | D-01 |

## Effect on verdicts

No verdict changed.
