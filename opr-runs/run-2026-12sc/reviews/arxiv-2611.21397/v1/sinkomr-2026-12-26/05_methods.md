# Phase 5: Methods deep-dive

## Topic 1: LP wave-scattering calibration

**What the paper does.** Fits Γ1 and Γ2 to a low-power frequency cut, then A_L as the only parameter to a power cut (pp. 5, S7-S8).

**What standard practice requires.** Comparison of several sensors at one plane [C-003]; rates from the data shown.

**Assessment.** Sound: three qubits at one plane, a one-parameter power fit, an analytic model checked against QuTiP (SM Fig. B2), and Ω^2 = 2Γ1P/(ħω) used with Γ as angular rates, which reproduces the plotted Fig. 2(c) curve. Gap: the quoted rates do not match the drawn fit curves or data widths; Γnr is set to zero without a measurement; the A_L fit does not carry the uncertainties of Γ1, Γ2; the power-cut residuals are S-shaped (up to 0.04); the Fig. B3(c) baseline is asymmetric (about 0.9 on one side, 1.1 on the other), which the model lacks and which may indicate reflections.

**Claims affected.** A-04, B-03, B-04, B-06, B-10.

**What would close it.** A joint global fit of the full frequency-power map per qubit with Γ1D, Γnr, Γφ, A_L and an asymmetry term, with its covariance; release of the traces.

## Topic 2: HP AC Stark calibration and transfer function

**What the paper does.** QuTiP shift fitted to two-tone data; Eq. 8 to V_r; H_r from Sonnet and uSimmics (pp. 7-8, SM C).

**What standard practice requires.** Comparison of the model with measured shifts [C-004]; a transfer function anchored to a measurement (my judgement, not a sourced standard).

**Assessment.** Sound: the shift curves follow the data over a wide power range. Gap: H_r is not anchored; it differs by up to 11 dB between two methods; at 6 GHz the STS is close to the resonators, so H_r depends strongly on the exact resonator frequency; C_g is taken from design.

**Claims affected.** C-03, C-04, C-07, D-04, E-03, E-06, E-08.

**What would close it.** Measured resonator frequency and linewidth in the circuit model; C_g from the measured dispersive shift; STS frequency scan.

## Topic 3: Uncertainty budget and averaging

**What the paper does.** Five-step combination of three qubits (pp. 10-11).

**What standard practice requires.** A budget by component, carried through, and a consistency check of the inputs (my judgement).

**Assessment.** Sound: the recipe includes between-qubit scatter and a coverage factor, and LP means reproduce. Gap: a second-order Taylor dB conversion is applied at a relative spread of 1.45; dividing by sqrt(3) treats common model errors as independent; HP individual uncertainties fail a chi^2 test; the description "Type A only" does not match the HP budget.

**Claims affected.** D-01, D-02, D-04, E-04, E-05.

**What would close it.** A budget table; geometric mean or range for HP; common-mode terms not divided by sqrt(3).

## Topic 4: Reference plane and controls

**What the paper does.** Common room-temperature reference REF, stated as checked (SM A). No independent cryogenic reference.

**What standard practice requires.** A comparison with an independent standard before validation is claimed (my judgement).

**Assessment.** Sound: both methods share one feedline and one reference plane on one chip. Gap: no data for the REF check, no power-meter uncertainty, no independent standard (stated as future work).

**Claims affected.** A-03, B-06, E-05.

**What would close it.** Calibrated noise source or bolometer at the chip plane; REF power table.

## Topic 5: Figures

**What the paper does.** Twin power axes and overlaid fits.

**What standard practice requires.** Axes and curves that allow a reader to check (checklist C-CONSISTENCY).

**Assessment.** Gap: upper axes of Figs. 2(c) and 4(a) are mis-scaled; frequency-cut fit curves of Figs. 2(b), B3 and B4 do not reflect the quoted rates (B4e matches in width on its printed labels, not in depth); the Fig. 2(c) y ticks read 0.2 and 0.8 at 0.25 and 0.75.

**Claims affected.** B-03, B-04, B-05, C-06.

**What would close it.** Regenerate figures from the fit script.

## Topic 6: Availability

**What the paper does.** Data on reasonable request; no code statement.

**What standard practice requires.** A repository (checklist C-AVAILABILITY).

**Assessment.** Gap: the traces and fit and simulation scripts would settle the main issues.

**Claims affected.** none directly.

**What would close it.** Deposit traces, scripts, Sonnet model and QuTiP code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Uncertainties and their origin | departs | D-01, D-02, C-04 |
| P-3 | Model terms carried through | departs | A-04, B-06, Topic 1 |
| P-4 | Room-temperature power calibration | not enough detail to tell | A-03, Topic 4 |
| P-5 | Independent attenuation reference | departs | E-05, Topic 4 |
| P-6 | Alternatives tested by measurement | departs | E-03, E-06 |
| P-7 | Protection against expectation | not enough detail to tell | Topic 3 |
| P-8 | Processing steps described | departs | C-01, C-04, D-01 |
| P-9 | Robust to processing choices | departs | D-04 |
| P-10 | Evidence in proportion | departs | E-04, E-05, C-07 |
| P-11 | Values beyond limits | departs | E-06 (acknowledged by the paper) |
| P-12 | Same values everywhere | departs | D-02; A-03 |
| P-13 | Numbers recompute | departs | C-04, D-03, D-04, B-03 |
| P-14 | Figures match text | departs | B-03, B-05, C-06 |
| P-15 | Separate data and curves | departs | B-04 |
| P-16 | Independent units stated | complies | three qubits per set, p. 10 |
| P-17 | Scatter versus uncertainty | departs | C-03, B-07 |
| P-18 | Radiative fraction established | departs | A-04 |
| P-19 | Several sensors compared | complies | B-07, C-03 |
| P-20 | Stark amplitude validated | not enough detail to tell | C-05 |
| P-21 | Transfer function checked | departs | C-03, E-03 |

## Effect on verdicts

No verdict changed.
