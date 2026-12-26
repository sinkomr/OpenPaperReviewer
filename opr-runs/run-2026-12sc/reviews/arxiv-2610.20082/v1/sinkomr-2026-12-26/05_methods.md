# Phase 5: Methods

## Topic 1: resonator characterisation and α
**What the paper does.** Transmission at 30 mK; α from f against SONNET with Lk = 0 (Eq. 6).
**What standard practice requires.** A check of the simulated α by temperature dependence or sheet resistance, as in the comparison work [C-001].
**Assessment.** Sound as a first estimate (simulated Qc agrees once Lk is fitted); gap: one route only, error covers ±1% geometry only.
**Claims affected.** B-02, B-03.
**What would close it.** R□ and Tc measurement; a simulation-model systematic.

## Topic 2: gap and Tc from the temperature scan
**What the paper does.** Fit of Δf/f with α fixed (Fig. 2).
**What standard practice requires.** Independent Tc, or a demonstration that the α-Δ0 correlation does not matter [C-001].
**Assessment.** Gap. Refit of digitised points: α fixed reproduces 95 µeV (χ² 7.2 for 12 points); α free gives α 0.13, Δ0 77 µeV (χ² 0.6). The digitisation (±3e-5 in Δf/f) and the simple weighting limit this refit; it shows model dependence, not a better value. The paper's drawn curve is up to 9% steeper than this expression; rescaling to it gives α 0.11, Δ0 74 µeV.
**Claims affected.** B-07, B-08, D-02.
**What would close it.** Direct Tc; joint fit of fr and Qi.

## Topic 3: material attribution
**What the paper does.** One bilayer; comparison to a different device (60 nm evaporated Al).
**What standard practice requires.** A control film from the same process [C-003 shows the bilayer and pure-Al values side by side].
**Assessment.** Gap: thickness, deposition method, geometry and gap all differ from the comparison.
**Claims affected.** B-05, B-06, D-07, D-08.
**What would close it.** 35 nm and 50 nm Al-only resonators, same chamber and mask.

## Topic 4: energy calibration
**What the paper does.** LED photon statistics, matched filter (p. 4).
**What standard practice requires.** The fit shown, with systematics.
**Assessment.** Gap: no data, components of ±0.21 not described; the method itself is published.
**Claims affected.** C-01, C-02, D-01.
**What would close it.** Variance-versus-mean plot, event counts, operating-point Q and f.

## Topic 5: phonon collection and device comparison
**What the paper does.** η = V_KID/V_Metal, then a 1.9x interface factor.
**What standard practice requires.** All phonon sinks including supports [C-004].
**Assessment.** Gap. Using the paper's numbers and Eq. 2, the response per unit efficiency is α S2 Q/(N0 Δ0² V) = 287 mrad/keV (W-Al) and 83 mrad/keV (Calder17, Δ = 182 µeV), so the implied efficiencies are 2.1% and 7.0% (the latter agrees with 7.4% measured in ref. 8 [C-001]). The implied ratio is 0.29, or 0.19 with Δ0 = 77 µeV, against 0.45 assumed. Substrate and support geometry of the new device are not given. This sanity check supports a real efficiency deficit, but not its cause.
**Claims affected.** D-02, D-03, D-04.
**What would close it.** Same-mount Al control; phonon simulation with all sinks.

## Topic 6: time response and projection
**What the paper does.** Static responsivity formula; one pulse.
**What standard practice requires.** Ring time and quasiparticle lifetime in the pulse-height estimate.
**Assessment.** Gap for the projection (ring time 65 µs at Q = 147k against 50 µs decay). Operating temperature near Tc/6 is sound.
**Claims affected.** C-04, D-06.
**What would close it.** Convolved pulse model; higher-Q device.

## Topic 7: availability
**What the paper does.** No data or code statement.
**What standard practice requires.** Access to traces and scan data.
**Assessment.** Gap.
**Claims affected.** C-01, B-07.
**What would close it.** Deposit scans, noise and calibration pulses.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data statement | departs | Topic 7 |
| P-2 | analysis repeatable | not enough detail to tell | Topic 4 |
| P-3 | uncertainties on quantities | departs | B-01, C-01 |
| P-4 | uncertainty carried through | departs | B-07, D-02 |
| P-5 | calibration shown | departs | C-01 |
| P-6 | Al-only control | departs | B-06, Topic 3 |
| P-7 | alternatives tested | departs | D-03, C-04 |
| P-8 | processing and raw data | not enough detail to tell | Topic 4 |
| P-9 | conclusions match results | departs | D-06, D-08 |
| P-10 | consistent values | complies (Qi 31 vs 31.7 rounding) | B-01 |
| P-11 | numbers recompute | complies, except N0 not derivable | B-02, D-02 |
| P-12 | figures match text | complies | B-07, C-04 |
| P-13 | device count stated | complies (single device) | abstract |
| P-14 | scatter against errors | complies (χ²ν < 1, with one-signed residuals) | B-07 |
| P-15 | independent Tc | departs | B-08 |
| P-16 | second α determination | departs | B-02 |
| P-17 | all phonon sinks | departs | D-02 |
| P-18 | matched conditions, time constants | departs | D-06 |

## Effect on verdicts
No verdict changed.
