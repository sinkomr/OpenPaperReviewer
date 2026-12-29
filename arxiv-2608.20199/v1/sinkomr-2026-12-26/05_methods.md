# Phase 5: Methods

## Topic 1: MEP acquisition and reconstruction

**What the paper does.** 300 kV, overfocused probe, EMPAD G2, multislice reconstruction with fold_slice, dz = 4–8 Å (p.1, p.3).

**What standard practice requires.** Convergence angle, defocus, probe current, scan step, probe modes, iterations, regularization; slice offsets normalized [C-002].

**Assessment.** Gap. The lattice images are of high quality (Figs. 1b, 3a) and the dose is given, but the settings are in the unavailable supplement or absent.

**Claims affected.** B-01, B-04, C-06.

**What would close it.** Full parameter list and raw 4D data.

## Topic 2: defect detection and nulls

**What the paper does.** Three qualitative criteria and exclusion of surface atoms (p.3–4).

**What standard practice requires.** A noise level, a threshold, and false-positive and false-negative rates at matched dose and thickness [C-002].

**Assessment.** Gap. No threshold, no Oi-free control, a stated two-atom limit that the plotted data go below.

**Claims affected.** B-01, B-05, B-07.

**What would close it.** Blind application of the criteria to simulations with known and with zero interstitials.

## Topic 3: count calibration

**What the paper does.** Intensity relative to apical oxygen, calibrated by simulation (Fig. 2).

**What standard practice requires.** Calibration at the experimental thickness, dose and slice thickness, with scatter [C-002].

**Assessment.** Gap. Referencing to a host column is a sound idea and the dz dependence is shown. The slab is about half as thick as the experiment, two of three experimental dz have no curve, and no count carries an uncertainty.

**Claims affected.** C-06, C-07, C-08, C-09.

**What would close it.** Matched calibration curves with error bars.

## Topic 4: sample, structure and twins

**What the paper does.** One MBE film with Al2O3 cap, FIB lamella; a twin-like scenario is discussed (p.5).

**What standard practice requires.** Phase and orientation characterization; for an orthorhombic film on a cubic substrate, a test for 90° domains [C-001].

**Assessment.** Gap. No diffraction data on domain orientation, no second zone axis.

**Claims affected.** B-02, D-07, D-10.

**What would close it.** XRD or plan-view diffraction for domain variants; simulation of a rotated segment.

## Topic 5: strain, correlation and statistics

**What the paper does.** Cu–Cu spacings mapped in one field; counts plotted against spacing with one fit (Fig. 3).

**What standard practice requires.** Strain reference and precision; one point per site; zero sites included; replication.

**Assessment.** Gap. Spacing maps resolve a clear first-layer modulation, which is a sound observation. The correlation lacks zero sites, uncertainties and replication, and the first-layer point number differs between Fig. 3a and 3b.

**Claims affected.** D-03, D-05, D-08, D-09, D-13.

**What would close it.** A per-site table from several fields.

## Topic 6: depth-resolved interface mapping

**What the paper does.** iFFT of (001) and (200) reflections and geometric phase to map the boundary and cores through depth (p.4–5).

**What standard practice requires.** Method parameters and a check against raw slices.

**Assessment.** Sound for steps and cores, which are visible in slices (Fig. 4c,d). Gap for picometre roughness and for linking these to Oi.

**Claims affected.** E-03, E-04, E-06, E-09, F-01.

**What would close it.** Precision estimate and a co-registered map.

## Topic 7: availability

**What the paper does.** No data or code statement; supplement placeholder [33].

**What standard practice requires.** Data and code, or a reason.

**Assessment.** Gap.

**Claims affected.** B-04, B-07.

**What would close it.** Deposit 4D-STEM data, reconstructions and the site table.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis repeatable | departs | Topics 1, 7 |
| P-3 | Uncertainties stated | departs | C-06, E-03 |
| P-4 | Uncertainties propagated | departs | C-09 |
| P-5 | Calibration described | departs | C-07 |
| P-6 | Oi-free control | departs | B-01, Topic 2 |
| P-7 | Fixed thresholds or blinding | not enough detail to tell | B-04 |
| P-8 | Alternatives tested | departs | B-02 |
| P-9 | Processing described | not enough detail to tell | Topic 1 |
| P-10 | Unprocessed data shown | departs | Topics 1, 7 |
| P-11 | Robust to processing | complies | C-08 (dz only) |
| P-12 | Evidence matches tier 3 | departs | D-13, D-14 |
| P-13 | Independent evidence | departs | B-01, D-13 |
| P-14 | Conclusions match results | departs | E-06, E-09 |
| P-15 | Values beyond limits | departs | Topic 5: about 11% expansion and 9% contraction, not discussed as elastic strain |
| P-16 | Same values everywhere | departs | A-03, B-05, C-07 |
| P-17 | Numbers recomputable | departs | C-02, C-09, D-11 |
| P-18 | Figures show what text says | departs | E-06, D-11 |
| P-19 | Separate panels, separate data | complies | no repeated panels noticed on inspection; Fig. 3c–e are crops of 3a, as marked |
| P-20 | Unit of replication | departs | C-08, D-13 |
| P-21 | Effect size with uncertainty | departs | D-03 |
| P-22 | Selection disclosed | departs | D-03, D-09 |
| P-23 | Scatter fits measurement | not enough detail to tell | D-03 |
| P-24 | Sensitivity established | departs | B-05 |
| P-25 | Slice offsets and surfaces | not enough detail to tell | B-04 |
| P-26 | Matched simulation | departs | C-06 |
| P-27 | Twins excluded | departs | B-02 |

## Effect on verdicts

No verdict changed.
