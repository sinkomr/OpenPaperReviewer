# Phase 5: Methods deep-dive

## Topic 1: What the angular range can resolve along the field

**What the paper does.** Rotation ±10°, tilt ±5°, 1° steps (Supp. p. 2), then shows structures over tens of nanometres of depth (Fig. 2a, 72 nm) with 14.8 nm voxels.

**What standard practice requires.** State the resolution along each axis; the method paper studied limited-projection effects with phantoms [C-001].

**Assessment.** Gap. The authors could answer that [C-001] validated the method on phantoms at only 5.8°; that compared averages and defect densities, not individual objects or axial positions. Estimate (this review's calculation, assuming the signal is mainly the first-order ring at q0 = 0.0052 Å⁻¹): rotating by θ samples a longitudinal component q_z ≈ q0 sin θ. For θ = 10°, q_z,max ≈ 9.0×10⁻⁴ Å⁻¹, so π/q_z,max ≈ 0.35 µm and 2π/q_z,max ≈ 0.70 µm. On the tilt axis (5°) the figures double. Scattering at higher q with measurable intensity would improve this in proportion; none is shown. Features along the field much finer than a few hundred nanometres are therefore set mainly by the regularizer and seed.

**Claims affected.** B-01, C-01, C-02, C-03, C-04, F-01, G-01.

**What would close it.** Phantom reconstructions at ±10°/±5° with known nested and merging textures, with an axial resolution figure.

## Topic 2: Model dependence of the reconstruction

**What the paper does.** Cites [21, 51] and gives magnetization and grid inputs. It does not mention the objective function, free-energy regularization, its weight, the initial guess or residuals.

**What standard practice requires.** Report the objective, weights, fit quality and solution spread [C-001].

**Assessment.** Gap. The cited method states that the reconstruction is one of many volumes that can minimise the objective and is not an image of any portion of the sample [C-001]. The energy terms plotted in Fig. 2c are the same ones minimised. In [C-001], defect densities changed by about a factor of two across h (which also changes the average magnetization).

**Claims affected.** B-01, B-06, C-01 to C-05, F-01, F-02, G-01.

**What would close it.** Several seeds, h and β values; χ² and residual maps; which features recur.

## Topic 3: Topological identification

**What the paper does.** Computes Q on one slice (0.006) and on selected vortex regions (Table I); shows emergent-charge blobs (Fig. 3a).

**What standard practice requires.** Integrated charge for each object named a meron or monopole [C-004].

**Assessment.** Gap for merons, bimerons and monopoles. Sound for showing Q ≈ 0 of the one slice.

**Claims affected.** B-03, C-02, C-03, C-05, E-02.

**What would close it.** Charge per object, per depth, with the integration contour.

## Topic 4: Selection and statistics

**What the paper does.** One skyrmionium, one composite object, 4–8 vortex regions per state, no uncertainties.

**What standard practice requires.** Stated selection rules and counts (cards C-STATISTICS 1 and 3).

**Assessment.** Gap. Region means of |Q| overlap between ordered and disordered states (0.14 for 0.035 T ordered, 0.136 for 0.025 T disordered).

**Claims affected.** E-02, E-03, F-02.

**What would close it.** Automatic identification of all vortices and objects, with distributions.

## Topic 5: Monte Carlo

**What the paper does.** Random exchange, bulk DMI, Zeeman; main text adds cubic anisotropy; A = 10 pJ/m, D = 3.93 mJ/m², Ms = 10⁶ A/m, H = 0.14 T.

**What standard practice requires.** Parameters matched or rescaled to the material, with size, temperature, disorder and schedule.

**Assessment.** Gap. Period 4πA/D ≈ 32 nm against 121 nm; Ms about 6.6 times the measured 1.5×10⁵ A/m. A reduced-unit mapping is not given. The in-plane ordering test is described but not shown.

**Claims affected.** D-01, D-02.

**What would close it.** Matched simulations with charge analysis.

## Topic 6: Consistency and availability

**What the paper does.** Wavelength 8 Å (p. 3) and 10 Å (p. 11); Fig. 4 caption names panels that do not exist; no data or code statement.

**What standard practice requires.** One value per setting; accessible data and analysis (cards C-CONSISTENCY, C-AVAILABILITY).

**Assessment.** Gap. Sound points: the grid arithmetic checks; sample and field co-rotate; four states were measured.

**Claims affected.** A-02, A-06.

**What would close it.** Correction, and deposit of SANS images, code and volumes.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 6 |
| P-2 | Code or algorithm detail | departs | Topic 2 |
| P-3 | Same values everywhere | departs | A-02, D-01 |
| P-4 | Derived numbers recompute | complies | A-06 |
| P-5 | Figures, scales, labels | departs | B-02, B-05; Topic 6 |
| P-6 | Separate states, separate data | complies | E-01 |
| P-7 | Control without structures | departs | B-01 |
| P-8 | Protection against selection | departs | Topic 4 |
| P-9 | Artefact alternatives tested | departs | Topics 1, 2 |
| P-10 | Evidence proportionate | departs | G-01, C-04 |
| P-11 | Independent evidence | departs | C-04, D-01 |
| P-12 | Abstract matches results | departs | G-06 |
| P-13 | Processing parameters stated | departs | Topic 2 |
| P-14 | Raw data shown | departs | A-04 |
| P-15 | Robustness to processing | departs | A-05; Topic 2 |
| P-16 | Number of objects and states | departs | Topic 4 |
| P-17 | Effects with uncertainty | departs | E-02 |
| P-18 | Selection disclosed | departs | Topic 4 |
| P-19 | Scatter consistent with noise | not enough detail to tell | Topic 4 |
| P-20 | Uncertainties stated | departs | B-02, E-02 |
| P-21 | Uncertainties propagated | departs | Topic 2 |
| P-22 | Calibration of field, M, q | not enough detail to tell | A-05 |
| P-23 | Phantom validation here | departs | Topic 1 |
| P-24 | Depth resolution | departs | Topic 1 |
| P-25 | Non-uniqueness reported | departs | Topic 2 |
| P-26 | Meron charges | departs | C-02, C-05 |
| P-27 | Monopole charges | departs | C-03 |
| P-28 | Simulation matches material | departs | Topic 5 |
| P-29 | Simulation details given | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
