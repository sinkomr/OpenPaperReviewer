# Phase 3: Scrutiny, Group B: Wavelength dependence (300 nm film)

### B-01: The control is only in Fig

**Claim (verbatim).** "Control experiments with different ramping rates can eliminate the issue of inaccurate thermocouple temperature measurements (Fig. S5)." (p.6)

**Internal evidence.** The only evidence is Fig. S5, not supplied. Even as described, a ramp-rate test checks whether the thermometer lags the stage; it does not show whether the film is hotter than the stage under continuous illumination.

**Literature.** None needed.

**Alternatives.** Film temperature above the thermometer temperature because of absorbed laser power (a steady offset independent of ramp rate); thermal contact changes with power.

**Standard practice.** A dark control at a known elevated film temperature, or a second thermometer on the film or substrate, is the normal way to separate a bolometric offset from a photoresponse (P-24).

**Strongest reading.** Cannot be stated.

- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.6; Fig. S5 not supplied
- **Would settle it:** Fig. S5, and a measurement of film temperature under illumination.

### B-02: Fig

**Claim (verbatim).** "with increasing incident laser wavelength, the superconducting Tc first increases, reaches a maximum at λ=800 nm, and then decreases." (p.6, Fig. 2d)

**Internal evidence.** Fig. 2d: Tc onset is about 87.1 K in the dark and about 86.7, 86.7, 86.85, 86.85, 86.95, 86.8 K at 400 to 900 nm (read from the plot). Tc zero spans about 84.8 to 85.2 K against 85.3 K in the dark. The maximum at 800 nm is a 0.1-0.2 K difference from neighbours, plotted without error bars, from one run, at an unstated 'constant power'. Photon flux and absorbed power per wavelength are not controlled or given.

**Literature.** No outside source is needed for the reading of the figure.

**Alternatives.** Noise and cooldown-to-cooldown variation of the thermometry (the same film's dark Tc onset varies by 0.5-1 K between Figs. 1g, 2d and 2g); wavelength-dependent absorption (so different absorbed power at fixed incident power); different photon flux at fixed power.

**Standard practice.** A wavelength trend should be shown at equal absorbed power or photon flux, with repeat runs and error bars (P-3, P-20, P-21).

**Strongest reading.** All six visible wavelengths lower Tc by a few tenths of a kelvin relative to the dark run, and the plotted points are ordered as described; a wavelength dependence larger than run-to-run variation is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d
- **Would settle it:** Repeat series at equal absorbed power with error bars, in several cooldowns.

### B-03: Rn is lowest in the dark and Tc highest

**Check.** Fig. 2c shows Rn between 0.608 and 0.6145 ohm (about 1% span); Fig. 2d's Tc points move opposite to it in the plotted wavelengths. The statement as an observation holds; its size is tiny and the Rn scale (0.6 ohm) differs from other figures for the same film (see C-01).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-04: Visible photons (1

**Claim (verbatim).** "A shorter laser wavelength corresponds to higher photon energy, which more effectively breaks Cooper pairs, thereby expectedly suppressing the superconducting Tc." (p.6)

**Internal evidence.** No measurement separates a photon-energy effect from an absorbed-power effect. Photon energies of 1.4 to 3.1 eV (400-900 nm) exceed any cuprate gap scale by two orders of magnitude, so each absorbed photon thermalizes through a cascade; the steady-state effect is then expected to depend mainly on absorbed power, with at most a weak photon-energy dependence.

**Literature.** Not tested against any source in this run.

**Alternatives.** Wavelength-dependent absorption and reflectance of YBCO and of the cryostat window; wavelength-dependent power at the sample; simple bolometric heating at equal incident power.

**Standard practice.** To claim a photon-energy effect, hold absorbed power (or photon flux) fixed across wavelengths (P-8).

**Strongest reading.** At an unstated fixed incident power, all visible wavelengths suppress Tc slightly; whether photon energy matters is untested.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-02
- **Basis:** paper: p.6, Fig. 2d
- **Would settle it:** Wavelength series at equal absorbed power with film temperature monitored.

### B-05: The 900 nm point sits 0

**Claim (verbatim).** "However, an anomalous behavior emerges at λ = 900 nm" (p.6, Fig. 2d)

**Internal evidence.** In Fig. 2d the 900 nm onset is about 0.15 K below the 800 nm point and the Rn at 900 nm is slightly higher (Fig. 2c). A single data point that departs from an assumed monotonic trend by about 0.15 K is called anomalous without an uncertainty.

**Literature.** None.

**Alternatives.** Noise; the assumed monotonic trend (B-04) is itself unsupported.

**Standard practice.** An 'anomaly' needs an uncertainty showing the deviation exceeds scatter (P-21).

**Strongest reading.** The last point of the series is slightly below the previous one.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-02
- **Basis:** paper: Fig. 2d
- **Would settle it:** Repeat measurement at 800-900 nm with error bars.

### B-06: A vacancy formation energy is not an optical excitation level, and the

**Claim (verbatim).** "A preliminary conjecture for this anomaly is that the photon energy of the 900 nm laser (1.38 eV) likely matches the energy level of oxygen vacancy defects in YBCO films7, triggering the selective excitation of defect-associated carriers." (p.10)

**Internal evidence.** Photon energy at 900 nm: 1239.84 eV nm / 900 nm = 1.378 eV, matching the 1.38 eV stated. The comparison is with a formation energy range (1.35-1.91 eV) from ref. 7 as the paper describes it; the paper offers no absorption or photoluminescence evidence for a defect level at 1.38 eV.

**Literature.** Ref. 7 [C-006] was reached at metadata level only, so what it reports is unverified. Federici et al. [C-001] link photoinduced conductivity to luminescence of oxygen-vacancy centres, which is the kind of evidence (spectral) that would be needed; it is not provided here.

**Alternatives.** Noise; interband or free-carrier absorption changes with wavelength.

**Standard practice.** A defect-resonance claim requires a spectral feature (action spectrum, photoluminescence) across several wavelengths (P-26).

**Strongest reading.** The authors suggest a possible resonance; no evidence for it is shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-05, E-10
- **Basis:** paper: p.10; C-006 (metadata only)
- **Would settle it:** Fine wavelength scan around 850-950 nm at equal absorbed power, with error bars.

## Group B summary

- Verdicts: 1 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
