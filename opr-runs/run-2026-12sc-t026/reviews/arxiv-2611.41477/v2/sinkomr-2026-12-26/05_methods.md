# Phase 5: Methods

## Topic 1: SQUID magnetomechanical readout and dual detection

**What the paper does.** Two eight-shaped coils on two SQUIDs; one in the loop, one outside (Sec. II); cross-talk measured by driving coil C (App. A).

**What standard practice requires.** An out-of-loop readout of the cooled motion [C-011].

**Assessment.** Sound hardware and a measured cross-talk (0.22% into A). Gap: B is never turned into a temperature, and its data depart from the model at G = 100-200.

**Claims affected.** A-02, A-03, D-06, D-07.

**What would close it.** T_eff from B with a measured C-to-B transfer function.

## Topic 2: Calibration and temperature scale

**What the paper does.** Equipartition calibration at 4.2 K and high pressure (Sec. IV A); at low pressure only the products c = a^2 T are fitted, and T is inferred from the two channels' ratio (App. B).

**What standard practice requires.** Calibration at, or demonstrably transferable to, the conditions where temperature is quoted [C-012].

**Assessment.** High-pressure calibration is sound. The transfer to low pressure is a gap: it assumes unchanged total coupling and readout gain.

**Claims affected.** D-08, D-10, E-01, E-03.

**What would close it.** A known drive through coil C (or a calibration coil) at both pressures, or a long zero-gain record at low pressure.

## Topic 3: Model fitting and spectra

**What the paper does.** Linear-response spectra (Eqs. 15-16) fitted per data set with g, c, η.

**What standard practice requires.** Stated PSD convention, window, averaging, fit objective and residuals [unverified judgement].

**Assessment.** The model is correctly derived and fits A well. Gap: estimation and fit procedure are not described; no residuals or goodness of fit; B at low pressure does not fit.

**Claims affected.** B-01, C-03, C-05, D-07.

**What would close it.** Acquisition and fit details, residual plots, parameter table with uncertainties and correlations.

## Topic 4: Damping

**What the paper does.** Spectral linewidth at high pressure; ringdown with a lock-in at low pressure (App. A).

**Assessment.** Sound; the damping ratio (202) is close to the pressure ratio (171). The two statements of the ringdown uncertainty disagree.

**Claims affected.** C-01, D-02, D-03, D-04.

**What would close it.** One uncertainty value.

## Topic 5: Internal consistency

**What the paper does.** Cross-checks of g, frequencies and damping between channels and pressures.

**What standard practice requires.** Recomputed ratios should agree within errors.

**Assessment.** f0 and Γ0 agree between channels. Gaps: g(A) against g(B), the pressure ratio for B, Fig. 11's factor of 2, S_τ^BA, T_min, and several statements about prior work.

**Claims affected.** B-04, C-05, D-08, E-05, F-02, F-03, G-02, G-04.

**What would close it.** Correct the figure and values.

## Topic 6: Data, code and statistics

**What the paper does.** No data or code statement; one sample; one record per gain apparently; no repeats stated.

**Assessment.** Gap: the spectra, fit code and repeat count are not available or stated.

**Claims affected.** none directly.

**What would close it.** Deposit spectra and fit scripts; state number and length of records.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties propagated, including model | departs | E-01, E-03 |
| P-3 | Calibration valid where used | departs | Topic 2; D-10 |
| P-4 | Zero-gain and alternative controls | departs | D-01 (high pressure ok); E-01 |
| P-5 | PSD and fit description | not enough detail to tell | Topic 3 |
| P-6 | Independent line per headline | departs | D-06, E-02 |
| P-7 | Values against established limits | departs | G-02, G-04 |
| P-8 | Internal consistency and recomputation | departs | Topic 5 |
| P-9 | Repeats and scatter | not enough detail to tell | Topic 6; D-07 |
| P-10 | Out-of-loop temperature check | departs | D-06, D-07 |
| P-11 | Calibration at low pressure | departs | E-01 |
| P-12 | Gain scaling checks | departs | C-05, D-08 |
| P-13 | Cross-talk measured | complies | A-02 |
| P-14 | PSD convention stated | departs | B-01 |

## Effect on verdicts

No verdict changed.
