# Phase 5: Methods deep-dive

## Topic 1: STEM site occupancy and domain composition

**What the paper does.** Averages column intensity over ~1000 cells from raw data of [48] (Fig. 1b).
**What standard practice requires.** Simulation at known thickness for absolute occupancy; spectroscopy for composition (unverified judgement).
**Assessment.** Sound for the contrast between domain types; gap for absolute occupancy and Ni content. Fe and Ni are not separable by HAADF.
**Claims affected.** A-01, A-02, F-03.
**What would close it.** Domain compositions, volume fractions and simulated intensities.

## Topic 2: XRD

**What the paper does.** 300 K synchrotron data; two c values; Δq from one- or two-Gaussian fits (supplement Sec. 1).
**What standard practice requires.** Resolution function and width-versus-Q analysis for strain claims (unverified judgement).
**Assessment.** Sound for coexistence of two c values; gap for linear-in-Q and strain attribution. The Gaussian-number rule (second peak below 15% is dropped) makes Δq definition-dependent.
**Claims affected.** A-05, A-06, A-07.
**What would close it.** Multi-reflection width analysis and a strain model.

## Topic 3: XPEEM processing and controls

**What the paper does.** Pre-edge division, per-helicity max normalization, 400 nm illumination and flat-field filters, one encapsulated flake (plus one bare crystal).
**What standard practice requires.** Contrast that vanishes off resonance and reverses between edges or with magnetization (unverified judgement).
**Assessment.** Gap: the supplement states stripes and circular dichroism exist below the Fe edge. Sound: integrated Fe dichroism reverses L3 to L2, and the substrate shows none.
**Claims affected.** B-03, B-04, B-05.
**What would close it.** Pixel-resolved L2 or reversed-magnetization maps.

## Topic 4: Magnetic temperature dependence

**What the paper does.** Magnetic imaging at 109 K; spectroscopy at 4–15 K.
**What standard practice requires.** Phase attribution of a TC needs temperature-resolved, phase-sensitive measurement.
**Assessment.** Gap: the central attribution has none.
**Claims affected.** B-05, A-07, G-05.
**What would close it.** XPEEM or MFM to ~500 K.

## Topic 5: SR-ARPES

**What the paper does.** 0.5 kOe training, remanence, one magnetization direction, S = 0.25 (0.22–0.29), several photon energies.
**What standard practice requires.** Magnetization reversal and an independent sign convention (unverified judgement).
**Assessment.** Sound: reproduction across photon energies and directions, stated Sherman range. Gap: no reversal; signs assigned by net spin balance together with DFT.
**Claims affected.** D-01 to D-05.
**What would close it.** Reversed-field repeat.

## Topic 6: DFT

**What the paper does.** PBE+D3, U = 0.3 eV, SOC electronic structure; unrelaxed, no-SOC Ni configurations; rigid 380 meV shift.
**What standard practice requires.** Relaxed, converged energies and a free-energy construction for phase claims; a U sensitivity test (unverified judgement).
**Assessment.** Sound as a description of ideal Fe6GeTe2 site structure; gap for phase separation and for consistent use of the energy shift (Fig. 4c).
**Claims affected.** C-01, E-04, F-01, F-03, F-04, F-05.
**What would close it.** Convex hull with SQS cells; state shifts in every comparison.

## Topic 7: Scale consistency between techniques

**What the paper does.** Magnetometry loop (Fig. 5d, saturation about 7 µB/f.u.), DFT moment 8.33 µB for Fe6GeTe2, domain lengths from XPEEM, STM, STEM.
**Assessment.** Gap. Calculation: with Fe-rich volume fraction f = 0.59–0.69 (Topic 1 assumption), f × 8.33 = 4.9–5.7 µB/f.u., below the measured ≈7; the Ni-rich regions would need about 4–5 µB/f.u. or the Fe-rich moment would need to be 10–12 µB (about 2 µB per Fe, which would give ≈7). The result depends on the Fe-rich moment, so it is an unclosed budget, not a contradiction. Domain length is quoted as 200 nm, 75 nm (FWHM), 50 nm (magnetic) and ~100 nm (STM).
**Claims affected.** B-02, B-04, A-01.
**What would close it.** Moment budget with measured fractions.

## Topic 8: Data availability

**What the paper does.** Zenodo deposit [84]; no code statement.
**Assessment.** Deposit not reachable from this environment; contents unchecked.
**Claims affected.** none.
**What would close it.** List of deposited raw data and analysis scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | not enough detail to tell | Topic 8 |
| P-2 | Uncertainties and calibration | departs | A-03, C-06, D-04 |
| P-3 | Controls where effect absent | departs | B-03, D-03; Topic 3 |
| P-4 | Processing described and robust | departs | Topic 3 |
| P-5 | Evidence matched to tier-3 claims | departs | B-05, A-07 |
| P-6 | Consistency of values | departs | C-07, E-02, B-02, F-03 |
| P-7 | Independent samples or regions | departs | B-01, C-02 |
| P-8 | Occupancy quantification | departs | A-01 |
| P-9 | XMCD off-edge and reversal tests | departs | B-03; Topic 3 |
| P-10 | SR reversal of magnetization | departs | D-03 |
| P-11 | Independent spin sign | departs | D-05 |
| P-12 | Phase-stability method | departs | F-01, F-03, F-04 |

## Effect on verdicts

No verdict changed.
