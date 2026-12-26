# Phase 5: Methods deep-dive

## Topic 1: THz source, field and fluence

**What the paper does.** DSTMS source, EO sampling in 50 µm GaP, waveform in Fig. 1c; fields to 1.3 MV/cm; fluence 176 µJ/cm² at 1 MV/cm.

**What standard practice requires.** A stated field calibration and fluence calculation; the absorbed fluence and internal field where compared with other pumps or thresholds [C-001] [C-005].

**Assessment.** Gap. The fluence does not follow from the waveform (about 450 µJ/cm²); no calibration; how the field was varied is not stated. Figure 1c peaks at 1.17, the field series at 1.3.

**Claims affected.** A-02, C-05, C-06, E-04.

**What would close it.** Spot size, pulse energy, field-variation method, and absorbed fluence from ε(ω).

## Topic 2: Polarization-rotation probe and controls

**What the paper does.** Balanced detection of 800 nm reflection, pump 0° and probe 45°; temperature above TN as a control.

**What standard practice requires.** Probe-polarization dependence to separate Kerr rotation from birefringence; signed pump-angle data.

**Assessment.** Sound for identifying a magnetic-order-dependent oscillation (temperature control). Gap on the probe mechanism and on sign in Fig. 1f.

**Claims affected.** B-01, B-03.

**What would close it.** Probe-angle scan; signed polar plot.

## Topic 3: Processing from time traces to amplitudes

**What the paper does.** FFT of Δθ(t); Lorentzian fit to the FFT intensity; amplitude, linewidth and frequency in Fig. 3.

**What standard practice requires.** Stated window, padding, background handling and fit range; or a damped-oscillator fit in time with a background, as in [C-001].

**Assessment.** Gap. Nothing of the processing is stated. Fig. 3b does not follow from the Fig. 3a peak heights; it roughly matches the peak area, which is not stated. The low-frequency background, large at high field (zero-frequency intensity above the magnon peak at 0.88 MV/cm), leaks under the peak and the Lorentzians visibly miss it.

**Claims affected.** E-01, E-02, E-03.

**What would close it.** Time-domain fits of all fields with the background shown, and the amplitude definition.

## Topic 4: Sample, statistics and uncertainty

**What the paper does.** One 10 µm crystal on SrTiO3; TN from a cited method; no error bars in any panel.

**What standard practice requires.** Number of scans and repeatability; uncertainties on fitted quantities.

**Assessment.** Gap. The main trends are large compared with visible noise; the exponent and the break in the field law need errors.

**Claims affected.** A-01, D-02, E-01, E-03.

**What would close it.** Error bars from repeated scans; static MOKE curve.

## Topic 5: Critical analysis

**What the paper does.** Fits ν(T) over 10-210 K to (1-T/TN)^2β.

**What standard practice requires.** A stated relation between gap and order parameter, TN, range and uncertainty, and comparison with static exponents [C-004].

**Assessment.** Gap; see D-02 and D-03. The fit describes the data well (rms 0.010 THz on refit) as an empirical form.

**Claims affected.** D-02, D-03.

**What would close it.** A fit near TN with stated assumptions.

## Topic 6: Data and code availability

**What the paper does.** No statement.

**What standard practice requires.** A repository or a statement.

**Assessment.** Gap. The vector figures allowed values to be recovered, but no time traces for the field series are shown.

**Claims affected.** none.

**What would close it.** Deposit the time traces and analysis script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code | departs | Topic 6 |
| P-2 | Uncertainties and calibration | departs | Topics 1, 4 |
| P-3 | Controls | not enough detail to tell | Topic 2; B-01, E-05 |
| P-4 | Processing described | departs | Topic 3; E-02 |
| P-5 | Conclusions match results | departs | F-02, F-04 |
| P-6 | Internal consistency | departs | A-02, E-01, E-02 |
| P-7 | Sample and scan numbers | departs | Topic 4 |
| P-8 | Phonon route separated | departs | F-01 |
| P-9 | Absorbed-fluence comparison | departs | C-05, C-06 |
| P-10 | Internal field at threshold | departs | E-04 |
| P-11 | Critical exponent practice | departs | Topic 5 |
| P-12 | Kerr versus birefringence | not enough detail to tell | Topic 2 |

## Effect on verdicts

No verdict changed.
