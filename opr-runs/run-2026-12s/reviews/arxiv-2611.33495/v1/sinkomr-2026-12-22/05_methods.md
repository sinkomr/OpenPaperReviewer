# Phase 5: Methods

## Topic 1: absolute calibration of the current-density data

**What the paper does.** Plots J in Figs. 2, 3, 4 and S3, S6.

**What standard practice requires.** One value per quantity across figures (card C-CONSISTENCY).

**Assessment.** Gap. Figs. 2c-f are about 1e4 times Figs. 2a, b while labelled A/cm2 (ln J = 9.8 at 5 nm, 400 K, 3 MV/cm is 1.8e4; Fig. 2a gives about 2). The values are consistent with A/m2. Fig. 4 data are 2-3 times below Figs. 2 and 3. Table I gives σ3 and γ3 without units; the fits are reproduced with σ3 E in A/cm2 and E in V/cm.

**Claims affected.** B-05, B-06, D-07, D-09.

**What would close it.** Correct the axis units, name the device behind each figure, state electrode areas.

## Topic 2: model and fitting

**What the paper does.** WKB, thermionic and odd-polynomial terms (Eqs. 5-10), fitted per temperature.

**What standard practice requires.** A stated objective function, bounds, shared physical parameters and uncertainties; an absolute-current check of a tunneling fit [C-008].

**Assessment.** Gap. Prefactors of 1e-8 (tunneling) and 1e-5 to 5e-3 (thermionic) are free, physical parameters differ between temperatures without trend, no uncertainties or bounds are given, and the trap channel is a polynomial rather than Eq. 9. Sound: the equations are written out and Table I plus Tables S2, S3 report parameters per temperature, which is why the 2 K fits could be rebuilt.

**Claims affected.** D-02, D-05, D-06, D-07, D-08, E-01, F-02, F-03.

**What would close it.** Release fit code; fix J0 from geometry; give confidence regions.

## Topic 3: controls for the transport mechanism

**What the paper does.** Two thicknesses, one device each in the main figures, a second in Fig. S6; electrodes of 50-150 µm.

**What standard practice requires.** Area and thickness scaling to separate area-uniform tunneling from local leakage (card C-CONTROLS; reviewer judgement).

**Assessment.** Gap. No area dependence, no current floor or offset for the Keithley 2400 at nA-level currents, no leakage blank through the Al2O3 isolation.

**Claims affected.** D-02, E-01, E-07.

**What would close it.** J against area at 2 K and 300 K; an open-circuit and Al2O3-only blank; three or more thicknesses.

## Topic 4: interfacial layer and field

**What the paper does.** Computes E = V/d(HZO), ignoring a 2.4-2.6 nm amorphous layer, and treats it as metallic with support from gated WO3 [C-006, C-005]. The text itself says it is likely not conducting at 10 K.

**What standard practice requires.** A series layer comparable in thickness to the barrier is modelled or shown to drop no voltage.

**Assessment.** Gap. The low-temperature fits are made where the paper doubts the assumption. It also breaks the symmetry assumed for the junction.

**Claims affected.** E-01, D-08, A-04.

**What would close it.** Capacitance-voltage or a thickness series giving the voltage split; a model with two layers.

## Topic 5: hysteresis protocol and polarization state

**What the paper does.** dc loops below 0.1 V/s; 25 kHz P-E loops; PUND.

**What standard practice requires.** Set the polarization by a pulse and read below the coercive voltage before naming ON and OFF states [C-013, not opened].

**Assessment.** Gap for transport; the P-E and PUND characterisation with leakage separation is sound and shows switchable polarization in the 5 nm film at both temperatures.

**Claims affected.** C-04, C-05, C-06, C-07, F-01, F-05.

**What would close it.** Write-read measurements at 2 K and 300 K.

## Topic 6: scaling plots and replication

**What the paper does.** Figs. S7, S8 compare thicknesses with arbitrary-unit ordinates. One or two devices per thickness.

**What standard practice requires.** Absolute units for scaling tests; different data in differently labelled panels (card C-CONSISTENCY).

**Assessment.** Gap. Overlaps come from free vertical offsets; S7a/c and S7b/d show the same curves, which match the 300 K data of Fig. 2 (confirmed 2026-12-24).

**Claims affected.** B-09, B-10, B-04.

**What would close it.** Replot in A/cm2 from raw data, with device counts.

## Topic 7: data availability

**What the paper does.** Gives a Globus collection link; no code.

**What standard practice requires.** Data in a repository with an identifier (card C-AVAILABILITY).

**Assessment.** Partly sound: a data location is given. It was not opened (sign-in), so contents are unchecked.

**Claims affected.** none.

**What would close it.** An archive with a DOI, including fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data for main results | not enough detail to tell | Topic 7 |
| P-2 | Fits can be redone | departs | Topic 2 |
| P-3 | Uncertainties on values | departs | Topic 2 |
| P-4 | Current floor and offsets | departs | Topic 3 |
| P-5 | Area and thickness controls | departs | Topic 3 |
| P-6 | Alternatives tested | departs | D-04, C-06 |
| P-7 | Robustness to fit choices | departs | D-08 |
| P-8 | Evidence for tier-3 claims | departs | E-01, E-07 |
| P-9 | Conclusions match results | departs | D-09, F-04 |
| P-10 | Values agree across paper | departs | Topic 1, C-07 |
| P-11 | Numbers recompute | departs | B-05, C-07, E-05 |
| P-12 | Separate panels, separate data | departs | B-10 |
| P-13 | Number of devices stated | departs | B-04 |
| P-14 | Scatter fits measurement | complies | B-02, B-07 |
| P-15 | Absolute tunneling current | departs | D-08 |
| P-16 | T^2 coefficient | departs | B-06 |
| P-17 | Independent barrier value | departs | E-01 |
| P-18 | Defined ON/OFF states | departs | F-01, F-05 |

## Effect on verdicts

No verdict changed.
