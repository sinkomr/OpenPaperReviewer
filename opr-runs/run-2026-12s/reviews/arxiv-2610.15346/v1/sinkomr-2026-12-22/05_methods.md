# Phase 5: Methods deep-dive

## Topic 1: The memristive unit

**What the paper does.** A circuit-board unit (Fig. 2b) with threshold behaviour (Fig. 2a), driven at 1 kHz, 10 Vpp; current read from an AD844 voltage-to-current stage (p. 26).

**What standard practice requires.** In this review's judgement, a schematic or component list, and switching statistics and stability of the states. A methods article on recommended characterisation exists [C-008, abstract only; its specific requirements were not read].

**Assessment.** Gap. One loop is shown, no current unit, no V_t, β or resistance limits, no retention, and no statement whether the unit is an emulator.

**Claims affected.** A-01, A-04, A-05, F-01.

**What would close it.** Schematic, parameters, per-unit cycle and retention data.

## Topic 2: Coupled-unit ordering experiment

**What the paper does.** Describes the wiring (p. 26); results are deferred to the supplement.

**What standard practice requires.** The measured traces for the headline statement, with the number of pairs and trials.

**Assessment.** Gap: the main text has no measured ordering data.

**Claims affected.** B-01, B-02, G-03, G-04.

**What would close it.** Traces for both polarities and several initial conditions.

## Topic 3: Circuit-model simulations

**What the paper does.** 1D domain walls (200 trajectories per point), 2D selection and recovery (400 per point), bootstrap and Wilson intervals.

**What standard practice requires.** All parameters and code, and null inputs for a recovery test.

**Assessment.** Statistics are sound and criteria stated. Gap: C, drive, saturation, noise and initial amplitudes are missing; no null input. The 1D boundary agrees with a hand estimate (B-06), and 1000 Ω follows from R_NN = 8 kΩ.

**Claims affected.** B-04, B-06, C-01 to C-06.

**What would close it.** A parameter table and code; recovery of unrelated inputs.

## Topic 4: Transport lattice and Laplacian reconstruction

**What the paper does.** All 36 nodes excited, Z inverted by truncated SVD, elements averaged by displacement, 2×2 Bloch eigenvalues (Eqs. 46-53).

**What standard practice requires.** Component values and tolerances, and the calculated Laplacian bands of the same circuit beside the measured ones [C-007 gives the circuit-Laplacian framework].

**Assessment.** The measurement procedure is complete and sound in outline (KCL in Eq. 47 is correct, full impedance matrix measured). Gaps: no resistor values, tolerances, uncertainties or theory overlay; boundary conditions and the rendering of 'spectral intensity' are not described; the spread of matrix elements before averaging is not shown.

**Claims affected.** D-05, E-01, E-02, E-03, E-05, E-09.

**What would close it.** Component table, overlay, element-wise scatter, eigenvector weights.

## Topic 5: Reservoir protocol and controls

**What the paper does.** Fixed mask, final current of 120 simulated units, linear softmax readout, ten seeds, four baselines.

**What standard practice requires.** A model tied to device data, and controls that separate memory and nonlinearity from simple access to the input [C-004].

**Assessment.** Data splits and paired seeds are sound. Gaps: no calibration; OFF-120 sees only column 18 (blank in 98.6% of test images, computed in this review); no linear-memory baseline. 48,000 + 8,000 leaves 4,000 of 60,000 training images unaccounted; "validation set" and "five-fold cross-validation" are both used for hyperparameters.

**Claims affected.** F-01 to F-06.

**What would close it.** Fitted parameters and overlay; a linear-integrator control; a timing sweep.

## Topic 6: Availability

**What the paper does.** Data on request; no code statement; supplement cited but absent.

**What standard practice requires.** Deposited data and code.

**Assessment.** Gap.

**Claims affected.** A-04, B-01, B-02, E-10.

**What would close it.** Post the supplement, data and code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 6 |
| P-2 | Code and parameters | departs | Topics 3, 5 |
| P-3 | Samples consistent everywhere | not enough detail to tell | Topic 2; A-04 |
| P-4 | Numbers and algebra recomputable | complies | B-03, D-02; departs in D-04 |
| P-5 | Figures, units, scales | departs | A-03, E-06 |
| P-6 | Separate panels separate data | complies | Fig. 5a,b similar but not identical |
| P-7 | Null control | departs | C-05, F-03 |
| P-8 | Alternatives tested | departs | C-03, E-02 |
| P-9 | Evidence proportional | departs | B-01, E-09 |
| P-10 | Conclusions match results | departs | G-03, G-04 |
| P-11 | Values beyond limits | complies | F-02 |
| P-12 | Processing described | departs | Topic 4 |
| P-13 | Independent units stated | departs | A-01, B-02 |
| P-14 | Effect sizes with uncertainty | not enough detail to tell | C-02 (given); F-02 (absent) |
| P-15 | Analysis choices disclosed | complies | Topic 3; F-06 |
| P-16 | Scatter against noise | not enough detail to tell | Fig. 4 shows rendered curves only |
| P-17 | Uncertainties on measurements | departs | Topic 4 |
| P-18 | Calibration and tolerances | departs | Topic 4 |
| P-19 | Memristive characterisation | departs | Topic 1 |
| P-20 | Circuit prediction with values | departs | E-01 |
| P-21 | Reservoir baselines isolate dynamics | departs | F-03 |

## Effect on verdicts

No verdict changed.
