# Methods deep-dive

## Topic 1: IMPLS acquisition and range

**What the paper does.** 515 nm laser with 10 % modulation, APD detection, lock-in, reference correction, sweep 1 Hz to 50 MHz (S19); intensity set by the Jsc of a matching cell.

**What standard practice requires.** Small-signal condition, instrument-response correction, fitted features inside the measured band.

**Assessment.** Sound for the first two. Gap: plotted data end near 7e7 rad/s (about 11 MHz), and the spiro fast pole (about 1e8 rad/s) lies above it. Sample numbers and noise-based errors are not given.

**Claims affected.** A-03, C-09.

**What would close it.** State the usable band and give fitted-frequency uncertainties.

## Topic 2: Steady-state PL lifetime comparison

**What the paper does.** n from QFLS, ni from Eg = 1.55 eV and assumed density of states, tau = n/G (S4).

**What standard practice requires.** A stated sensitivity to Eg and density of states.

**Assessment.** The paper names these uncertainties but does not quantify them. Reviewer calculation: tau scales as sqrt(Nc Nv) exp(-Eg/2kT); 20 meV in Eg is a factor exp(0.02/0.0517) = 1.47.

**Claims affected.** B-05, B-07.

**What would close it.** An uncertainty band on the open symbols of Fig. 1d, or TRPL differential lifetimes.

## Topic 3: Bilayer kinetic model and fit identifiability

**What the paper does.** 0D two-reservoir model with an electrostatic term; global fit; cost profiles (S9); alternatives without the term and with first-order recombination (S10, S12).

**What standard practice requires.** Profiles, confidence levels tied to noise, stated fit range.

**Assessment.** Sound in structure: the derivation checks out, profiling is shown and model variants are compared. Gap: no confidence level; spiro kint shallow; dE poorly bounded for the spiro stacks; the SnO2 kbulk is constrained but not reported.

**Claims affected.** C-04 to C-07, C-11, C-12, E-01.

**What would close it.** Noise-weighted fit with intervals; temperature series.

## Topic 4: Predicted device limit (reviewer's re-solution)

**What the paper does.** Solves S50-S53 at one sun with bilayer parameters and reports (n+p)/2G (S56).

**What standard practice requires.** A bound compared with data should be the same observable, with propagated uncertainty.

**Assessment.** Gap. Calculation by the reviewer (Python, Newton solution of S50-S53 with S54-S55, T = 300 K). Inputs: Table 1; n_phi about 2.2e16 (SnO2), 8e15 cm-3 (OAI/spiro), read from S10 and S12, and 6e15 cm-3 for spiro, whose profile in S11 is flat, so this value is not constrained; alpha 0.05 and 0.5; G = 2.5e21 cm-3 s-1 (about 24 mA/cm2 over 600 nm, an assumption).

| Quantity | control | OAI |
|---|---|---|
| (n+p)/2G, the paper's definition | 202 ns | 751 ns |
| same including charge in both transport layers | 1.7 µs | 3.3 µs |
| slowest small-signal pole of the three-state system | 0.63 µs | 1.2 µs |
| (n+p)/2G at G = 2.5e20 | 383 ns | 1.55 µs |
| (n+p)/2G at G = 5e21 | 166 ns | 582 ns |
| kint of spiro halved / doubled | 323 / 126 ns | 1.15 µs / 479 ns |
| kint of spiro 2e-10 to 2e-9 (range of Fig. S11) | 423-89 ns | not computed |
| n_phi of spiro 1.5e15 to 2e16 | 313-198 ns | 735-751 ns |
| dE of the spiro interface 0.20 to 0.40 eV | 196-199 ns | about 750 ns |

At one sun the control solution has n about 9.5e14 and p about 6e13 cm-3, so the absorber is far from n = p. The result is insensitive to dE of the HTL and to kint of SnO2 (199-204 ns for a factor of two) and sensitive to kint of the HTL interface and to G. A factor of two in the HTL n_phi moves the control result only between 199 and 219 ns.

**Claims affected.** D-01, D-02, D-05.

**What would close it.** Simulate the full-stack IMPLS/IMVS response and analyse it with eqs. (9)-(11).

## Topic 5: Device circuit analysis and cross-technique consistency

**What the paper does.** Fits IMPLS with eq. (7) and IMVS with eq. (8), measured simultaneously; maps to three times with the circuit of [C-001].

**What standard practice requires.** A test of the model beyond fit quality.

**Assessment.** Gap. The model predicts shared poles and a ratio 1 + iw*tau_elec; the fast poles differ by 1.5-3 times, and in the control cell above about 0.7 suns the slow poles differ too (S16a); the cabling explanation is untested and capacitance alone cannot split poles of a shared circuit. No independent device lifetime is given.

**Claims affected.** A-04, D-03, D-04, D-05.

**What would close it.** Short-cable measurements; the ratio test; an independent lifetime.

## Topic 6: Samples, replication and availability

**What the paper does.** Device statistics on 11 and 24 cells; IMPLS on one sample of each type shown; code and sample data in a repository.

**What standard practice requires.** Stated replication; data for the main results.

**Assessment.** Device statistics are sound. Gap: IMPLS replication unstated; measured control J-V (13.5 % backward) lies outside the control statistics unless the scan labels are swapped (Figs. S5, S6); only sample data, not all spectra, are offered. The repository was not opened.

**Claims affected.** D-07, D-08.

**What would close it.** Archive all spectra; repeat on further samples.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code | departs | Topic 6 |
| P-2 | uncertainties | departs | Topics 1-4 |
| P-3 | calibration described | complies | Topic 1 |
| P-4 | control comparison | complies | B-03 |
| P-5 | alternatives measured | departs | D-04, D-05 |
| P-6 | fit ranges | complies | Topic 3 |
| P-7 | conclusions match results | departs | D-02, D-05 |
| P-8 | internal consistency | departs | A-03, C-12 |
| P-9 | replication | departs | Topic 6 |
| P-10 | poles inside band | departs | C-09 |
| P-11 | circuit cross-prediction | departs | Topic 5 |
| P-12 | degeneracies | not enough detail to tell | Topic 3 |
| P-13 | ss-PL sensitivity | departs | Topic 2 |

## Effect on verdicts

No verdict changed in Phase 5: the methods findings are already reflected in the Phase 3 files. (Phase 7 later changed D-02 and E-01; see 07_verification.md.)
