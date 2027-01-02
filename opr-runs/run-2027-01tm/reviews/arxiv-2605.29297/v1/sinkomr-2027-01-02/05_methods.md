# Phase 5: Methods

## Topic 1: Separation of the anomalous Hall terms

**What the paper does.** Antisymmetrizes ρyx, removes R0B by a two-term fit (Eq. 1), then fits ρA/(Mρxx) against ρxx with two lines using 1 T data (Eq. 2, Fig. 4d).

**What standard practice requires.** Independent variation of residual resistivity, or a stated assumption checked against calculation [C-001, C-002].

**Assessment.** Sound: the raw Hall sweeps and magnetization are good and let the total σxy be recomputed. Gap: the decomposition is underdetermined, and the total σxy is never plotted or compared with the parts.

**Claims affected.** C-01 to C-07.

**What would close it.** Plot measured σxy(T) and σxy/M; a disorder series; show residuals and a smooth fit.

## Topic 2: Thermoelectric measurement

**What the paper does.** 1 kΩ heater, field-antisymmetrized Nernst voltage, α from Eq. 3 (p. 3, p. 6).

**What standard practice requires.** State how ∇T and the contact geometry were measured and their uncertainty (unverified judgement).

**Assessment.** Sound: the sign change is visible in raw sweeps and Eq. 3 closes with Fig. 5a,b. Gap: no thermometry, ∇T, dimensions or uncertainties; Fig. 5d's SA scale disagrees with Fig. 5a.

**Claims affected.** D-01 to D-08.

**What would close it.** Describe thermometry and geometry; correct Fig. 5d.

## Topic 3: Magnetometry

**What the paper does.** ZFC/FC M(T), M(B) in two orientations (Figs. 3, 4a).

**What standard practice requires.** A stated TC criterion (unverified judgement).

**Assessment.** Sound for anisotropy and moment. Gap: conflicting labels in Fig. 3c; directions apparently swapped in the text.

**Claims affected.** B-01, B-02.

**What would close it.** Relabel; Arrott plots.

## Topic 4: Crystals and characterization

**What the paper does.** Flux growth from La flux; EDX; single-crystal XRD (pp. 3–4).

**What standard practice requires.** Composition table and refinement statistics (unverified judgement).

**Assessment.** Gap: neither is shown; two space groups are written; number of crystals is not stated.

**Claims affected.** A-01 to A-04.

**What would close it.** CIF, EDX table, sample list per figure.

## Topic 5: First-principles calculations

**What the paper does.** VASP PBE, 500 eV, 7×7×7, SOC, ferromagnetic state (pp. 3, 7).

**What standard practice requires.** State U, moments and lattice; for a transport claim compute σxy and α [C-004]; document node search and chirality (unverified judgement).

**Assessment.** Gap: no moment, U, lattice, Berry curvature or transport quantity; the Weyl pairing argument uses a symmetry the ferromagnet lacks.

**Claims affected.** E-03 to E-06, D-08, F-02.

**What would close it.** Wannier-based σxy(E), α(T), fixed-moment runs.

## Topic 6: Uncertainty, replication, availability

**What the paper does.** No uncertainties except on lattice constants; no replication; no data statement.

**What standard practice requires.** Uncertainties carried into derived values and data available (core cards).

**Assessment.** Gap. It matters most for the two-line fit, where the break depends on point-level precision.

**Claims affected.** C-02 to C-05.

**What would close it.** Error bars, a second crystal, a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 6 |
| P-2 | Analysis reproducible | not enough detail to tell | Topics 1, 2 |
| P-3 | Uncertainties on values | departs | Topic 6; C-03 |
| P-4 | Thermometry and calibration | departs | Topic 2 |
| P-5 | Comparison without Lifshitz signature | departs | F-03 |
| P-6 | Alternatives tested | departs | C-06, D-08, F-01, F-03 |
| P-7 | Processing described | complies (briefly) | Topic 1; B-07 |
| P-8 | Robust to fit choices | departs | C-02, C-04 |
| P-9 | Evidence proportionate | departs | F-02, F-03, F-04 |
| P-10 | Independent support | departs | F-03 |
| P-11 | Conclusions match results | departs | F-04, F-05 |
| P-12 | Numbers consistent | departs | B-06, C-09, D-03 |
| P-13 | Labels match text | departs | B-02 |
| P-14 | Crystals and replication | departs | Topic 4 |
| P-15 | Scatter and parameter count | departs | C-02 |
| P-16 | Skew scaling form | departs | C-01, C-07 |
| P-17 | Single-sweep separability | departs | C-01 |
| P-18 | Conductivity regime | departs | B-06 |
| P-19 | Nernst closure | departs (Fig. 5d only) | D-03 |
| P-20 | Magnetometry consistency | departs | B-01, B-02 |
| P-21 | Refinement and dopant size | departs | A-01, A-03 |
| P-22 | Weyl node documentation | departs | E-04, E-05 |
| P-23 | DFT details and transport | departs | E-06 |

## Effect on verdicts

No verdict changed.
