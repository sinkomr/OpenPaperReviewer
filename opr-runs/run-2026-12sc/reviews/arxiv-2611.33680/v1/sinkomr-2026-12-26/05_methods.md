# Phase 5: Methods deep-dive

## Topic 1: The bench PLL test

**What the paper does.** Two generators on a common 10 MHz reference; AD8302; offset circuit; oscilloscope (Fig. 5, Fig. 6).

**What standard practice requires.** A loop test against a resonator of representative bandwidth, with acquisition, hold-in and phase error reported; established stands use VCO-PLL on cavities of order 1 Hz bandwidth [C-001].

**Assessment.** Sound as a check that the feedback chain closes and that hold-in scales with deviation (six settings over 4.6 decades, consistent with a constant voltage swing). Gap: no resonator, no SSPA, no phase-error or noise data, no statement of how edges were found.

**Claims affected.** B-03, B-05, B-06.

**What would close it.** A high-Q resonator (or cavity) in the loop: capture range, hold-in range, residual phase error, and carrier spectra.

## Topic 2: Coupling from reflected power

**What the paper does.** |Γ| = sqrt(Ppm/Ppm_off), then Eq. 7 and Eq. 3.

**What standard practice requires.** Directivity, leakage and re-reflection budgets [C-003]; RF-power Q0 is most accurate near critical coupling [C-004]; coupling state determined separately [C-001].

**Assessment.** The algebra is sound. Gap in the error budget. Two effects behave differently (derivations of the review):

1. Uncorrelated error in the power ratio. Γ = (1−β)/(1+β) (under-coupled), so dβ/β = −[2Γ/(1−Γ²)] dΓ/Γ, which grows as 1/(2β) for small β. A power ratio error of x dB gives dΓ/Γ = 0.115 x. Exact values of the β error:

| β_out \ error (dB) | 0.001 | 0.003 | 0.01 | 0.03 | 0.1 |
|---|---|---|---|---|---|
| 0.001 | ±6 % | ±17 % | ±58 % | −100/+173 % | −100/+576 % |
| 0.003 | ±2 % | ±6 % | ±19 % | ±58 % | −100/+192 % |
| 0.01 | ±1 % | ±2 % | ±6 % | ±17 % | ±58 % |
| 0.03 | <1 % | ±1 % | ±2 % | ±6 % | ±19 % |
| 0.1 | <1 % | <1 % | ±1 % | ±2 % | ±6 % |
| 0.3 | <1 % | <1 % | <1 % | ±1 % | ±2 % |

Since Eacc is proportional to sqrt(Pout Qout) and Qout = Q0/β_out, the Eacc error from this term is half the β error.

2. Stable leakage, e = 10^(−(I − L)/20), with I the isolation in dB and L the round-trip line loss in dB, adding to both readings: |Γ_meas| = |Γ ± e|/|1 ± e|. For a weak port this gives δΓ ≈ e(1−Γ), a fractional β error of about e, not amplified:

| β \ I − L (dB) | 10 | 20 | 30 | 40 |
|---|---|---|---|---|
| 0.001 to 0.1 | −26/+53 % | −10/+12 % | −3/+4 % | ±1 % |
| 1 (matched) | β within 0.37 to 2.72 | 0.80 to 1.25 | 0.94 to 1.07 | 0.98 to 1.02 |

The table takes the leakage in phase or anti-phase (worst case). It assumes the same leakage phase on and off resonance. It does not model multiple reflections.

**Claims affected.** C-01, C-02, C-04, C-05, D-03.

**What would close it.** Part data for circulators and couplers, short/open/load tests through the installed paths, and a comparison with decay-method values.

## Topic 3: Output-path calibration

**What the paper does.** Eq. 8-10 with a variable attenuator matched to Lhot.

**What standard practice requires.** Measured loss of each accessible section and half the round-trip loss of the in-cryostat section, verified independently [C-001, C-009].

**Assessment.** Gap: the Lhot measurement is not given, no loss values or repeatability are reported, and forward/reverse equality of the circulator path is not discussed.

**Claims affected.** C-06, C-07, D-03.

**What would close it.** A written step sequence, one table of losses with uncertainties, and a repeat over a cooldown.

## Topic 4: Remote operation

**What the paper does.** Instrument drivers, GUI, web monitor (Sec. 3, Fig. 7).

**What standard practice requires.** Every element changed during a sequence must be remotely actuated if the sequence is called fully remote.

**Assessment.** Instrument control and logging are a sound part of the work. Gap: phase shifter, attenuator and mode selector have no described actuator (Fig. 1, Fig. 2). Fig. 7a shows power meters between −64 and −79 dBm with sensor frequencies of 1000, 1500 and 2000 MHz; if used for measurement at 1.5 GHz the frequency-correction settings would need to match.

**Claims affected.** D-01, D-04, E-03, E-04.

**What would close it.** An actuator list and a logged remote run.

## Topic 5: Uncertainty, replication and availability

**What the paper does.** Fig. 6 gives values to 1 Hz with no uncertainty or repeat count. No data or code statement.

**What standard practice requires.** Stated uncertainties and accessible code for a paper whose product is a system.

**Assessment.** Gap.

**Claims affected.** B-05, E-02.

**What would close it.** Repeats, edge resolution, and a code repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | E-02; Topic 5 |
| P-2 | Uncertainties and calibration | departs | Topic 5; C-06 |
| P-3 | Controls with known load | departs | C-04; Topic 2 |
| P-4 | Processing steps described | not enough detail to tell | B-05 |
| P-5 | Conclusions match results | departs | D-01, D-03 |
| P-6 | Internal consistency | departs | B-02, D-01, D-06 |
| P-7 | Repeats stated | departs | B-05 |
| P-8 | Resonant-load loop test | departs | Topic 1 |
| P-9 | Directivity and re-reflection | departs | Topic 2 |
| P-10 | Coupling state determination | departs | C-02 |
| P-11 | Independent calibration check | departs | Topic 3 |

## Effect on verdicts

No verdict changed.
