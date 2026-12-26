# Methods deep-dive

## Topic 1: TR-µARPES temperature series and pump resonance

**What the paper does.** Pumps at 775 nm at 90, 150 and 300 K (pp. 2, 8); shows the optical resonance only at 300 K (Fig. 1(b)).

**What standard practice requires.** The exciton energy at each temperature, or tuning of the pump to it [C-001 gives a 70 meV shift from 300 to 90 K].

**Assessment.** Gap. Temperature and detuning are confounded.

**Claims affected.** A-04, B-04, C-07, C-08, E-01, E-03, F-05.

**What would close it.** Optical spectra of the probed spot at each temperature and a series at fixed detuning.

## Topic 2: Fluence and density calibration

**What the paper does.** Spot from a two-photon YAG image, average power, a half-space substrate factor (p. 10).

**What standard practice requires.** Peak fluence of a Gaussian beam, 2E cos θ/(π wx wy), and absorption for the actual multilayer.

**Assessment.** Gap. The quoted fluence is half of what the stated inputs give; the Au reflector is left out. The paper does state that spot size is uncertain.

**Claims affected.** A-05, A-06, C-07.

**What would close it.** Beam diameters after the two-photon correction, a knife-edge or camera check, and a transfer-matrix absorbance.

## Topic 3: Fitting and time response

**What the paper does.** Biexponential (K) and single exponential (Q) convolved with a fixed 70 fs Gaussian (p. 9); errors on data from counting and background.

**What standard practice requires.** Sensitivity of sub-response times to the fixed width; reduced χ² or residuals.

**Assessment.** Sound model disclosure, with a gap: no sensitivity test, no residuals. The paper says the times are not assigned to single processes, which is a proper limit.

**Claims affected.** B-03, C-02, C-07.

**What would close it.** Refits across 62-78 fs and a shared-time-zero global fit.

## Topic 4: Energy referencing and peak fitting

**What the paper does.** Rigid shifts tracked at Γ and corrected; EDCs fitted with Lorentzian plus linear background; resampling of noise (pp. 8, 10).

**What standard practice requires.** Statistical and systematic uncertainty, and a check of momentum-dependent energy calibration.

**Assessment.** Sound for statistics (two estimates agree; the sign holds at 18 delays). Gap for systematics.

**Claims affected.** D-01, D-02.

**What would close it.** The same K-Q offset measured on a static band of known dispersion, and a second temperature or fluence.

## Topic 5: Replication and controls

**What the paper does.** One flake; one data set per temperature and fluence; fluence sets differ between temperatures (40 only at 300 K; none below 95 at 90 K).

**What standard practice requires.** Repeats or an order of acquisition; matched conditions.

**Assessment.** Gap.

**Claims affected.** C-03, C-04, C-06, C-07.

**What would close it.** Repeat at 90 K with randomized fluence order.

## Topic 6: Availability

**What the paper does.** Promises a Zenodo deposit (p. 11); identifier not registered on 2026-12-26.

**What standard practice requires.** Data and fit code at a resolvable identifier.

**Assessment.** Gap.

**Claims affected.** F-06.

**What would close it.** Publishing the record.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis available | departs | F-06; Topic 6 |
| P-2 | Uncertainties including systematics | departs | B-02, D-01; Topics 3, 4 |
| P-3 | Calibration described and correct | departs | A-05; Topic 2 |
| P-4 | Control without the effect | departs | B-04, C-08 |
| P-5 | Alternatives tested by measurement | departs | B-04, C-07; Topics 1, 5 |
| P-6 | Processing and robustness | not enough detail to tell | Topics 3, 4 |
| P-7 | Conclusions matched to results | departs | E-01, F-05 |
| P-8 | Internal consistency of numbers | departs | A-05; p. 3 against p. 10 delay (D-01) |
| P-9 | Repeats and scatter | departs | Topic 5; D-01 |
| P-10 | Resonance tracked with temperature | departs | A-04; Topic 1 |
| P-11 | Density and regime established | departs | A-05, A-06 |
| P-12 | Sub-response times robust | departs | C-02, B-03 |
| P-13 | Phonon momentum and energy matched | complies | E-02, E-03; an M-point LA phonon matches the momentum [C-011]; the energy step needs excess energy |

## Effect on verdicts

No verdict changed.
