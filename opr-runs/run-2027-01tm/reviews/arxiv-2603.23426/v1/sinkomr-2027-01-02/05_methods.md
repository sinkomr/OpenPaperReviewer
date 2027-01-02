# Methods deep-dive

## Topic 1: Crystals and structure

**What the paper does.** Flux growth (p. 4); XRD with a Rietveld model including Mn/Sb antisites (p. 5, Fig. 1, Table).
**What standard practice requires.** A physically sensible model, not only small R values [C-010]; composition by an independent probe.
**Assessment.** Gap. Tabulated coordinates give a 2.19 A contact; no goodness of fit, occupancy errors or composition; number of crystals not stated. The growth recipe is fully stated (sound).
**Claims affected.** A-02, A-03, A-04, F-09.
**What would close it.** Corrected coordinates with uncertainties, bond lengths, EDS/ICP, single-crystal XRD or STEM.

## Topic 2: DC magnetometry

**What the paper does.** M(T) at five fields and M(H) to 7 T for two orientations (Fig. 2).
**What standard practice requires.** Saturation moment per ion, Curie-Weiss analysis, stated ZFC/FC protocol.
**Assessment.** Sound as data: two orientations, several fields, consistent anisotropy. Gap in analysis: no moment per Mn, no Curie-Weiss fit, no demagnetisation statement.
**Claims affected.** B-07, B-09, A-06.
**What would close it.** Report M per Mn, effective moment, and M to saturation.

## Topic 3: AC susceptibility and dynamics

**What the paper does.** Nine frequencies, 250 Hz to 10 kHz, 5 Oe (Fig. 3).
**What standard practice requires.** Wide frequency range; z nu, T_SG and tau0 reported [C-003]; DC-field and time-dependent tests to separate glass types [C-004].
**Assessment.** Sound: real and imaginary parts at many frequencies, two fit forms compared. Gap: 1.6 decades only, exponent omitted, frequency convention mixed, axis in Fig. 3d mislabelled, no mass normalisation, no blank.
**Claims affected.** C-02, C-05, C-07, C-08, C-10, C-11.
**What would close it.** Extend to 0.1 Hz; aging and memory; publish Tf(f) table.

## Topic 4: Heat capacity

**What the paper does.** 2 to 50 K at 0 and 9 T; low-T fit (Fig. 4).
**What standard practice requires.** Lattice reference and magnetic entropy when arguing about ordering.
**Assessment.** Gap: no lattice subtraction; field effect misdescribed; theta_D miscalculated. The fitted gamma and beta reproduce from the inset (sound).
**Claims affected.** D-01 to D-06.
**What would close it.** Nonmagnetic analogue (e.g. a lattice reference) and C_mag(T, H).

## Topic 5: Hall transport

**What the paper does.** rho_yx(H) to 9 T at seven temperatures; derivative comparison with M (Fig. 6).
**What standard practice requires.** rho_xx measured together; antisymmetrisation stated; rho_xy = R0 Hz + Rs Mz decomposition [C-011]; units consistent with derived density.
**Assessment.** Sound: temperature series and comparison of Hall and magnetisation field scales. Gap: no rho_xx, no geometry or antisymmetrisation, Hall-axis unit (probably mislabelled) in conflict with p, no decomposition.
**Claims affected.** E-02, E-06, E-07, F-06, F-07.
**What would close it.** SI-unit rho_xx and rho_xy on one crystal with thickness and decomposition.

## Topic 6: Consistency and availability

**What the paper does.** Values repeated in text, table and figures; data on request (p. 13).
**What standard practice requires.** One value per quantity; data deposited.
**Assessment.** Gap: lattice constants, node energy (7 vs 0.7 meV), Ref. [39] description, second-step field and figure numbers disagree; data on request only.
**Claims affected.** A-03, B-08, F-01, F-04, E-04.
**What would close it.** Correct the values; deposit raw data and fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties carried through | departs | A-04, C-07, E-02 |
| P-3 | Alternatives tested by measurement | departs | B-09, C-02, C-05 |
| P-4 | Processing described | departs | C-07, E-03 |
| P-5 | Conclusions match evidence | departs | F-07, F-10 |
| P-6 | Consistency and recomputation | departs | C-10, D-05, E-02 |
| P-7 | Number of crystals, fit parameters | not enough detail to tell | Topic 1 |
| P-8 | Physically sensible refinement | departs | A-04 |
| P-9 | Glass tests beyond peak shift | departs | C-05, C-11 |
| P-10 | Dynamic exponent and tau0 | departs | C-07 |
| P-11 | Hall decomposition with rho_xx | departs | E-06, E-07 |

## Effect on verdicts

No verdict changed.
