# Phase 5: Methods

## Topic 1: Thermal gradient and calibration

**What the paper does.** On-chip heater, two gold thermometers on the film, resistance calibration, power and frequency sweeps (Methods; Fig. S3a-d).

**What standard practice requires.** A measured gradient in the linear regime, in the thermal plateau of frequency.

**Assessment.** Sound: the gradient is measured directly and is linear in power and flat from 2 to 13 Hz at 70 K. Gap: linearity does not bound a heat leak (B-01); calibration shown at 70 K only; no uncertainty on the gradient; the heater-power expression is wrong (B-02).

**Claims affected.** B-01, B-02.

**What would close it.** Calibration data at 10-30 K and an uncertainty on the gradient.

## Topic 2: The Nernst null and its floor

**What the paper does.** 10 nV/K threshold; three-fold heater power at 20 K (Fig. S3e); DC repeat (Fig. S3g); antisymmetrization in field.

**What standard practice requires.** A noise level with averaging stated, and upper limits quoted as limits [C-004].

**Assessment.** Sound: two methods and two gradients, antisymmetrized data. Gap: point scatter at 500 uW is about +/-40 nV/K, four times the threshold; how the threshold follows from it, and whether the 1500 uW trace was smoothed, is not stated. A fixed threshold on N, which grows with B, makes T_N0 depend on field and on sensitivity (Fig. 2g); it is a detection contour and not a phase boundary.

**Claims affected.** B-03, C-02, D-05.

**What would close it.** N/B slopes with confidence intervals and the lock-in settings.

## Topic 3: Comparing the null with expectations

**What the paper does.** Infers exclusion of vortices, amplitude fluctuations, pair breaking and quasiparticles from N below the floor.

**What standard practice requires.** The expected signal of each, compared with the floor [C-004, C-006].

**Assessment.** Gap. Using N = (S_v/k_B) x (k_B/Phi0) x rho, with k_B/Phi0 = 1.3806e-23/2.0678e-15 = 6.68 nV/(K Ohm): for the SC sample the expected vortex signal is below the floor over most of its resistive window (D-06); for AM the floor bounds S_v below about 0.0015 k_B at 20 K (D-05); quasiparticle N of order S tan(theta_H) is of order 0.2 nV/K (D-10). The same gap affects all the exclusion claims.

**Claims affected.** D-05, D-06, D-09, D-10, F-01, F-02.

**What would close it.** A table of expected and bounded signals per channel, per sample.

## Topic 4: Sample set and ground-state classification

**What the paper does.** A family of films with one etch variable (Figs. 1-3, S2).

**What standard practice requires.** A sample table and one classification.

**Assessment.** Gap: "nine" samples against eleven patterned curves in Fig. S2c (B-05); SC/AM boundary near 5 kOhm in Fig. 3b,c against about 2.6 kOhm in Fig. 3e, and Fig. S2g lists 2.86 kOhm (s1) among anomalous-metal samples; T_N0 in Fig. 3e differs from Fig. 1 (F-07). Sound: the family spans both sides of the transition with consistent trends.

**Claims affected.** B-05, F-07, C-09.

**What would close it.** A table of name, R_N, ground state and the figures using each.

## Topic 5: Consistency between figures

**What the paper does.** Shows the AM Nernst data in Figs. 1e, 2c, 2f, 2g, S3e, S4.

**What standard practice requires.** One value per quantity.

**Assessment.** Sound: Figs. 2b, 2c and 2f agree with one another (recomputed at 30, 40 and 60 K to within about 20%). Gap: Fig. S4a differs at 30 K by about six times (A-08); the SC window is 30 K, not 20 K (C-03).

**Claims affected.** A-08, C-03.

**What would close it.** The tabulated N(B,T) data.

## Topic 6: Data availability

**What the paper does.** Says the data are openly available.

**What standard practice requires.** A repository and identifier.

**Assessment.** Gap: no location given. No code statement.

**Claims affected.** none.

**What would close it.** A deposit with identifier.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data cover claimed range | departs | C-02 |
| P-2 | Thermal calibration and leak | departs | B-01; Topic 1 |
| P-3 | Nernst noise floor | not enough detail to tell | B-03; Topic 2 |
| P-4 | Field symmetrization | complies | Topic 2 |
| P-5 | Control for the null | complies | B-03, B-04 |
| P-6 | Recomputed numbers | complies | A-05, D-01 |
| P-7 | Data availability | departs | Topic 6 |
| P-8 | One sample list | departs | B-05; Topic 4 |
| P-9 | Values consistent | departs | A-08, C-03, C-08 |
| P-10 | Expected signal per carrier | departs | D-05, D-06, D-10; Topic 3 |
| P-11 | Data for exclusions shown | departs | D-07, D-08 |
| P-12 | Vortex entropy benchmark and geometry | departs | D-03, D-04, D-06 |
| P-13 | Positive prediction tested | departs | F-02, F-07 |

## Effect on verdicts

No verdict changed.
