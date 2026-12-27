# Methods deep-dive

## Topic 1: Sample identity and phase purity

**What the paper does.** Flux growth in three batches (Table 1); SCXRD on one crystal, STEM on a FIB lamella made from powder pieces, EDX on six crystals.

**What standard practice requires.** XRD of the measured pieces or of representative material, and composition with uncertainty, so that the superconducting signal can be assigned to a phase. The source family has several structures chosen by growth conditions [C-001].

**Assessment.** Gap. Imaging and diffraction show layered composites; the member is not identified, S/Sr in EDX is below the formula, the polycrystalline pellet is undescribed, and competing Sr-Ta-S superconductors are not excluded [C-002].

**Claims affected.** A-01, A-02, F-02, F-04.

**What would close it.** Index and measure the same crystals; powder XRD of the pellet.

## Topic 2: Magnetometry

**What the paper does.** ZFC/FC at 50-1000 Oe on single crystals, crystal collections and a pellet; M(H) at 1.8 K. Showing three batches and several sample forms is a sound practice.

**What standard practice requires.** Shielding fraction with density and demagnetisation correction [C-005], consistent units, data extending well below Tc.

**Assessment.** Gap. No fraction is estimated although the density follows from the cell; units and ZFC/FC labels differ between Fig. 4 and SI Fig. 7; M(H) magnitude does not fit; 1.8 K is only 0.7 K below Tc.

**Claims affected.** D-02, D-03, D-05, D-06, D-07, F-02.

**What would close it.** Restated units and masses; 4πχ estimates; measurement below 0.5 K.

## Topic 3: Electrical transport

**What the paper does.** Four-probe ρ(T,H,θ); two-probe checks on other batches. Zero resistance, field dependence and angle dependence are shown directly, which is sound.

**What standard practice requires.** Current, contact geometry, Tc and Hc criteria, field orientation, and identification of the crystal in each panel.

**Assessment.** Gap (reporting). Fig. 4b field direction unstated; Fig. 5a and 5b differ by a factor 3 at the same nominal condition; small negative resistivity offset.

**Claims affected.** C-08, C-09.

**What would close it.** A table of crystals, geometries and criteria.

## Topic 4: Heat capacity

**What the paper does.** Zero-field relaxation measurement on one ≈ 5 mg plate, addenda subtracted.

**What standard practice requires.** Field-on reference, a jump at Tc with ΔC/γTc, correct units (unverified judgement).

**Assessment.** Gap. Values exceed the Dulong-Petit limit by about 19 times; no field run; anomaly at 3 K, not 2.5 K.

**Claims affected.** E-01, E-02, E-03, F-02.

**What would close it.** Molar units with raw data, field dependence, lower temperature.

## Topic 5: STM and structural wavevectors

**What the paper does.** Constant-current maps at 77 K, FFT, inverse FFT of chosen peaks, cross-check with Z channel (a sound step, and the artefact in Z is disclosed).

**What standard practice requires.** Comparison of q with diffraction from the same material, bias dependence.

**Assessment.** Gap. No diffraction q; the 1.4 nm period is not reconciled with 3-4.2 nm moiré wavelengths of the family [C-001].

**Claims affected.** B-03, B-04, B-05.

**What would close it.** Indexed XRD overlaid on the FFT; bias and temperature series.

## Topic 6: Uncertainty, statistics and availability

**What the paper does.** No uncertainties on any quantity; no data or code statement; crystal counts are mostly not given.

**What standard practice requires.** Uncertainties on derived values, numbers of samples, a data statement.

**Assessment.** Gap.

**Claims affected.** A-04, C-08, D-06, D-07.

**What would close it.** Error estimates, sample table, deposited raw files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Analysis repeatable | not enough detail to tell | Topic 3 |
| P-3 | Uncertainties stated | departs | Topic 6 |
| P-4 | Uncertainty propagated | departs | D-06, D-07 |
| P-5 | Calibration described | departs | A-04, E-01 |
| P-6 | Null or reference measurement | departs | E-02, F-04 |
| P-7 | Alternatives tested | departs | B-03, C-04, C-09 |
| P-8 | Processing described | not enough detail to tell | Topic 5 |
| P-9 | Robust to processing | complies | B-02; raw maps shown |
| P-10 | Evidence for tier-3 | departs | F-04 |
| P-11 | Independent lines | complies | F-01 for occurrence; not for bulk (F-02) |
| P-12 | Conclusions matched | departs | F-02, A-03 |
| P-13 | Values beyond limits | departs | E-01, D-05 |
| P-14 | Consistent values | departs | A-04, D-02, C-08 |
| P-15 | Recomputable numbers | departs | A-02 |
| P-16 | Figures match text | departs | E-03, D-02 |
| P-17 | Separate panels, separate data | not enough detail to tell | D-02 (same two curve values under exchanged labels) |
| P-18 | Sample numbers | departs | C-10 |
| P-19 | Effect sizes | departs | F-02, F-03 |
| P-20 | Selection disclosed | not enough detail to tell | Topic 3 |
| P-21 | Scatter plausible | complies | Figs. 4-6 show ordinary noise |
| P-22 | Shielding fraction | departs | D-03, F-02 |
| P-23 | Specific-heat jump | departs | E-02 |
| P-24 | Phase purity | departs | Topic 1 |

## Effect on verdicts

No verdict changed.
