# Phase 5: Methods deep-dive

## Topic 1: Nonlocal transport
**What the paper does.** First-harmonic lock-in voltage with ac source and dc gate (p. 5, Figs 1-2); two-terminal control with angular and source-current dependence.
**What standard practice requires.** Separation of electrically and thermally generated contributions and of the modulator's spin Hall and heating effects [C-004].
**Assessment.** Sound for the source: cos^2 symmetry and near-linear current dependence are shown. Gap for the gate: no odd/even decomposition, no error bars, no repeat, one device.
**Claims affected.** B-05, E-01, E-02.
**What would close it.** Decompose Fig. 2c for both polarities and both field directions; show a second device and a down-sweep.

## Topic 2: Heating under dc bias
**What the paper does.** Not discussed for the gate.
**What standard practice requires.** A temperature estimate or measurement, or pulsed current; heating terms are comparable to spin terms in modulator experiments [C-004][C-008].
**Assessment.** Gap. Calculation on assumed values: R = ρL/(wt) with L = 40 um, w = 300 nm, t = 4 nm and assumed ρ = 3e-7 to 6e-7 Ω m gives 10-20 kΩ. P = I^2 R = 10-20 mW at 1 mA. Spreading estimate ΔT ≈ P/(πκL) · ln(4L/w), with assumed substrate κ = 15-25 W/(m K) and ln(533) = 6.3, gives about 20-65 K at 1 mA and 30-105 K at 1.25 mA. Units: W/(W m^-1 K^-1 · m) = K. Interface resistance and laser heating are ignored (the first raises ΔT). The ρ and κ values are recollection-based assumptions, not sources; ΔT scales as ρ/κ. Independent of them, the data show a current-even part: at 0.8 mA about 0.33-0.67 uV (12-24 % of V(0)) from Fig. 2b, depending on whether 360, 0 or 180 deg is read. A nonlinear spin-torque response would also give a current-even part (B-05), so this does not by itself establish heating.
**Claims affected.** B-05, C-04, C-07, E-01, E-02.
**What would close it.** Pt resistance against dc current with a temperature calibration; pulsed gate current.

## Topic 3: BLS acquisition and fitting
**What the paper does.** Spectra on the bar and 1 um away; fitted amplitude and width (Fig. 3).
**What standard practice requires.** Stated fit function, instrument linewidth, integrated intensity, and threshold analysis [C-006].
**Assessment.** Sound: spatial comparison separates a localized from a propagating signal, and fit error bars are shown. Gap: line shape and instrument width not stated; no frequency plot; one current polarity; the bright 6.7 GHz feature under the gate is not analysed; range stops at 1.0 mA.
**Claims affected.** C-02, C-06, C-07, C-12.
**What would close it.** Disclose fits; extend to 1.25 mA; reverse polarity.

## Topic 4: Consistency between transport, BLS and text
**What the paper does.** Compares turnover currents across Figs 2c, 3d, 4.
**What standard practice requires.** Same device or a stated mapping of current scales.
**Assessment.** Gap. Maxima: transport plateau 0.85-1.10 mA, BLS 0.75 mA, simulation 0.83-0.85 mA; text quotes 0.7, 0.75 and 0.9 mA. Whether the BLS bar belongs to the transport device is not stated.
**Claims affected.** B-04, C-09, C-12.
**What would close it.** One device measured by both, one current axis.

## Topic 5: Micromagnetic model
**What the paper does.** MuMax3, two damping laws, T = 0 and 30 K (pp. 10, 14-15).
**What standard practice requires.** Full parameters, seed or excitation, convergence and noise floor, and a fit criterion for free parameters.
**Assessment.** Gap: M_s, exchange, anisotropy, thickness, cell size and spin Hall efficiency are not given; α0 = 0.0015 has no source; α2 and I_th are chosen; blue amplitudes are about 1e5 times below the constant-damping run with no noise floor given; under the assumptions in D-06 the damped model does not reach compensation. The paper does state that the simulations are qualitative.
**Claims affected.** D-02, D-06, E-01.
**What would close it.** Publish input scripts; run amplitude-dependent damping and M_s(T) alternatives.

## Topic 6: Availability
**What the paper does.** No data or code statement; Supplementary Information Section II is cited but not provided.
**What standard practice requires.** Data for headline figures and the simulation inputs.
**Assessment.** Gap.
**Claims affected.** D-04, D-06.
**What would close it.** Deposit data, scripts and the supplement.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data, code, supplement | departs | Topic 6 |
| P-2 | Uncertainties and calibration | departs | Topic 1; Topic 3 |
| P-3 | Controls and alternatives | departs | B-05, E-01 |
| P-4 | Processing and fitting | not enough detail to tell | Topic 3 |
| P-5 | Evidence proportional to claims | departs | E-02, E-03 |
| P-6 | Internal consistency | departs | B-03, B-04, C-10, C-12 |
| P-7 | Devices and replication | departs | B-02, E-03 |
| P-8 | Odd/even separation, temperature | departs | Topic 2 |
| P-9 | Independent threshold identification | departs | C-02 |
| P-10 | Nonlinear damping identified | departs | C-07 |
| P-11 | Simulation parameters and noise | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
