# Phase 5: Methods

## Topic 1: Devices and sample accounting

**What the paper does.** Graphite dual-gated hBN-encapsulated rhombohedral devices, stacking found by near-field imaging and AFM isolation (Methods 1). Data: one 4L, three 5L, two 6L, one 8L; 3L, 7L and 9L points with no trilayer source and refs. 14 and 25 for 7L and 9L.

**What standard practice requires.** A list of devices with layer number, which figure uses which, and replication behind each layer-number contrast.

**Assessment.** Gap. Zoom-out maps for moiré exclusion are a sound practice. There is no device table; Figs. 2b, 3 and 4 do not name the device; the surface-state contrast rests on one device per side in the maps shown.

**Claims affected.** B-07, B-09, D-05, D-06.

**What would close it.** A device table with gate capacitances and figure usage, and the source of every point in Fig. 2c,d.

## Topic 2: Gate calibration and derived scales

**What the paper does.** Defines n and D from Ct, Cb (p. 3) and plots Ec·d (Fig. 2d).

**What standard practice requires.** Stated capacitances (or hBN thicknesses), how they were fixed, the D = 0 offset, and the formula and dielectric constant for any derived energy.

**Assessment.** Gap. None is stated. Fig. 2d is reproduced by Dc(N-1)(0.335 nm)/4. The sign of D in the text on p. 7 does not follow the definition on p. 3.

**Claims affected.** B-07, C-01, C-02, D-02, D-08.

**What would close it.** Values of Ct, Cb, offsets, and the Ec·d formula.

## Topic 3: Phase boundaries and uncertainties

**What the paper does.** Takes boundaries from temperature-independent crossings (p. 5); error bars in Fig. 2c,d.

**What standard practice requires.** The procedure and what the error bars are [C-001 shows one criterion: linear fits of conductivity].

**Assessment.** Gap in description; the crossings are visible in Fig. 2a, which is sound. Arrhenius fits behind Fig. S5 are not shown. The decision not to quote an activation gap for the LAF state, because the Arrhenius plot is nonlinear, is argued with data (Fig. S3) and is sound.

**Claims affected.** B-06, B-07, B-08.

**What would close it.** Stated crossing-point rule and uncertainty budget.

## Topic 4: Self-consistent calculation

**What the paper does.** Hartree electrostatics on a tight-binding continuum model, ε = 4, parameters listed (Methods 3; SI 6).

**What standard practice requires.** Hamiltonian, parameters, and the electrostatic recursion; comparison with earlier screening theory [C-004, C-009].

**Assessment.** Largely sound and unusually complete. The screened potential and S can be checked against Fig. 2e (they agree). Gaps: no code; no unscreened comparison; the criterion for the calculated Dc is not given; no treatment of the interacting LAF state, although its critical field is interpreted.

**Claims affected.** C-01, C-05, C-06, C-07.

**What would close it.** Dc criterion, an unscreened curve, code.

## Topic 5: Magnetotransport and edge analysis

**What the paper does.** Hall-bar Rxx and Rxy maps; conductivities in Fig. S13; schematic level assignment.

**What standard practice requires.** Contact configuration, geometry factor, inversion formula; non-local or length-dependent tests for edge-mode mechanisms [C-007, C-008].

**Assessment.** Gap. The maps are rich and show the crossing lattice well. The axis scale of Fig. S13c,d is inconsistent with the description, and no edge-transport test or contact-equilibration analysis is given. Two-band fits are at unmatched D.

**Claims affected.** B-05, E-05, E-06, E-08.

**What would close it.** Non-local data, edge-length dependence, corrected axes.

## Topic 6: Consistency, data and code

**What the paper does.** Data "within this paper and its Supplementary Information files or ... upon request"; no code statement.

**What standard practice requires.** Deposited source data and code.

**Assessment.** Gap. Also: Fig. 2b caption says 1.5-200 K while data stop at 10 K; SI 9 cites Fig. S11(a) for the 1 T map that is Fig. S10(a); SI 8 points to "Fig. 2(b)" for two-gate Landau features, which is a temperature plot.

**Claims affected.** B-03, D-05.

**What would close it.** A repository with maps and line cuts; corrected references.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Reusable data | departs | Topic 6 |
| P-2 | Code and analysis steps | departs | Topics 2, 4 |
| P-3 | Uncertainties and origin | departs | Topic 3; B-05 |
| P-4 | Capacitance and offset calibration | not enough detail to tell | Topic 2 |
| P-5 | Matched control | departs | D-05 |
| P-6 | Alternatives tested | departs | E-06, C-04 |
| P-7 | Processing and raw data | not enough detail to tell | Topic 5; E-08 |
| P-8 | Independent lines of evidence | complies | F-03 |
| P-9 | Conclusions matched to results | departs | F-04, F-05, C-09 |
| P-10 | Internal consistency | departs | D-08, E-07, Topic 6 |
| P-11 | Derived numbers recomputable | complies | C-01, B-04, C-06 |
| P-12 | Device count | departs | Topic 1 |
| P-13 | Two-gate slopes, capacitance ratio | departs | D-02, D-04 |
| P-14 | Equilibration and spin protection | departs | E-06 |
| P-15 | Screening compared at same D | complies | Fig. S7; C-06, D-06 |
| P-16 | Earlier thickness series | departs | F-01 |

## Effect on verdicts

No verdict changed.
