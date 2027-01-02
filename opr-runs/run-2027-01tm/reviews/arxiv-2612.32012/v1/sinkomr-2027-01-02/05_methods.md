# Methods deep-dive

## Topic 1: Samples and composition

**What the paper does.** CVT growth; (00l) and (hk0) specimens; XRD, EDS, HRTEM/SAED.

**What standard practice requires.** A refinement with site occupancies for a non-stoichiometric phase [C-002, C-012].

**Assessment.** Gap. Orientation and local order are shown; occupancies, atomic positions and sample count are not.

**Claims affected.** A-02, A-03, A-04, B-06.

**What would close it.** Single-crystal refinement of the transport specimens.

## Topic 2: Magnetometry

**What the paper does.** M(B) for two field directions at many temperatures.

**What standard practice requires.** One value per quantity, stated masses, same specimen as transport [C-010].

**Assessment.** Gap. In-plane curves disagree between Fig. 3a and Fig. 6a,b (1.50 vs 2.11 µB/f.u. at 2 K; saturation near 0.9 T vs below 0.2 T). The easy-plane conclusion is robust: 3.5 T along c is far above the demagnetizing limit of about 0.57 T.

**Claims affected.** B-06, B-07, C-05, F-01.

**What would close it.** Specimen identity, mass and shape for every curve; remeasurement.

## Topic 3: Hall decomposition

**What the paper does.** Linear fit at 4-9 T for the ordinary term; ρA from M(H); remainder called topological. Details only in Fig. S2.

**What standard practice requires.** Stated ρA model, antisymmetrized data, M on the Hall specimen, tests for multiple AHE channels [C-010, C-011].

**Assessment.** Gap. Sound: raw total ρxy is shown for all temperatures, and the 2 K low-field anomaly is visible in it. The rest cannot be repeated from the text.

**Claims affected.** F-01, F-02, F-08.

**What would close it.** Formula and raw data; same-specimen M(H); minor loops.

## Topic 4: Scaling analysis

**What the paper does.** ρA against ρxx² over 2-320 K (Fig. 4d).

**What standard practice requires.** Proper separation of residual resistivity and constant M [C-009].

**Assessment.** Gap for B//ab: resistivities differ from Fig. 1d, low-temperature Hall values differ from Fig. 3c, M falls by 30% (the slope alone is similar, 210-230, with Figs. 1d and 3c). Sound for B//c: inputs match Figs. 1d and 2e.

**Claims affected.** D-01 to D-05.

**What would close it.** Tabulated inputs; ρA/M fit with uncertainties.

## Topic 5: Calculations

**What the paper does.** PBE (cites PBEsol [C-013] alongside PBE), SOC, U = 1 eV, moments 25° from y, Wannier interpolation, 201³ mesh.

**What standard practice requires.** Magnetization direction of the measured state; sensitivity to U and E_F [C-007].

**Assessment.** Gap. The mesh is fine; the direction, U and the choice of 25° are not justified, and U appears only in passing.

**Claims affected.** E-01, E-03 to E-06, D-05.

**What would close it.** σ for M//c and M//ab, relaxed anisotropy energies, U and E_F scan.

## Topic 6: Uncertainty, replication and availability

**What the paper does.** No uncertainties, no specimen dimensions, no count of crystals; data on request.

**What standard practice requires.** Stated uncertainties and accessible data (core cards C-UNCERTAINTY, C-AVAILABILITY).

**Assessment.** Gap. Values are quoted to five digits.

**Claims affected.** C-02, D-03, F-02.

**What would close it.** Uncertainty budget including geometry; data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties and geometry | departs | Topic 6; C-02 |
| P-3 | Alternatives tested | departs | F-07, F-08 |
| P-4 | Processing described and robust | not enough detail to tell | Topic 3 |
| P-5 | Conclusions matched to evidence | departs | C-04, F-09 |
| P-6 | Internal consistency | departs | B-01, B-06, D-04, E-04 |
| P-7 | Sample number and replication | departs | Topic 6 |
| P-8 | Antisymmetrization, same specimen | not enough detail to tell | F-01 |
| P-9 | Multi-channel AHE excluded | departs | F-01, F-08 |
| P-10 | Scaling inputs and M | departs | D-02, D-04 |
| P-11 | Calculation direction and sensitivity | departs | E-05 |
| P-12 | Lattice geometry of structure type | departs | A-02 |
| P-13 | Moment against prior bulk | departs | B-06 |

## Effect on verdicts

No verdict changed.
