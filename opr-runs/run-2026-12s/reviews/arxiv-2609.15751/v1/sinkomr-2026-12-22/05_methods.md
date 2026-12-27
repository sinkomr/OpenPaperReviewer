# Phase 5: Methods deep-dive

## Topic 1: Rabi measurements and controls

**What the paper does.** Q2 spin-up probability against pulse length and frequency, with Q2-only controls (Figs. 1b, 3a) and a Rabi-difference map (Fig. 4a).

**What standard practice requires.** For simultaneous-drive crosstalk, off-resonant second tones and frequency measurements under drive [C-002, C-003].

**Assessment.** Sound: the single-drive controls and the continuous variation of J and Ω− are direct. Gap: no off-resonant control, only one qubit shown, shot numbers unstated.

**Claims affected.** B-04, B-05, E-03.

**What would close it.** Off-resonant Q1 tone at equal power; Q1 and joint readout.

## Topic 2: Calibration of J, drive frequency and Rabi frequency

**What the paper does.** J from decoupled CZ [C-008]; drive frequencies "on resonance"; Ω from damped-sinusoid fit.

**What standard practice requires.** Calibration data and uncertainties at the pulse conditions used.

**Assessment.** Gap: none of the calibration data is shown.

**Claims affected.** A-04, C-03, C-06, D-04.

**What would close it.** Table of J, drive frequencies and Ω with uncertainties; conditional spectroscopy.

## Topic 3: Node extraction and reanalysis

**What the paper does.** Fits Eq. (1) to each trace (Fig. 2).

**What standard practice requires.** A fit function that follows the data, with residuals; or a fit of the physical model.

**Assessment.** Gap.

**Reanalysis made for this review.** Phase 7 redid it from the marker coordinates in the vector figures of the arXiv source (300 points per Fig. 2a trace, 300 per Fig. 1b trace), which replaces the first pass on digitized renderings. Least squares with several starting values; no uncertainties propagated. rms residual in P2:

| J/h label (kHz) | Eq. (1) | Eq. (2) resonant, J fixed | Eq. (2) with two detunings | two free tones | 2Δf of two tones (MHz) | amplitude ratio |
|---|---|---|---|---|---|---|
| 160 (Fig. 1b, to 12 µs) | 0.034 | 0.066 | 0.032 | 0.021 | 0.22 | 0.26 |
| 187 | 0.057 (authors' curve) | 0.065 | 0.026 | 0.022 | 0.21 | 0.24 |
| 222 | 0.036 | 0.043 | 0.028 | 0.025 | 0.24 | 0.54 |
| 274 | 0.034 | 0.042 | 0.024 | 0.022 | 0.28 | 0.54 |
| 304 | 0.028 | 0.035 | 0.025 | 0.022 | 0.32 | 0.68 |
| 325 | 0.028 | 0.035 | 0.024 | 0.022 | 0.32 | 0.64 |
| 425 | 0.026 | 0.036 | 0.023 | 0.021 | 0.40 | 0.64 |

Fitted detunings for Fig. 2a are about 0.1 to 0.3 MHz (drive below the qubit). At resonance, unequal Rabi frequencies (about 1.07 and 1.12 MHz) also lower the residual to about 0.03 for 222 to 425 kHz. The values depend on model assumptions (common decay, square pulses) and are hypotheses, not measurements. For Fig. 2a the two-tone 2Δf is within 12% of the labelled J, and its envelope minimum within 5% of the Eq. (1) τnode.

Fig. 2b: τnode − h/J = 0.33 to 0.61 µs (mean 0.44, standard deviation 0.10, 12 points). This is a description, not a cause: a common delay of all pulses would shift the Rabi phase, which is near zero, and Fig. 1b (no exchange pulse) shows a node near h/J.

**Claims affected.** C-03, C-04, C-05, C-06, F-04.

**What would close it.** Release the traces; fit Eq. (2) with measured detunings and pulse shape.

## Topic 4: Two-spin model

**What the paper does.** Eq. (2), Fig. 4b, a regime map, and a supplementary strong-coupling simulation.

**What standard practice requires.** Overlay on data with stated parameters.

**Assessment.** Sound: the Hamiltonian is correct and gives the node, the entangled state and the suppression with Ω−. Gap: no quantitative comparison; simulation parameters incomplete; supplement missing.

**Claims affected.** F-01 to F-04, D-06.

**What would close it.** Overlays with residuals; supply the supplement.

## Topic 5: From Rabi oscillations to gates

**What the paper does.** Draws two mitigation rules for parallel gates (conclusions).

**What standard practice requires.** A gate-error estimate or benchmarking [C-006, C-007].

**Assessment.** Gap. Calculation made for this review: U from Eq. (2), square pulses (the paper uses raised-cosine pulses; not modelled) starting together, the shorter one followed by the other alone; average gate fidelity F = (|Tr(T†U)|² + 4)/20 against X(θ)⊗X(θ). Results at Ω = 1.1 MHz, π pulses:

| J/h (MHz) | equal Ω | ΩQ1 = 0.8 MHz | ΩQ1 = 1.4 MHz |
|---|---|---|---|
| 0.05 | 5.1e-4 | 9.3e-4 | 5.0e-4 |
| 0.16 | 5.2e-3 | 9.5e-3 | 5.1e-3 |
| 0.30 | 1.8e-2 | 3.3e-2 | 1.8e-2 |

Not covered: long random circuits, shaped pulses, delayed or centred pulse alignment.

**Claims affected.** G-01, G-02.

**What would close it.** Simultaneous randomized benchmarking against J and Ω−.

## Topic 6: Data and code

**What the paper does.** No availability statement.

**What standard practice requires.** Archived data and analysis.

**Assessment.** Gap.

**Claims affected.** none directly.

**What would close it.** Deposit traces, maps, fit and simulation code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | analysis repeatable | not enough detail to tell | Topic 3 |
| P-3 | uncertainties stated | departs | Topic 2 |
| P-4 | uncertainties propagated | departs | C-03 |
| P-5 | calibrations described | departs | Topic 2; A-04 |
| P-6 | control without effect | complies | B-02, D-01 |
| P-7 | alternatives measured | departs | B-04, B-05 |
| P-8 | fitting steps described | not enough detail to tell | C-04 |
| P-9 | robust to analysis choice | departs | Topic 3 |
| P-10 | evidence proportionate | departs | D-03, E-02, E-03 |
| P-11 | conclusions match results | departs | G-01, G-02 |
| P-12 | within established limits | complies | no value found outside limits |
| P-13 | conditions used consistently | departs | C-05 |
| P-14 | numbers recomputable | departs | D-02, D-04 |
| P-15 | figures show what text says | departs | C-05, D-04 |
| P-16 | panels show distinct data | complies | Figs. 3, 4: no repeated panel seen |
| P-17 | repetitions stated | departs | Topic 1 |
| P-18 | effect sizes with uncertainty | departs | C-02 |
| P-19 | choices and examples disclosed | not enough detail to tell | C-04 |
| P-20 | scatter fits noise | not enough detail to tell | shot number unstated; scatter looks ordinary |
| P-21 | model overlaid on data | departs | F-04 |
| P-22 | off-resonant drive controls | departs | Topic 1 |
| P-23 | gate errors quantified | departs | Topic 5 |
| P-24 | J calibrated as used | not enough detail to tell | Topic 2 |

## Effect on verdicts

Phase 5 changed no verdict. Phase 7 changed several; see 07_verification.md.
