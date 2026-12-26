# Phase 5: Methods

## Topic 1: Remote picosecond acoustics

**What the paper does.** 50 nm Ti on 170 µm MgO, fluence series (p. 4-5, 15).
**What standard practice requires.** A known or measured strain waveform at the detector [C-010].
**Assessment.** Sound for arrival and nonlinear propagation; gap for the waveform: 1D KdV-Burgers only, no diffraction, no reference measurement.
**Claims affected.** A-03, A-04.
**What would close it.** A reference detector film on the same substrate.

## Topic 2: Balanced polarimetry and sign calibration

**What the paper does.** S4 gives Jones calculations for both configurations.
**What standard practice requires.** Calibration of amplitude and sign with a known retardation or rotation.
**Assessment.** The amplitude relations check out: re-deriving S4 gives S1 = 2 I0 theta and 2 I0 psi. Gap: the stated handedness of positive psi (counter-clockwise) disagrees with the Jones vector used (clockwise for the stated viewing direction), and detector wiring fixes an overall sign that is not calibrated independently. The relative sign of theta and psi matters for the model (topic 4).
**Claims affected.** D-05, D-06.
**What would close it.** A measured calibration of both signs.

## Topic 3: Controls and artefacts

**What the paper does.** Field, spot, temperature, probe-fluence and probe-angle tests; leakage estimate; reflectivity comparison.
**What standard practice requires.** Controls on the observable that carries the claim.
**Assessment.** Probe-angle symmetry, spot repetition and temperature series are sound. Gap: probe fluence tested on ellipticity only; reflectivity too noisy.
**Claims affected.** B-05, C-02, C-03.
**What would close it.** Rotation against probe fluence.

## Topic 4: Transfer-matrix model (independent re-calculation by this review)

**What the paper does.** Transfer matrix, 0.8 nm slices, Eq. (1) photoelasticity (p. 9-16).
**What standard practice requires.** Parameters constrained by independent data, with fit uncertainty.
**Assessment.** The forward calculation reproduces; the parameter choice is weakly constrained.

Review calculation (assumptions, stated): film of thickness d on semi-infinite MgO (n = 1.74); Ru, MgO cap, Ta and W omitted; s = 4.7 km/s; strain in the film eta = eta_in(t+z/s) - eta_in(t-z/s), with eta_in an N-wave from -A to +A between -20 and +20 ps, edges about 1 ps, A = 6.4e-4 (the MgO value 3e-4 times 9.96/4.7); permittivity eps = n^2 - n^4 p exp(i phi) eta per axis; slice thickness scaled by (1+eta); exp(-i omega t). Output c = (dr_x/r_x - dr_y/r_y)/2 for incidence at 45 deg. Two independent implementations (characteristic-matrix and Fresnel recursion) agree to the printed precision.

- theta = -Re c, psi = -Im c (counter-clockwise positive) reproduces the shapes of Figs. 4c, 4d and the 30 nm dotted curves of Fig. 4e.
- Fig. 4e parameters: rotation lead -11 and plateau +6 µrad; ellipticity lead -7 and plateau +1 µrad (measured in Fig. 2d about -20 lead, -30 trail, +15 plateau).
- Sensitivity: phi_x = 0.33 or 0.27 pi (from 0.30) changes the ellipticity shape and size strongly; nx = 0.6+3.0i or 3.2i with the other parameters fixed reverses the ellipticity sign.
- Static film-on-MgO transmittance ratio Tx/Ty for nx = 3.7i, ny = 3.0i: 0.52 (30 nm), 0.64 (20 nm); measured 1.06 and 1.05. The omitted Ta/W layers change absolute R and T considerably, so only the ratio is used and it is approximate.
- Isotropic n = 0.6+3.0i: theta + i psi_J proportional to (p13 - p23). With psi_J = +Im c (S4.2 Jones sign), arg(p13-p23) of about 148-172 deg (30 nm) and 136-152 deg (20 nm) gives notched rotation with notch-free ellipticity of matching signs (overlap about 148-152 deg); at the higher-spike end the rotation plateau is near zero. Phase 7 repeated the calculation with separate code and got the same sign result and these ranges. Fig. model_sign_test uses |p13-p23| = 0.065, arg 149 deg; it is not a quantitative fit.

**Claims affected.** D-03, D-05, D-06, D-07, E-01.
**What would close it.** Ellipsometry, sign calibration, and a global fit.

## Topic 5: Uncertainty and consistency of constants

**What the paper does.** S9 gives index intervals; traces have no uncertainty bands.
**What standard practice requires.** Uncertainties propagated into the model.
**Assessment.** Gap: D_y = 0.83 against a recomputed 0.09; ny 3.0i vs 3.1i; s = 4.7 km/s against about 4.2 from [C-001]; tau_d = 7.5 ps against 6.4; Fig. S4 titles 0.3i; Fig. 3 time origin differs from Fig. 2 by about 8 ps without comment.
**Claims affected.** A-07, A-08.
**What would close it.** Corrections and a stated t0 rule.

## Topic 6: Availability

**What the paper does.** Data on request; no code.
**What standard practice requires.** Deposited traces and simulation code.
**Assessment.** Gap.
**Claims affected.** none directly.
**What would close it.** A repository with traces and code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties carried through | departs | Topic 5; A-07 |
| P-3 | Polarimetry signs consistent | departs | Topic 2; D-05 |
| P-4 | Control on the feature | departs | Topic 3; C-02 |
| P-5 | Alternatives tested by measurement | departs | B-10, E-01 |
| P-6 | Processing steps stated | not enough detail to tell | B-01 |
| P-7 | Evidence proportionate | departs | E-05 |
| P-8 | Values consistent | departs | Topic 5 |
| P-9 | Separate panels, separate data | complies | B-03 |
| P-10 | Repeats and spots | not enough detail to tell | B-03 |
| P-11 | Strain waveform validated | departs | Topic 1 |
| P-12 | Bandwidth matches wording | departs | A-05 |
| P-13 | Fit constrained and unique | departs | Topic 4 |
| P-14 | Model respects measured constants | departs | D-06 |
| P-15 | Velocity for correct direction | departs | A-08 |

## Effect on verdicts

No verdict changed.
