# Phase 5: Methods

## Topic 1: Nonlinear Hall transport as a Berry-curvature probe

**What the paper does.** Second-harmonic transverse voltage at 17.777 Hz; two probe pairs, angle dependence, σ2ω against σaa (ED Fig. 1).

**What standard practice requires.** Inversion must be broken [C-005]; V⊥ quadratic in current and reversing with it; scaling with σ² [C-006].

**Assessment.** Gap. The monolayer is centrosymmetric [C-001, C-002]; no inversion-breaking mechanism is named; no I–V plot; scaling at ne is linear but not proportional, so it tests nothing; none of the tests is at nh. Sound: longitudinal response is small and two probe pairs agree.

**Claims affected.** A-02, A-03, B-01, B-02.

**What would close it.** State and test the inversion breaking; I–V, frequency and reversal data at nh; scaling where only τ varies.

## Topic 2: Gate-history protocols

**What the paper does.** Cooling at fixed density, isothermal forward and backward scans, stepped cooling, retention (Figs. 3, 4, ED4, ED5).

**What standard practice requires.** An OFF-state control, repeated cycles, sweep-rate and dwell information (unverified judgement).

**Assessment.** Sound overall: OFF and ON are compared at identical conditions, thresholds are sharp, Rxx(n) overlaps so a gate-charge shift is disfavoured. Gap: sweep rate, ramp rate and cycle count not stated.

**Claims affected.** C-01 to C-07.

**What would close it.** Rates, dwell times and the number of write/erase cycles per device.

## Topic 3: Identification of the superlattice and its period

**What the paper does.** Infers it from densities ±ne, memory, Raman and Device 2 resistance peaks; cites preliminary STM in the SI.

**What standard practice requires.** A probe sensitive to periodicity; ref. [7] names STM [C-003].

**Assessment.** Gap: none in the material supplied. The area assumes an unstated degeneracy and differs from the 15×1 cell of refs. [7], [66].

**Claims affected.** D-01, D-02, D-06, F-02, F-05, F-06.

**What would close it.** STM or diffraction of ON and OFF states.

## Topic 4: Raman

**What the paper does.** Cross-circular spectra at 532 and 633 nm; Lorentzian-like multi-peak fits.

**What standard practice requires.** Comparison at matched doping and temperature, repetition, fit parameters (unverified judgement).

**Assessment.** Sound: Figs. 5c,e are matched in T and n. Gap: temperature maps compare different dopings; device unnamed; one cooldown each; no fit table. Fig. 5d and ED Fig. 10a appear to be one map.

**Claims affected.** E-02, E-03.

**What would close it.** Matched-doping warming maps, an erase-and-repeat cycle, fit values.

## Topic 5: Devices, statistics and uncertainty

**What the paper does.** Four transport devices and a Raman device; error bars in Fig. 3g only.

**What standard practice requires.** Number of devices and selection, per-device densities and temperatures with uncertainties.

**Assessment.** Gap: error bars undefined; ne and nh have no uncertainty; Device 4 is noisy; device count and selection not stated; no device dimensions. Ref. [66] reports sample-to-sample phase variation across many devices [C-002].

**Claims affected.** B-06, D-03, F-04, F-05.

**What would close it.** A device table.

## Topic 6: Free-energy model and DFT

**What the paper does.** Two-order-parameter Landau form; PBE calculations and a Fröhlich–Peierls superlattice.

**What standard practice requires.** Parameter values and a computed-to-measured comparison; spin–orbit coupling stated for a QSH band structure (unverified judgement).

**Assessment.** Gap: parameters and superlattice calculation are in the unsupplied SI; Methods do not mention spin–orbit coupling. The bilinear coupling needs a time-reversal-even φ.

**Claims affected.** D-07, D-08, F-06.

**What would close it.** Parameters, boundaries over Fig. 6a, DFT settings.

## Topic 7: Availability

**What the paper does.** Dataverse DOI for source data; rest on request; no code statement.

**What standard practice requires.** Data for main results in a repository; analysis described.

**Assessment.** A repository is named (not reachable from this run, so contents unchecked). Processing of V2ω (offsets, symmetrization) is not described.

**Claims affected.** none.

**What would close it.** Processing description and code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | not enough detail to tell | Topic 7 |
| P-2 | Analysis reproducible | departs | Topics 6, 7 |
| P-3 | Uncertainties and calibration | departs | C-02, D-02; Topic 5 |
| P-4 | Control with effect absent | complies | C-01 |
| P-5 | Alternatives tested | departs | D-01, D-03, D-06 |
| P-6 | Processing stated | departs | Topic 7 |
| P-7 | Tier-3 evidence strength | departs | D-01, D-06, F-05 |
| P-8 | Conclusions within results | departs | F-05, F-06 |
| P-9 | Internal consistency | departs | B-02, C-06, E-02 |
| P-10 | Separate panels, separate data | departs | E-02 (Fig. 5d, ED10a) |
| P-11 | Device and cycle counts | departs | B-06; Topic 5 |
| P-12 | Scatter fits measurement | complies | B-06 (Device 4 noisy), E-03 |
| P-13 | Symmetry allows the dipole | departs | A-02 |
| P-14 | Quadratic, reversal, angle at nh | not enough detail to tell | B-01; Topic 1 |
| P-15 | Scaling consistent | departs | B-02 |
| P-16 | Direct probe of periodicity | departs | D-01, D-02 |
| P-17 | Cycling and rate dependence | not enough detail to tell | C-04; Topic 2 |
| P-18 | Matched, repeated Raman | departs | E-02, E-03 |

## Effect on verdicts

No verdict changed.
