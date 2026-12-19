# Phase 5: Methods deep-dive

## Topic 1: Power calibration and normalization of the photocurrent spectra

**What the paper does.** Photocurrent is divided by the optical power measured after the objective, "at the location of the sample after all optics" with a calibrated meter (Secs. II.D, II.E; Appendix 3, Figs. A4, A5). Wavelength is calibrated by fitting the monochromated line at every step (Fig. A4a).

**What standard practice requires.** Measuring power at the sample plane and calibrating the wavelength axis is standard. For a process that is not linear in power, the normalization must match the process (I/P² for two photons) and the raw current and power should be shown so a reader can see what the ratio does (P-5, P-8, P-9, P-23).

**Assessment.** Sound for 1PA (measured power at the sample, wavelength calibrated at each step). Gap for the 2PA spectrum: it is normalized by P, not P², and the laser power varies by a factor 70 across the scan with deep minima (Fig. A5), which imprint themselves on the ratio (C-04). The raw current is never shown.

**Claims affected.** C-01, C-04, C-05, C-07, C-11, C-12.

**What would close it.** Raw photocurrent and power spectra, and a P² normalization or constant-power scans.

## Topic 2: Identifying two-photon absorption

**What the paper does.** A femtosecond Ti:sapphire laser (140 fs, 80 MHz) is scanned from 680 to 1080 nm; the photocurrent divided by average power is called the 2PA PR (Sec. II.E, III.C). No power series is shown at any wavelength.

**What standard practice requires.** A two-photon origin is shown by a quadratic power dependence at fixed wavelength, and sub-gap 1PA through defects is excluded by a sensitive CW measurement (P-23, P-24). Benchmarks were not opened (the 2PA photocurrent references [22], [27] were unreachable); this is the reviewer's judgement.

**Assessment.** Gap. The spectra are consistent with a sub-gap photocurrent whose size follows P rather than P² between 1.25 and 1.45 eV (C-01), and the paper's own defect level at 1.3 eV (SG1) coincides with peak 3.

**Claims affected.** C-01, C-04, C-05, C-07, E-02, E-04.

**What would close it.** Log-log photocurrent against power at a few wavelengths, including 1.2 to 1.35 eV.

## Topic 3: Zero-bias photocurrent in the vertical device

**What the paper does.** A graphite/CuScP2S6/graphite device with about 90 nm of crystal; spectrum from a monochromated lamp, polarization series and power series at 405 nm (Secs. II.D, III.D). The device is described as having asymmetric Schottky junctions and trapping with hysteresis (Fig. 1c).

**What standard practice requires.** Controls that separate bulk from interface effects (contact swap, area scaling, spatial map, temperature), a second device, and a statement of dark current, noise and bias history, since the signal is 0.1 to 8 pA (P-6, P-9, P-19, P-29). [38] (C-003) uses symmetry controls of this kind.

**Assessment.** Gap. The observations (sign change, 180° dependence, saturation) are clear in the plots, but nothing discriminates a bulk shift current from two-junction photovoltaics (D-04), and spectral currents of 0.1 to 0.6 pA come from a device with long trap time constants.

**Claims affected.** D-01 to D-11, E-01, E-02.

**What would close it.** The controls above, and a time trace of the zero-bias dark current.

## Topic 4: Polarization optics and crystal orientation

**What the paper does.** A Glan-Thompson polarizer, a half-wave plate and a second analyzer; extinction ratio 9000:1 measured after the objective (Appendix 3, Fig. A6). θ is a laboratory angle.

**What standard practice requires.** A measured extinction ratio is good practice; the angle must be tied to a crystal axis, and the polarization of the lamp in the spectral scan should be stated (P-5, P-30).

**Assessment.** Sound for the polarization purity (A-07: 5.83e-4/6.48e-8 = 8997). Gap for the orientation of the flake and for the polarization of the spectral source (D-01, D-05).

**Claims affected.** A-07, D-01, D-02, D-05, D-06.

**What would close it.** Polarized Raman or SHG on the flake to fix θ, and the lamp's polarization.

## Topic 5: PL, ΔR/R and 1PA PR line fits

**What the paper does.** Gaussian fits to PL, Lorentzian-type fits to ΔR/R, Gaussians for PR parametrized from the other two (Sec. III.A). Assignments to DFT bands by energy (Table I, Figs. A2, A3), called preliminary.

**What standard practice requires.** Free fits with uncertainties, a stated reference spectrum for ΔR/R and consideration of thin-film interference for a 90 to 200 nm flake, and assignments supported by calculated transition strengths (P-2, P-8, P-27, P-28).

**Assessment.** Sound as a catalogue of transition energies, with three techniques that agree within 0.05 to 0.11 eV and a consistent lowest transition at 2.33 to 2.38 eV (B-01). Gap in independence (the PR fit is seeded from the others) and in the direct/indirect labels.

**Claims affected.** B-01 to B-06, B-10, D-14.

**What would close it.** Unconstrained fits with uncertainties and a calculated JDOS.

## Topic 6: Sample and structure characterization

**What the paper does.** Flux synthesis, EDS "stoichiometric, within error", XRD "probed", Raman (Fig. A1), AFM thickness (Secs. II.A, III.A, III.C).

**What standard practice requires.** Composition with errors, diffraction data with a phase analysis, and for a symmetry-dependent claim the data that fix the space group (P-1, P-12).

**Assessment.** Sound for Raman and thickness. Gap for composition and structure: no EDS values and no XRD pattern are shown, and the structural premise (Cc) rests on sources not reachable here while an opened source gives C2/c (A-08).

**Claims affected.** A-01, A-02, A-08, C-02, E-01.

**What would close it.** EDS table, XRD and a refinement that separates Cc and C2/c.

## Topic 7: Statistics, uncertainty and replication

**What the paper does.** No error bars; one quoted fit uncertainty (85.4 ± 2.2 meV); one lateral and one vertical device; no repeats or device-to-device comparison.

**What standard practice requires.** Uncertainties on headline quantities and more than one device for a claim that a material is a "platform" (P-3, P-19, P-20, P-22).

**Assessment.** Gap, though a letter-length spectroscopy paper often has this scope. The observations that stand alone (sign change at 3.41 eV, the 180° curve) are well beyond the plotted scatter.

**Claims affected.** B-01, C-06, D-01, D-02, E-02.

**What would close it.** Repeat scans and a second device.

## Topic 8: Availability of data and analysis

**What the paper does.** "Available from the authors upon reasonable request" (p. 7). Fit procedures and parameters not given.

**What standard practice requires.** Repository deposit or a stated reason; fit details (P-1, P-2).

**Assessment.** Gap. No data could be checked beyond the plotted curves.

**Claims affected.** All figure-based claims.

**What would close it.** A deposit of the raw photocurrent, power and polarization data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 8; A-01, A-08 |
| P-2 | Analysis repeatable | departs | Topics 5, 8; B-10 |
| P-3 | Uncertainties stated | departs | Topic 7; B-01, C-09 |
| P-4 | Uncertainties carried through | departs | A-06; B-02 |
| P-5 | Calibration described | complies | Topic 1, 4; A-07 |
| P-6 | Control where effect absent | departs | Topic 3; D-04 |
| P-7 | Alternatives tested | departs | C-05, D-03, D-04 |
| P-8 | Processing steps described | departs | Topics 1, 5; C-04 |
| P-9 | Raw data shown | departs | Topic 1; C-01, D-01 |
| P-10 | Robustness to processing | departs | C-04 |
| P-11 | Evidence for tier-3 claims | departs | C-05, C-07, D-09 |
| P-12 | Independent lines of evidence | departs | A-08, E-01 |
| P-13 | Conclusions matched to results | departs | B-07, E-02, E-04 |
| P-14 | Values beyond established limits | departs | C-07 (85 meV against Raman) |
| P-15 | Same values everywhere | departs | A-06, B-05, C-08 |
| P-16 | Numbers recomputable | departs | C-06 (complies), C-08, D-14 |
| P-17 | Figures show what text says | departs | B-07, C-12; Fig. 1d, Fig. A4 caption |
| P-18 | Separate figures, separate data | complies | the 1PA curve in Fig. 2a is the lateral-device curve of Fig. 1a, labelled so; no duplicated panels found |
| P-19 | Independent samples stated | departs | Topic 7 |
| P-20 | Effect sizes with uncertainty | departs | Topic 7 |
| P-21 | Analysis choices disclosed | departs | B-10; Topic 5 |
| P-22 | Scatter fits measurement | not enough detail to tell | D-02: scatter ±0.5 nA/W is plausible for sub-pA currents, but no noise floor is given |
| P-23 | 2PA shown by P² and suitable normalization | departs | Topic 2; C-01 |
| P-24 | Defect 1PA excluded | departs | C-01, C-05 |
| P-25 | Phonon sidebands against phonon energies | departs | C-07 |
| P-26 | Narrow features vs laser characteristics | departs | C-04 |
| P-27 | Direct/indirect from more than PL; reference for ΔR/R | departs | B-03, B-04, B-06 |
| P-28 | Fits seeded by other spectra | departs | B-10 |
| P-29 | Interface, photothermal and ion effects separated | departs | Topic 3; D-04 |
| P-30 | Polarization stated and referenced to crystal | departs | Topic 4; D-01, D-05 |
| P-31 | Symmetry-allowed tensor consistent | not enough detail to tell | D-06, D-07 (compatible; not shown) |
| P-32 | Square-root law specific and fitted | departs | D-08, D-12 |
| P-33 | Sign change compared with calculation and alternatives | departs | D-03, D-04, D-13 |

## Effect on verdicts

No verdict changed.
