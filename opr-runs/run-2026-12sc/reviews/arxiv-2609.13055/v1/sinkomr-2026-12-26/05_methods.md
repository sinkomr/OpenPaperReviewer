# Methods deep-dive

## Topic 1: Threshold measurement and definition

**What the paper does.** Ground-state preparation, flat-top pulse (ramp about 10 ns, 0.1–1 µs, differing between devices), readout; threshold where ground-state population halves (pp. 5–6).

**What standard practice requires.** A stated criterion and fixed or characterized pulse shape; the group's earlier study shows duration matters [C-001].

**Assessment.** Criterion is clear and applied to all devices. Gap: duration is not held fixed, no threshold uncertainty is given, and ground-state loss alone does not identify the final states.

**Claims affected.** A-06, A-07, B-06, B-10.

**What would close it.** Per-device durations and thresholds with errors; duration sweeps on two devices.

## Topic 2: Drive-amplitude calibration

**What the paper does.** ac-Stark shift at low amplitude against frequency, cubic spline, quartic-approximation conversion (p. 5).

**What standard practice requires.** The same method with a demonstrated linear range [C-004].

**Assessment.** The method is sound and independent of the threshold measurement. Gap: linearity to threshold is asserted only; accuracy near subharmonics is stated to be lower.

**Claims affected.** A-05, B-06, B-10.

**What would close it.** Linearity curves of the drive chain.

## Topic 3: Mapping between experiment and model

**What the paper does.** Uses γ ≈ ωq/α and Ωd ≈ ωd/ωq (pp. 2–3).

**What standard practice requires.** One definition for data and model, or fitted EJ and EC for each device.

**Assessment.** Gap: the approximations are of order 10–30% at γ near 13 (diagonalization of Eq. 1).

**Claims affected.** A-01, A-04, B-06, B-10.

**What would close it.** Fitted EJ, EC per device and a replot.

## Topic 4: Simulation and heuristics

**What the paper does.** Floquet branches, two heuristics, averaging over gate charge, truncation masks, Poincaré maps (pp. 3–5).

**What standard practice requires.** Branch or semiclassical analysis as in [C-002], [C-003], with convergence checks.

**Assessment.** Sound: two independent model levels agree, thresholds are ng-resolved, unreliable truncation regions are marked. Convergence evidence is in the unavailable supplement; heuristic thresholds are empirical.

**Claims affected.** A-09, B-03, B-04, B-08.

**What would close it.** Sensitivity of ηmax to the 0.6 and 1 cut-offs.

## Topic 5: Fitting and statistics

**What the paper does.** Log–log least squares on 14 experimental points and on MBC (p. 6).

**What standard practice requires.** Uncertainties including systematics and a check of the functional form (unverified judgement).

**Assessment.** The fit reproduces (0.585 ± 0.027). Gap: residuals are curved and sub-range slopes differ (0.71 and 0.44).

**Claims affected.** B-05, B-06, B-07.

**What would close it.** Local-slope plot and systematic error budget.

## Topic 6: Availability

**What the paper does.** Refers to a supplement and video; no data or code statement.

**What standard practice requires.** Supplement posted with the preprint; data on request or deposited.

**Assessment.** Gap: the supplement was not supplied with the arXiv version read.

**Claims affected.** A-05, B-01, B-11.

**What would close it.** Post the supplement and device table.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Availability of data and supplement | departs | Topic 6 |
| P-2 | Calibration and uncertainties | departs | Topics 1, 5; C-02 |
| P-3 | Controls against non-chaos leakage | not enough detail to tell | B-12 |
| P-4 | Processing stated and even | complies | Topic 1; MBC/BC choice stated |
| P-5 | Evidence proportionate to claims | departs | C-11, C-14 |
| P-6 | Internal consistency | departs | C-02, C-03 |
| P-7 | Fit statistics | departs | Topic 5 |
| P-8 | Calibration linearity | not enough detail to tell | Topic 2 |
| P-9 | Pulse-shape dependence controlled | departs | Topic 1 |
| P-10 | One γ definition | not enough detail to tell | Topic 3 |
| P-11 | Power law tested over sub-ranges | departs | Topic 5 |
| P-12 | Semiclassics consistent with earlier work | complies | B-04 |

## Effect on verdicts

No verdict changed.
