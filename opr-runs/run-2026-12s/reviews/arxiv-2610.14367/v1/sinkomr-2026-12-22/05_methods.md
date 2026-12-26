# Methods deep-dive

## Topic 1: Angle-resolved cross-axial transport and extraction of chi

**What the paper does.** Current at 16 angles, out-of-plane and in-plane second-harmonic voltages, fit to Eq. (3) and the Note 2 in-plane form (pp. 6-7, SI).

**What standard practice requires.** A model that fits, device dimensions and resistances, uncertainties.

**Assessment.** Sound: quadratic current scaling; zeros at 0° and 90°; a channel whose sign survives flake rotations. Gap: the measured angle dependence does not follow either model; the geometry inputs, rms convention and uncertainties are missing.

**Claims affected.** C-02, C-05, C-07, C-08.

**What would close it.** Tabulated inputs, residuals, and a current-flow model of the multi-electrode geometry.

## Topic 2: Controls against spurious second harmonics

**What the paper does.** No frequency dependence, lock-in phase, lead reversal, thermal or contact-linearity check is shown.

**What standard practice requires.** Contact rectification is a named alternative for second-order transport [C-009].

**Assessment.** Gap.

**Claims affected.** C-03, G-01.

**What would close it.** Frequency sweep, phase, current and voltage lead swaps, contact I-V curves.

## Topic 3: Handedness and replication

**What the paper does.** STEM of two flakes; one transport device of each handedness.

**What standard practice requires.** A tilt series with stated sense compared with models [C-007]; the measured devices identified.

**Assessment.** Gap.

**Claims affected.** B-01, C-03.

**What would close it.** Device-matched STEM or an independent transport marker (as in [C-003]), and more devices.

## Topic 4: Resistivity scaling

**What the paper does.** β + γρ + δρ² fits between 10 and 100 K; mechanism from signs of γ and δ.

**What standard practice requires.** Measured ρ for the plotted configuration, coefficients with uncertainties, an argument that separates terms [C-008].

**Assessment.** Sound: the quadratic form follows the points. Gap: ρ_l equals half of ρxx to within 0.2%, labels crossed between Fig. 4 and Suppl. Fig. 3; table powers of ten wrong; γ not resolved; Cin not separable.

**Claims affected.** F-01, F-03 to F-07.

**What would close it.** Raw ρ_l, corrected tables, disorder varied independently.

## Topic 5: Dipole extraction and comparison with calculation

**What the paper does.** Eq. (4), Hall mobility, m* = 0.150 m0, DFT/Wannier D(E_F) (Fig. 3d).

**What standard practice requires.** Symmetrised tensor [C-001]; calculation evaluated at the sample's Fermi level [C-002].

**Assessment.** Sound: calculation uses HSE06 with SOC and a dense mesh, gives the symmetry-required traceless odd tensor. Gap: factor 3/2 in Eq. (4), RH value not reproducible, measured magnitude far above calculation, Fermi level unreported.

**Claims affected.** D-04, E-01 to E-04.

**What would close it.** Corrected equations; measured density per device; D at that density.

## Topic 6: Consistency of the linear transport data

**What the paper does.** One Hall trace; ρ(T) curves; thickness "several tens of nanometers".

**What standard practice requires.** Density, mobility, resistivity and thickness that agree for each device.

**Assessment.** Gap: R_sheet from the Hall trace (≈79 Ω) against ρ of 2.5 to 5.5×10⁻⁴ Ω·m implies t of 3 to 7 µm (calculation; assumes the Hall trace and ρ describe comparable flakes).

**Claims affected.** E-02.

**What would close it.** Per-device Hall, AFM thickness, ρ.

## Topic 7: Availability

**What the paper does.** No data or code statement. SI is complete as referred to.

**What standard practice requires.** Data for the main results, or a reason they cannot be shared.

**Assessment.** Gap.

**Claims affected.** none.

**What would close it.** Deposit raw lock-in data and the Wannier model.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 7 |
| P-2 | Analysis can be recomputed | departs | C-07; Topic 1 |
| P-3 | Uncertainties stated and propagated | departs | C-05, C-07, F-04 |
| P-4 | Geometry and calibration described | departs | A-04; Topic 1 |
| P-5 | Control where effect vanishes | not enough detail to tell | C-03; zeros at 0°, 90° are symmetry nulls only |
| P-6 | Ordinary alternatives tested | departs | C-06, F-06; Topic 2 |
| P-7 | Fits robust | departs | C-02; Topic 1 |
| P-8 | Evidence proportionate | departs | G-01, F-06 |
| P-9 | Conclusions match results | departs | C-06, G-01 |
| P-10 | Internal consistency of values | departs | E-04, F-01, F-03 |
| P-11 | Derived numbers recompute | departs | E-01, E-03, F-03 |
| P-12 | Separate panels, separate data | departs | F-01 (abscissae related by a factor one half) |
| P-13 | Number of devices | complies | one per handedness, visible in Tables; C-03 |
| P-14 | Scatter against noise | not enough detail to tell | points in Fig. 2c,d lie on lines; no noise figure |
| P-15 | Frequency, phase, lead reversal | departs | Topic 2 |
| P-16 | Scaling separates mechanisms | departs | F-05 to F-07; Topic 4 |
| P-17 | Handedness procedure | departs | B-01; Topic 3 |
| P-18 | Theory at sample Fermi level | departs | D-04, E-04; Topic 5 |

## Effect on verdicts

No verdict changed.
