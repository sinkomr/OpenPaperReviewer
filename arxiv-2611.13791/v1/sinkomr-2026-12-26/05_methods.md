# Phase 5: Methods deep-dive

## Topic 1: LSM reconstruction

**What the paper does.** 1.2 µW, ≈30 µm spot; integrates |S21,on − S21,off| over 16.5 MHz per peak (Sec. III).

**What standard practice requires.** Stated baseline handling, for example modulated illumination with demodulation [C-003].

**Assessment.** Gap: no baseline treatment, repeat scan or window-robustness test. A magnitude integral keeps a positive noise bias, which Fig. 2b and the lowest sites show to be small (B-06). The window (16.5 MHz) is wider than the linewidth (≈10 MHz) and the spacing of neighbouring eigenmodes (3–4 MHz, Fig. 6), and printed frequencies differ from the arrows by up to 22 MHz. In Fig. 2b one trace sits about 0.25×10⁻⁴ above the other; the map values show this is a display offset, which is not stated. Sound: the first-order theory of the signal (App. D) and the mode-specific maps.

**Claims affected.** B-03, B-05, B-06, C-01, E-04.

**What would close it.** Raw per-site spectra, the baseline handling, results for several windows, a scan across one resonator.

## Topic 2: Disorder inference

**What the paper does.** Mode-averaged A and PR against simulated ensembles in σ and η (Fig. 3), σJ (Fig. 8).

**What standard practice requires.** A likelihood or exclusion at a stated confidence [C-001].

**Assessment.** Gap: per-mode values, number of realizations, band definition and confidence are absent, and the plotted maps give a larger A than the line used (table in the Group C scrutiny file). The idea of using two metrics with different sensitivities is sound.

**Claims affected.** C-01, C-03, C-04, C-05, C-06.

**What would close it.** Per-mode table, code, joint (σ, σJ, η) posterior.

## Topic 3: NV field imaging

**What the paper does.** Fixed-duration pulsed ODMR per site, on/off resonance, 20 ms dead time (Sec. IV, Apps. I–K).

**What standard practice requires.** Per-site Rabi frequency for calibrated amplitudes [C-009], or a transfer curve at the settings used.

**Assessment.** Sound for relative maps: on/off subtraction, checked thermal recovery, mode-specific agreement. Gaps: calibration at one setting only; no error bars or integration times; Rabi formula in Sec. IV lacks a 1/√2 for a linearly polarized drive on one transition.

**Claims affected.** D-02, D-03, D-05.

**What would close it.** Transfer curves per setting, repeat maps.

## Topic 4: Model and device condition

**What the paper does.** Tight-binding and input-output model from electrostatic simulation; a linear gradient for the diamond-loaded device.

**What standard practice requires.** Stated origin of every parameter, fitted or simulated.

**Assessment.** Peak positions agree well. Gaps: whether ω0, J and the gradient were fitted; sign of the identity term in Eq. 4; the two imaging methods are not run on a common mode.

**Claims affected.** A-05, A-06, D-07, E-03.

**What would close it.** Parameter provenance and one common-mode measurement.

## Topic 5: Sample count and availability

**What the paper does.** One array, one diamond; six of 14 maps shown; no data or code statement.

**What standard practice requires.** Data and code, or a reason for withholding.

**Assessment.** Gap. One device is acceptable for a demonstration; conclusions should be read as about this device.

**Claims affected.** B-02, B-07, C-01.

**What would close it.** Deposit of spectra, maps and simulation code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 5 |
| P-2 | uncertainties on headline numbers | departs | C-03, D-05 |
| P-3 | calibrations described | departs | D-02, D-07 |
| P-4 | controls and nulls | not enough detail to tell | A-04, B-01, D-03 |
| P-5 | alternatives tested by measurement | departs | B-06, E-04 |
| P-6 | processing described and robust | departs | Topic 1 |
| P-7 | two methods per headline claim | complies | E-01, E-03 |
| P-8 | conclusions match results | departs | C-03, D-10 |
| P-9 | numbers consistent and recomputable | departs | C-01; Topic 1 |
| P-10 | figures show what text says | complies | B-01, D-03 |
| P-11 | separate measurements, separate data | complies | Figs. 1f and 2a are the same spectrum, presented as the same device; no other repeat seen |
| P-12 | independent units stated | complies | Topic 5 |
| P-13 | choice of shown modes disclosed | departs | B-02 |
| P-14 | scatter in keeping with noise | not enough detail to tell | Figs. 4c, 10 scatter visibly; maps have no repeats |
| P-15 | pedestal-free LSM reconstruction | departs | Topic 1 |
| P-16 | disorder with interval | departs | Topic 2 |
| P-17 | calibrated microwave amplitude | departs | Topic 3 |

## Effect on verdicts

No verdict changed.
