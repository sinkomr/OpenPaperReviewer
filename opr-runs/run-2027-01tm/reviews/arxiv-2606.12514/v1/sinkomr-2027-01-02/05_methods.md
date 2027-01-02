# Phase 5: Methods

Numbers marked "this review" come from vector paths extracted from the PDF figures (Fig. 4(e,f); reading uncertainty about ±0.02 T and ±0.005 of full scale) and from calculations on them.

## Topic 1: Temperature-modulation instrument

**What the paper does.** A cut RuO2 chip serves as heater and thermometer under a 1 mm MoSi2 cube inside a pick-up coil; ΔT = 16 mK at 690 mK and 22.08 Hz (pp. 3, Figs. 2, 3).

**What standard practice requires.** In-field thermometer calibration, ΔT and phase against T and B, a frequency test of thermal coupling. Unverified judgement.

**Assessment.** Sound: a compact design whose raw signal has a negligible background and resolves many harmonics (Figs. 3, 4(a)). Gap: heating power, ΔT elsewhere than one point, in-field calibration, lock-in phase, thermal time constant and sweep rate are not given.

**Claims affected.** B-02, D-03, D-05.

**What would close it.** Tables or plots of T0, ΔT and phase against B and T; a frequency sweep.

## Topic 2: FFT filtering and inverse transform

**What the paper does.** Each peak is cut from the 1/15–1/2 T⁻¹ spectrum with a rectangular window and transformed back; envelopes are plotted to 15 T and read at 1/12 T⁻¹ (pp. 4, 5). Cut widths are not given.

**What standard practice requires.** Test the filter on a calculated signal, or keep clear of the ends of the record. Unverified judgement.

**Assessment.** Gap. This review computed, for p = 1–13, a signal A(B) cos(2π p·723 T/B) with A ∝ √B · exp(−p λ/B) · |∂R_T/∂T| (m* = p × 0.362 m_e, 690 mK, λ = 0 or 5.32 T), sampled uniformly in 1/B over 1/15–1/2 T⁻¹; it zero-padded, kept p·723 T ± 10, 20 or 40 T, and inverted. For p = 10–13 the true envelope rises up to 15 T, but the filtered one peaks at 10.5–13.7 T and falls to 0.5–0.95 of maximum at 15 T, as in Fig. 4(e). The temperature fit at 12 T is changed by at most about 6 % in mass.

**Claims affected.** C-03, C-04.

**What would close it.** The same model passed through the authors' code, plotted with the data.

## Topic 3: LK analysis and masses

**What the paper does.** Fits ∂R_T/∂T against T0 at 1/12 T⁻¹ (p. 5); gives three masses with uncertainties.

**What standard practice requires.** Show fit and residuals, state range and field, compare with published masses; LK form as in [C-002].

**Assessment.** Gap. The 5× and 10× curves agree on about 0.25 m_e per harmonic index, close to published α1 masses [C-001], [C-002], but not on the reported 0.362 m_e. No fit curve is visible; the α1 mass moves between 0.34 and 0.39 m_e with fit range (this review); published dHvA gives 0.29 and 0.32 m_e for α1 and α2 [C-001]; no α2 or β data are shown.

**Claims affected.** D-03, D-04, D-05.

**What would close it.** Fits for every harmonic and orbit, with m*(p) plotted against p.

## Topic 4: Controls and alternatives

**What the paper does.** No conventional dHvA measurement and no test of magnetic interaction; selectivity is argued from the LK formula and, for overlap, from simulation (SM III).

**What standard practice requires.** A comparison in which the effect should be absent; exclusion of magnetic interaction, which has been reported in MoSi2 [C-002].

**Assessment.** Gap.

**Claims affected.** B-05, D-05, E-01, E-03, E-04.

**What would close it.** Conventional dHvA on the same cube; search for combination frequencies; a sample with a known overlapping heavy orbit.

## Topic 5: Simulations

**What the paper does.** Noise-free, damping-free two-orbit LK simulations (SM III).

**What standard practice requires.** Realistic Dingle damping, noise and reachable temperature.

**Assessment.** Sound as an illustration of the temperature factor; gap as support for "reliably isolate". With equal T_D, the heavy/light TM ratio at T → 0 is (m_h/m_l) exp(−14.69 T_D Δm/B), below 1 for T_D > 0.38 K in the paper's example at 12 T.

**Claims affected.** E-01, E-02.

**What would close it.** Simulations over a range of T_D, noise and T ≥ the cryostat base.

## Topic 6: Sample, statistics and availability

**What the paper does.** One crystal; data on request; no code.

**What standard practice requires.** One crystal is usual for a technique demonstration; repeats and deposited data help [unverified judgement].

**Assessment.** Sound for a demonstration on one sample, identified consistently. Gap: number of sweeps not stated; no data or code deposit.

**Claims affected.** None changes verdict.

**What would close it.** Deposit raw sweeps and analysis code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code | departs | Topic 6 |
| P-2 | Uncertainties | departs | D-03, D-04 |
| P-3 | Thermometry, ΔT calibration | not enough detail to tell | Topic 1 |
| P-4 | Conventional-dHvA control | departs | Topic 4 |
| P-5 | Alternatives tested | departs | B-05 |
| P-6 | Processing described and robust | departs | Topic 2 |
| P-7 | Conclusions match results | departs | E-01, E-04 |
| P-8 | Agreement with earlier values | departs | B-03, D-03 |
| P-9 | Same values everywhere | departs | E-05 |
| P-10 | Numbers recompute | departs | D-02, E-05 |
| P-11 | Figures match text | departs | B-04, D-01 |
| P-12 | Panels show different data | complies | Fig. 4 panels differ in window or temperature |
| P-13 | Samples and repeats | not enough detail to tell | Topic 6 |
| P-14 | Scatter and marked curves | complies | Fig. 4(f): points scatter by a few per cent; lines join points |
| P-15 | Maxima agree with LK | departs | C-03, D-05 |
| P-16 | Magnetic interaction | departs | B-05, D-05 |
| P-17 | Fit shown over full range | departs | D-03 |
| P-18 | Filter end effects | departs | C-03; Topic 2 |
| P-19 | Damping and noise | departs | E-01, E-03 |

## Effect on verdicts

No verdict changed.
