# Phase 5: Methods deep-dive

## Topic 1: Phase measurement and convention

**What the paper does.** Zeroes the lock-in on the direct field, rotates the emitter and reads the phase (Secs. IV-V). Theory uses exp(-i omega t + i phi).

**What standard practice requires.** The instrument's phase sign stated and mapped onto the theory's convention [C-006].

**Assessment.** Gap, decisive. The reading (lead positive) is set equal to the theory's phi (lag positive). The data equal minus the Drude phase to 1.7 degrees rms over 150 points.

![Measured phase against the Drude phase with its sign as published and reversed](figures/phase_sign.png)

*Redrawn by this review from the data points of Fig. 5 of Dhital et al., arXiv:2611.25856 (h = 42 and 62 mm, x = 42 mm), with the Drude phase computed by this review from Eqs. (5), (26), (27).*

**Claims affected.** D-02 to D-05, E-02, F-01.

**What would close it.** A known-lag test through the same chain, stated against Eq. (22).

## Topic 2: Absolute calibration and controls

**What the paper does.** Gaussmeter fit of coil moments; AC solenoid cross-check without numbers; no control measurement with a known answer after assembly.

**What standard practice requires.** An end-to-end check where the answer is known (unverified judgement, P-14).

**Assessment.** Gap. A 0.86 scale factor on theory fits the magnitudes to 4.3% rms; nothing excludes a scale error. The reference configuration already contains a direct-field reading that could test it.

**Claims affected.** B-01, B-02, B-09, C-02, F-01.

**What would close it.** Report the direct-field readings; measure at 1-10 kHz, where the plate is a mirror.

## Topic 3: Data processing

**What the paper does.** Subtracts a scalar 21 nV; converts emf to B; forms Re and Im.

**What standard practice requires.** Vector background subtraction, applied as described.

**Assessment.** Gap. The plotted magnitudes match the unsubtracted example values (B-05). Whether lock-in rms readings were converted to peak, as needed with I_peak, is not stated. Re and Im reproduce |B| exactly, so Eq. (23) was applied consistently.

**Claims affected.** B-05, C-02 to C-04.

**What would close it.** Table of X, Y with and without plate.

## Topic 4: Uncertainty and statistics

**What the paper does.** Ten readings, Student factor at 67%, systematic terms combined by three rules.

**What standard practice requires.** Replication including re-mounting, and a full budget.

**Assessment.** Repeatability is well documented and arms are visible on every point; the budget for absolute accuracy is incomplete. The theory-band propagation from x and h is sound.

**Claims affected.** B-02, B-09, B-10.

**What would close it.** Independent re-assembled runs.

## Topic 5: Theory calculation

**What the paper does.** Point-dipole evanescent integral with finite-thickness Drude reflection coefficient.

**What standard practice requires.** Verification of the numerics and of idealisations.

**Assessment.** Sound. My independent quadrature reproduces the bands. Point-dipole and plate-size corrections are small (B-07, B-08; a surface-impedance sheet model gives about 1% for plate size). Conductivity is quoted as from the manufacturer and confirmed by unreported measurements.

**Claims affected.** C-05, B-07, B-08.

**What would close it.** Report the conductivity check.

## Topic 6: Internal consistency and availability

**What the paper does.** Quotes deviation ranges and shows all data points graphically.

**What standard practice requires.** Text matching figures; a data statement.

**Assessment.** Gap. Ranges in text differ from the figures (C-03, C-04). No data or code statement. All points are plotted as vector graphics, which made this re-analysis possible.

**Claims affected.** C-03, C-04.

**What would close it.** Deposit the data table.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis availability | departs | Topic 6 |
| P-2 | Complete uncertainties | departs | B-02, B-09; Topic 4 |
| P-3 | Calibration described and checked | departs | B-01; Topic 2 |
| P-4 | Control with known answer | departs | C-02; Topic 2 |
| P-5 | Alternatives tested by measurement | departs | C-02, B-08 |
| P-6 | Processing applied as described | departs | B-05; Topic 3 |
| P-7 | Evidence proportional to claim | departs | F-01 |
| P-8 | Text numbers match figures | departs | C-03, C-04, E-02 |
| P-9 | Separate panels, separate data | complies | Figs. 4-7; panel (f) is a stated replot |
| P-10 | Sample size and scatter | not enough detail to tell | B-09 |
| P-11 | Phase convention | departs | D-03; Topic 1 |
| P-12 | Passivity | departs | D-04, F-04 |
| P-13 | Earlier induced-field work | departs | A-03 |
| P-14 | Known-answer scale check | departs | B-01; Topic 2 |

## Effect on verdicts

No verdict changed.
