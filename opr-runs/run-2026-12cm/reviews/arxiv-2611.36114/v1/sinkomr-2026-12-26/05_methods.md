# Phase 5: Methods deep-dive

## Topic 1: PL mapping as a transport measurement

**What the paper does.** Raster-scans one objective that excites and collects at the same ~700 nm spot; maps peak intensity, fitted energy and exciton/trion ratio; calls bright, red-shifted pixels funnelled (pp. 5, 10–11).

**What standard practice requires.** Separate excitation and detection positions, emission-profile imaging, or time resolution (Kim et al. [C-004]; Kulig et al. [C-006]).

**Assessment.** Gap. Co-scanned intensity does not distinguish transport from a change of quantum yield, absorption or collection at the excitation point. Sound: the power series shows no peak shift up to 120 µW (Fig. S7a,b), and maps at 12 µW resemble those at higher power for the 10 µm hole (Fig. S7c).

**Claims affected.** C-05, C-07, F-01.

**What would close it.** Fixed-point excitation in region m with spatial imaging of emission, repeated on a 5 µm hole and a pit.

## Topic 2: Controls and replication

**What the paper does.** Compares a 10 µm hole with a 10 µm pit, and with 3 and 5 µm holes and pits.

**What standard practice requires.** A control that differs in the tested factor only, and more than one device.

**Assessment.** Partly sound: the size series and pits are useful and are shown. Gaps: one 10 µm hole carries every headline; that hole has a torn sector, wrinkles and dark central patches in SEM (Fig. S2b); the 3 and 5 µm holes show the same dim-centre ring at 12 µW (Fig. S7e,g,h) although described as not funnelling; pit and hole differ in material and depth.

**Claims affected.** A-04, A-05, C-05.

**What would close it.** Several 10 µm holes, and the same area analysis on the smaller holes.

## Topic 3: Strain from AFM, PL and Raman

**What the paper does.** Slope-only strain from filtered AFM; PL gauge 49 meV/%; Raman 2LA(M) gauge 0.95 cm⁻¹/%; zero strain at the centre.

**What standard practice requires.** A mechanical model for topography; gauge factors matched to source, wavelength and strain state (Dadgar et al. [C-003]; Aslan et al. [C-005]).

**Assessment.** The PL gauge agrees with an independent value (47 meV/%). The energy shift and 2LA softening both put tensile strain near the rim. Gaps: slope-only strain ignores in-plane displacement; the 2LA gauge is about twice that in the open copy of its source; the three methods differ by factors of 2 (strain) and 3 or more (SG); no uncertainty budget.

**Claims affected.** B-01 to B-05, D-03 to D-05.

**What would close it.** Finite-element fit to the topography; a 2LA calibration at 633 nm; one reconciled radial profile.

## Topic 4: Data processing and the area criterion

**What the paper does.** Savitzky-Golay and Gaussian filtering, smoothing before differentiation, peak fitting, three thresholds for the area.

**What standard practice requires.** Stated parameters and a sensitivity study.

**Assessment.** Gap. The raw maps are shown (Fig. S6g,h), which is good practice. Window sizes, fit model and uncertainties are not given; the area error covers only the ratio cut; criterion (iii) is worded with the wrong sense (C-08).

**Claims affected.** B-02, C-07, C-08.

**What would close it.** Area versus both thresholds, and the filter and fit settings.

## Topic 5: Numerical model

**What the paper does.** Steady-state drift-diffusion under a raster spot with AFM SG, D = 0.3 cm²/s, τ = 1.1 ns, no Auger, reporting λ ≥ 50 %.

**What standard practice requires.** Material parameters for the material studied, neglected terms shown to be small, and an output comparable with the measurement.

**Assessment.** Gap. The Einstein relation and the continuity equation are the usual ones. D is a WS2 value [C-006]; the estimated density (about 4×10¹² cm⁻² without Auger loss, 1.6×10¹¹ cm⁻² with it) makes Auger large; λ is not compared with PL; the plotted area is smaller than the quoted one.

**Claims affected.** E-01, E-02, E-03.

**What would close it.** A simulated PL map and funnelling efficiency with a parameter sweep.

Sensitivity of the drift estimate (calculation; µτ = D τ/kT with D = 0.3 cm²/s, τ = 1.1 ns gives drift length l = 1.28×10⁻⁸ cm²/V × E):

| ∇Eg (meV/µm) | field (V/cm) | drift length (nm) |
|---|---|---|
| 10 | 100 | 13 |
| 30 | 300 | 38 |
| 100 | 1000 | 128 |
| 150 | 1500 | 192 |
| 300 | 3000 | 383 |

The length scales as D × τ. Reaching 1 µm at 150 meV/µm needs Dτ about five times larger than assumed.

## Topic 6: Availability

**What the paper does.** Data and code on reasonable request.

**What standard practice requires.** A repository for the maps and code.

**Assessment.** Gap: the area cannot be recomputed from raw spectra.

**Claims affected.** C-07, E-01.

**What would close it.** Deposit of spectra maps, AFM files and code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainty on headline quantities | departs | C-07, D-02, D-03 |
| P-3 | Control without funnelling | departs | Topic 2; B-03, F-04 |
| P-4 | Alternatives tested by measurement | departs | C-05, A-04 |
| P-5 | Processing robustness | departs | Topic 4 |
| P-6 | Evidence for record claim | departs | F-01, F-02 |
| P-7 | Internal consistency | departs | A-07, B-05, C-04, C-09, E-01 |
| P-8 | Independent devices | departs | Topic 2 |
| P-9 | Direct transport measurement | departs | Topic 1 |
| P-10 | Drift versus diffusion length | departs | C-05, E-02, Topic 5 |
| P-11 | Quantum yield versus transport | departs | C-05 |
| P-12 | Gauge factors match sources | departs | D-03 (Raman); PL complies, D-06 |
| P-13 | In-plane relaxation in AFM strain | departs | B-01 |
| P-14 | Model parameters and neglected terms | departs | E-02, E-03 |

## Effect on verdicts

No verdict changed.
