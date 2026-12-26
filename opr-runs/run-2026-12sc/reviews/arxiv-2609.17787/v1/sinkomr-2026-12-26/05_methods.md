# Methods deep-dive

## Topic 1: displacement readout and its calibration

**What the paper does.** Mach–Zehnder homodyne at 637 nm with acousto-optic phase locking; calibration "from the interferometer response and optical wavelength" (p. 14); about 10 pW reaches the detector.

**What standard practice requires.** A known-amplitude tone or moving mirror, especially when a lock suppresses the measured signal; the earlier sphere setup did both [C-001].

**Assessment.** Gap. Lock bandwidth and suppression, calibration uncertainty, spectral estimator and record length are not given. The shot-noise figure does not follow from 10 pW. The design (common setup with the sphere study, smooth mirror) is sound and gives a clear spectrum.

**Claims affected.** D-01, D-02, D-03, D-04.

**What would close it.** A calibration tone in the spectrum, the lock transfer function, and the shot-noise formula with detected rate.

## Topic 2: finesse measurement

**What the paper does.** Room-temperature cavity with an unreleased mirror; linewidth from 1 GHz sidebands; length from microscope images; F = c/(2LΔν) (p. 15).

**What standard practice requires.** Length from the free spectral range, finesse with uncertainty, several devices [C-009].

**Assessment.** Gap. The sideband frequency scale is sound practice; L, Δν, F and their uncertainties are missing, and the released device was not measured.

**Claims affected.** A-05, A-06, E-04, E-05.

**What would close it.** Report L and Δν; measure a released device.

## Topic 3: lifetime measurements and heating

**What the paper does.** Ramp to current, time to drop by camera, warm above 12 K between runs (p. 14); current and power series; an aperture series described but not shown.

**What standard practice requires.** Repeated runs, more than one device, a fit of heating rate against power [C-001].

**Assessment.** Gap, with sound points: resetting trapped flux between runs is good practice, and the current and power trends are large. No repeats, error bars, device count or incident-power calibration are given.

**Claims affected.** B-03 to B-07, B-10, B-13, E-01.

**What would close it.** Repeated runs, the aperture data, and 1/t against P.

## Topic 4: camera tracking and radial feedback

**What the paper does.** 500 Hz triggered images, circle finding, sinusoid fits; pulsed then proportional feedback (Fig. 3).

**What standard practice requires.** State the measure quoted and show data with the loop off and on.

**Assessment.** Sound demonstration with data and fits shown before and after; the quoted values are RMS although called amplitudes, and no axial-loop data exist.

**Claims affected.** C-04, C-05, C-07, C-11.

**What would close it.** Correct labels; axial feedback spectra.

## Topic 5: mechanical spectrum and dissipation

**What the paper does.** Spectrum at 3.55 A, frequency against time, Q ≥ 1500 (Fig. 4).

**What standard practice requires.** Ringdown or resolved linewidth [C-007].

**Assessment.** Gap for Q. The drift record is shown with a fit and matches the text. Peak positions agree with the quadrupole model.

**Claims affected.** C-02, C-08, C-09, C-10, E-02.

**What would close it.** Ringdown of the axial mode.

## Topic 6: samples, replication and data availability

**What the paper does.** 36 devices per chip; the number measured and the device behind each figure are not stated. Data "will be openly available".

**What standard practice requires.** Name the devices and give the data with an identifier.

**Assessment.** Gap.

**Claims affected.** B-04, C-02, and the generality of all device results.

**What would close it.** A device table and a repository link.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data with identifier | departs | Topic 6 |
| P-2 | Analysis redoable | departs | C-10; Topic 1 |
| P-3 | Uncertainties on headlines | departs | A-05, D-01 |
| P-4 | Calibration uncertainty propagated | departs | Topic 1 |
| P-5 | Calibrations described | departs | Topics 1, 2 |
| P-6 | Effect-absent comparison | not enough detail to tell | D-04, B-13 (D-05 complies) |
| P-7 | Alternatives tested | departs | B-06, C-09, E-08 |
| P-8 | Processing described | departs | C-08, D-02 |
| P-9 | Raw data for results | departs | B-05, C-03, A-06 |
| P-10 | Robust to processing | not enough detail to tell | D-02 |
| P-11 | Tier-3 evidence | departs | E-02, E-09 |
| P-12 | Independent lines | not enough detail to tell | E-01, B-13 |
| P-13 | Conclusions match results | departs | C-07, E-04, E-05 |
| P-14 | Established limits | departs | D-03, A-02 |
| P-15 | Same values everywhere | departs | B-12, B-11 |
| P-16 | Numbers recomputable | departs | C-04, B-10, B-12 |
| P-17 | Figures show what text says | departs | B-11, B-03 |
| P-18 | Devices and runs stated | departs | Topic 6 |
| P-19 | Selection disclosed | departs | Topic 6 (choice of device and window) |
| P-20 | Scatter fits measurement | complies | B-07, C-08 |
| P-21 | Lock-independent calibration | not enough detail to tell | Topic 1 |
| P-22 | Shot noise matches power | departs | D-03 |
| P-23 | Frequencies against formula and current | not enough detail to tell | C-01, C-02 |
| P-24 | Q by ringdown or resolved line | departs | C-10 |
| P-25 | Cavity length measured | departs | A-05 |

## Effect on verdicts

No verdict changed.
