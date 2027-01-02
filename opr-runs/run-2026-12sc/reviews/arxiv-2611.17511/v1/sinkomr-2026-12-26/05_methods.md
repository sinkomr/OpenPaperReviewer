# Methods deep-dive

## Topic 1: Extraction of I1 and I2

**What the paper does.** I2/I1 read from dc I-V curves "as in Fig. 2b" (p4).

**What standard practice requires.** A stated bias, offset treatment and noise floor, and comparison of the lineshape with multiple-Andreev-reflection theory [C-001].

**Assessment.** Gap. No window, background treatment or averaging is given. In the tunnel limit the current between Delta and 2Delta depends strongly on bias. My Floquet-Keldysh calculation (single channel, tau = 0.01, T = 0, ideal BCS leads, normalized to the normal-state current) gives I/(tau Gn Delta/e) = 0.88, 1.06, 1.29, 1.58, 1.85, 2.21, 2.77, 3.98 at eV/Delta = 1.05, 1.2, 1.35, 1.5, 1.6, 1.7, 1.8, 1.9; the main step is pi/2 = 1.57 in the same units. So I2/I1 = tau only near 1.5 Delta. The measured curves rise slowly from Delta, peak and flatten (Fig. 2b). The smallest-junction trace is close to the noise.

**Claims affected.** A-03, A-05, C-01, C-02, B-08.

**What would close it.** Publish I-V and dI/dV for all areas with the window marked and a MAR fit.

## Topic 2: Controls on the subgap current

**What the paper does.** One temperature, zero field, all-aluminium junctions (p4).

**What standard practice requires.** Separation of junction Andreev current from other subgap processes, for example with a normal electrode [C-002].

**Assessment.** Gap. The filtering and four-probe wiring (Fig. S1) are described and sound, but no control exists.

**Claims affected.** A-03, C-02, C-03, E-03.

**What would close it.** Field, temperature or SIN measurements on a subset of sizes.

## Topic 3: Samples, geometry and batches

**What the paper does.** 134 junctions in ten series; four exposures and two square batches (Table S1).

**What standard practice requires.** Factors varied one at a time on common wafers.

**Assessment.** Sound in breadth: several batches, exposures and replicates support the existence of area dependence. Gap in design: square and HAR junctions are different batches with different maximum areas; tb is not stated; only Square A has measured dimensions (from a duplicate wafer).

**Claims affected.** A-02, B-05, B-09.

**What would close it.** A same-wafer matrix of area and aspect ratio with stated dimensions.

## Topic 4: The thickness model and its statistics

**What the paper does.** Deterministic order statistics of a normal thickness distribution, two regions (Eqs. 4, 5, S16, S18, S31).

**What standard practice requires.** Physical parameter range; predicted spread compared with data; parameter uncertainties.

**Assessment.** Gap. I re-implemented the model (n_ch = 1e6/um2, theta = 1.15 eV, tb = 37 nm) and it reproduces the plotted trends. It also gives: a thinnest channel of 0.19 to 0.40 nm at measured areas; 90 to 94 % of I2 in ten channels; I2 that never decreases with area. Sampling 600 junctions with independent channels (exact draw of the 3000 thinnest, expectation for the rest) gives 16th/84th percentile ratios of tau_e of 16 to 24 (Square A) and 6 to 9 (HAR A). The paper reports the same kind of spread (p33, Fig. S8) and replaces it with the typical value. The normal-against-log-normal comparison is a sound step.

**Claims affected.** D-01, D-03, D-05, D-06, D-07, B-08, E-05.

**What would close it.** Sampled predictions against measured distributions; a thickness floor; microscopy.

## Topic 5: Uncertainty, availability

**What the paper does.** Uncertainties on Ne fits only; data on request (p12); no code.

**What standard practice requires.** Uncertainties on fitted parameters; data and code in a repository.

**Assessment.** Gap. Error bars in Fig. 3 are not defined, and Table 1 has no uncertainties. Table S1 and the equations are detailed enough to re-implement the model, which is a strength.

**Claims affected.** B-12, B-13, D-08.

**What would close it.** Deposit I-V data and fit code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code | departs | Topic 5 |
| P-2 | uncertainties | departs | Topic 5; B-12 |
| P-3 | offsets and noise floor | departs | Topic 1 |
| P-4 | control measurement | departs | Topic 2 |
| P-5 | alternatives tested | departs | Topics 2, 3 |
| P-6 | processing described | departs | Topic 1 |
| P-7 | independent evidence for mechanism | departs | D-01, D-06 |
| P-8 | conclusions match results | departs | C-01, E-01, E-06 |
| P-9 | internal consistency | departs | A-07, B-02, B-08, B-11 |
| P-10 | sample size and scatter | complies for data; departs for model | Topic 4; D-06 |
| P-11 | MAR lineshape | departs | Topic 1; A-03 |
| P-12 | other subgap mechanisms | departs | Topic 2 |
| P-13 | consistency with microscopy | not enough detail to tell | D-02, D-03 |
| P-14 | predicted against measured spread | departs | Topic 4; D-06 |
| P-15 | size against circuit data | departs | E-01, E-02 |

## Effect on verdicts

No verdict changed.
