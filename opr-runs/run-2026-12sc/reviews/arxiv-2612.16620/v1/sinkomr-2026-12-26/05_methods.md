# Phase 5: Methods

## Topic 1: spectroscopy and line positions

**What the paper does.** Two-tone spectroscopy against power; a power window per transition; Lorentzian centres (p. 2, supp. p. 7).

**What standard practice requires.** Line positions checked for drive-power and photon-number shifts [C-007].

**Assessment.** Gap. Statistical errors are given and small (0.05-0.3 MHz). Windows and power dependence are not. Residuals of about 1 MHz exceed the statistical errors.

**Claims affected.** A-03, C-05.

**What would close it.** Centre against power for each transition.

## Topic 2: inverse fit and identifiability

**What the paper does.** Unweighted least squares on up to five frequencies per gate; N fixed at 2, or raised from 4 until RMSE < 1.5 MHz (supp. p. 8).

**What standard practice requires.** Shown identifiability: uncertainties, degeneracy, synthetic recovery [C-001 for the leading dependence on moments].

**Assessment.** Gap, the central one. The reviewer recomputed the spectra with the following (Python with NumPy and SciPy):

```python
phi = 2*np.pi*np.arange(512)/512
U = -Delta*sum(np.sqrt(1 - t*np.sin(phi/2)**2) for t in tau)   # GHz
c = np.fft.rfft(U).real/512
n = np.arange(-35, 36)
H = c[np.abs(n[:, None] - n[None, :])] + np.diag(4*EC*(n - ng)**2)
E = scipy.linalg.eigvalsh(H)[:6]
g = (E[1:] - E[0])/np.arange(1, 6)                             # f0n/n
```

Inputs: marker coordinates of Figs. 2b, 2c, 3 and S3 from `pdftocairo -svg`, calibrated on axis ticks. Data frequencies at a gate: f01 = abscissa of the Fig. 3 point matching that gate's S1, S2, S3 (57 of 110 high-regime gates and 22 of 30 low-regime gates matched); higher transitions from α. Fits: `scipy.optimize.least_squares`, bounds [0, 1], 30-40 random starts. Level spacings from Fig. 2c reproduce the data to about 1 MHz after removing the common offset, and refits reach 0.15-0.8 MHz at typical gates, so the digitised set is adequate. Limits: marker reading (about 0.001 in τ, a few MHz in f01 at high frequency) and ng = 0.

Results are in B-05, B-06 and B-07. Phase 7 repeated the digitisation and fits independently: the plotted high-regime values reproduce f01 and the higher transitions to a median RMSE of 0.7 MHz.

**Claims affected.** B-05, B-06, B-07, B-08, E-03, F-02.

**What would close it.** Publish per-gate data; report the solution set within noise; recover known unequal multi-channel inputs.

## Topic 3: global parameters and model adequacy

**What the paper does.** Fixes EC/h = 200 MHz, Δ/h = 43 GHz from minimum mean RMSE over shown pairs; compares a finite-length model (supp. pp. 8-10).

**What standard practice requires.** Independent inputs or the full correlation; residuals compared with noise.

**Assessment.** Gap. Residuals are structured: the fitted short-junction sets give |α012| too large and |α345| too small by a few MHz in the high regime, and the finite-length model fits better, with a free energy scale 11% above Δ. Offset charge is not stated; at the lowest gates it moves f05/5 by tens of MHz (reviewer's computation; see [C-005] for the level dependence). The plotted low-regime transmissions do not reproduce f01 (B-02).

**Claims affected.** B-01, B-02, B-03, E-01.

**What would close it.** State ng or average over it; independent EC; an RMSE map.

## Topic 4: perturbative moment analysis

**What the paper does.** Eqs. 7-9; validity tested on simulated spectra (supp. pp. 5-6).

**What standard practice requires.** Propagated uncertainty and physical-bound checks.

**Assessment.** The derivation and the simulation test are sound and state the S3 weakness for simulations. The application to data lacks error bars, and the S3 values break S2² ≤ S1·S3 (C-05).

**Claims affected.** C-04, C-05, C-06, C-07, C-08, D-01, D-02.

**What would close it.** Error bars; bias correction; the inequality check.

## Topic 5: availability and reporting

**What the paper does.** No data or code statement; fabrication and setup by reference to Ref. 10 [C-006].

**What standard practice requires.** Data and analysis available or described fully.

**Assessment.** Gap. Missing: ng, basis size, optimizer and starts, power windows, per-device inputs. The device count differs between text and supplement.

**Claims affected.** D-01, B-04.

**What would close it.** A repository with line positions, fitted values and code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 5 |
| P-2 | Analysis repeatable | departs | Topic 5 |
| P-3 | Uncertainties on derived values | departs | B-03, B-06, D-01 |
| P-4 | Fixed inputs sourced | departs | B-01, D-01 |
| P-5 | Synthetic multi-channel test | departs | B-06 |
| P-6 | Alternative distributions tested | departs | B-07, C-07 |
| P-7 | Processing steps stated | not enough detail to tell | Topic 1 |
| P-8 | Robust to model choices | departs | B-08, E-03 |
| P-9 | Data count against parameters | departs | B-05 |
| P-10 | Residuals against noise | departs | B-02, Topic 3 |
| P-11 | Internal consistency | departs | D-01, B-02 |
| P-12 | Numbers recomputable | complies | C-02, E-01 |
| P-13 | Physical bounds | departs | C-05, D-02 |
| P-14 | Conclusions match results | departs | F-02, E-03 |
| P-15 | Identifiability shown | departs | B-06 |
| P-16 | Charge dispersion handled | not enough detail to tell | B-03 |
| P-17 | Power shifts excluded | not enough detail to tell | A-03 |

## Effect on verdicts

No verdict changed.
