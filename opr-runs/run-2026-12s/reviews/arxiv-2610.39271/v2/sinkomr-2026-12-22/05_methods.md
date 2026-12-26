# Methods deep-dive

## Topic 1: Static-strain spectroscopy and the susceptibility fit
**What the paper does.** Converts resonator frequency to stress, corrects local cross-section from PL (SI D), fits one factor to Ref. [10] (p. 3, SI H).
**What standard practice requires.** A described fit with residuals and uncertainty, and a fixed strain convention [C-001, C-005].
**Assessment.** The strain source is a real improvement in simplicity. Gap: no fit description, no uncertainty, convention choice not tested.
**Claims affected.** B-02, B-03, B-05, B-07.
**What would close it.** Released data and fit code; factor per admissible convention.

## Topic 2: Coupling-rate extraction
**What the paper does.** Δν_pp from a convolved arcsine fit, displacement from a Bessel fit of harmonics (SI H, Fig. H.1), g = q_zpf ∂ν/∂q.
**What standard practice requires.** Calibrated displacement and stated effective mass.
**Assessment.** Sound in the main: the numbers recompute (66 GHz × 27 fm / 535 nm = 3.3 kHz). Gaps: the Bessel fit has residuals of several dB at low orders, no uncertainty on g, x0 unstated.
**Claims affected.** C-02, C-04.
**What would close it.** Uncertainties per point, x0, effective mass.

## Topic 3: Quality factor and intrinsic loss
**What the paper does.** Q versus stress, one-parameter fit of Q_int (SI F).
**What standard practice requires.** Stated ringdown or linewidth procedure; matched controls; comparison at matched thickness [C-002].
**Assessment.** Q values up to 26e6 and the dilution trend are clear. Gap: measurement method not stated, no matched control.
**Claims affected.** A-02 to A-05.
**What would close it.** Method statement and unimplanted control.

## Topic 4: Cooperativity and outlook estimates
**What the paper does.** C = 4g²/γΓ (p. 4), SI I, SI J.
**What standard practice requires.** Every input stated, at the operating point [C-001, C-002].
**Assessment.** Gap: γ_GS unstated, baseline of the thousand-fold mixed with C/n_th, Q_int at 100 mK taken from a lower temperature.
**Claims affected.** D-01, D-02, D-04, D-06.
**What would close it.** A table of inputs and measured orbital T1.

## Topic 5: Consistency, statistics and availability
**What the paper does.** Reports stress, energies and factors across main text and SI.
**What standard practice requires.** One value per quantity; number of devices; data statement.
**Assessment.** Gap: 810 kHz quoted as ~500 MPa; 90 keV against 76.5/96.5 keV; D_ε ≈ 15; device count absent; no data or code statement.
**Claims affected.** A-07, A-08, C-05.
**What would close it.** A per-device table and a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 5 |
| P-2 | Analysis repeatable | departs | Topic 1; B-05 |
| P-3 | Uncertainties on headline values | departs | B-05, B-07 |
| P-4 | Calibrations described | complies | Topics 1-2 (displacement, stress) |
| P-5 | Controls | departs | A-04; centre SiVs comply for C-01 |
| P-6 | Alternatives tested | departs | B-05, C-06 |
| P-7 | Raw data and processing robustness | not enough detail to tell | Fig. 2b, 3a |
| P-8 | Evidence proportionate | departs | B-07, D-01 |
| P-9 | Abstract matches results | departs | C-03, D-01 |
| P-10 | Values beyond cited limits | departs | D-06, D-07 |
| P-11 | Values recomputable | departs | A-07, A-08, B-06, C-05 |
| P-12 | Device and emitter numbers | departs | Topic 5 |
| P-13 | Strain convention bounded | departs | B-05 |
| P-14 | γ_GS against strain | departs | D-02 |
| P-15 | Q_int at matched conditions | departs | A-05, D-06 |
| P-16 | String formula corrections | departs | B-02 |

## Effect on verdicts
No verdict changed.
