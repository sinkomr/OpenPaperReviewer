# Phase 5: Methods

## Topic 1: Field calibration and dynamic range

**What the paper does.** Fits g = 2πA√(B − B0) on a CPW at 3 GHz and applies it to all maps (p.2).

**What standard practice requires.** A traceable field scale with uncertainty, the data points and residuals, and a stated valid range.

**Assessment.** Gap. Power-to-field conversion, A and all uncertainties are absent from the main text; B below B0 is unmeasurable; mapped values exceed the plotted calibration range; the law applies at zero detuning [C-001].

**Claims affected.** A-02, A-04, D-05, E-08.

**What would close it.** Publish the conversion and its uncertainty, mask below-threshold pixels, calibrate to the largest mapped field.

## Topic 2: Sensitivity analysis

**What the paper does.** Fixed-frequency readout at 240 nT; ASD divided by slope (p.2–3).

**What standard practice requires.** Noise-equivalent field per root bandwidth at stated operating point [C-008].

**Assessment.** Sound as a single-point figure; it does not describe noise in the imaging mode, and the slope and Allan data are not in the main text.

**Claims affected.** B-01, B-02.

**What would close it.** Per-pixel field noise for the fitted-spectrum mode, with averaging time.

## Topic 3: Spatial imaging and magnetic selectivity

**What the paper does.** Raster scan above an open-ended CPW compared with simulation (Fig. 3).

**What standard practice requires.** A structure with known field, stated resolution and step, comparison on a common scale.

**Assessment.** Sound for discriminating B from E through node positions. Gap in amplitude comparison, resolution, and in the unshown no-sphere control. Retuning the source per position is a constraint on general use.

**Claims affected.** C-01, C-02, C-03, F-02.

**What would close it.** Line-spread measurement, overlaid absolute profiles, the control data.

## Topic 4: Time resolution

**What the paper does.** Stroboscopic trFCS with 200 ns delay steps against a drive with µs edges (Fig. 3f–k).

**What standard practice requires.** A step much faster than the claimed response, a common time origin, stated probe width.

**Assessment.** Sound for µs envelopes. Gap for 130 ns: not measured, cited source is unrelated [C-003], and build-up of the coupling depends on drive power in earlier work [C-002].

**Claims affected.** D-02, D-03, D-04.

**What would close it.** Fast-edge step response at several amplitudes.

## Topic 5: Amplifier analysis

**What the paper does.** One normal and one faulted board; rise/fall and a field-ratio gain (Fig. 4).

**What standard practice requires.** Settled reference levels for transition times; port-referenced gain; same-unit fault comparison.

**Assessment.** The envelope comparison and the fault contrast are sound. Gap for fall time (window-limited) and gain (not validated). The steady-state maps in Fig. 4b(iii) and 4e differ in where the output field peaks and in the input-line level (colour reading); the main text does not give the conditions of 4e.

**Claims affected.** E-02, E-05 to E-09.

**What would close it.** Longer pulses, two-port gain record, same-board before and after.

## Topic 6: Data, code and supplement

**What the paper does.** Data on request; no code statement; supplement not posted.

**What standard practice requires.** Supplement and data for headline results available.

**Assessment.** Gap: Notes 1–5 and both videos are unavailable.

**Claims affected.** B-02, C-03, C-04, E-04.

**What would close it.** Post the supplement and deposit spectra and analysis code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Uncertainties stated | departs | A-02, E-07; Topic 1 |
| P-3 | Calibration traceable | not enough detail to tell | A-04; Topic 1 |
| P-4 | Controls | departs | C-03, E-09; Topic 3 |
| P-5 | Alternatives tested | complies | C-02; D-03 departs |
| P-6 | Processing described, raw shown | not enough detail to tell | D-01, E-07 |
| P-7 | Claims no stronger than results | departs | E-03, F-02 |
| P-8 | Independent check | complies | D-04, E-05 |
| P-9 | Values consistent across figures | departs | A-03, B-04, D-05; Topic 5 |
| P-10 | Numbers recomputable | complies | A-02, A-05; E-08 departs |
| P-11 | Separate data distinct | complies | Figs. 3, 4 panels differ visibly |
| P-12 | Repeats and devices stated | departs | E-02, E-09 |
| P-13 | Sensitivity conditions | complies | B-01; Topic 2 |
| P-14 | Calibration validity range | departs | A-04; Topic 1 |
| P-15 | Time-resolution test | departs | D-02, D-04; Topic 4 |
| P-16 | Spatial resolution | departs | F-02; Topic 3 |

## Effect on verdicts

No verdict changed.
