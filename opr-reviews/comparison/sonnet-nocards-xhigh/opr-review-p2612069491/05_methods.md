# Phase 5: Methods deep-dive

Date: 2026-12-15. Eight topics. The supplementary material (Note 1, Figs. S1-S7) was not supplied, so every control or calibration that the paper places there could be judged only by its title.

## Topic 1: Sample preparation and structural characterization

**What the paper does.** YBCO films of 15-300 nm were grown by pulsed laser deposition on MgO(001) at about 750 C in 10-50 Pa of oxygen (Methods, p. 3). Thickness comes from cross-sectional TEM (Fig. 1b, 1c); crystal quality from ADF-STEM (Fig. 1d) and theta-2theta XRD of the 300 nm film (Fig. 1e); a c-axis volume fraction of 99.95 % is derived in Supplementary Note 1; c-axis lattice parameters of 11.714 and 11.697 A are given from the (005) reflections (Fig. S4); the smaller value in the 15 nm film is read as stronger in-plane tensile strain; both films are called optimally doped from the linear R(T) above 130 K (p. 4).

**What standard practice requires.** A structural claim of high quality rests on a rocking curve or phi scan, on a lattice parameter with an uncertainty and a sample-height correction, and on an independent doping measurement. A c-axis fraction of this kind needs the peak intensities and the method (reviewer's judgement; no source opened).

**Assessment.** Gap, with some sound practice. Sound: the thickness is measured directly by TEM, and a-axis grains and a Y2O3 phase are disclosed. Gaps: Fig. 1e shows a-axis peaks at 1-2 % of the neighbouring (00l) peak heights, which does not sit easily with a 99.95 % c-axis fraction (B-03); the first peak in Fig. 1e is labelled (100) at about 7.5 degrees, where (001) is expected; the lattice parameters have no uncertainty, and a difference of 0.017 A (0.15 %) corresponds to about 0.06 degrees in 2-theta near the (005) peak at 38.4 degrees, comparable to sample-height and alignment errors, so the strain inference is not established (B-04, B-05); "optimally doped" rests on linear R(T) alone while Tc(zero) is 81.3 and 67.75 K against the 92 K the paper gives for optimum (B-06). The extrapolated residual resistance in Fig. 1f is about 13 % (300 nm) and 30 % (15 nm) of the 300 K value, which also indicates disorder or grain-boundary scattering not mentioned in the text.

**Claims affected.** B-01, B-02, B-03, B-04, B-05, B-06, H-01 (through the doping state).

**What would close it.** Rocking curves and phi scans for both films, the raw XRD data and the Note 1 calculation, lattice parameters with uncertainties from several reflections with a height correction, and a doping measurement (Hall coefficient, or Tc against a calibrated c-axis parameter).

## Topic 2: Illumination dose, calibration and optical absorption

**What the paper does.** Continuous visible lasers are coupled into a PPMS DynaCool-14T; the spot radius is 5.9 mm; the power density is "calibrated in Fig. S2" (not supplied). Power densities of 13.8 to 833.0 mW cm-2 are given to 0.1 mW cm-2. Six wavelengths (400-900 nm) are compared at a "constant" power whose value is not given. The paper says 532 nm light penetrates 70-80 nm, citing ref. 21.

**What standard practice requires.** A dose should be stated as incident and absorbed power (or photon flux) with the beam profile and the sample size, so that wavelengths and thicknesses can be compared (P-26; reviewer's judgement). Recomputed here: the spot area is pi x (0.59 cm)^2 = 1.094 cm2, so 833.0 mW cm-2 is 0.911 W over the spot and 155.9 mW cm-2 is 0.171 W; the sample size is not given, so the power on the film is unknown. With the paper's 75 nm depth, 15 nm absorbs 18 % and 300 nm 98 % of the light, a ratio of 5.4; absorption at the other five wavelengths is not considered. Photon energies recomputed as 1239.84/wavelength in nm: 3.10, 2.48, 2.33, 2.07, 1.77, 1.55 and 1.378 eV for 400, 500, 532, 600, 700, 800 and 900 nm, so 800 and 900 nm are near-infrared, not visible.

**Assessment.** Gap. The wavelength comparison has no stated power, no photon-flux matching and no reflectivity; the power calibration, the beam profile and the sample size are not given in the paper's text; the penetration depth could not be checked against its source (F-04). The power spread for the same nominal 172.9 mW cm-2 cannot be assessed.

**Claims affected.** B-08, C-01, C-02, C-04, C-05, C-06, F-04, E-02.

**What would close it.** Fig. S2, the beam profile at the sample, the sample dimensions, the stated power of the wavelength series, and the optical constants or reflectivity of the films at each wavelength.

## Topic 3: Film temperature under illumination (thermometry and thermal controls)

**What the paper does.** The only mention is that "control experiments with different ramping rates can eliminate the issue of inaccurate thermocouple temperature measurements (Fig. S5)" (p. 6), and, on p. 10, an assertion that YBCO dissipates heat rapidly and that fast electronic relaxation prevents thermal artefacts; p. 11 says localized heating "cannot be quantitatively excluded". No measurement of the film's own temperature, no dark-after-light check, no reference superconductor and no thermal model are reported.

**What standard practice requires.** Under continuous light the film temperature is set by absorbed power and thermal resistance to the sensor and bath. It is established by a sensor on the film, a reference sample of known Tc mounted alongside, or the film's own resistance used as a thermometer, and by comparing illuminated and dark curves at fixed film temperature (reviewer's judgement, P-24). The El Hage et al. protocol (C-020, full text read) illuminates, switches the light off and waits 30 minutes in the dark to thermalize before measuring.

**Assessment.** Gap, and the central one for the paper. A ramp-rate control tests sensor lag, not a steady offset (C-02). The paper's own data show what a thermometry check would be needed for. Rn at 90 K, 8-14 K above the onset temperatures, carries the pattern of Tc in the 15 nm film (a maximum at 155.9 mW cm-2, a dip at 241.8) at about 1.7 times the offset that the Tc shift implies, and in the 300 nm film agrees with a temperature offset from 88 to 156 mW cm-2 but not from 173 mW cm-2 up. A uniform offset is therefore neither shown nor excluded; the paper's argument that electronic relaxation prevents heating is beside the point (H-04). The I-V hysteresis in Fig. 2h is the usual signature of current-driven self-heating (D-05).

**Claims affected.** C-02, D-05, G-01, G-02, H-04, H-07, H-08, H-09.

**What would close it.** A thermometer or reference superconductor on the film, dark and illuminated curves compared at fixed measured film temperature, the film's Tc measured in the dark after illumination, and a heat-flow estimate with the sample size and mounting.

## Topic 4: Tc extraction and data processing

**What the paper does.** Tc(onset) and Tc(zero) are the intersections of the R-T curve with the extrapolated normal-state resistance and with the zero-resistance baseline (p. 4); Tc(0.5Rn) is the temperature at R = Rn/2, with Rn taken at 90 K; dR/dT is plotted for Fig. 4. No smoothing or fit parameters are described; Note 1 and the extrapolation windows are not supplied.

**What standard practice requires.** A transition temperature should be given with its extraction window and an uncertainty, shown to be robust against the choice of window and criterion, and the raw curves should be available (P-9, P-10, P-11).

**Assessment.** Partly sound: three definitions are shown together, and the second maximum appears in all three, which makes it less likely to be an extraction artefact. Gaps: the onset definition depends on the extrapolated normal-state line, and at 9 T the 9 T curve gives no clear onset; Rn is read at the fixed temperature 90 K, only 3-4 K above the dark onset of the 300 nm film, so Rn changes when the transition moves even if the normal state does not (the paper uses Rn both as a normalisation and as an independent result); the text gives Tc(onset) of 71.2 K at 155.9 mW cm-2 where Fig. 2g shows about 74.1 K and 71.2 K is the Tc(zero) value (D-02); Fig. 5 is drawn as a smooth line, not from the points (G-02).

**Claims affected.** D-02, D-04, G-01, G-02, H-05.

**What would close it.** The raw R-T files, the extraction windows, a Tc from a fixed resistive criterion (for example 10 % and 50 % of Rn at a fixed temperature), and an uncertainty from the fit.

## Topic 5: Reproducibility, uncertainty and consistency between figures

**What the paper does.** One film per thickness and one sweep per film; no error bars on Tc, Rn or power; no repeated cool-down. Values for the same quantity are given in several figures.

**What standard practice requires.** Effects of 0.3-1 K need repeats and an uncertainty (P-3, P-20, P-21), and the same quantity should have the same value wherever it appears (P-16, P-18, P-19).

**Assessment.** Gap. Recomputed from the figures (readings of the plots, about 0.3 K and 0.01 ohm): the dark Tc(onset) of the 300 nm film is 86.57 K (Fig. 1g), 86.1 K (Fig. 2g, text) and about 87.07 K (Fig. 2d), a spread of 0.97 K, which equals the first maximum (0.9 K); the dark Tc(zero) is 81.34, about 84.2 and about 85.3 K, a spread of about 4 K. Rn at 90 K of the same film reads about 1.5 ohm (Fig. 1g), 0.61 ohm (Fig. 2c) and 1.42 ohm (Fig. 2f); for the 15 nm film about 175 ohm (Fig. 1g) and 37.5 ohm (Fig. 3d), with Tc(zero) 67.75 K (Fig. 1g) against about 72.8 K (Fig. 3c). The same nominal condition (300 nm, 532 nm, 172.9 mW cm-2) gives Tc(0.5Rn) of 76.4 K in Fig. 2g and about 80 K in Fig. 4a, and Tc(zero) of 75.3 K (Fig. 2g), about 77 K (Fig. 4a) and 74.9 K (Fig. 2h). Fig. 2e contains an R-T curve with Tc near 47 K that is not in Fig. 2g, whose points stop near 420 mW cm-2, and its colour scale does not match Fig. 2g. The wavelength series changes Tc by 0.30-0.32 K over the illuminated range (0.40 K from the dark point). The scatter between runs or figures is thus as large as the dome I and wavelength effects and about half of the dome II step.

**Claims affected.** B-07, C-01, D-01, D-03, G-01, F-02, E-01.

**What would close it.** Repeated series on at least two cool-downs with error bars, one table of the dark values with their provenance, and an explanation of Figs. 2e and 2g.

## Topic 6: Magnetotransport and I-V controls

**What the paper does.** One field (9 T) at one power (172.9 mW cm-2) on both films (Fig. 4); the field orientation is not stated; I-V curves at one power over 71.4-81.4 K in 0.5 K steps (Fig. 2h), classified in Fig. S6 (not supplied); the absence of a photovoltaic effect is stated with no data.

**What standard practice requires.** Features in dR/dT at high field should be compared with a field-only reference of the same sample, and the orientation of the field should be given (P-27). A claim that an effect is absent needs the data that show its absence (P-6). Hysteresis in I-V is separated from weak links by sweep rate and bias history.

**Assessment.** Gap. No dark 9 T curve is shown, so the "second bump" cannot be assigned to light; the 15 nm film's transition is wide enough to hide a second feature; the photovoltaic "null" is asserted. The two-layer interpretation conflicts with the 0 T data (F-05). Sound: Figs. 2h and 4 are real measurements with the curves shown in full.

**Claims affected.** D-05, D-06, D-07, F-01, F-02, F-03, F-05, H-02, H-03.

**What would close it.** A dark 9 T curve for both films, several fields and field angles, I-V curves at several powers and sweep rates, and a plot of open-circuit voltage against power.

## Topic 7: Mechanism evidence against ordinary alternatives

**What the paper does.** The mechanism (oxygen stoichiometry, nonequilibrium carriers, lattice dynamics) is argued from the shape of Tc against power, the inverse Tc-Rn trend in the wavelength series, one field curve, and citations. No oxygen content, carrier density, lifetime or lattice measurement is made, and no measurement is made after the light is off.

**What standard practice requires.** A new mechanism for a light-induced Tc change needs, at least, a measurement that distinguishes it from heating, and an independent measurement of each proposed factor (P-8, P-12, P-13); an oxygen mechanism needs persistence or reversibility to be tested (P-25; Kudinov et al., C-019, and El Hage et al., C-020, whose results for optimally oxygenated samples are an absence of the photo-effects).

**Assessment.** Gap. The Tc-Rn correlation in the wavelength series (0.006 ohm, about 0.3 K equivalent at 0.02 ohm per kelvin) is what a small temperature offset produces. The citations used for the mechanism do not support the specific steps: ref. 14 is an electron-irradiation study (C-008); ref. 20 gives no link between photovoltage and defects (C-011); refs. 18, 19 are about dark critical current and current-driven self-heating (C-009, C-010); refs. 22, 23 concern single-photon vortex pairs in 2D films (C-013, C-014). Laser writing that changes oxygen content in ref. 21 needs about 2.3 x 10^5 W cm-2 (C-012), a factor of 2.8 x 10^5 above the paper's maximum. The paper's own statements that the films are optimally doped and that Dome I comes from oxygen optimization conflict (B-06, H-01). Sound: the paper states in its Discussion that heating cannot be excluded and that the interplay is unclear (H-06).

**Claims affected.** A-05, C-03, C-06, H-01, H-02, H-03, H-04, H-05, H-07, H-08, H-09.

**What would close it.** A thermal control (Topic 3); measurement of the oxygen content or c-axis parameter under illumination; persistence tests; a probe of carrier and lattice dynamics (pump-probe, Raman) over the same power range.

## Topic 8: Availability of data, code and supplementary material

**What the paper does.** "Data available upon reasonable request" (p. 12); no raw R-T files, no code. The supplementary material (Note 1 and Figs. S1-S7) is listed but was not supplied with the version reviewed; there are no ancillary files on the arXiv page. The arXiv listing names a related DOI (10.1063/5.0326529, an Applied Physics Letters record per Crossref, with no correction notice found); the published version was not read.

**What standard practice requires.** Raw data behind the main figures and the controls cited in the text should be available to a reader of the preprint (P-1, P-2, P-10).

**Assessment.** Gap. The controls on which the paper's reply to the heating question rests (Fig. S5), the power calibration (Fig. S2), the c-axis calculation (Note 1) and the I-V classification (Fig. S6) are all in the missing supplement, so B-03, B-04 and B-08 are rated Cannot Evaluate and C-02 and D-05 carry that qualification.

**Claims affected.** B-03, B-04, B-08, C-02, D-05.

**What would close it.** The supplement, the raw R-T and I-V files, and the Fig. S5 data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis described to repeat | departs | Topic 4; Topic 8 |
| P-3 | Uncertainty on each quantity | departs | Topic 5; C-01; B-07 |
| P-4 | Uncertainty carried into derived values | departs | B-03; F-04; Topic 1 |
| P-5 | Calibration described | departs | B-08; Topic 2 |
| P-6 | Control where the effect should be absent | departs | C-02; D-06; F-03; Topic 3 |
| P-7 | Order and history of measurements (adapted) | not enough detail to tell | Topic 5; Q-8 |
| P-8 | Alternatives tested by measurement | departs | H-04; Topic 3; Topic 7 |
| P-9 | Raw-to-plotted steps described | departs | Topic 4 |
| P-10 | Unprocessed data shown or available | departs | Topic 4; Topic 8 |
| P-11 | Features survive other extraction | complies | G-01 (second dome only); Topic 4 |
| P-12 | Tier-3 claims backed by stronger evidence | departs | G-01; H-04; H-07 |
| P-13 | More than one independent measurement | departs | H-02; H-07; Topic 7 |
| P-14 | Abstract matches specific results | departs | G-02; G-03; H-08; H-09 |
| P-15 | Values beyond established limits | not enough detail to tell | G-01; H-04 (shifts of 15 K, film temperature unknown) |
| P-16 | Same value wherever it appears | departs | B-07; D-02; Topic 5 |
| P-17 | Derived numbers recomputable | complies | A-05; F-04; Topic 2 (the c-axis fraction, B-03, excepted) |
| P-18 | Each figure shows what the text says | departs | D-02; F-02; G-02; Topic 5 |
| P-19 | Separate panels show separate data | departs | F-02; Topic 5 |
| P-20 | Independent samples and replication | departs | E-02; E-03; G-03; Topic 5 |
| P-21 | Effect sizes with uncertainties | departs | C-01; D-01; Topic 5 |
| P-22 | Analysis choices disclosed | departs | E-01; G-01; Topic 5 |
| P-23 | Scatter consistent with measurement | departs | G-02 (smooth Fig. 5); Topic 4 |
| P-24 | Film temperature under illumination known | departs | C-02; H-04; Topic 3 |
| P-25 | Persistence or reversibility tested | departs | H-01; Topic 7 |
| P-26 | Wavelength comparison at known absorbed power | departs | C-01; Topic 2 |
| P-27 | Dark 9 T curve and field orientation | departs | F-02; F-05; Topic 6 |
| P-28 | Oxygen content determined independently | departs | B-06; H-01; Topic 1 |

## Effect on verdicts

No verdict changed. Phase 5 re-examined the claims in the Topic lists against the methods as a whole and found nothing that moved a verdict set in Phase 3.
