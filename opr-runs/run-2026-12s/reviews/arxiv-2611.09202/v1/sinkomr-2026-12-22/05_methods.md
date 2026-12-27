# Phase 5: Methods deep-dive

## Topic 1: High-pressure single-crystal XRD

**What the paper does.** ID15B, helium medium, 30 K, about 25 pressures, three refinements (p. 14-15, Table 1).

**What standard practice requires.** Absence violations, significance tests on R factors and a symmetry check for subgroup assignments [C-007, unverified].

**Assessment.** Sound: helium loading, many pressure points, lattice parameters with small scatter, EoS consistent with the plotted volumes. Gap: the model selection is in the supplement; main text has no comparison, no coordinates, no displacement sizes; redundancy is low (obs/parameters about 3.8 for Pmm2); only one crystal is evident.

**Claims affected.** A-04, A-05, E-05.

**What would close it.** Comparative refinements of the same data, absence violations, CIFs.

## Topic 2: Raman spectroscopy

**What the paper does.** 514.5 nm, 5 K, 4:1 methanol-ethanol, unpolarized (p. 15-16).

**What standard practice requires.** Selection rules for the geometry used [C-008, unverified]; background and off-sample spectra when new weak lines appear.

**Assessment.** Sound: high resolution (< 0.3 cm-1), 14 pressures, a clear discontinuity. Gap: no geometry or polarization analysis, no off-sample or decompression spectrum, panels a and b differ at 0 GPa.

**Claims affected.** B-01, B-02, B-05, B-09, B-10.

**What would close it.** Polarized spectra, a medium-only spectrum, a table of fitted lines.

## Topic 3: Pressure environment and consistency between techniques

**What the paper does.** Helium for XRD, methanol-ethanol in a different cell for optics; 30 K against 5 K.

**What standard practice requires.** Allowance for non-hydrostatic stress: in methanol-ethanol, effects develop from low pressure on cooling, and helium, argon and nitrogen are much better [C-006].

**Assessment.** Gap. Onsets of about 1 GPa (Raman), 1.8 GPa (XRD figure), 1.5 GPa (abstract) and about 2 GPa (PL text) are treated as one transition, with the difference put down to temperature. No ruby line widths or pressure uncertainties are given.

**Claims affected.** B-02, B-03, C-02.

**What would close it.** Optics in helium on the same loading conditions.

## Topic 4: Photoluminescence

**What the paper does.** 10 µW, InGaAs, 5 K (p. 15-16).

**What standard practice requires.** Absorption or reflectance, or lifetimes and yield, to assign gap character (MoS2 was studied by absorption, photoconductivity and yield [C-009]).

**Assessment.** Sound: broad range, dense points above 3.5 GPa, XA disappearance unambiguous. Gap: no points at 0.95-1.8 and 2.45-3.6 GPa; fringes not treated; no absorption.

**Claims affected.** C-01, C-02, C-04, C-05.

**What would close it.** Reflectance or absorption through 5-8 GPa.

## Topic 5: DFT and DFPT

**What the paper does.** GGA+U, experimental lattice constants with relaxed atoms; phonons (p. 16-17).

**What standard practice requires.** Stated structures and symmetry for each pressure, sensitivity to U; Kohn-Sham gaps are not exciton energies.

**Assessment.** Sound: both magnetic states, limits of Kohn-Sham gaps acknowledged ("without further corrections"). Gap: structures above 12.6 GPa unstated; no U sensitivity; relaxation reported to remove the distortion, and the consequence for the polar assignment is not discussed.

**Claims affected.** B-08, B-09, D-01, D-02, D-03, C-05.

**What would close it.** Total energies of Pmmn, P21/m and Pmm2 at the same cell; relaxed coordinates.

## Topic 6: Availability

**What the paper does.** Supporting information is announced; no data or code statement.

**Assessment.** Gap: no repository, structure deposition or raw frames named. The supplement was not available to this review.

**Claims affected.** A-04, A-05, B-08.

**What would close it.** CIFs and raw data deposited.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | analysis repeatable | not enough detail to tell | Topic 5; D-03 |
| P-3 | uncertainties on headline values | departs | Topic 3; A-04 |
| P-4 | uncertainty propagation | departs | E-02 |
| P-5 | calibration described | complies | p. 14-15; panels differ, B-01 |
| P-6 | null or background comparison | departs | Topic 2; E-04 |
| P-7 | alternatives tested | departs | A-03, A-05, C-05 |
| P-8 | processing described | not enough detail to tell | Raman fits, p. 9 |
| P-9 | raw data shown | complies | Figs. 1c, 2a, 3a |
| P-10 | evidence proportionate | departs | A-05, C-05 |
| P-11 | independent support | departs | A-05, B-10 |
| P-12 | conclusions match results | departs | E-04, E-06, E-07 |
| P-13 | conflicts with prior values | departs | E-01, E-02 |
| P-14 | same values everywhere | departs | A-04; Topic 3 |
| P-15 | numbers recomputable | departs | B-05, E-02; A-06 complies |
| P-16 | figures match text | departs | C-01, B-09; Fig. 3d,e missing |
| P-17 | panels agree | departs | B-01, B-02 |
| P-18 | number of crystals and loadings | departs | Topic 1 |
| P-19 | analysis choices disclosed | not enough detail to tell | supplement unavailable |
| P-20 | scatter fits measurement | complies | Figs. 1a, 3b |
| P-21 | subgroup model justified | not enough detail to tell | A-04, A-05 |
| P-22 | line count allowed by symmetry | departs | A-05, B-05, B-09 |
| P-23 | cryogenic medium considered | departs | Topic 3 |
| P-24 | indirect gap beyond PL loss | departs | C-05 |

## Effect on verdicts

No verdict changed.
