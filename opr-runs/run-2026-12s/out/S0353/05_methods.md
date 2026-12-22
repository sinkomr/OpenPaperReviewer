# Methods deep-dive

## Topic 1: Magnetostatic simulation and optimization

**What the paper does.** Magpylib fields of two uniformly magnetized cuboids, 40 nm below; metric is the x-extent with ∇xBy ≥ 0.45 mT/nm; one parameter swept at a time (p.6–8).

**What standard practice requires.** Analytic models are sound for ideal magnets [C-009]; design work checks non-uniform magnetization [C-005] and dephasing and misalignment [C-011].

**Assessment.** Partly sound. The 222 nm figure and the Fig. 4 simulation extrema at 350 nm reproduce. Gap: Fig. 3 does not match the stated model (about twice the range), no B0 value, no sensitivity to Ms or depth, one-at-a-time sweeps, no dephasing or misalignment analysis. Reviewer's sensitivity (calculation, G = 0.3 µm): the range is 225 nm at 40 nm depth, about 190 nm at 60 nm and 137 nm at 80 nm (at G = 0.3 µm), and zero at 100 nm, so it is strongly depth-limited.

**Claims affected.** C-03, C-04, C-05, C-07, C-09.

**What would close it.** Publish the script; regenerate Fig. 3; add micromagnetics and depth, Ms and alignment sensitivity.

## Topic 2: Scanning-NV magnetometry and comparison

**What the paper does.** ODMR map at a nominal 350 nm; three components from BNV [C-012]; bilinear interpolation; qualitative comparison (p.8–9).

**What standard practice requires.** Calibrated NV axis and height, raw BNV shown, comparison on one scale.

**Assessment.** Gap. Colour scales differ by 29 to 41 times; simulated Bz appears to be for the mirror plane; no axis, bias field, height calibration, reference measurement or second device. Interpolation can also smooth structure.

**Claims affected.** D-03, D-04, D-05, D-06, D-07, D-08, E-04.

**What would close it.** Raw BNV line cuts against the simulated projection, height calibration, fitted magnetization.

## Topic 3: Frequency allocation and addressability

**What the paper does.** Eq. (3) slot counting and a geometric count of atoms in the gradient region (p.4, p.6–8).

**What standard practice requires.** Enumeration of driven lines with sampled hyperfine values and a collision criterion (reviewer's judgement; no verified benchmark).

**Assessment.** Gap. ESR lines per cluster undercounted, NMR lines not budgeted, same-column near-degeneracy not treated, antenna bandwidth not estimated.

**Claims affected.** A-05, A-07, B-07, E-02, E-03.

**What would close it.** A Monte Carlo line-collision study for the 120-atom array, ESR and NMR.

## Topic 4: Consistency of numbers and citations

**What the paper does.** Quotes 222 nm (p.7) and 231 nm (p.10); cites [27] for decoupling; calls a midrange a median.

**What standard practice requires.** One value per quantity and sources that bear on the statement.

**Assessment.** Gap. Listed above; arithmetic elsewhere (23.4 mT, 0.45 mT/nm, 163.5 MHz, 0.99 %) checks.

**Claims affected.** B-03, B-04, C-07.

**What would close it.** Correct the values and references.

## Topic 5: Availability and replication

**What the paper does.** Data on request; supplementary information referred to but absent; one device shown.

**What standard practice requires.** Deposited data and code; the supplement; number of devices.

**Assessment.** Gap.

**Claims affected.** C-02, C-04, D-04.

**What would close it.** Deposit raw ODMR data and scripts; post the supplement.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 5 |
| P-2 | Uncertainties on values | departs | D-01, D-05 |
| P-3 | NV calibration description | departs | D-03, D-04 |
| P-4 | Null or reference measurement | departs | D-05; Topic 2 |
| P-5 | Alternatives for shortfall | departs | D-07 |
| P-6 | Processing and raw BNV | departs | D-04 |
| P-7 | Evidence proportional to claims | departs | E-02, E-04 |
| P-8 | Internal consistency of values | departs | C-04, C-07 |
| P-9 | Number of devices | not enough detail to tell | D-01; Topic 5 |
| P-10 | Fields follow from geometry | departs | C-04; C-01, C-06 reproduce |
| P-11 | Uniform-magnetization check | departs | C-09, D-07 |
| P-12 | Dephasing and misalignment | departs | B-02; Topic 1 |
| P-13 | NV state and stand-off | departs | D-03, D-05 |
| P-14 | Frequency-collision count | departs | A-05, E-02 |

## Effect on verdicts

No verdict changed.
