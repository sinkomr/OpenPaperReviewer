# Phase 5: Methods

## Topic 1: Fixed-bias switching-rate measurement

**What the paper does.** Ramp, hold, record waiting time; N of several hundred; maximum likelihood (Sec. II).
**What standard practice requires.** Survival distributions or a test of exponential waiting times, stated hold times and dead time.
**Assessment.** Sound design, better suited to low-probability tails than histogram inversion. Gap: hold time, ramp time, waiting-time distributions and dead-time treatment are not given; points above the stated 1 kHz appear.
**Claims affected.** A-05, A-06, A-07.
**What would close it.** Survival plots and timing parameters.

## Topic 2: Leakage diagnostics

**What the paper does.** Two-terminal gate current of 15-30 pA, attributed mostly to wiring (App. B).
**What standard practice requires.** Resolution comparable with the event rate of interest; other work sees gate-induced switching at fA to sub-pA currents [C-001, C-003].
**Assessment.** Gap.
**Claims affected.** A-08, A-09, F-01, F-02.
**What would close it.** Guarded femtoampere measurement or single-event detection.

## Topic 3: Field-emission exclusion

**What the paper does.** Fowler-Nordheim estimate with β = 5 and a shape argument.
**What standard practice requires.** Emission computed for the real electrode geometry in both polarities, or measured [C-002].
**Assessment.** The estimate is arithmetically right; its input is assumed, and the shape argument does not discriminate (refit, claim C-02).
**Claims affected.** C-02, C-03, C-04, E-05, F-02.
**What would close it.** Emission characteristic of this or a sister gap.

## Topic 4: Escape-rate fits

**What the paper does.** MCMC fits of Eq. (D1), a = 5/8, common A and B, b and Ic per curve; 0 V separate; above 13 V excluded because of steps.
**What standard practice requires.** Stated priors and fitted values, residuals, and stability to fixed or shared parameters.
**Assessment.** The degeneracy is acknowledged, and the convexity of gated curves is robust in my refits. Gap: fitted A, B and Ic are not reported, and b(VG) depends on the sharing assumption. Error bars in the fit are Poisson only; refit residuals are up to about 0.5 decades, so the narrow credible bands understate the uncertainty.
**Claims affected.** D-01, D-03, D-04, D-07.
**What would close it.** Table of fitted values, residuals, alternative parameterizations.

### My refits (calculation)

Data: marker centres from the vector graphics, axes calibrated on tick marks (position error negligible against marker size; error bars not extracted). Weights: 0.15 decades for Γ > 0.02 Hz, 0.3 below. These are stand-ins, so χ² values compare models and are not goodness-of-fit probabilities.

| Fit (Fig. 3c data, 58 points) | χ² | b at 5, 9, 11, 12, 13 V |
|---|---|---|
| Common A, B (as paper; best B = 45) | 75 | 0.25, 0.42, 0.61, 0.70, 0.81 |
| B fixed 30 | 223 | 0.15, 0.24, 0.43, 0.47, 0.56 |
| B fixed 40 | 88 | 0.22, 0.36, 0.56, 0.62, 0.72 |
| B fixed 55 | 84 | 0.13, 0.23, 0.36, 0.42, 0.54 |
| B fixed 90 | 87 | 0.06, 0.11, 0.18, 0.21, 0.29 |
| As paper, 2.8 kHz point at 5 V removed | 65 (57 pts) | 0.31, 0.43, 0.62, 0.71, 0.83 |
| b = 5/4, A, B, Ic free (Ic capped at 40 µA) | 306 (5 V fails; 9-13 V at the cap) | fixed |

| Fit (Fig. 2b data, 59 points) | χ² |
|---|---|
| exp(aV), slope per current | 80 |
| V² exp(-V0/V), V0 per current | 41 |
| exp(cV²) | 179 |
| exp(-C/V²) | 125 |
| quadratic exponent | 28 |
| exp(aV), common slope | 89 |
| V² exp(-V0/V), common V0 | 120 |

Three markers in Fig. 2b that are clipped at the top of the axis were dropped, because their extracted positions are not data values.

![Refit of Fig. 2b](figures/fig2b_refit.png)

*Fig. 2b data of Rog et al., arXiv:2610.09806v1, extracted and replotted with my two fits and their residuals; clipped markers omitted.*

## Topic 5: Controls, replication, drift

**What the paper does.** 0 V control; current reversal; three temperatures; gate cycled to zero periodically.
**What standard practice requires.** Interleaved conditions, repeats, a second device.
**Assessment.** Current reversal is a good control. Gap: one device; polarity order and repeats not stated; the 0 V curve scatters by about a factor of 5 near 15.6 µA.
**Claims affected.** E-01, E-02, F-06.
**What would close it.** Second device; interleaved polarity runs.

## Topic 6: Electromechanical simulation

**What the paper does.** COMSOL electrostatics and linear elasticity (App. C).
**What standard practice requires.** Stated material constants and built-in stress.
**Assessment.** Order of magnitude plausible; constants not stated; offset voltages not considered; caption and text numbers differ.
**Claims affected.** C-05, C-06, C-07.
**What would close it.** Constants table; symmetry-voltage test.

## Topic 7: Availability

**What the paper does.** No data or code statement.
**What standard practice requires.** Deposited waiting times and fit code.
**Assessment.** Gap.
**Claims affected.** none directly.
**What would close it.** Repository with raw switching times.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Code and analysis detail | departs | Topics 4, 7 |
| P-3 | Uncertainties stated and carried | departs | Topic 4; D-01 |
| P-4 | Rate range and calibration | departs | Topic 1; A-07 |
| P-5 | Effect-absent control | complies | B-01, E-01 |
| P-6 | Ordering against drift | not enough detail to tell | Topic 5 |
| P-7 | Alternatives tested by measurement | departs | Topics 2, 3 |
| P-8 | Processing and exclusions described | complies | Topic 4 |
| P-9 | Independent evidence lines | departs | F-01 |
| P-10 | Conclusions match results | departs | F-01, F-02 |
| P-11 | Values against limits | complies | D-05 |
| P-12 | Consistency of numbers | departs | C-07, A-07 |
| P-13 | Figures match text | complies | Figs. 2-4 |
| P-14 | Number of devices | departs | Topic 5 |
| P-15 | Scatter against errors | departs | Topics 1, 4 |
| P-16 | Exponent stability | departs | D-04 |
| P-17 | Leakage resolution | departs | A-08 |
| P-18 | Emission for real geometry | departs | C-04, E-05 |
| P-19 | Phonon channel tested | departs | A-02 |
| P-20 | Zero-gate exponent against same material | departs | D-02 |

## Effect on verdicts

No verdict changed.
