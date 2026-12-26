# Methods deep-dive

Numbers below use r = 1.27 um, chi = 0.8825, eta = 1.0 mPa s, f = 2.77 (Eq. S5 at h = 42 nm), T = 295 K.

## Topic 1: Torque balance and the field fit

**What the paper does.** Converts mean rates to torque by Eq. S7, tau = 48 pi eta r^3 f (dalpha/dt), and fits Eq. S11 for H (Fig. 3c).

**What standard practice requires.** A fitted value that reproduces the plotted curve, with an uncertainty (checklist card benchmark, unverified judgement).

**Assessment.** Gap. From Eq. S3 at theta = 60 degrees, the alpha-dependent part is V = -P (const + 0.894 cos 2alpha), with P = mu0 m^2/(16 pi r^3) [J]. So tau = 1.789 P sin 2alpha, which equals Eq. S11. At H = 740 A/m: m = 5.60e-15 A m^2, P = 3.83e-19 J, amplitude 6.85e-19 N m. Drag coefficient: 48 pi x 1e-3 Pa s x 2.05e-18 m^3 x 2.77 = 8.57e-19 N m s. The model rate amplitude is 0.80 rad/s. Fig. 3c's dashed curve peaks at 0.31 rad/s and 0.27 aN m. Since tau scales as H^2, the plotted curve corresponds to H = 0.46 kA/m.

Sensitivity of the fitted H:

| Change in assumption | Inferred H (kA/m) |
|---|---|
| Paper's equations as written | 0.46 |
| Prefactor 10 % lower, as Figs. 2g, 3f and S4b appear to use | 0.49 |
| Add rotational drag of four spheres (32 pi eta r^3 x about 1.2) | 0.53 |
| chi 20 % higher or lower (H scales as 1/chi) | 0.39 to 0.58 |

The wall factor itself is adequate: the lubrication form of Goldman, Cox and Brenner for translation gives about 2.8 at this gap (from memory, unverified [C-007]).

**Claims affected.** E-02, E-03, C-03, E-08.

**What would close it.** Publish the fit inputs and code; measure chi; report H with uncertainty.

## Topic 2: Force for the shape change

**What the paper does.** Infers a drag force from dtheta/dt (Eq. S18) and compares it with a model force projected on a fixed mode vector (Eq. S19).

**What standard practice requires.** Both forces as generalized forces along the same constrained coordinate (mechanics; unverified judgement).

**Assessment.** Gap. Positions: x1,3 = -/+ 2r cos(theta/2), y2,4 = -/+ 2r sin(theta/2). The tangent |dX/dtheta| = sqrt(2) r at all theta, with components in the ratio sin(theta/2) : cos(theta/2), so the equal-weight mode is tangent only at 90 degrees. F = -(dV/dtheta)/(sqrt(2) r). At alpha = 0, V = -P b(theta) with b = 6c^2 - 2 + 1/(8c^3) - 1/(16 s^3), c = cos(theta/2), s = sin(theta/2), and db/dtheta = -3 sin theta + (3/16) s/c^4 + (3/32) c/s^4. At 90 degrees db/dtheta = -2.21, so F = 2.21 x 3.83e-19 J / (1.414 x 1.27e-6 m) = 0.47 pN. Eq. S19 gives 0.94 pN.

| theta (deg) | 60 | 70 | 80 | 90 | 100 | 110 | 120 |
|---|---|---|---|---|---|---|---|
| Eq. S19 (pN) | 1.02 | 1.10 | 1.06 | 0.94 | 0.75 | 0.45 | -0.05 |
| Tangent projection (pN) | 0.24 | 0.40 | 0.47 | 0.47 | 0.41 | 0.27 | 0.02 |

(H = 0.74 kA/m; magnitudes; Fig. 3f reads about 0.9 times the Eq. S19 row.) The data (Fig. 3e) peak at 0.069 pN, and S18 gives 0.068 pN from 0.57 rad/s, which agrees.

**Claims affected.** E-05, E-06, E-07, E-08.

**What would close it.** Recompute Fig. 3f from dV/dtheta and compare on the same axes with the same event selection.

## Topic 3: Point-dipole model and calibration

**What the paper does.** Equal dipoles along the applied field; field from a meter reading at 2 Vpp.

**What standard practice requires.** A bound on neglected induction and a calibration in the configuration used (unverified judgement).

**Assessment.** Gap, small beside Topics 1-2. For a touching pair the self-consistent dipole is m/(1 - chi/12) = 1.08 m along the bond and m/(1 + chi/24) = 0.96 m across it (point-dipole estimate). Whether 0.88 kA/m is peak or rms, and for one or both coil pairs, is not stated.

**Claims affected.** A-04, E-03.

**What would close it.** State the amplitude convention; bound induction.

## Topic 4: Sampling and statistics

**What the paper does.** Shows one ring type; bands are quartiles of binned rates.

**What standard practice requires.** Numbers of rings, runs and events (checklist card; unverified judgement).

**Assessment.** Gap: no counts are given; onset-delayed and resting states enter the bin means; no noise floor for the sum of |dtheta|.

**Claims affected.** B-02, B-03, C-07, C-11, C-12.

**What would close it.** Counts per condition, a no-field record, state histograms.

## Topic 5: Data availability

**What the paper does.** Names a Zenodo DOI.

**What standard practice requires.** A findable deposit (checklist card; unverified judgement).

**Assessment.** Gap: the identifier did not resolve on 2026-12-26 [C-006].

**Claims affected.** F-04.

**What would close it.** Publish the deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data reachable | departs | F-04; Topic 5 |
| P-2 | Analysis repeatable | not enough detail to tell | Topic 4 |
| P-3 | Derived numbers follow | departs | E-02, E-07; Topics 1-2 |
| P-4 | Figures match text | departs | C-02, C-05, E-05 |
| P-5 | Uncertainties and sources | departs | A-04, E-02 |
| P-6 | Field calibration | not enough detail to tell | Topic 3 |
| P-7 | Counts stated | departs | Topic 4 |
| P-8 | Noise floor or null | departs | C-07, C-12 |
| P-9 | Alternatives tested | departs | D-04, E-06 |
| P-10 | Abstract backed | departs | C-11, C-12, F-02 |
| P-11 | State occupation shown | departs | C-11, C-12 |
| P-12 | Drag model complete | departs | Topic 1 |
| P-13 | Tangent projection | departs | E-07; Topic 2 |
| P-14 | Induction bounded | departs | Topic 3 |

## Effect on verdicts

No verdict changed.
