# Phase 5: Methods deep-dive

## Topic 1: resonator circuit model and calibration

**What the paper does.** A transmission line terminated by series Lk and a parallel-plate Ce (SM III, VIII); vp from the reference resonator; ns from Eq. (30).

**What standard practice requires.** A calibrated participation of the flake inductance and a model that reproduces the measured frequency [C-007].

**Assessment.** Gap. The algebra of Eqs. (3)-(7) and (27)-(30) is dimensionally consistent. Z0, the line lengths and Lk0 are not stated. With Z0 = 50 Ω and the reference quarter-wave length (assumptions of this review) the listed Ce give frequencies 1 to 9 % below those measured, and adding positive Lk increases the gap. The participation implied by the Fig. 4d inset is about 1 %. The expansion used in Eqs. (12) and (14) requires a = Ce/(C'l) far from 1; a is about 0.7, 2.1, 4.7 and 8.4 for A-D, so the large-Ce limit used for the TLS scaling (Eq. 20) is poor for A and B.

**Claims affected.** B-05, C-04, D-03, F-02.

**What would close it.** Z0, lengths, permittivities and Lk0, with computed and measured frequencies tabulated.

## Topic 2: low-temperature superfluid-density analysis

**What the paper does.** Fig. 4d and inset; Eqs. (31)-(33).

**What standard practice requires.** An exponent determined from the data, a window well below the gap, and a magnitude check with measured λ(0) [C-001], [C-003].

**Assessment.** Partly sound: the data extend to 40 mK with scatter of about 0.09e-4 and are close to linear (exponent 1.26, 1.02-1.52, this review's digitization). Gaps: no fit, exponent or uncertainty is reported; Eq. (33) disagrees with the plotted slope; the predicted range rests at its lower end on a DFT λ(0); the slope is far below the nodal estimate with measured λ(0).

**Claims affected.** D-04, D-06, D-07, E-01, E-02.

**What would close it.** Fitted exponent with uncertainty; Eq. (32) from measured λ(0) only.

## Topic 3: TLS modelling and device geometry

**What the paper does.** QP plus TLS fits to devices A-C (SM IV), capacitance scaling (SM V).

**What standard practice requires.** TLS form [C-013] with parameters reported and, for loss, a power dependence.

**Assessment.** Partly sound: varying the geometry over several devices is a useful design, and the fit separates the upshift in B and C. Gaps: misfit in A; Δ0 without units; no prefactor or uncertainties; no loss power series; D's residual TLS not bounded; D has the lowest Qint.

**Claims affected.** B-02, B-03, B-06.

**What would close it.** Power-dependent Qint for all devices and a full parameter table.

## Topic 4: controls, drive power and thermometry

**What the paper does.** A flake-free λ/4 Nb reference on the same chip; power series at 50 mK; several minutes of settling per temperature.

**What standard practice requires.** A control that shares the features suspected of producing the effect.

**Assessment.** Partly sound: the on-chip reference shows that substrate, Nb film and thermometry do not by themselves produce a shift of this size. It has no flake, no capacitive contact and no comparable power sensitivity, so it does not control for interface states or flake heating. The sweep power is not stated.

**Claims affected.** C-03, D-04, E-01, E-03.

**What would close it.** A known-gap flake (for example a conventional van der Waals superconductor) in the same geometry, and two sweep powers.

## Topic 5: samples and replication

**What the paper does.** Devices A-C for TLS, D for superfluid density, separate flakes for transport and STEM, an aged device and a bubble device.

**What standard practice requires.** The headline result reproduced in an independent device.

**Assessment.** Gap: the linear result is from one flake, swept twice. Tc of that flake is not measured. The failed devices are reported, which helps the reader judge yield.

**Claims affected.** D-02, D-04, E-01, F-02.

**What would close it.** A second device with large overlap.

## Topic 6: availability

**What the paper does.** States that all data needed are in the paper and supplement.

**What standard practice requires.** Numerical data and analysis code or a full parameter list.

**Assessment.** Gap: no numerical data or code; the values here were digitized from figures.

**Claims affected.** none directly.

**What would close it.** Deposit the frequency sweeps and fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis availability | departs | Topic 6 |
| P-2 | Uncertainties stated and propagated | departs | Topic 2; D-06, B-04 |
| P-3 | Calibration described | departs | Topic 1; D-03 |
| P-4 | Control for the linear shift | departs | Topic 4 |
| P-5 | Alternatives tested by measurement | departs | E-01, E-03 |
| P-6 | Fits described and robust | departs | Topic 2; B-02 |
| P-7 | Evidence proportionate to claim | departs | E-01, E-02 |
| P-8 | Conclusions match results | departs | F-01, F-02, E-02 |
| P-9 | Values consistent and recomputable | departs | D-06, B-05, A-03 |
| P-10 | Separate panels, plausible scatter | complies | D-01, D-02; no duplicated traces seen |
| P-11 | Number of independent devices | departs | Topic 5 |
| P-12 | Participation established independently | departs | Topic 1 |
| P-13 | Drive power controlled in sweeps | not enough detail to tell | Topic 4; C-03 |
| P-14 | TLS model constrained | departs | Topic 3 |
| P-15 | Slope compared using measured λ(0) | departs | D-07 |
| P-16 | Window and exponent adequate | departs | Topic 2; E-01 |

## Effect on verdicts

No verdict changed.
