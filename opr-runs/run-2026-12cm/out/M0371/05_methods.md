# Methods deep-dive

## Topic 1: reflectometry and circuit model

**What the paper does.** Uncalibrated VNA; division by a no-circuit reference; spline removal in the reference; off-resonance drift subtraction; 18-parameter lumped model with two per-chip parameters (Sec. II).

**What standard practice requires.** Calibration to the plane of interest where absolute impedance is wanted; a calibration at the tunnel junction has been demonstrated [C-009].

**Assessment.** Sound: fixing the circuit off sample and then predicting the junction response with no further parameters is a strong test. Gap: ripple and offsets of 0.3-1 dB in magnitude, parameter values not listed, loss to the chip not stated.

**Claims affected.** A-02, C-01, C-07.

**What would close it.** Parameter table, residual plots, one-port calibration.

## Topic 2: capacitive fit and tip radius

**What the paper does.** Fits ΔCtip(z) with a two-term capacitance model (Fig. 2d).

**What standard practice requires.** Report which geometric parameters are fitted, their correlations and an independent check of the radius.

**Assessment.** Sound: two chips give the same curve. Gap: the stray term is nearly linear in z over 200 nm and trades against the radius (B-02); Fig. 2e's x axis is of unstated origin.

**Claims affected.** B-02, B-05.

**What would close it.** Fit with A/L^2 and z offset free, covariance reported; SEM of the tip.

## Topic 3: RF drive level

**What the paper does.** Pin from -55 to 0 dBm at the VNA; 30 dB attenuator, removed for Fig. 4a (Secs II, IV, V).

**What standard practice requires.** State the RF amplitude at the junction [C-009 quotes it].

**Assessment.** Gap: the amplitude is not stated; my lumped estimate is about 0.2 V per 1 uW incident on the chip. Power independence (Fig. 3b) shows this is harmless on Au(111) within the error bars.

**Claims affected.** C-02, C-06, E-05, E-06, F-01.

**What would close it.** Loss measurement to the chip and an amplitude estimate or a photon-assisted-tunneling calibration.

## Topic 4: constant-height imaging

**What the paper does.** Feedback frozen, DC line removed, spectra per pixel normalized to a reference pixel and fitted with a Lorentzian (Fig. 4a,b).

**What standard practice requires.** A noise estimate, a repeat or forward/backward pair, drift assessment. Unverified judgement (P-12).

**Assessment.** Sound: the DC-line removal and the constant-current null. Gap: row jumps, one reference pixel, no noise floor, traces offset from topography.

**Claims affected.** D-02, D-03, D-04.

**What would close it.** Repeat maps, drift correction, two-dimensional cross-correlation.

## Topic 5: uncertainty, replication, availability

**What the paper does.** Error bars on Fig. 3b only; 20-curve averages; no data or code statement.

**Assessment.** Gap. Two or three tip-chips, one sample material.

**Claims affected.** A-01, A-06, B-02, D-02.

**What would close it.** Deposit traces, model code and parameters; uncertainties on fitted values.

## Topic 6: appendix model

**What the paper does.** Quasiclassical derivation of junction capacitance, series resistance and kinetic inductance.

**Assessment.** Sound: Cdyn and the 3D kinetic inductance agree with independent checks. Gap: inconsistent resistance prefactors, dimensionally incomplete sensitivity formulas, no detectability estimate.

**Claims affected.** E-01 to E-06.

**What would close it.** Corrected formulas and a signal budget.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data, code, parameters | departs | Topic 5 |
| P-2 | uncertainties on derived values | departs | B-02, Topic 5 |
| P-3 | calibration | departs | Topic 1 |
| P-4 | nulls and controls | complies | D-08, C-06 |
| P-5 | processing described and robust | not enough detail to tell | Topic 4, A-03 |
| P-6 | conclusions match results | departs | D-04, E-06, F-01 |
| P-7 | values consistent | departs | A-06, D-06, E-04 |
| P-8 | replication and spread | departs | Topic 5 |
| P-9 | RF amplitude stated | departs | Topic 3 |
| P-10 | capacitance separated from conductance | complies | C-03, D-05 |
| P-11 | stray capacitance compared | departs | A-05 |
| P-12 | noise and drift in imaging | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
