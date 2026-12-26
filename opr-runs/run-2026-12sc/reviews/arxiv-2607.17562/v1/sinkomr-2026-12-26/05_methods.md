# Phase 5: Methods deep-dive

## Topic 1: Flux modulation and coupling calibration

**What the paper does.** Biases at the sweet spot, drives the flux line at ωm, quotes geff, κ and ωq,on (Sec. II).

**What standard practice requires.** The modulation spectrum consistent with the bias point [C-002] and a shown calibration of the sideband rate.

**Assessment.** Gap: the drive is described as a modulation at ωm, the calibrations are not shown, and no uncertainty is given.

**Claims affected.** A-03, A-05, A-06.

**What would close it.** Flux dispersion, swap data against drive amplitude, ring-down of the resonator.

## Topic 2: Gated spectroscopy and controls

**What the paper does.** π pulse, continuous or gated drive, readout; sweeps of Δm, τ, N and duty cycle.

**What standard practice requires.** Controls in which fringes must be absent, and stated sequence parameters.

**Assessment.** Sound in design: the continuous drive and N = 1 are good nulls, and fringes move with τ. Gap: N or total duration is missing for Figs. 1b, 1c, 3c, 3d, 4, and the duration for Fig. 3a; averages are not given.

**Claims affected.** B-01, D-01.

**What would close it.** A table of sequence parameters per panel.

## Topic 3: Model, scaling and fitting

**What the paper does.** Eqs. (1)–(3) and (7)–(9) overlaid on data.

**What standard practice requires.** One parameter set, with fitted quantities and vertical or frequency adjustments declared, and residuals.

**Assessment.** The algebra is sound and reproducible. Gap: vertical scales, a frequency offset, gb, Aoff and the truncation are not reported; the curve labelled N = 3 matches the stated values only with about six blocks; no T1 or readout model is described.

**Claims affected.** D-01, D-02, D-06.

**What would close it.** Code and parameters, residual plots.

## Topic 4: Switching transients

**What the paper does.** Adds delta-function transients with fitted amplitudes.

**What standard practice requires.** Characterisation of the gate waveform, or variation of edge speed.

**Assessment.** Gap: neither is done, and the outer-dip spacing in the data differs from 1/tc by 4–5%.

**Claims affected.** D-05, D-06, D-07.

**What would close it.** Oscilloscope trace of the gated tone, a rise-time series, a check of the block period.

## Topic 5: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** A repository or a statement.

**Assessment.** Gap.

**Claims affected.** none (verdicts rest on the figures).

**What would close it.** Deposit traces, maps and simulation code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 5 |
| P-2 | Code or full parameters | departs | D-01; Topic 3 |
| P-3 | Consistent conditions and labels | departs | E-03, E-04 |
| P-4 | Numbers follow from inputs | departs | C-02 (sign); ωm,0 and spacing check out |
| P-5 | Figures show what text says | departs | D-06, D-04 |
| P-6 | Separate panels, separate data | complies | Figs. 1, 3, 4 show differing noise and conditions; no repeated trace noticed by eye |
| P-7 | Null comparisons | complies | B-01; Topic 2 |
| P-8 | Alternatives tested | departs | D-05 |
| P-9 | Protection from expectation in fits | not enough detail to tell | Topic 3 |
| P-10 | Evidence matched to claims | departs | D-01, F-02 |
| P-11 | Values beyond limits | complies | none found |
| P-12 | Processing described | departs | Topic 3 |
| P-13 | Averages, N, durations | departs | Topic 2 |
| P-14 | Scatter matches measurement | not enough detail to tell | averages not given; scatter looks ordinary |
| P-15 | Uncertainties on parameters | departs | A-06; Topic 1 |
| P-16 | Readout calibration | departs | baselines of 0.77 to 0.93 unexplained; Topic 3 |
| P-17 | Bias point against modulation form | departs | A-03 |
| P-18 | Sideband rate measured | not enough detail to tell | A-06 |
| P-19 | Gate edges characterised | departs | Topic 4 |
| P-20 | One stated parameter set | departs | D-02 |
| P-21 | Prior switched-coupling work | departs | F-01 |

## Effect on verdicts

No verdict changed.
