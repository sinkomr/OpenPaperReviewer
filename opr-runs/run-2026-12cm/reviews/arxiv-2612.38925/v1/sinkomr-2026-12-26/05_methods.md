# Phase 5: Methods

## Topic 1: Magnetotransport and two-carrier analysis
**What the paper does.** One FIB device; ρxx (I⊥a) and ρyx (I∥a) averaged, resampled and fitted together with a two-carrier model from 81 starting points (SI pp. 18-23).
**What standard practice requires.** A carrier model consistent with the band structure's neutrality condition, parameter uncertainties, stated (anti)symmetrization (judgement from derivation; no outside source).
**Assessment.** Sound: multi-start search, simultaneous fit, explicit caveat that the model is minimal, odd Hall curvature clear against noise. Gap: n ≠ p conflicts with compensation for stoichiometric BaAu2; two current paths in one tensor; fit misses ρ(0) by about 10%; no uncertainties.
**Claims affected.** D-04, D-06, E-01.
**What would close it.** Constrained multi-carrier or Boltzmann analysis, same-path tensor components, profile-likelihood errors.

## Topic 2: XPS and core-level calculation
**What the paper does.** Fractured samples, Au reference, pseudo-Voigt doublets, Fermi-edge charging check, Z+1 supercells with AuZn and AuMg benchmarks.
**What standard practice requires.** Surface condition assessed and shift uncertainty given [C-004 for the method].
**Assessment.** Sound: charging check, honest report of surface carbonate, two benchmarks. Gap: surface Au/Ba 0.68, one spectrum per material, no uncertainty, 0.08 eV calculation-experiment difference with benchmark errors to 0.2 eV.
**Claims affected.** B-01, B-04, B-06.
**What would close it.** In-vacuum cleaved or probe-depth-varied measurement; fit uncertainties.

## Topic 3: Electronic-structure calculation
**What the paper does.** Quantum ESPRESSO, PBE, PAW, experimental lattice, 12^3 grid; projected bands, Fermi surface, gap, Zak map.
**What standard practice requires.** Settings stated; convergence and functional sensitivity where small energies matter.
**Assessment.** Sound: settings are stated; results are internally consistent between Figs. 2, 3, S9 and S10. Gap: no rigid-shift or functional test, although parts of the sheet lie within about 0.1 eV of E_F; no DOS or pocket volumes; SI cites the wrong references for Z+1 and charge analysis.
**Claims affected.** C-01, C-02, C-12, E-01.
**What would close it.** Report pocket volumes (which must balance), DOS(E_F) by orbital, and a shift test.

## Topic 4: Samples, handling and stability
**What the paper does.** Arc melting, XRD, EDX, EBSD-oriented FIB devices, under 10 min air exposure.
**What standard practice requires.** Phase, composition and orientation shown; number of devices stated.
**Assessment.** Sound: thorough phase, orientation and air-stability documentation. Gap: number of devices not stated; device dimensions and their uncertainty not given.
**Claims affected.** A-06, D-02.
**What would close it.** Give dimensions and data for a second device.

## Topic 5: Availability
**What the paper does.** No data or code statement.
**What standard practice requires.** Data for main results findable, or a reason.
**Assessment.** Gap: raw transport and XPS data and calculation inputs are not offered.
**Claims affected.** none.
**What would close it.** Deposit data and input files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 5 |
| P-2 | Uncertainties and calibration | departs | Topics 1, 2 |
| P-3 | Controls | complies | claims A-04, A-05, B-02 |
| P-4 | Ordinary alternatives tested | departs | D-09, A-06 |
| P-5 | Processing described | not enough detail to tell | Topic 1 |
| P-6 | Conclusions match results | departs | E-01, E-03 |
| P-7 | Independent lines of evidence | departs | B-06, E-03 |
| P-8 | Values consistent and recomputable | departs | B-04, D-06 |
| P-9 | Figures show what text says | departs | C-02 |
| P-10 | Number of samples stated | departs | Topic 4 |
| P-11 | Carrier neutrality | departs | D-04 |
| P-12 | Consistent current paths | departs | Topic 1 |
| P-13 | XPS surface representative | departs | B-01; Topic 2 |

## Effect on verdicts

No verdict changed.
