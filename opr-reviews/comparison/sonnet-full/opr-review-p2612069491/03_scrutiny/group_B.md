# Group B: Illumination setup and wavelength dependence (300 nm film)

Passages and figures were re-read before this group was judged. Checklist items (P-n) are in `01_checklist_and_references.md`. Claim ids look like C-01; citation ids (C-001 and so on) have three digits.

### B-01: Spot size and laser calibration

**Claim (verbatim).** "with a laser spot size of 5.9 mm in radius and laser intensity calibrated in Fig. S2" (p. 3)

**Internal evidence.** Fig. S2 was not supplied. The text gives no laser source, power meter, stability or reflectance, and does not say whether the quoted power density is incident or absorbed, or how it compares with the sample size. A spot of radius 5.9 mm has area pi x 0.59^2 = 1.09 cm2, so 833 mW/cm2 corresponds to about 0.9 W in the beam, of which the sample intercepts a fraction set by its unstated size.

**Literature.** No literature needed.

**Alternatives.** Power set by attenuators may not scale linearly, and reflectance differs between 15 nm and 300 nm films and between wavelengths.

**Standard practice.** Optical studies in a cryostat state the window transmission, film reflectance and absorbed power (P-4, C-UNCERTAINTY 3).

**Strongest reading.** Not evaluable without Fig. S2.

- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S2 not supplied
- **Would settle it:** Fig. S2, with the power-meter calibration, the linearity check and the absorbed-power estimate for each film.

### B-02: Curves separate under light

**Check.** Fig. 2b shows the dark and illuminated R(T) curves displaced from one another, with a lateral spread of roughly 0.5 K near the middle of the transition. The statement is an observation and holds; its size is small (see B-04).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-03: Ramp-rate control

**Claim (verbatim).** "Control experiments with different ramping rates can eliminate the issue of inaccurate thermocouple temperature measurements (Fig. S5)." (p. 6)

**Internal evidence.** Fig. S5 was not supplied. As worded, the control varies the sweep rate. Independence of Tc from sweep rate excludes lag between thermometer and film, but a constant temperature difference produced by absorbed light is not removed by slowing the sweep.

**Literature.** C-006 (abstract) compares thermal and optical stimulation of a YBCO film and finds an identical response at 0.6 Tc, which shows that continuous illumination can act as a temperature change; this does not test the present sample.

**Alternatives.** Steady laser heating of the film relative to the thermometer; thermal lag; thermometer placement.

**Standard practice.** A direct test puts a second sensor on the film or uses the film's own R(T) in the normal state to calibrate its temperature under light (P-27, ad hoc).

**Strongest reading.** Not evaluable. Even if S5 shows rate independence, it would address lag only.

- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S5 not supplied; paper: p. 6
- **Would settle it:** Fig. S5, plus a measurement of film temperature under light (calibrated film resistance in the normal state against a second sensor).

### B-04: Tc versus wavelength

**Claim (verbatim).** "with increasing incident laser wavelength, the superconducting Tc first increases, reaches a maximum at" (p. 6, Fig. 2d)

**Internal evidence.** The text continues: '... 800 nm, and then decreases.' Read from Fig. 2d: Tc onset is about 87.1 K in the dark, 86.7 K (400 and 500 nm), 86.85 K (600 and 700 nm), 86.95 K (800 nm), 86.8 K (900 nm). The whole illuminated range is under 0.3 K. Tc zero and Tc0.5Rn have the same pattern. The dark point is plotted at 'wavelength 0'. No uncertainty is given, and the baselines of different figures differ by about 1 K (A-08). The 'constant power' is not stated, so power density or photon flux may differ by wavelength.

**Literature.** No literature offered.

**Alternatives.** Run-to-run baseline drift, wavelength-dependent reflectance and absorption (different absorbed power for the same incident power), small thermometer offsets.

**Standard practice.** A weak trend needs error bars from repeats and a stated, equal absorbed power or photon flux (P-3, P-19, P-4).

**Strongest reading.** Under equal nominal power, visible light lowers Tc by a few tenths of a kelvin compared with dark, with differences between wavelengths of 0.1-0.25 K.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d
- **Would settle it:** Repeated wavelength scans in randomised order at equal absorbed power, with error bars.

### B-05: Tc opposite to Rn

**Check.** Fig. 2c (Rn highest at 400-500 nm, lowest at 800 nm) and Fig. 2d (Tc onset lowest there, highest at 800 nm) are opposite as stated. Note that Rn is read at 90 K, about 3 K above the onset, where the transition tail (Fig. 2b) is still rising, so a lower Tc automatically raises R(90 K); the anticorrelation is therefore weak evidence of anything beyond the Tc shift itself. The Rn change is about 1 percent.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-06: Pair breaking by photon energy

**Claim (verbatim).** "A shorter laser wavelength corresponds to higher photon energy, which more effectively breaks Cooper pairs, thereby expectedly suppressing the superconducting Tc." (p. 6; p. 10)

**Internal evidence.** The trend is at most 0.25 K among illuminated points (B-04) and the dark point is the highest, so the data show 'light lowers Tc a little'. Nothing isolates photon energy: absorbed power (reflectance and absorption depend on wavelength) and photon number change together.

**Literature.** C-007 (abstract) describes optical response of 15-50 nm YBCO films as a two-temperature, partly bolometric one, so pair breaking by a photon is not the only first-order channel; its use here is as a general alternative, not a test of this sample.

**Alternatives.** Wavelength-dependent absorbed power and bolometric heating.

**Standard practice.** Equal absorbed power or equal photon flux per wavelength, with repeats (P-4, P-19).

**Strongest reading.** Illumination lowers Tc slightly; the dependence on photon energy is not resolved.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d
- **Would settle it:** A scan at equal absorbed power with error bars, plus the film temperature under light.

### B-07: Anomaly at 900 nm

**Check.** The full sentence continues '... λ = 900 nm, with possible reason discussed later.' In Fig. 2d the 900 nm point lies about 0.15 K below 800 nm, within the scatter of the series (B-04), and the paper's own description of the trend (maximum at 800 nm, then decrease) already contains the 900 nm point. No anomaly is distinguishable. Would settle it: repeats at 800-1000 nm with error bars.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium

### B-08: 1.38 eV matches vacancy level

**Check.** The 1.38 eV conversion is correct (1239.84 / 900 = 1.378 eV). The paper itself labels the statement a 'preliminary conjecture'. The cited work (C-001, abstract only) is about the location and structural effects of oxygen vacancies, not about an optical excitation level, and the anomaly it is to explain is not resolved (B-07). Would settle it: optical or photoconductivity spectra of the films.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium

## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: B-01, B-05
- Registry changes made in this phase: none
