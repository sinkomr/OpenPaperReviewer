# Phase 5: Methods deep-dive

## Topic 1: Two-tone ODMR readout of static field

**What the paper does.** Strong ESR drive (µ0h1 = 0.1 mT) read by PL phase or amplitude, weak second tone swept through FMR (pp. 2-3); ON/OFF ESR spectra (Fig. 1f); phase-to-field factor 1.5 µT/° (footnote 40).

**What standard practice requires.** Show that the signal is a line shift and that it vanishes off resonance.

**Assessment.** Sound. The rigid shift is checked against ESR fits and the off-resonance baseline is flat. Gap: integration time, modulation parameters and noise per root hertz are not given, so sensitivity cannot be compared.

**Claims affected.** B-05, B-06.

**What would close it.** Noise floor in µT/√Hz and time per point.

## Topic 2: Bias-field calibration

**What the paper does.** Permanent magnet translated axially; alignment by minimising the Kittel frequency (p. 2). How µ0H0 is measured is not said.

**What standard practice requires.** A measured field with uncertainty; the NV ESR frequency provides one.

**Assessment.** Gap. Stated fields disagree with the Kittel frequencies by up to 8 mT (A-04).

**Claims affected.** A-04, D-04, F-03.

**What would close it.** Per-run NV field readings and the values used in the model.

## Topic 3: Drive level, linearity and angle calibration

**What the paper does.** h1 from foldover onset; θ from Kerr shift and from static field.

**What standard practice requires.** Power series with fitted position and width; error bars on θ (compare ref. 23 [C-001]).

**Assessment.** Gap: three powers for one mode; Fig. 2b and 3 at higher powers; θ routes disagree.

**Claims affected.** A-03, B-04, B-05, C-01, C-03, C-04, C-05, D-02.

**What would close it.** Power series per mode down to the noise floor.

## Topic 4: Spin-wave model

**What the paper does.** WKB over a local lowest-thickness-mode dispersion with Table I inputs (p. 3); exchange neglected.

**What standard practice requires.** Stated inputs that reproduce the plotted markers.

**Assessment.** Sound construction [C-011]; relative spacings reproduce to about 3%. Gap: markers at stated fields do not (D-04). Exchange at n ≈ 20 is of order 1 MHz (review estimate), so its neglect is harmless.

**Review calculation, for checking.** Thickness-averaged Nzz(ρ) = (1/2πt)∫₀^2π [s − √(s² + t²) + t] dφ with s(φ) = −ρ cos φ + √(R² − ρ² sin² φ); Hi = H0 − Ms·Nzz; k from k = 2 arctan(p^−1/2)/(p^1/2 t); ∫₀^rt k dr = π(n + ½).

**Claims affected.** D-04.

**What would close it.** Release the script and inputs.

## Topic 5: Scanning and spatial mapping

**What the paper does.** Static maps versus r and z (Fig. 3a,b), spectra versus r (3c), signal maps for two modes (3e).

**What standard practice requires.** Stand-off and resolution stated; quantitative overlay.

**Assessment.** Static-field comparison sound; mode-map comparison only visual, and the measured mode-0 profile is much flatter than the prediction (E-03); resolution not addressed.

**Claims affected.** E-03, E-04, E-05, F-01.

**What would close it.** Radial averages against predictions in µT.

## Topic 6: Sample, statistics and availability

**What the paper does.** One disk, one NV; no uncertainties on derived quantities except error bars in Fig. 3b; data on request.

**What standard practice requires.** Uncertainties on headline numbers; deposited data.

**Assessment.** A single-device demonstration is appropriate for a method paper; gaps are uncertainties and data access.

**Claims affected.** A-01, B-04, C-05.

**What would close it.** Deposit sweeps, maps and analysis code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and analysis availability | departs | Topic 6 |
| P-2 | uncertainties on θ, η, h1 | departs | Topic 3 |
| P-3 | field calibration | departs | Topic 2 |
| P-4 | nulls and alternatives | complies | Topic 1; claim B-02 |
| P-5 | conversion and fits described | not enough detail to tell | Topic 1 |
| P-6 | conclusions match results | departs | claims E-03, F-01, F-03 |
| P-7 | consistent values across figures | departs | claims A-04, C-03, D-04 |
| P-8 | derived numbers recomputable | complies | claims C-01, C-02 |
| P-9 | noise and signal-to-noise stated | departs | claims B-05, E-04 |
| P-10 | cone angle with errors, prior work | departs | claims B-05, B-06, C-05 |
| P-11 | stand-off and resolution | departs | claim F-01 |
| P-12 | linearity by power independence | departs | claim D-02 |
| P-13 | field geometry in Mz conversion | complies | claim C-02 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changed B-06, C-04, E-03 and E-04 (see 07_verification.md).
