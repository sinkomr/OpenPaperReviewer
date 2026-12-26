# Methods

## Topic 1: Magnetotransport of the arrays
**What the paper does.** dV/dI maps against bias, B⊥ and B∥; four-point from corners (p. 2).
**What standard practice requires.** Temperature, excitation, sweep protocol and line cuts (reviewer judgement).
**Assessment.** Sound in showing raw-looking two-dimensional maps in which the headline features are directly visible. Gap: temperature, electronics, sweep rate/direction, array size and contact layout (in the missing supplement) are not given.
**Claims affected.** D-03, D-05 (generality), B-03, B-06.
**What would close it.** A methods section.

## Topic 2: Vector-field alignment
**What the paper does.** Applies B∥ to 500 mT with B⊥ set to f (pp. 3–5); no compensation described.
**What standard practice requires.** Measure and compensate the perpendicular component from sample–magnet misalignment [C-005].
**Assessment.** Gap. At 170 mT, 0.1° of tilt is 0.30 mT, about 0.1 of the small array's flux period (2.8 mT) and 0.04 of the square's (7.4 mT). Fig. 3d (peaks at nominal positions at 100 mT, θ = 0) limits the θ = 0 component; the component seen at θ = 90° is unconstrained.
**Claims affected.** C-06 (asymmetry), C-01 and C-02 only in relative amplitudes; D-03 supported by Fig. 3d.
**What would close it.** B⊥ sweeps at several (B∥, θ) to locate f = 0.

## Topic 3: Controls and device comparison
**What the paper does.** One square, one small and one large super-honeycomb device.
**What standard practice requires.** Replication and a control that varies one thing.
**Assessment.** The large device is a useful contrast, and f = 0 data give an internal null for the minimum. Gap: no replicate; spacing, island size, cell area and Ic all differ between devices.
**Claims affected.** A-02, D-05, F-01.
**What would close it.** Graded series and a second small device.

## Topic 4: Orbital and other in-plane mechanisms
**What the paper does.** A single-junction Fraunhofer estimate (p. 4).
**What standard practice requires.** Consider orbital effects in the proximitised 2DEG under the superconductor [C-006].
**Assessment.** Gap for the network as a whole; a single-junction node is disfavoured by the f = 0 data (D-06).
**Claims affected.** C-03, F-01.
**What would close it.** Island-size dependence or a calculation.

## Topic 5: Simulation
**What the paper does.** XY plus φ0 with random junction lengths, annealed by RCSJ dynamics (pp. 4–5).
**What standard practice requires.** Parameters, disorder statistics and the computed observable (reviewer judgement).
**Assessment.** The f = 1 and 2 ground states are a sound illustration. Gap: no Ic is shown, disorder width and field units are missing, and a uniform φ0 is a pure gauge.
**Claims affected.** E-02, E-03.
**What would close it.** Disorder-averaged Ic(B∥, f).

## Topic 6: Reporting and availability
**What the paper does.** Refers to a supplement as "S.??"; no data or code statement.
**What standard practice requires.** Supplement posted; data availability stated.
**Assessment.** Gap.
**Claims affected.** C-07, D-07.
**What would close it.** Posting the supplement and data.

## Checklist close-out
| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Features readable quantitatively | departs | B-03, B-04; Topic 1 |
| P-2 | Field misalignment compensation | not enough detail to tell | C-06; Topic 2 |
| P-3 | Alternatives tested | departs | C-03, D-06, F-01 |
| P-4 | Derived numbers reproduce, uncertainty | departs (no uncertainties; numbers reproduce) | A-01 |
| P-5 | Spin-orbit mechanism isolated | departs | C-03 |
| P-6 | Simulation reported and compared | departs | E-02, E-03 |
| P-7 | Devices and repeats | departs | D-03, D-05; Topic 3 |
| P-8 | Temperature and protocol | departs | Topic 1 |
| P-9 | Control isolates one variable | departs | A-02, F-01 |
| P-10 | Availability and supplement | departs | Topic 6 |

## Effect on verdicts
No verdict changed in Phase 5. Phase 7 later changed D-06 and the severity of E-03 (see 07_verification.md).
