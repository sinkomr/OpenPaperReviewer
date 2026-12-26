# Phase 5: Methods

## Topic 1: Crystals and sample identity

**What the paper does.** Sn-flux crystals, SEM/EDX, single-crystal XRD, Laue (p. 4, Fig. S1).

**What standard practice requires.** Say which crystal carries each result, with dimensions and alignment.

**Assessment.** Gap. Growth and phase identification are adequate. No crystal count, identifiers, dimensions, mass or refinement statistics are given, so it cannot be told whether M, Cp, transport and pressure data come from one crystal.

**Claims affected.** B-08, C-08, D-06.

**What would close it.** A table of crystals against figures, with orientation accuracy.

## Topic 2: Magnetometry and the pressure series

**What the paper does.** MPMS-XL; BeCu piston cell, Daphne oil, Sn manometer (p. 4).

**What standard practice requires.** A zero-pressure reference in the cell, same crystal and orientation, with cell background handling (unverified judgement).

**Assessment.** Gap, the most consequential one. The paper does not say how the 0 GPa data were mounted. Their paramagnetic magnetization is about 1.4 times that of every pressurized run (Figs. 5a, 6a-c), and their critical fields are about 0.8 times (Fig. S5d). The manometer method and the persistence of hysteresis are sound. The stated field range (1 T) does not match Fig. 6f (7 T). No pressure uncertainty or low-temperature pressure value is given.

**Claims affected.** D-03, D-05, D-06, D-07, D-08, D-09, D-10, F-05.

**What would close it.** 0 GPa in-cell runs before and after the pressure series; orientation check; raw SQUID response fits in the cell.

## Topic 3: Heat capacity

**What the paper does.** PPMS relaxation, 2-14 K, to 0.8 T in the methods (1.0 T in Fig. 3), field points measured three times (p. 4).

**What standard practice requires.** A long-pulse or slope analysis across first-order transitions [C-006].

**Assessment.** Gap for the absolute values and hysteresis width at TN2; sound for locating anomalies. Scatter between the three repeats is not shown.

**Claims affected.** A-04, A-05, B-07.

**What would close it.** Long-pulse heating and cooling traces.

## Topic 4: Electrical transport

**What the paper does.** Four-probe ac, to 9 T, rotator angles to 360° (pp. 4, 10-12).

**What standard practice requires.** Both field polarities, symmetrized ρxx and antisymmetrized ρxy, stated contact geometry and current (unverified judgement).

**Assessment.** Sound for the B ∥ c magnetoresistance, whose features are large and match magnetization and Cp. Gap for ρxy: no antisymmetrization, contact geometry or excitation current is given, and the B ∥ I curve in Fig. 4f is not zero. The angle convention differs between Fig. 2c and Figs. 4g,h, and Fig. 4f's angles are undefined.

**Claims affected.** C-07, C-08, C-09, C-11, C-12, C-13.

**What would close it.** Raw ρxy at ±B, the antisymmetrized result, and a second crystal in a Hall-bar geometry.

## Topic 5: Data reduction and uncertainties

**What the paper does.** Critical fields from dM/dB, transition temperatures from dM/dT, phase diagrams with dashed guides.

**What standard practice requires.** Stated criteria and uncertainties.

**Assessment.** Gap. No uncertainty on any value; the same quantity differs between text, figures and SI (B-02, A-07, D-02; TN2 at 0.3 T in Figs. 5d and S5b).

**Claims affected.** A-07, B-02, D-02, D-03.

**What would close it.** One criterion per quantity, values with uncertainties, plotted points equal to measured ones.

## Topic 6: DFT

**What the paper does.** VASP PAW-PBE with SOC; 4f in core for the non-magnetic state; DFT+U (6 eV) for FM and in-plane AFM states (pp. 5-6).

**What standard practice requires.** Model the measured magnetic order when linking bands to magnetic behaviour (unverified judgement).

**Assessment.** Sound for the non-magnetic bands and Fermi surface; gap for any link to the measured phases. The paper states that the calculations do not describe the magnetic states.

**Claims affected.** C-05, E-04, E-06.

**What would close it.** Bands for the collinear c-axis structure.

## Topic 7: Availability

**What the paper does.** No data or code availability statement.

**What standard practice requires.** Data for the main results in a repository or a stated reason.

**Assessment.** Gap.

**Claims affected.** none.

**What would close it.** Deposit the M, Cp, ρ and pressure data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 7 |
| P-2 | Analysis repeatable | departs | Topics 4, 5 |
| P-3 | Uncertainties stated | departs | Topic 5; A-07 |
| P-4 | Calibrations stated | not enough detail to tell | Topic 2 |
| P-5 | Null controls | departs | C-12, D-06 |
| P-6 | Alternatives tested | departs | C-05, C-13, D-06 |
| P-7 | Robustness to processing, raw data | not enough detail to tell | Topic 4 |
| P-8 | Conclusions match results | departs | D-09, F-05 |
| P-9 | Independent support | complies | A-04, C-03 |
| P-10 | Values consistent | departs | A-02, B-02, D-02, F-01 |
| P-11 | Derived numbers recompute | complies | A-09, A-10; exception A-02 (Ho-Ho distance) |
| P-12 | Panels and angles defined | departs | Topic 4 |
| P-13 | Crystal count and identity | departs | Topic 1 |
| P-14 | Field (anti)symmetrization | not enough detail to tell | C-11, C-12 |
| P-15 | Anomalous Hall separated | departs | C-13 |
| P-16 | One mounting for pressure series | not enough detail to tell | D-06 |
| P-17 | Cp method at first order | not enough detail to tell | Topic 3 |
| P-18 | DFT states match measured | departs | E-06 |

## Effect on verdicts

No verdict changed.
