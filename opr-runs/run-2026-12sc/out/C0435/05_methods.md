# Methods deep-dive

## Topic 1: Transport measurement and derivatives

**What the paper does.** Four-point DC I–V at 17 mK; dV/dI and d²V/dI² by differentiation (pp.3–5). Raw I–V curves are not shown.

**What standard practice requires.** Derivative maps need the current step, smoothing and differentiation method, and a test that weak features survive them.

**Assessment.** Gap: none of these is stated. The second-transition feature is broad and weak (about a quarter of the first peak), so processing matters. Sound: line cuts (Fig. 1d) show the f = 0.20 plateau without any second derivative.

**Claims affected.** C-01, C-04, C-05, E-01

**What would close it.** Raw I–V, derivative procedure, line cuts at many f.

## Topic 2: Field calibration and geometry

**What the paper does.** f from the applied field; 8.5 mT quoted for f = 0.525 (p.4).

**What standard practice requires.** State area per plaquette, calibration and offset.

**Assessment.** Gap: 8.5 mT gives f = 1.0 for a 750 nm lattice (A-04); low-current dips are offset by about +0.01 near 1/6 and 1/4. Sound: the dip pattern itself anchors the f axis.

**Claims affected.** A-04, B-03

**What would close it.** Field at f = 1/2, lattice constant of each device, offset.

## Topic 3: Devices, replication and history

**What the paper does.** Main data from a 490 nm-spaced array; supplement S5 uses one 550 nm device (different spacing), at 30 mK and up to 20 µA.

**What standard practice requires.** Replicate the main observation and report history on the same device.

**Assessment.** Gap: history dependence is not shown for the main device; one device per geometry. Sound: the second device reproduces two-stage curves near f = 0.20–0.22 and single-stage behaviour at 0.25, and the history test is shown openly.

**Claims affected.** B-07, C-01, C-03

**What would close it.** The Fig. 2 map repeated after field cooling and reversed sweeps; a second 750 nm device.

## Topic 4: Controls on the two-step feature

**What the paper does.** Commensurate f = 0.25 as comparison.

**What standard practice requires.** Test alternatives: inhomogeneity, edge versus bulk depinning, size dependence [C-001].

**Assessment.** Partly sound: the single-step commensurate curve argues against a fixed two-region sample. Gap: no test of filling-dependent edge or contact effects.

**Claims affected.** C-01, E-01

**What would close it.** Devices of different width and length; contact-configuration check.

## Topic 5: 1D and 2D simulations

**What the paper does.** Overdamped vortex dynamics, exponential noise, 1D 50 wells, 2D '240 wells', B/A = 2, 6, 8 (pp.10–12).

**What standard practice requires.** State temperature, time step, averaging, seeds; analyse structure for wall claims [C-004, C-005]; vary the parameter a claim depends on [C-002].

**Assessment.** Gap: T, Δt, run length not given; non-Gaussian noise without justification; well count conflicts with Fig. 4b; no disorder sweep; no structural analysis. Sound: the model is written out and the 1D two-step behaviour is shown for several fillings.

**Claims affected.** D-02 to D-08, E-01

**What would close it.** Code and parameters; order-parameter analysis; disorder sweep.

## Topic 6: Uncertainty and statistics

**What the paper does.** No uncertainties on Rff, f or transition currents.

**What standard practice requires.** Uncertainties and a stated criterion for transition currents (reviewer judgement).

**Assessment.** Gap: transition positions are marked by hand on broad features.

**Claims affected.** B-04, C-01, D-05

**What would close it.** Fitted peak positions with widths.

## Topic 7: Data and code availability

**What the paper does.** No statement.

**What standard practice requires.** Data and code deposited or described to reproduce.

**Assessment.** Gap: neither is available.

**Claims affected.** all

**What would close it.** A repository with I–V data and simulation code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 7 |
| P-2 | Code or full description | departs | Topic 5 |
| P-3 | Uncertainties quoted | departs | Topic 6 |
| P-4 | Uncertainty propagated | departs | Topic 6 |
| P-5 | Field and current calibration | departs | Topic 2 |
| P-6 | Commensurate control | complies | C-03 |
| P-7 | Alternatives measured | departs | E-01 |
| P-8 | Processing described, raw shown | departs | Topic 1 |
| P-9 | Second peak robust | not enough detail to tell | C-01 |
| P-10 | Evidence proportional | departs | E-04 |
| P-11 | Conclusions match results | departs | E-02, E-04 |
| P-12 | Same samples and values | departs | B-07, Topic 3 |
| P-13 | Derived numbers recompute | departs | A-04, D-08 |
| P-14 | Figures match text | departs | C-04 |
| P-15 | No duplicated data | complies | Fig. 1a differs from [29] Fig. 1a in transition temperature |
| P-16 | Number of devices stated | departs | Topic 3 |
| P-17 | Choice of fillings shown | not enough detail to tell | C-01 |
| P-18 | Matches prior characterization | not enough detail to tell | A-03, B-02 |
| P-19 | f consistent with geometry | departs | A-04 |
| P-20 | Structural analysis of simulation | departs | D-08 |
| P-21 | Disorder dependence simulated | departs | D-04 |

## Effect on verdicts

No verdict changed.
