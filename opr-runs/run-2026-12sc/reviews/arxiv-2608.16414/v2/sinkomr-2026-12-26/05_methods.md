# Methods deep-dive

## Topic 1: Interference measurements and symmetry tests

**What the paper does.** Current-biased dV/dI maps against Bz at fixed in-plane field and angle, at about 50 mK (p. 8).

**What standard practice requires.** Both current signs and both field signs for each symmetry asserted, with a stated resolution [C-001].

**Assessment.** Gap. The method shows the angle contrast well across several figures. P is shown by plotting both current signs on one field axis, without a difference signal; Eq. (3) is not shown for the orthogonal junctions; no sweep direction, repeat count, switching-current readout or scatter is given.

**Claims affected.** B-05, C-01; limits the precision of B-04 and E-02.

**What would close it.** Difference plots Ic+(Bz) - |Ic-(Bz)| and Ic(Bz, theta) - Ic(-Bz, theta + 180 deg) with repeat scatter.

## Topic 2: Field calibration and data processing

**What the paper does.** A Bz offset per angle from a Gaussian fit to the central maximum (SI 1.2); Idiff from 20 points near each first-lobe maximum (p. 4).

**What standard practice requires.** A calibration independent of the quantity whose symmetry is tested.

**Assessment.** Gap. The sinusoidal offset (amplitude about 1.05 mT at 40 mT, a tilt of about 1.5 deg) is convincing as a tilt, but it is applied point by point, and Fig. 4(c) has one panel offset by 0.25 mT. Averaging 20 points near a maximum is a clear, stated choice.

**Claims affected.** A-04, B-04.

**What would close it.** One tilt fit for all data; raw traces.

## Topic 3: Controls and alternatives

**What the paper does.** Zero-field reference, perpendicular-field reference, two orthogonal junctions, three lengths, a second material.

**What standard practice requires.** A test whose outcome differs between the proposed mechanism and each ordinary alternative [C-001] [C-002].

**Assessment.** Sound for excluding a crystallographic axis (C-02). Gap for the mechanism: flux focusing, spin-orbit coupling with contact asymmetry and unequal contacts share the angle law; no electrode-geometry control; hysteresis and vortices are mentioned but not tested with both sweep directions (SI 2.3 also writes that Bz was swept from 500 mT to 0, which is presumably Bin).

**Claims affected.** D-01, D-05.

**What would close it.** Electrode thickness or flux-hole control; both sweep directions after thermal cycling.

## Topic 4: Simulation

**What the paper does.** 30 x 120 site lattice (90 x 360 nm), fourth-order supercurrent, dipole field in strips at the contacts, fields scaled by the area ratio (SI 4).

**What standard practice requires.** Physical energy scales and robustness tests in the regime of the claim; stated parameters.

**Assessment.** Gap. The Zeeman term uses the scaled field; robustness scans are 1 to 3 orders below the experimental field; fB, nx, g for the main figures are not stated; the current-phase relation is first harmonic only, so reciprocity is built in. The mirrored-disorder test (Fig. S14) is a good check: it shows that the sign of the imbalance follows the disorder layout along the current. The model reproducing the angle contrast is a real result.

**Claims affected.** D-02, D-03, D-04, D-05.

**What would close it.** Physical Zeeman energy, large-field robustness runs, parameter table, code.

## Topic 5: Consistency of numbers and labels

**What the paper does.** Device dimensions, material estimates and field conversions (Methods, Table S1, Table S2, SI 4.5).

**What standard practice requires.** One value per quantity; derived numbers reproducible.

**Assessment.** Gap: two device areas (2.2 and 2.61 um2) and labels matching neither; Table S2 not following Eq. (S18); Fig. S5 angle axis unlike Fig. 2. Minor slips: the flux axis of Fig. 3(c,d) is labelled in units of h-bar/2e where the SI defines h/2e; SI 2.2 announces both current signs at 90 deg but Fig. S3(b) shows one; Eq. (S24) has the opposite sign convention to the main-text An and no modulus.

**Claims affected.** C-03, D-06, D-07.

**What would close it.** Correct the labels and formula.

## Topic 6: Sample characterisation and availability

**What the paper does.** AFM thickness, optical dimensions (SI 1, Table S1); data deposit named (p. 9).

**What standard practice requires.** Normal-state transport of the junctions; accessible data; analysis and simulation code.

**Assessment.** Gap: no R(T), normal resistance or coherence-length estimate; Zenodo files restricted on 2026-12-26 [C-004]; no code statement.

**Claims affected.** A-02, A-05.

**What would close it.** Transport data, open files, code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available as stated | departs | claim A-05 |
| P-2 | Code or enough detail | departs | Topic 4, 6 |
| P-3 | Uncertainty or resolution | departs | B-04, B-06, B-08 |
| P-4 | Field calibration described | complies | claim A-04 |
| P-5 | Control without asymmetry | complies | A-03, B-08 |
| P-6 | Alternatives tested | departs | D-01, D-05 |
| P-7 | Processing steps described | not enough detail to tell | Topic 2 |
| P-8 | Features survive processing | not enough detail to tell | A-04 |
| P-9 | Conclusions match results | departs | B-01, C-01, E-03, E-04 |
| P-10 | Second line of evidence | complies | C-02, C-04 |
| P-11 | Same values everywhere | departs | C-03, D-07 |
| P-12 | Derived numbers recompute | departs | D-06, D-07 |
| P-13 | Devices and repeats stated | departs | Topic 1; C-04 |
| P-14 | Both current and field signs | departs | B-04, C-01 |
| P-15 | Symmetry argument complete | departs | D-05 |
| P-16 | Vortices and sweep history | departs | Topic 3 |
| P-17 | Geometry control of focusing | departs | D-01 |
| P-18 | Simulation in experimental regime | departs | D-03, D-04 |
| P-19 | Model parameters stated | departs | D-02, D-03 |

## Effect on verdicts

No verdict changed.
