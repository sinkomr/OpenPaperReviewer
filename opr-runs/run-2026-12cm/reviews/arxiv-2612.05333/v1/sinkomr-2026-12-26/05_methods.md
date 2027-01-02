# Methods deep-dive

## Topic 1: FTIR transmission and normalisation

**What the paper does.** Hg lamp, Mylar beam splitter, He-cooled bolometer, closed-cycle cryostat; reference is the structure without grating; Fabry–Pérot removal by Fourier processing at 2 cm⁻¹ (p. 2, Fig. 2).

**What standard practice requires.** Stated polarization at the sample, raw spectra, reference at each temperature (judgement).

**Assessment.** Sound in using a grating-free reference and in not claiming the mode outside the band. Gap: the transmission level (0.8–0.9) is hard to reconcile with an unpolarized beam and an 81% grating; no raw spectra; residual undulations of about 0.03.

**Claims affected.** A-03, A-04, E-06, B-03 (150 K).

**What would close it.** Polarization measurement, raw sample and reference spectra, repeated scans giving a noise level.

## Topic 2: Line-shape fitting and uncertainty

**What the paper does.** Fits Eq. (1) to each dip; Table I (p. 3).

**What standard practice requires.** Fit overlays, window, baseline and uncertainties.

**Assessment.** The functional form is that of Ref. [4] [C-001] and positions reproduce up to 100 K. Gap: no uncertainties; widths vary with window; the 150 K fit is poorly constrained.

**Claims affected.** B-04, B-05, B-06, D-01, D-02.

**What would close it.** Overlays and a window-variation study.

## Topic 3: Model and its inputs

**What the paper does.** Kronig–Penney bright-mode condition with numerically solved local dispersions; no adjusted parameter (p. 3).

**What standard practice requires.** Input values with uncertainties and a sensitivity estimate [C-002].

**Assessment.** Sound: Table II reproduces exactly and no parameter is tuned to the spectra. Gap: m* = 0.0716 m0 against 0.076 m0 in Ref. [28] on the same heterostructure; agreement depends on it.

**Claims affected.** D-01, D-02.

**What would close it.** A justified common m* and an error budget for n2D, h, m*.

## Topic 4: Temperature as a variable

**What the paper does.** Attributes the shifts to m*(T) from Ref. [37]; n2D held at one value.

**What standard practice requires.** Exclude other temperature-dependent parameters, above all the density [C-004].

**Assessment.** Gap: n2D(T) not reported; thermometry of the sample not described.

**Claims affected.** D-02.

**What would close it.** Hall or CR-based n2D(T) on the device.

## Topic 5: Scattering calculation and its link to the spectra

**What the paper does.** Calculates DA, PA, PO and non-phonon mobilities (Fig. 4) and argues they explain the suppression.

**What standard practice requires.** Compare predicted and measured widths and depths [C-001].

**Assessment.** Sound: the arithmetic and the separation of non-phonon scattering using the measured mobility. Gap: no quantitative comparison; the estimate here does not agree below 100 K. Fig. 4b uses a constant mass although the paper's argument has it rising by 17% at 150 K and 28% at 200 K.

**Claims affected.** E-03, E-05, E-06.

**What would close it.** A calculated T(ν) at each temperature laid over Fig. 2.

## Topic 6: Samples, replication and availability

**What the paper does.** One sample; no statement on repeats or data.

**What standard practice requires.** State repeats; make spectra available.

**Assessment.** Gap, not decisive for a one-device study.

**Claims affected.** none.

**What would close it.** A second cool-down and deposited spectra.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Uncertainties on fitted values | departs | Topic 2 |
| P-2 | Resolution and calibration | not enough detail to tell (resolution stated, frequency calibration not) | Topic 1 |
| P-3 | Reference measurement | complies, level unexplained | A-04, Topic 1 |
| P-4 | Alternatives for shift | departs | D-02, Topic 4 |
| P-5 | Processing described, robust | departs | A-03, B-04 |
| P-6 | Raw data available | departs | Topic 6 |
| P-7 | Conclusions within results | departs | B-03, F-04 |
| P-8 | Sections agree | departs | B-03 |
| P-9 | Numbers recomputable | complies (Q, Table II, µother) | C-01, E-04 |
| P-10 | Samples and repeats | departs | Topic 6 |
| P-11 | High-T feature above ripple | departs (150 K marginal) | B-03 |
| P-12 | Width and depth consistent | departs | E-06 |
| P-13 | Model inputs and sensitivity | departs | D-01 |
| P-14 | m*(T) against prior data | departs (large rise, not discussed against GaAs data) | D-02, D-03 |

## Effect on verdicts

No verdict changed.
