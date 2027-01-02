# Phase 5: Methods deep-dive

## Topic 1: FTIR, isotope substitution and polarization

**What the paper does.** 20–25 K absorption at 1–2 cm−1 resolution on [110] plates, with H2, D2 and 1:1 H2:D2 anneals and a wire-grid polarizer (p. 2, Figs. 1–4).

**What standard practice requires.** Isotope shift, mixed-isotope test, polarization, and for site symmetry a perturbation such as uniaxial stress [C-006].

**Assessment.** Sound. Isotope pairs, mixed-gas null and ⊥c selection are clear and are the strongest part of the paper. Gap: polarization is shown for O–D only; one visible line near 2445 cm−1 in (Na/K) (Figs. 3, 7; ratio 1.344 to the 3286 line) is not mentioned.

**Claims affected.** C-01, C-03, C-06.

**What would close it.** A line table with positions, widths, areas, polarization and sample occurrence.

## Topic 2: Intensities and concentrations

**What the paper does.** Converts Fig. 1 intensities to concentrations with SnO2 cross sections (p. 3).

**What standard practice requires.** A host-specific calibration and a stated geometry factor; one has been published for r-GeO2 [C-003].

**Assessment.** Gap. No fitting procedure, no areas, wrong units on the conversion factor, and the quoted post-hydrogenation range misses the undoped (Na/K) value (digitized 20 cm−2, 2–5.5×10^17 cm−3).

**Claims affected.** B-02, B-04.

**What would close it.** A table of integrated areas and the calibration used.

## Topic 3: Thermal history and kinetics

**What the paper does.** 1 h anneals at 350–550 °C with water quench, aqua-regia etch, isochronal Ar anneals with about 2 min cooling (p. 2); one 135 °C/30 min step (Fig. 7).

**What standard practice requires.** For a mobile species: stated delay and storage temperature, decay against time at several temperatures [C-007].

**Assessment.** Gap. The delay before measurement, storage temperature and Fig. 6 step duration are absent, and no room-temperature time series is shown, although two claims are about room-temperature lifetimes.

Order-of-magnitude test (review calculation). Capture by static traps: τ ≈ 1/(4πRDN). With R = 2 nm and N = 10^18 cm−3 = 10^24 m−3: H, D = 3.65×10^−15 m2/s gives 4π × 2×10^−9 × 3.65×10^−15 × 10^24 = 92 s−1, τ ≈ 11 ms; D, 5.86×10^−16 m2/s gives 15 s−1, τ ≈ 68 ms. At 10^17 cm−3 the times are ten times longer. The formula is three-dimensional while the motion is along c, and R and N are assumed, so this is good only to orders of magnitude. A donor in SnO2 is reported stable for weeks at room temperature [C-006], so these capture times may be much too short. Survival for 10^5 s at 300 K would need hops about 10^6 times slower, that is an effective barrier higher by kT ln 10^6 = 0.36 eV (about 0.85 eV), unless there are no available traps.

**Claims affected.** D-04, D-05, D-09, E-05, E-07.

**What would close it.** D2 area against time at 295 K and lower, starting minutes after quench.

## Topic 4: DFT barrier and frequencies

**What the paper does.** PBE, 72-atom supercell with H+, CI-NEB along c, harmonic DFPT at minimum and saddle (p. 2, p. 8).

**What standard practice requires.** Convergence with cell size and sampling, anharmonic correction when frequencies are used for assignment, and calculations for the competing defects (unverified judgement).

**Assessment.** Barrier and zero-point arithmetic are sound and reproduce. Gap: only Hi+ is computed; no VGe–H or impurity complex, so the calculation cannot discriminate assignments, and only hops along c are considered, which in [110] plates do not lead to the large faces.

**Claims affected.** E-03, E-07, B-08, D-09.

**What would close it.** Anharmonic frequencies and binding energies for Hi, VGe–nH and likely impurity–H complexes.

## Topic 5: Samples, replication and availability

**What the paper does.** Four crystal types from two routes (p. 2, Fig. 1); no sample counts, no trace analysis, no data statement.

**What standard practice requires.** Numbers of samples, impurity analysis for impurity-exclusion arguments, and data access.

**Assessment.** Two independent growth routes are a real strength. Gap: no chemical analysis, although Si or other common impurities could explain H1; no data availability statement.

**Claims affected.** B-05, B-06, B-07, F-01.

**What would close it.** SIMS or GDMS per crystal type and deposited spectra.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 5; F-01 |
| P-2 | Uncertainties and calibration | departs | Topic 2; B-04 |
| P-3 | Controls and nulls | complies | B-01, C-04 |
| P-4 | Alternatives measured | departs | B-07, B-08, D-09 |
| P-5 | Baseline and CO2 subtraction | not enough detail to tell | Topic 1; steps named, parameters not |
| P-6 | Sample numbers, representativeness | departs | Topic 5; B-03, D-03 |
| P-7 | Conclusions within results | departs | B-08, D-09, E-07 |
| P-8 | Lists and text agree with figures | departs | A-05, B-02 |
| P-9 | Numbers recompute | departs | C-02, B-04; E-02, E-04 comply |
| P-10 | Mixed-isotope resolving power | not enough detail to tell | C-03 |
| P-11 | Host-specific calibration | departs | B-04, A-04 |
| P-12 | Barrier and isotope effect against analogue | departs | E-05, E-07 |
| P-13 | Frequencies discriminate | departs | E-03 |
| P-14 | Delay and temperature history | departs | D-05, E-07 |

## Effect on verdicts

No verdict changed.
