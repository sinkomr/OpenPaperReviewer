# Phase 5: Methods deep-dive

## Topic 1: Noise-source calibration of the output chain

**What the paper does.** Varies the 20 mK stage from 0.11 to 1.25 K, fits output power in 1 MHz linearly (App. C, Fig. 8): Gsys = 67.31 ± 0.26 dB, Tadd = 2.97 ± 0.17 K.

**What standard practice requires.** An in-situ calibration at the measurement frequency, with reference plane and bandwidth stated [C-001].

**Assessment.** Sound for Gsys and Tadd: the values follow from Fig. 8. Gap: the calibration plane is the output of the components that warm with the load; if everything on the stage is in equilibrium, loss after the TWPA lowers the reported squeezing, so it is not an overstatement, but the paper does not say which components were at T. The 1 MHz bandwidth is not tied to the squeezing acquisition.

**Claims affected.** C-02, C-03, C-04, E-01.

**What would close it.** State the reference plane; show the pump-off noise power in the squeezing configuration against Gsys·k_B·BW·(Tadd + T).

## Topic 2: ON/OFF quadrature reconstruction

**What the paper does.** Interleaved 10 µs pulses, central 8 µs, Var(X) = Var(V_on) − Var(V_off) + 1/2 (E8), min and max over angle.

**What standard practice requires.** Interleaving [C-001, C-004]; in this review's judgement, evidence that pumps do not change chain gain, and a defined temporal mode.

**Assessment.** Interleaving is sound and no internal-loss correction is applied, which keeps the numbers conservative in that respect. Gaps: bandwidth and mode not stated; the Fig. 4 voltage scale (σ ≈ 1.8 mV) corresponds to 300–600 times the noise power of the 1 MHz calibration (estimate in C-02); 0.05–0.08 dB of pump-induced chain compression would equal the signal, and no control addresses it. Order of magnitude of pump level: about −74 dBm at the device plus roughly 67 dB of chain gain measured at 5.15 GHz gives some −7 dBm near the chain output, if the gain at the pump frequencies were similar; that gain is not reported.

**Claims affected.** C-01, C-02, C-03.

**What would close it.** Repeat with pumps detuned so that 5.15 GHz is not (f1 + f2)/2, at equal pump powers: the ON−OFF variance should be zero or positive in every quadrature.

## Topic 3: Pump powers and gain measurement

**What the paper does.** Equal powers at the cryostat input, 4 dB digital attenuation on one channel; gains from CW ON/OFF with a −110 dBm probe.

**What standard practice requires.** Single-pump processes suppressed at the operating point [C-001]; probe phase or detuning stated for gain.

**Assessment.** Single-pump calibrations are a useful, shown control. Gaps: reference plane of P1, P2 not stated; "balanced" trajectory not balanced at high power at half flux, and Fig. 6(a) marker colours disagree with Fig. 9(a); gain maps disagree with the phase sweep at half flux.

**Claims affected.** B-02, B-04, D-01, D-04, F-04.

**What would close it.** Referenced powers, a gain-balanced trajectory, stated probe phase.

## Topic 4: Uncertainty and replication

**What the paper does.** Propagates standard errors of the calibration fit; one device.

**What standard practice requires.** Component list including systematics.

**Assessment.** Error bars are shown on Figs. 6 and 10 and the scatter is consistent with smooth curves dominated by a common calibration error. Gap: the half-flux bars are larger than gain error alone gives (C-07); no repeatability across cooldowns or days.

**Claims affected.** C-02, C-03, C-07.

**What would close it.** An uncertainty table and a repeat of the two optima.

## Topic 5: Model and simulation

**What the paper does.** Analytic coupled-mode model (App. A, F) and JosephsonCircuits.jl spectra.

**What standard practice requires.** Parameters given so the curves can be regenerated.

**Assessment.** The algebra is sound. Gaps: circuit parameters and U are not given; Fig. 2 mismatch is large on the scale 1/N; the current-to-power convention is unstated.

**Claims affected.** A-03, A-04, A-05, E-03.

**What would close it.** A parameter table and a script.

## Topic 6: Availability

Data on request only; no code. Gap for P-1; no claim verdict depends on it.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data in a repository | departs | Topic 6 |
| P-2 | Analysis redoable | not enough detail to tell | Topics 2, 5 |
| P-3 | Same values everywhere | departs | B-02, B-04, C-07 |
| P-4 | Derived numbers recomputable | complies | C-04, E-01; exceptions C-07 |
| P-5 | Figures show what text says | departs | A-03, B-02 |
| P-6 | Null comparison | departs | Topic 2, C-01 |
| P-7 | Alternatives tested | departs | D-01, D-04 |
| P-8 | Evidence proportionate | complies | C-01, F-09; F-05 narrower |
| P-9 | Values beyond limits | complies | C-01 (S−·S+ ≥ 1) |
| P-10 | Processing described | not enough detail to tell | Topic 2 |
| P-11 | Replication stated | departs | Topic 4 |
| P-12 | Scatter and error bars | departs | C-07 |
| P-13 | Uncertainties with systematics | departs | C-02, C-03 |
| P-14 | Calibration plane and bandwidth | not enough detail to tell | Topic 1 |
| P-15 | Matched noise-source calibration | not enough detail to tell | Topics 1, 2 |
| P-16 | Interleaved; chain gain unchanged | departs (second part) | Topic 2 |
| P-17 | Single-pump processes suppressed | departs | F-04 |
| P-18 | Gain consistent | departs | B-04 |

## Effect on verdicts

No verdict changed.
