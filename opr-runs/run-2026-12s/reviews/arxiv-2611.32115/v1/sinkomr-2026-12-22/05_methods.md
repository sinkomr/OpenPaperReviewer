# Phase 5: Methods deep-dive

## Topic 1: Line-shape decomposition

**What the paper does.** Five components: three Voigt lines and two zero-frequency Lorentzians of unclear origin; σ fixed to f0/√2 (Secs. III, IV, VI).

**What standard practice requires.** (Judgement.) Show residuals, state fixed and free parameters, and test the fixed ones.

**Assessment.** Gap. The fits follow the data closely, and the main precession peaks are unambiguous. But the Gaussian width, on which the hyperfine conclusions turn, is assumed; the background is large under the hole lines and in back scattering; a free-parameter check is reported for T2* only and not shown.

**Claims affected.** B-02, C-04, D-01 (caveat), D-03, E-01.

**What would close it.** Free-σ fits at low power, residuals and alternative backgrounds.

## Topic 2: Field and frequency calibration, shot-noise normalisation

**What the paper does.** Helmholtz coil field; spectra in shot-noise units; no calibration, LO power or averaging time stated.

**What standard practice requires.** (Judgement.) Calibrated field and frequency axes and a stated noise normalisation.

**Assessment.** Gap. Fig. 8 is inconsistent with its stated field (E-02). Figs. 2–7 are consistent with g = 2.64 and −0.39.

**Claims affected.** B-04, E-02, E-04.

**What would close it.** Field calibration, field reversal, normalisation procedure.

## Topic 3: Temperature analysis

**What the paper does.** γ0 + γa exp(−Ea/kBT) per species; Ea to aloc (Eq. 6) to σ (Eq. 7).

**What standard practice requires.** State how the prefactor was treated; report covariance [C-008].

**Assessment.** Gap. Eq. (6) and Eq. (7) reproduce Table I, which is sound. Table I's Ea values follow from γa = 5000 MHz (e, h2) and 260 MHz (h1), a choice not explained. With the prefactor free, a refit of the plotted points gives about 420 MHz for h1, close to the paper's choice, but much larger prefactors and higher Ea for e and h2. Measurements were at the highest power used.

**Claims affected.** D-03, D-04, D-07.

**What would close it.** Free and common-prefactor fits with error bars on the points.

## Topic 4: Power and energy series

**What the paper does.** Six powers, five energies (Figs. 4, 6).

**Assessment.** Sound design and informative; few error bars. The series themselves show that widths depend on the probe, which limits the word "intrinsic".

**Claims affected.** C-05, C-06, C-07, D-01.

**What would close it.** Low-power series at lower energy, dark and illuminated.

## Topic 5: Forward against back scattering

**What the paper does.** Double ratios of fitted areas, interpreted with uniform-slab absorption (Eqs. 9, 10).

**Assessment.** The double ratio is a sound way to cancel collection efficiency and resonance strength. The depth inference lacks measured α, rear-face reflection and any sample-orientation control.

**Claims affected.** E-01, E-03, E-04.

**What would close it.** Flip the crystal; measure α.

## Topic 6: Replication and availability

**What the paper does.** One crystal; no data or code statement.

**Assessment.** Gap. Spot-to-spot or sample-to-sample variation is unknown.

**Claims affected.** E-01 and all quantities.

**What would close it.** Deposited spectra and fit code; a second crystal or spot.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 6 |
| P-2 | uncertainties stated and propagated | departs | B-04, C-05; Topic 4 |
| P-3 | field and frequency calibration | departs | E-02; Topic 2 |
| P-4 | alternatives tested by measurement | departs | E-01, C-02, C-06 |
| P-5 | protection against expectation | not enough detail to tell | Topic 1 |
| P-6 | processing steps described | departs | Topics 1, 2 |
| P-7 | robustness to fit choices | not enough detail to tell | C-04; Topic 1 |
| P-8 | conclusions match results | departs | E-01, D-03 |
| P-9 | independent measurements | departs | D-03, F-02 |
| P-10 | internal consistency | departs | E-02 |
| P-11 | number of samples and repeats | departs | A-01; Topic 6 |
| P-12 | widths determined, not assumed | departs | D-01, D-03 |
| P-13 | activation prefactor treatment | departs | D-04 |
| P-14 | depth model against absorption | departs | E-01, E-03 |
| P-15 | non-perturbative regime | departs | C-06; Topic 4 |

## Effect on verdicts

No verdict changed.
