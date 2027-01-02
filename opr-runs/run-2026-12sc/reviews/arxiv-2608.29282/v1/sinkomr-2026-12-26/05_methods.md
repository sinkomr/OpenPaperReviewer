# Phase 5: Methods

## Topic 1: Temperature sweeps and frequency extraction
**What the paper does.** f0 and Qi from transmission fits at n ≈ 1 for seven devices in three cooldowns (Fig. 2, Table I).
**What standard practice requires.** Loss and shift reported with power and temperature, and fit uncertainties [C-014].
**Assessment.** Sound for sign and size: seven devices, smooth curves. Gap: no uncertainties, no up/down sweeps, no thermalisation time.
**Claims affected.** A-01, A-02.
**What would close it.** Error bars and a repeated or reversed sweep.

## Topic 2: Power calibration and nonlinear fits
**What the paper does.** n from Eq. 1 with "estimated" Pin; Duffing fits at high power (App. B, C).
**What standard practice requires.** Stated attenuation chain and its uncertainty.
**Assessment.** The Duffing algebra (B14–B33, C1–C4) checks on inspection. Gap: no calibration of Pin; two different Kerr values (0.54 and 1.06 Hz/photon).
**Claims affected.** C-01, C-07, C-08, E-02.
**What would close it.** Attenuation budget; one Kerr analysis with stated model dependence.

## Topic 3: Model fitting
**What the paper does.** Fits MB, MB+TLS and a JJ-array form to one device (Fig. 5).
**What standard practice requires.** Fitted expression given, residuals, parameter uncertainties, and both parts of one response reproduced.
**Assessment.** TLS exclusion is sound. Gap: finite-D expression unpublished; printed F(x) wrong; loss missed 100-fold; only one device.
**Claims affected.** B-05, B-06, B-08, B-09.
**What would close it.** Publish the expression; global fit of seven devices.

## Topic 4: Heating analysis
**What the paper does.** Maps power data onto Δf(T) with one fitted exponent (Fig. 8).
**What standard practice requires.** Test against non-thermal distributions [C-013] and absolute power balance.
**Assessment.** Gap: quasiparticle loss assumed independent of n while total loss varies (Fig. 3c); no independent thermometry; one device.
**Claims affected.** C-04, C-05, C-06.
**What would close it.** Justify constant β/Qi or refit; two-tone test.

## Topic 5: Impact measurements
**What the paper does.** Fixed-tone S21(t) converted by a steady-state look-up table, n ≈ 10⁴ (App. D).
**What standard practice requires.** Validity of the conversion under drive; event selection rule.
**Assessment.** Sign visible in data; gap: no low-drive control, threshold not stated, data for two of five or seven devices.
**Claims affected.** D-01, D-02, D-05.
**What would close it.** Threshold, a two-quadrature conversion and a low-drive data set.

## Topic 6: Availability
**What the paper does.** No data or code statement; theory expression in unpublished work.
**What standard practice requires.** Deposited data and code.
**Assessment.** Gap.
**Claims affected.** B-08, C-02.
**What would close it.** A repository with Δf, Qi arrays and fit code.

## Checklist close-out
| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code | departs | Topic 6 |
| P-2 | Uncertainties and calibration | departs | Topics 1, 2 |
| P-3 | Control device without effect | departs | no plain-Al or reference resonator; alternatives in B-01, B-06 |
| P-4 | Alternatives tested | departs | C-04, B-06 |
| P-5 | Processing reproducible | departs | B-08; Topic 3 |
| P-6 | Claims matched to devices shown | departs | C-02, D-02 |
| P-7 | Internal consistency | departs | B-02, B-09, C-07, C-08, E-01 |
| P-8 | Numbers of devices and events | complies | Table I; 308 events |
| P-9 | TLS bounded by loss | complies | B-01 (bound computed in review) |
| P-10 | Non-thermal distributions | departs | C-04 |
| P-11 | Shift and loss together, across devices | departs | B-06 |
| P-12 | Conversion validity under drive | not enough detail to tell | D-01 |

## Effect on verdicts
No verdict changed.
