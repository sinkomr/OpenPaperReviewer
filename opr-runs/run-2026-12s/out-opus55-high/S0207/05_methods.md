# Phase 5: Methods deep-dive

## Topic 1: Sample preparation and characterization

**What the paper does.** Sputtered Py(20 nm)/NiO(200 nm) on Si with an oxide layer, NiO grown in a 300 Oe in-plane field (p. 3); XRD (Fig. 1b), SEM/EDS (Fig. 1c), MOKE loops of Py and Py/NiO (Fig. 1d).

**What standard practice requires.** Thickness calibration, texture quantified (rocking curve or pole figure), and a stated number of samples. Exchange bias against a reference Py film is the standard indicator of interfacial AF order.

**Assessment.** Sound for what it is used for: Fig. 1 establishes polycrystalline (111)-preferred NiO (A-03), Ni/O composition (A-04) and ≈50 Oe room-temperature exchange bias against a centred Py loop (A-06). Gaps: thicknesses nominal; oxide thickness and its origin unsupported (A-02); texture not quantified (A-07); number of samples never stated.

**Claims affected.** A-02, A-05, A-07.

**What would close it.** XRR or ellipsometry for layer and oxide thicknesses; a rocking curve; the number of samples made and measured.

## Topic 2: The magneto-optical spectroscopy behind Fig. 3

**What the paper does.** 532 nm, 5 mW laser; lenses, iris, polarizer/analyzer, electromagnet; "spectrometer coupled to a photodetector (mid-infrared photodiode)" (p. 4–5; Fig. 2a). Fig. 3a shows "relative reflection" at 4–12 µm for 0 and 5.2 kOe; Fig. 3b a "spectral position" against field.

**What standard practice requires.** For a spectroscopic reflectance or magneto-optical measurement: the source and its spectral range, spectrometer and detector ranges, the reference used for relative reflectance, angle of incidence and polarisation geometry, field direction and calibration, and wavelength-axis calibration (P-5, P-24; the ad hoc benchmark could not be verified in this run).

**Assessment.** Gap, fundamental. No source of 4–12 µm light is described; the only source emits at 0.532 µm. The Fig. 3a peak positions equal the reciprocals of the Raman 2M positions in Fig. 4b, and the paper's own conversion of 74 cm⁻¹ to 400 nm only works by treating Raman shifts as photon wavenumbers (D-04). Whatever Fig. 3 is, it is not shown to be the optical reflectance of the sample at the plotted wavelengths. Field direction is unstated, which also prevents comparing Fig. 3b with Py's saturation in Fig. 1d (E-01).

**Claims affected.** B-01, B-02, B-03, B-04, C-05, D-04, E-02, E-03, E-04.

**What would close it.** The raw detector output for both fields with the instrument's own calibrated wavelength axis, the identity of the light source for 4–12 µm, and the angle, polarisation and field geometry.

## Topic 3: Raman spectroscopy under field

**What the paper does.** A "commercial confocal Raman microscopy system", with an external field and polarizers, "following the methodology described in Refs. [39] and [50]" (p. 8). Fig. 4a one spectrum; Fig. 4b one spectrum at 0 Oe and one at 5 (or 5.2) kOe.

**What standard practice requires.** Excitation wavelength and power at the sample, spot size, grating and resolution, wavenumber calibration against a reference line, acquisition time, sample temperature, polarisation configuration, and for a field effect a field series with repeats and ±H (P-5, P-26, P-27). Positions checked against established NiO values (2M ≈1490 cm⁻¹ at room temperature [C-005]).

**Assessment.** Gap. None of these parameters is stated. All 2P and 2M positions are ≈85–90 cm⁻¹ below established room-temperature values (D-01), which points to the wavenumber axis and is not discussed. Sound element: in Fig. 4b the phonon bands coincide between the two spectra, which rules out a uniform calibration drift between them (D-05). The cited methodology ([39]) is a pump–probe experiment, not a field-dependent Raman method (ref_39); [50] could not be read.

**Claims affected.** D-01, D-02, D-06, D-07, E-01, E-02.

**What would close it.** The acquisition parameters; a calibration spectrum; the Raman field series on one spot with spot temperature recorded.

## Topic 4: Controls and alternatives

**What the paper does.** No control sample is measured in the optical or Raman set-ups. Heating is addressed by the choice of 5 mW (p. 4) and by the statement that monotonic behaviour rules out thermal variation (Fig. 3 caption). The Py contribution is addressed only by the spin-current decay argument (p. 5, 8).

**What standard practice requires.** A null measurement in which the effect should be absent (a non-magnetic reference, NiO without Py, Py without NiO), field reversal, sample temperature monitoring, and a zero-field repeat after the field run (P-6, P-8).

**Assessment.** Gap, and the one that matters most for the headline interpretation. Monotonicity does not exclude coil heating (B-04); the spin-current argument does not exclude Py's own optical response, which Fig. 1d shows is optically accessible through the NiO (E-01); a 2M-only change can arise from structural variation between spots [C-005] (D-07). Blinding (P-7) is not expected in this kind of experiment and is a note only.

**Claims affected.** B-04, D-02, D-07, E-01, E-02, E-03.

**What would close it.** Fig. 3 and Fig. 4b repeated with ±H, temperature at the spot, a zero-field return, and on NiO-only and Py-only films.

## Topic 5: Quantitative analysis and consistency between techniques

**What the paper does.** ΔE_αβ = hΔf_αβ = 2.6 × 10^7 eV (p. 5); ΔE_M-O = γhΔλΔH/λ_Laser = 1.1 × 10^7 eV, "which yields" 1.6 × 10^7 eV (p. 7); comparison of the two (p. 8); 74 cm⁻¹ ↔ 400 nm (p. 8).

**What standard practice requires.** Derived values reproducible from stated inputs with correct constants [C-001]; units consistent; a derivation for a non-standard expression; uncertainty propagated (P-4, P-17).

**Assessment.** Gap, decisive. Every derived number fails recomputation: the magnon splitting in the paper's own Fig. 2b is ≈3.9 meV, not 2.6 × 10^±7 eV (C-02); γ is 10³ too small (C-03); the ΔE_M-O expression evaluates to 2.96 × 10⁻⁷ eV with the stated inputs, matching neither stated value, and is underived (C-05); the comparison therefore fails (C-06); 74 cm⁻¹ corresponds to 2.4 nm of scattered-light wavelength, not 400 nm (D-04). Quantities from the two techniques agree only because one appears to be the reciprocal of the other.

**Claims affected.** C-02, C-03, C-04, C-05, C-06, D-04, E-04.

**What would close it.** A worked derivation of each value from stated inputs, with corrected constants and uncertainties.

## Topic 6: Statistics, scatter and replication

**What the paper does.** One spectrum per field in Fig. 3a and Fig. 4b; Fig. 3b a single sweep of 29 points without error bars; no number of samples or repeats.

**What standard practice requires.** Repeats, uncertainties, and scatter consistent with the noise of the method (P-3, P-20, P-23).

**Assessment.** Gap. The 20 ramp points in Fig. 3b deviate from a straight line by ≤ 0.0015 µm (rms 0.0008 µm), at the digitisation limit, while the spectra they are said to be extracted from are ≈1 µm wide and visibly noisy; how positions were extracted is not stated, and whether the points are measured or calculated is not said (B-03). Without repeats, no uncertainty can be attached to any headline number.

**Claims affected.** B-03, D-02, D-03.

**What would close it.** Fitted peak positions with fit uncertainties for every field step; repeated sweeps; the number of samples.

## Topic 7: Availability of data and analysis

**What the paper does.** "Data will be made available on reasonable request." (p. 10). No code; no raw spectra.

**What standard practice requires.** Data for the main results in a repository with an identifier (P-1); analysis described well enough to repeat (P-2).

**Assessment.** Gap. The questions in Topics 2, 5 and 6 could be answered from the raw spectrometer files; none are available.

**Claims affected.** B-02, B-03, D-02.

**What would close it.** Deposit of the raw spectra for Figs. 3 and 4 with acquisition metadata.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available with identifier | departs | Topic 7 |
| P-2 | Analysis repeatable | departs | C-05; Topics 5, 6 |
| P-3 | Uncertainties stated | departs | B-03; D-02; D-03; Topic 6 |
| P-4 | Uncertainties propagated, constants | departs | C-03; C-04; C-05 |
| P-5 | Calibration of axes and field | departs | B-01; D-01; Topics 2, 3 |
| P-6 | Null or control measurement | departs | B-04; E-01; Topic 4 |
| P-7 | Protection against expectation | not enough detail to tell | Topic 4 (note only) |
| P-8 | Alternatives tested by measurement | departs | B-02; B-04; D-02; D-07; E-01; Topic 4 |
| P-9 | Processing steps described | departs | B-02; Topic 2 |
| P-10 | Unprocessed data shown | departs | D-06; Topic 7 |
| P-11 | Robustness to processing | not enough detail to tell | B-03 |
| P-12 | Evidence matches tier-3 claims | departs | B-02; D-02; E-02 |
| P-13 | Independent lines of evidence | departs | D-04; E-02; E-03 |
| P-14 | Conclusions match results | departs | E-02 to E-06 |
| P-15 | Values beyond established limits | departs | C-02; C-05; D-02 |
| P-16 | Same values everywhere | departs | C-05 (1.1 vs 1.6); D-02 (5 vs 5.2 kOe) |
| P-17 | Derived numbers recompute | departs | C-02; C-05; D-04; Topic 5 |
| P-18 | Figures show what text says | departs | B-01; D-01 (2M not most intense) |
| P-19 | Separate measurements, separate data | departs | B-02; D-04 |
| P-20 | Number of samples and repeats | departs | B-02; D-02; Topic 6 |
| P-21 | Effect sizes with uncertainties | departs | C-06 |
| P-22 | Choice of representative data disclosed | not enough detail to tell | D-01 ("representative" spectrum) |
| P-23 | Scatter fits the measurement | departs | B-03; Topic 6 |
| P-24 | Spectral range matches source and detector | departs | B-01; Topic 2 |
| P-25 | Magnon energies match established values | departs | C-02 |
| P-26 | Raman positions match established values, calibrated | departs | D-01 |
| P-27 | Field effects compared with Zeeman scale, correct constants | departs | C-03; D-02 |
| P-28 | Spin decay length from NiO measurement in range | departs | C-07; C-08 |

## Effect on verdicts

No verdict changed.
