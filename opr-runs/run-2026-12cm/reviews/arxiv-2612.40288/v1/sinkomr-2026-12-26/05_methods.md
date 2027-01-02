# Phase 5: Methods deep-dive

## Topic 1: T-modulated polar MOKE

**What the paper does.** 633 nm probe, 780 nm pump at 21 kHz, polarization rotated over 180°, field-cooled both ways in about 300 Oe (SI 2; Fig. 1).

**What standard practice requires.** Unverified judgement: state that the lock-in signal is the pump-induced change of the Kerr angle, and check that pump heating does not differ between compared spots.

**Assessment.** Sound for detecting field-odd order and its sign pattern: polarization rotation and both field directions are good controls. Gap: the signal is called "MOKE" and compared as a response strength without the derivative relation or the temperature swing.

**Claims affected.** B-07, C-05, C-06, E-05.

**What would close it.** Static (Sagnac or balanced) Kerr angle at the same spots, or integration with a measured ΔT.

## Topic 2: Stacking fractions from 4D-STEM

**What the paper does.** EWPC dark-field maps, Otsu threshold per map, area fractions (SI 3.2; Figs. 2, S5).

**What standard practice requires.** A validated segmentation with uncertainty; EWPC itself is established [C-008].

**Assessment.** Sound: the two periodicities are identified with simulations (Fig. S4) and two fields of view are shown. Gap: no threshold test or error bar; fractions move by up to 12 points between fields; probed depth is given as about 20 nm (p. 4) and about 50 nm (SI 3.2) with no optical constants.

**Claims affected.** C-03, C-04, C-06, D-10.

**What would close it.** Threshold variation, a simulated mixed stack, depth weighting from a measured optical penetration depth.

## Topic 3: Peak positions and "strain"

**What the paper does.** 2D Gaussian and Voigt fits of SAED superlattice peaks after homography correction on host peaks; tilt angle θ from averaged spacings (SI 3.3–3.4).

**What standard practice requires.** Separate stacking disorder from lattice strain, since both move superlattice reflections.

**Assessment.** Sound: referencing to host peaks removes projector distortion, and the residual is reported. Gap: the shifts follow opposite directions for k = 1 and 2, which a homogeneous shear cannot produce and stacking faults do; no fault model is fitted.

**Claims affected.** D-02, D-03, D-04, D-10, E-04.

**What would close it.** Fit the diffuse 0kl profiles with a stacking model; map strain in real space.

## Topic 4: Friedel-pair asymmetry

**What the paper does.** PACBED minus its 180° rotation; Bloch-wave simulations of an ideal and two distorted models (SI 3.5).

**What standard practice requires.** Exclude mis-tilt; simulate the structures known to be present [C-007].

**Assessment.** Sound: the ideal-structure null simulation is a useful control. Gaps: tilt not quantified although named as a source; faults not simulated; thickness unknown; no quantitative fit; one model carries a space group its drawn cell cannot have.

**Claims affected.** D-06, D-07, D-08, D-09.

**What would close it.** Tilt and thickness fits, fault-containing simulations, repeated areas.

## Topic 5: Sampling and statistics

**What the paper does.** Three spots on one crystal, one lamella each as far as stated.

**What standard practice requires.** Independent regions enough to test a correlation, with uncertainties.

**Assessment.** Gap: n = 3 for every structure–response statement; no errors on MOKE amplitudes, fractions or shifts (θ alone has them).

**Claims affected.** C-02, C-06, D-09, E-03, E-05, E-07.

**What would close it.** Ten or more spots across the signal range and both signs.

## Topic 6: Characterization, labelling and availability

**What the paper does.** Transport, neutrons, Raman (SI 1); no data or code statement.

**What standard practice requires.** Consistent labels; data for the main results available.

**Assessment.** Gap: Raman legend and caption conflict; neutron data do not by themselves fix the magnetic structure; no composition measurement of the three spots although ref. 20 reports V:Nb data per polytype; transport crystal not identified; no data or code statement.

**Claims affected.** A-05, A-07, E-03.

**What would close it.** Corrected labels, EDS at the three spots, a data deposit with the structure files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Analysis repeatable | not enough detail to tell | Topics 2, 4 |
| P-3 | Uncertainties on headline quantities | departs | Topic 5 |
| P-4 | Calibrations described | not enough detail to tell | Topic 1 |
| P-5 | Control where effect absent | departs | Topic 4; D-06 |
| P-6 | Alternatives tested | departs | D-02, D-06, E-08 |
| P-7 | Processing described | complies | Topics 2, 3 |
| P-8 | Robust to processing choices | departs | Topic 2 |
| P-9 | Evidence proportional to claim | departs | E-01, E-05, E-07 |
| P-10 | More than one line per headline | departs | C-06, D-04 |
| P-11 | Values consistent | departs | A-04, A-07, B-04, D-08 |
| P-12 | Figures match text | departs | B-04, A-07 |
| P-13 | Independent regions | departs | Topic 5 |
| P-14 | Scatter fits measurement | complies | B-02 |
| P-15 | T-mod vs static Kerr | departs | Topic 1 |
| P-16 | Stacking fractions validated | departs | Topic 2; C-03 |
| P-17 | Faults separated from strain | departs | Topic 3; D-02 |
| P-18 | Mis-tilt excluded | departs | Topic 4; D-06 |

## Effect on verdicts

No verdict changed.
