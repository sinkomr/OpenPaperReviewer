# Phase 5: Methods

## Topic 1: cw-ODMR, derivative fitting and responsivity

**What the paper does.** Contrast spectra are differentiated numerically, fitted with derivative-of-Voigt functions, and the maximum of |dC/dB0| is taken as responsivity (App. B 2, Eqs. B11-B17).

**What standard practice requires.** Sensitivity needs slope, detected rate and noise at the operating point [C-008] [C-009]; fit errors should account for correlated points and repeatability.

**Assessment.** Sound: the closed form for the maximum slope (Eq. B17) is correct and Table IV reproduces; fit parameters, residuals and errors are given. Gap: no noise measurement; unweighted fit to differentiated data with correlated noise; one scan per condition; Eq. (B16) lacks 1/π (no numerical effect); two Table III rows do not match Fig. 12b; plotted field spacing is twice the stated step.

**Claims affected.** D-01, D-02, D-07, D-09, D-10, D-12

**What would close it.** Noise spectral density or Allan deviation at each operating point; repeated scans; regenerate tables and figures from one script.

## Topic 2: RF drive chain and calibration

**What the paper does.** Two antennas, a signal generator, an SLP-15+ filter and an amplifier; RF power quoted in dBm; B1 about 54 µT assumed from an expected Rabi frequency (Sec. II B, III A).

**What standard practice requires.** The drive amplitude at the sample should be measured, and the response of the chain stated at each frequency [C-008].

**Assessment.** Gap: no Rabi measurement; drive loss of the low-pass filter at 17.2 MHz not stated; a reviewer estimate from the power-dependent shift of f2,2 gives about 33 µT at 15 dBm, against 54 µT assumed. RF amplitude noise moves the f2,2 resonance and is not treated.

**Claims affected.** A-03, A-04, D-02, E-06

**What would close it.** Measured B1 against dBm at both frequencies (Rabi oscillations or a fit of shifts), and the filter and amplifier transfer.

## Topic 3: Samples, controls and comparisons

**What the paper does.** Natural-abundance and purified samples differ in dose, anneal, substrate, antenna, power and laser (Sec. II). DQ responsivity is measured in the purified sample only.

**What standard practice requires.** A comparison that isolates isotopic content changes only that [C-005].

**Assessment.** Gap: isotope effect confounded; no unirradiated or substrate control; no filter on/off comparison for the harmonic lines.

**Claims affected.** A-02, B-04, B-06, F-04

**What would close it.** Matched pair of samples measured on one setup.

## Topic 4: Floquet, Schrieffer-Wolff and line assignment

**What the paper does.** Effective Hamiltonians are derived for multiphoton lines and anticrossings; lines are assigned by slope and intercept (Sec. III, App. A).

**What standard practice requires.** Assignments are checked against predicted position and power dependence; analytic results against numerics [C-004].

**Assessment.** Sound: intercepts, crossing fields and spot-checked matrix elements and derivatives are correct, and the main lines appear where predicted. Gap: no overlay of analytic shifts or couplings on numerics or data; RF polarization not varied; some lines unassigned or assigned to a feature that does not move with frequency.

**Claims affected.** C-01, C-02, D-05, D-06, F-01

**What would close it.** Plot analytic positions and Rabi frequencies over numerics and data; vary RF polarization.

## Topic 5: Lindblad simulation and noise model

**What the paper does.** Nine-level model with shelving, fixed rates and slow Gaussian longitudinal magnetic and electric noise swept over 0-50 kHz (Sec. IV B).

**What standard practice requires.** The simulated linewidth regime should be the measured one, or the difference stated; power broadening limits cw ODMR [C-009].

**Assessment.** Gap: measured widths are about tenfold larger than the modelled noise and the responsivity differs about tenfold; T2 = 42 µs is used without a stated source; conclusions about the experiment are drawn from the model alone. The Stark coefficient used to translate electric noise is wrong by the arithmetic and by the cited source [C-001].

**Claims affected.** E-02, E-05, E-07, E-08, E-09, E-10

**What would close it.** Ramsey T2*, linewidth against power and field, and a simulation fitted to the measured spectra.

## Topic 6: Statistics and reproducibility

**What the paper does.** Uncertainties are standard errors from the fits (Tables I-IV). Number of repeated scans is not stated.

**What standard practice requires.** Uncertainty statements cover repeatability [C-009].

**Assessment.** Gap: enhancements of 8 % rest on single scans; the 32 % is large compared with fit errors but drift between scans is not bounded.

**Claims affected.** D-01, D-02, D-10

**What would close it.** Three or more interleaved repeats of SQ and DQ scans.

## Topic 7: Data, code and disclosure

**What the paper does.** A data-availability statement is given (p. 20); use of an AI tool for fitting is disclosed. No ancillary files or supplementary material on arXiv.

**What standard practice requires.** Raw spectra and analysis code should be retrievable without request where possible.

**Assessment.** Gap: raw data and scripts are not deposited in a public repository in the version reviewed, so D-07 and D-09 cannot be resolved by the reader.

**Claims affected.** D-07, D-09

**What would close it.** Deposit raw sweeps and fitting and simulation code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 7 |
| P-2 | Uncertainties include reproducibility | departs | Topic 6; D-10 |
| P-3 | RF, field, filter calibrated | departs | Topic 2; A-03, A-04 |
| P-4 | Control without the effect | departs | Topic 3; A-02, B-06, F-04 |
| P-5 | Alternatives tested by measurement | departs | E-06, E-07 |
| P-6 | Processing repeatable | not enough detail to tell | Topic 1; D-10 |
| P-7 | Robust to processing, raw shown | not enough detail to tell | Topic 1; D-09 |
| P-8 | Conclusions no stronger than results | departs | D-02, E-08, F-04 |
| P-9 | Text, tables, figures agree | departs | B-10, D-07, D-09 |
| P-10 | Derived numbers recompute | departs | E-05, D-12; others recompute |
| P-11 | Repeat count stated | departs | Topic 6 |
| P-12 | Scatter matches uncertainties | not enough detail to tell | D-10 |
| P-13 | Sensitivity backed by noise | departs | D-02; Topic 1 |
| P-14 | RF optimum bracketed | departs | D-01: f2,2 at 30 dBm is the largest tried |
| P-15 | Assignments tested | departs | D-05, D-06, B-07 |
| P-16 | Analytics against numerics | departs | C-01; Topic 4 |
| P-17 | Simulated regime is measured one | departs | E-07, E-08; Topic 5 |

## Effect on verdicts

No verdict changed.
