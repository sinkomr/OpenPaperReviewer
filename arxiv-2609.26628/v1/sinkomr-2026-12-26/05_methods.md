# Methods

## Topic 1: Powder XRD and phase identification

**What the paper does.** Two room-temperature runs (methanol-ethanol, neon), Rietveld refinement at 25.2 GPa, Le Bail fits and symmetry-mode indexing at 55 GPa (pp. 6-9, Figs. 2, s1, s3, s4; Tables S1, S2).

**What standard practice requires.** A proposed cell has a plausible volume and, where claimed as a structure, a model with atoms (unverified judgement). Derived angles follow from the coordinates.

**Assessment.** Sound for the low-pressure sequence (two media, refinement). Gap at high pressure and in derived quantities: the R32 cell is unphysical, rotation and bond angles use a relation wrong for this tilt system, and the Table S1 uncertainty on a (0.023 Å) is incompatible with that on V (0.08 Å³ of 241). The "phase fraction" is a peak-height ratio whose two phases sum above 1.

**Claims affected.** B-05, B-06, B-13, G-03, E-11, D-07.

**What would close it.** Volume-constrained re-indexing; corrected angles with coordinates at each pressure.

## Topic 2: Equation of state and Raman analysis

**What the paper does.** Third-order Birch-Murnaghan fits per phase; mode Grüneisen parameters with zero-pressure B0 (Fig. s2).

**What standard practice requires.** Compare moduli at a common pressure with uncertainties (unverified judgement).

**Assessment.** Gap: no uncertainties; the compressibility and γ statements do not follow. Raman tracking of the transitions is qualitatively sound; Im-3 modes are given labels (A1g, A2g) that m-3 does not have, and the Raman-active set for R-3c (A1g + 3Eg) is stated correctly as to count.

**Claims affected.** B-07, B-08, B-09, B-10.

**What would close it.** B(P) curves with errors; γ from B(P).

## Topic 3: Transport, pressure scale and Hc2

**What the paper does.** van der Pauw R(T, H) on powder in NaCl to 79 GPa; pressure set at 300 K; GL and WHH fits (pp. 15-18).

**What standard practice requires.** Stated criterion, zero resistance, field suppression; bounded drift (unverified judgement); correct fit equations [C-006].

**Assessment.** Sound: clear transitions to zero with field suppression at 16-28 GPa, two criteria quoted, drift measured and disclosed. Gap: drift is +3.2 GPa between 300 and 77 K at 8 GPa (Fig. s9) and is not propagated; printed equations are wrong; Fig. 6g labels 14 kOe where 14 T is meant; diffusivity units are wrong; single loading, not stated.

**Claims affected.** C-01, C-02, C-05, C-07, C-08, C-09.

**What would close it.** Low-temperature pressure readings in the transport cell; corrected equations.

## Topic 4: Diamond-cell magnetometry

**What the paper does.** ZFC susceptibility and trapped flux, 7.8-37 GPa, with empty-cell background subtraction and dipole fitting; density and demagnetization factors (pp. 18-19, 24).

**What standard practice requires.** Background subtraction, demagnetization and volume at measuring pressure [C-007]; field-cooled data or an independent bulk probe for a volume statement (unverified judgement).

**Assessment.** Largely sound: background measured, a null at 7.8 GPa, two protocols. Gaps: geometry and porosity taken at ambient pressure, no uncertainty, no field-cooled data, raw signals not shown, background measured at one pressure, nothing above 37 GPa. Trapped flux alone does not separate networks from volume [C-005].

**Claims affected.** D-02, D-05, D-06, D-07, E-10.

**What would close it.** Data above 40 GPa, field-cooled curves, sample dimensions under pressure.

## Topic 5: Consistency of pressure conditions across probes

**What the paper does.** XRD (methanol-ethanol or neon), transport and Raman (NaCl), magnetization (Nujol), low-temperature XRD (neon), with boundaries drawn from run 1 (p. 4).

**What standard practice requires.** Explicit offsets or a combined pressure uncertainty (unverified judgement).

**Assessment.** Gap: run 1 and run 2 boundaries differ by up to 8-11 GPa for single-phase R-3c onset; the paper notes "minor offsets" (p. 4).

**Claims affected.** D-07, D-08, G-01.

**What would close it.** Structure and magnetization with one medium, at low temperature.

## Topic 6: First-principles calculations

**What the paper does.** PBE enthalpies, mode-following to mP16, DFPT coupling without spin-orbit, McMillan-Allen-Dynes with μ* = 0.16.

**What standard practice requires.** Stability of structures, convergence, reproducible Tc, μ* sensitivity (unverified judgement).

**Assessment.** Sound: atom-resolved coupling, both phases computed, most Tc values reproduce. Gaps: one Tc value (20.1 K) does not reproduce; no convergence data or meshes for coupling; no unstable mode shown; mP16 coordinates not given.

**Claims affected.** E-02, E-03, E-05, E-06, E-07.

**What would close it.** Phonons above 43 GPa, a table of structures and settings, Tc(P) with a μ* band.

## Topic 7: Low-temperature lattice measurements

**What the paper does.** V(T) at 1-30 GPa by two extraction methods, pressure monitored (pp. 19-21).

**What standard practice requires.** Isobaric data with uncertainties and dense sampling (unverified judgement).

**Assessment.** Gap: no error bars, 6-8 temperatures, method differences as large as the features, 3.8 GPa drift at 30 GPa. The two-method cross-check and the pressure monitoring are good practice and show the limits.

**Claims affected.** F-01, F-02, F-03.

**What would close it.** Isobaric runs with fine steps and stated errors.

## Topic 8: Availability and referencing

**What the paper does.** Data "will be made available"; no identifier.

**What standard practice requires.** A deposited data set with identifier (core card C-AVAILABILITY).

**Assessment.** Gap. Reference numbering errors at [7]-[10], uncited [5], several wrong figure call-outs.

**Claims affected.** A-01, A-02.

**What would close it.** Deposit data; correct references.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Code and analysis detail | not enough detail to tell | Topics 3, 6 |
| P-3 | Uncertainties stated | departs | C-02, F-02 |
| P-4 | Uncertainty propagation | departs | D-02, B-07, C-09 |
| P-5 | Calibrations | complies | Methods; pressure gauges stated |
| P-6 | Same values everywhere | departs | B-05, B-06, E-05 |
| P-7 | Separate data differ | complies | Figs. 2, 6, 7 show distinct traces; Fig. s7g-i replots Fig. 6d-f in tesla without saying so |
| P-8 | Controls and nulls | complies | 7.8 GPa magnetic null; D-01 |
| P-9 | Alternatives tested | departs | E-10, F-03, G-01 |
| P-10 | Evidence proportional | departs | F-02, F-03 |
| P-11 | Conclusions match results | departs | E-10, F-01, G-02 |
| P-12 | Second probe per claim | complies | D-06; departs for F-02 |
| P-13 | Comparison with prior work | departs | A-04 |
| P-14 | Numbers and citations check | departs | A-02, E-05, B-13 |
| P-15 | Processing and raw data | departs | Topic 4 (raw magnetization not shown) |
| P-16 | Loadings and selection | not enough detail to tell | Topic 3 |
| P-17 | Refinement and second medium | complies | B-01 |
| P-18 | Beam test; moduli at equal pressure | departs | B-04, B-08 |
| P-19 | Physical cell volumes | departs | B-13 |
| P-20 | Zero resistance, field, criterion | complies | C-02, C-05; departs for C-01 |
| P-21 | Drift and media bounded | departs | D-07, E-10 |
| P-22 | Hc2 equations and alternatives | departs | C-07, C-08 |
| P-23 | Shielding volume and demagnetization | departs | D-02 |
| P-24 | Networks against volume | departs | D-05 |
| P-25 | Angle geometry | departs | B-05, E-11 |
| P-26 | Tc reproducible, sensitivity | departs | E-05, E-06 |
| P-27 | Dynamical stability shown | departs | E-03 |
| P-28 | Isobaric, sampled, errors | departs | F-01, F-02 |

## Effect on verdicts

No verdict changed.
