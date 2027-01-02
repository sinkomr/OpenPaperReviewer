# Phase 5: Methods deep-dive

## Topic 1: SPAM fidelity and device statistics

**What the paper does.** One device against anneal duration (Fig. 2C) and a per-state CDF over 282 devices from six lots (Fig. 2D, p. 4).

**What standard practice requires.** Per-state assignment fidelity with shot numbers, uncertainties, any pre-selection and the rule for choosing the shown device [C-001].

**Assessment.** Sound in showing the whole distribution per prepared state, which few papers do. Gap: no shots, uncertainties, yield, exclusions, anneal duration for Fig. 2D or statement on pre-selection; the summary text quotes values near the good end of the distribution.

**Claims affected.** B-01, B-03, B-04, B-05.

**What would close it.** A table of medians and quartiles, shots per device, devices excluded and why, and the duration used.

## Topic 2: Timing of the operations

**What the paper does.** Sweeps the α anneal duration (Fig. 2C) and QFP anneal (Fig. 4B) and adds stage times (Fig. 4A).

**What standard practice requires.** The duration from command to usable digital result, plus reset, measured as a sequence [C-001], [C-003].

**Assessment.** Gap: preparation has four legs (Fig. 2A) with no total time; no end-to-end 15 ns run; reset and |0⟩ initialization are not addressed; the chain used for Fig. 2 is not stated, and the resonator path of the earlier design reported 98.6% with 80 ns integration [C-004].

**Claims affected.** B-02, C-01, E-04, G-02.

**What would close it.** A waveform timing diagram and ADC data for a 15 ns sequence.

## Topic 3: Flux control and robustness

**What the paper does.** Maps the signal against Δ with a time-dependent simulation (Fig. 2B).

**What standard practice requires.** Margins shown for each parameter a claim of robustness names.

**Assessment.** Sound for Δ amplitude and anneal duration; the simulation with one free parameter is a strong check. Gap: CQ frequency, pulse timing and long-term drift are not swept. Pulse shapes and bandwidth at the device are not given.

**Claims affected.** A-04, B-11, C-03, G-03, G-06.

**What would close it.** SPAM error against CQ frequency with fixed waveforms, and against time.

## Topic 4: Coherence

**What the paper does.** One Ramsey trace (Fig. 3C) and one T1 decay (Fig. S2B).

**What standard practice requires.** A comparison with and without the added circuit, over several devices.

**Assessment.** Gap: no control. A two-mode estimate (claim A-05) allows the flux qubit to set a Purcell limit of about 110-420 µs.

**Claims affected.** A-05, D-06.

**What would close it.** T1 and T2 statistics against a no-FQ reference.

## Topic 5: Model and simulation

**What the paper does.** Circuit Hamiltonian fitted to spectroscopy, then time-dependent simulation (Appendix A, Figs. 2B, S1B, S2A).

**What standard practice requires.** Fit parameters stated so the model can be rebuilt.

**Assessment.** Sound as validation: the model matches spectroscopy, the Δ scan and the 130 mK S-curve, and a Boltzmann estimate agrees with the shoulder height. Gap: parameter values (capacitances, critical currents, inductances, coupling) are not listed.

**Claims affected.** A-01, A-02, A-03, F-06, C-02.

**What would close it.** A parameter table.

## Topic 6: Loss budget

**What the paper does.** Estimates dielectric and TLS losses and shows one Γ1(α) trace (Appendix C, Fig. S3).

**What standard practice requires.** A budget that reproduces measured errors from measured loss rates.

**Assessment.** Gap: estimates are order of magnitude; the Landau-Zener expression leaves g undefined (factor of four); |0⟩ errors are unexplained.

**Claims affected.** B-08, B-10, F-01 to F-05.

**What would close it.** Integrate measured Γ1(α) over the ramp and compare with the same device's error.

## Topic 7: Availability

**What the paper does.** States data and code are in a public repository (p. 8).

**What standard practice requires.** An identifier or link (checklist card C-AVAILABILITY).

**Assessment.** Gap: none is given.

**Claims affected.** G-07.

**What would close it.** A DOI.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code identifier | departs | G-07; Topic 7 |
| P-2 | Uncertainties on headline values | departs | B-05, B-07; Topic 1 |
| P-3 | Calibration and chain described | departs | B-12; Topic 2 |
| P-4 | Controls with effect absent | departs | D-06, B-11; Topics 3, 4 |
| P-5 | Alternative error sources tested | departs | B-10, F-01, F-05; Topic 6 |
| P-6 | Processing steps described | departs | D-03, D-04 |
| P-7 | Abstract scope matches results | departs | B-01, B-02, E-04, D-06 |
| P-8 | Independent support for headlines | not enough detail to tell | E-04, G-02 |
| P-9 | Text, captions, figures consistent | departs | A-03, D-02, D-05 |
| P-10 | Derived numbers recomputable | complies | F-02 (arithmetic), F-03 |
| P-11 | Sample size, shots, exclusions | departs | Topic 1 |
| P-12 | Scatter fits noise | complies | E-03 |
| P-13 | Full readout and reset time | departs | B-02, E-04; Topic 2 |
| P-14 | Per-state fidelity and preparation stated | complies | Fig. 2D; Topic 1 (pre-selection unstated) |
| P-15 | Fastest published comparison | departs | G-02 |
| P-16 | Landau-Zener consistency | not enough detail to tell | F-03 |
| P-17 | QFP chain tested on its signal | departs | E-01, E-02 |

## Effect on verdicts

No verdict changed.
