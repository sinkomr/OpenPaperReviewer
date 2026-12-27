# Phase 5: Methods deep-dive

## Topic 1: Electrical detection conditions and the measured signal

**What the paper does.** A tunable diode laser (1045–1085 nm, <200 kHz linewidth) is focused with an NA 0.83 lens between Ti/Au electrodes 100 µm apart; DC current, or lock-in magnitude and phase of the AC impedance, is recorded at about 4 K, with an in-plane field below 400 mT (p. 2). Fig. 3 uses the lock-in phase; Figs. 2 and 4 plot "signal (a.u.)" without naming the channel.

**What standard practice requires.** The authors' own earlier bulk work [C-002] reports laser power dependence, finds above-gap illumination crucial for signal quality and reports the temperature and power; the same setup description is needed for readers to compare linewidths.

**Assessment.** Gap. Laser power, spot size, bias, lock-in frequency and time constant, above-gap light, the channel plotted, and the wavelength calibration are not given. The phase response being a linear measure of the photoconductivity (needed for Lorentzian fitting) is not argued. The signal is shown only after normalisation.

**Claims affected.** B-01, C-02, D-01, E-01, G-01.

**What would close it.** A table of experimental conditions, a power series and unnormalised spectra with noise.

## Topic 2: Sample preparation and characterisation

**What the paper does.** Three SOI films (Table I); P by in-growth doping (A) or 20 keV implantation (B, C); 28Si layer with SIMS-measured 29Si < 800 ppm; one suspended film (B) (pp. 1–2).

**What standard practice requires.** A donor profile and activation after the implant anneal; the anneal is the main determinant of damage and is only alluded to on p. 3.

**Assessment.** Sound for the layer design (the dose-over-thickness arithmetic is right and the isotopic purity is stated); gap for the P profile, anneal, activation and number of devices.

**Claims affected.** A-01, A-02, C-03, E-01, E-02.

**What would close it.** SIMS or electrical profiles after anneal, and the anneal conditions.

## Topic 3: Assignment of the resonances and controls

**What the paper does.** Sample A is assigned through its zero-field profile and field-dependent shape; B and C through spectral proximity. No field dependence is expected or seen in B and C (D-05) and no polarisation, power, donor-species, no-donor control or dose series is reported.

**What standard practice requires.** Lo et al. and Vogl et al. identify D0X lines by Zeeman and stress patterns and by donor species [C-001, C-003]; for shifted or strongly broadened lines, a doping or species series and a donor-free control are the standard discriminators.

**Assessment.** Sound for A; gap for B and C.

**Claims affected.** B-03, G-01, G-02, G-03.

**What would close it.** A non-implanted 80 nm 28Si control, an As-implanted sample, and fields above 1 T.

## Topic 4: Data processing

**What the paper does.** Normalisation of all spectra; Fourier-domain notch filtering of B's spectra at 0.003–0.006 and 0.007–0.010 µeV^-1; Lorentzian fits with fixed empirical weights (pp. 2–4, SI p. 8).

**What standard practice requires.** Show raw and processed data side by side and demonstrate robustness to the processing choice (no source needed beyond the logic of the check).

**Assessment.** Partly sound: the fringe is correctly identified (F-02: a 222 µeV period gives 734 µm against 725 µm nominal) and Fig. S1 shows raw and filtered data side by side, which is a good practice. Gap: the filter acts on a band that overlaps the Fourier content of a 140 µeV line, lowers the peak by about a quarter in Fig. S1c, and is not tested for its effect on the fitted width; the claim that line shapes are unaffected is not what the figure shows.

**Claims affected.** F-01, D-04, E-01.

**What would close it.** Simultaneous fringe-plus-line fits and fits with varied stop bands.

## Topic 5: Strain model, deformation potentials and zero of energy

**What the paper does.** The model of Lo et al. with fixed b, d, a − Ξd, Ξu, g1, g2; strain components as free parameters; zero detuning at the 28Si line (pp. 3–4, SI p. 7).

**What standard practice requires.** A consistent set of deformation potentials with the sign convention stated, and the isotope offset of natural Si accounted for; Ref 17 gives Ξd + Ξu/3 − a = 1.39 ± 0.03 eV for P [C-003].

**Assessment.** Gap. The model reproduces peak positions by construction because one strain value per sample is adjusted. With the printed a − Ξd = −3.2 eV and Ξu = 17.41 eV the hydrostatic coefficient is 9.0 eV, 6.5 times Ref 17's value, and its sign is opposite to what Ref 17's re-analysis of Lo et al. implies (and by Ref 17's Eqs. (1), (6), (9) a blue shift needs tensile, not compressive, strain); for sample A the natural-Si isotope shift (≈100 µeV in Fig. 2a) is absorbed into the strain; Eq. S5 as printed doubles the shear splitting that the figure shows. The paper correctly states that the absolute strain depends on the potentials and that only the sample-to-sample comparison is robust (but see D-03).

**Claims affected.** D-01, D-02, D-03, D-04, E-03.

**What would close it.** Strain values recalculated with an explicit convention and Ref 17's potentials, uncertainties from the fit, and the correct isotope zero.

## Topic 6: Uncertainty, statistics and replication

**What the paper does.** Gives values without uncertainties (shifts, widths, strain components); shows one spectrum per condition; no repeats, devices or residuals are mentioned.

**What standard practice requires.** An uncertainty on each headline value [C-008, not opened].

**Assessment.** Gap, mitigated for the qualitative conclusions by large margins (B and C shifts and widths differ from bulk by several times the reading uncertainty).

**Claims affected.** C-01, C-02, D-01, D-02, D-04, E-01.

**What would close it.** Fit uncertainties for positions, widths and strains; statements of the number of devices and repeated sweeps.

## Topic 7: Internal consistency

**What the paper does.** Quotes values in the abstract, text, table, figures and SI.

**Assessment.** Mostly consistent: dose/thickness arithmetic, fringe thickness and the strain-to-shift conversion all reproduce (the last by construction). Departures: shift of A "∼100 µeV" versus the figure (C-01); "linewidth" used for components and envelopes (C-01, D-04); "comparable" donor numbers (C-03); "several meV" versus 1.7–2.7 meV (G-02); Eq. S5 factor (D-04); the Fig. 4 caption says the fit uses "the maximum shear strain consistent with the data" while the text says equally good fits are obtained with shear set to zero.

**Claims affected.** C-01, C-03, D-04, G-02.

**What would close it.** One definition of linewidth and one list of values.

## Topic 8: Availability

**What the paper does.** No data or code availability statement; Ref [23] for the supplement is a placeholder, but the supplement is appended.

**Assessment.** Gap: no data location, no fit code or fit settings (weights, bounds).

**Claims affected.** all (reproducibility).

**What would close it.** Deposition of the spectra and the fit script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Fit procedure repeatable | not enough detail to tell | D-01; Topic 5 |
| P-3 | Uncertainty on headline values | departs | C-01, D-04; Topic 6 |
| P-4 | Uncertainty carried into strain | departs | D-02; Topic 5 |
| P-5 | Wavelength-axis calibration | not enough detail to tell | Topic 1 |
| P-6 | No-signal control | departs | B-03, G-01; Topic 3 |
| P-7 | Alternatives to strain tested | departs | E-01, D-03 |
| P-8 | Each processing step described | departs | F-01; Topic 4 |
| P-9 | Raw and processed together | complies | F-01 (Fig. S1, B only) |
| P-10 | Robustness to processing | departs | F-01; D-04 |
| P-11 | Conclusions match results | departs | G-01, G-02, G-03 |
| P-12 | Independent lines of evidence | departs | B-03; D-05 |
| P-13 | Same values everywhere | departs | C-01, C-03, G-02; Topic 7 |
| P-14 | Derived numbers recomputable | complies | A-01, F-02, D-02 (conversion reproduces) |
| P-15 | Figures show what text says | departs | C-01, B-02 (normalised) |
| P-16 | Separate measurements, separate data | not enough detail to tell | Figs. 2b and 4a,c show the same peaks over different ranges and baselines; the paper does not say whether they are the same sweeps |
| P-17 | Number of devices and sweeps | not enough detail to tell | Topic 6 |
| P-18 | How examples were chosen | not enough detail to tell | D-01 |
| P-19 | Scatter fits measurement | not enough detail to tell | D-01, D-05 |
| P-20 | Values beyond limits | departs | D-02 (Ξu twice other literature; acknowledged by Ref 17) |
| P-21 | Standard fingerprints of D0X | departs | B-03 |
| P-22 | Detection conditions reported | departs | E-01; Topic 1 |
| P-23 | Deformation-potential convention | departs | D-02 |
| P-24 | Notch-filter effect on width | departs | F-01 |

## Effect on verdicts

No verdict changed.
