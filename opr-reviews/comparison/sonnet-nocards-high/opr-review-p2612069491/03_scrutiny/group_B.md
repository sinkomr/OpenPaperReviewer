# Phase 3: Group B: Wavelength dependence (300 nm film)

### B-01: Tc versus wavelength

**Claim (verbatim).** "with increasing incident laser wavelength, the superconducting Tc first increases, reaches a maximum at … 800 nm, and then decreases." (p. 6; Fig. 2b, 2d)

**Internal evidence.** Fig. 2d gives Tc-onset of about 87.07 K (dark), 86.7 K (400 nm), 86.7 K (500 nm), 86.8 K (600 nm), 86.85 K (700 nm), 86.95 K (800 nm), 86.8 K (900 nm); the whole illuminated spread is about 0.26 K, and Tc-zero spreads about 0.3 K. The power for this series is not stated ('constant power'). No error bars, repeats or uncertainties. The dark Tc-onset differs by about 1 K between Fig. 1g, Fig. 2d and Fig. 2g (A-07), several times the effect being described. All six wavelengths lie below the dark value, so illumination suppresses Tc slightly at every wavelength.

**Literature.** None cited for this observation.

**Alternatives.** Run-to-run drift, thermometer drift between sweeps, and wavelength-dependent differences in reflectance and absorbed power (which change heating at fixed incident power) could produce a few-tenths-of-kelvin pattern. The paper's ramp-rate control (Fig. S5) is not available and tests thermal lag, not these.

**Standard practice.** Effects of a few tenths of a kelvin are normally accompanied by repeat sweeps and an uncertainty, and the incident and absorbed power are stated (P-3, P-21, P-24). (Checklist items: P-3, P-21, P-26, P-23.)

**Strongest reading.** At an unstated power, each illuminated sweep has a Tc about 0.1 to 0.4 K below the dark sweep, with the highest illuminated value at 800 nm; whether the 0.1-0.3 K ordering among wavelengths exceeds run-to-run variation is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d; Fig. 1g, 2g
- **Would settle it:** Repeat sweeps at each wavelength at a stated, equal absorbed power with an uncertainty on Tc.

### B-02: Tc and Rn anticorrelated across wavelengths

**Check.** Fig. 2c: Rn(90 K) is 0.6085 ohm dark, 0.6145 (400 nm), 0.6144 (500), 0.6125 (600), 0.6107 (700), 0.6101 (800), 0.6116 (900), a 1.0 percent total change. Fig. 2d Tc is highest dark and at 800 nm and lowest at 400-500 nm. The two panels are anticorrelated as stated. The magnitude of the Rn change is about 1 percent. (Rn here, 0.61 ohm, is also smaller than Rn in Fig. 2f and Fig. 1g by a factor of about 2.3; see Methods topic 4.)

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-03: shorter wavelength breaks Cooper pairs more effectively

**Claim (verbatim).** "A shorter laser wavelength corresponds to higher photon energy, which more effectively breaks Cooper pairs, thereby expectedly suppressing the superconducting Tc." (p. 6)

**Internal evidence.** Fig. 2d does show Tc lowest at 400-500 nm, but the differences are 0.3 K, and the dark Tc is above all illuminated values. The statement is offered as an expectation, with no calculation.

**Literature.** No source is cited. The standard picture (an absorbed photon produces a cascade of quasiparticles) gives a number of excited quasiparticles proportional to the absorbed energy, not to the photon energy per se. At fixed incident power, the quasiparticle generation and the heating therefore depend on absorbed power; the photon energy mainly changes the reflectance and absorption depth. This is the reviewer's recollection and was not checked against a source in this run.

**Alternatives.** Wavelength-dependent absorption and reflectance of YBCO and of the substrate at equal incident power, producing different absorbed power and heating; none is measured.

**Standard practice.** A claim that higher photon energy is more pair-breaking at fixed power needs the absorbed (not incident) power and photon flux to be stated. (Checklist items: P-8, P-24.)

**Strongest reading.** Tc is slightly lower under 400-500 nm light than under 800 nm light at an unstated incident power; why is not shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 6, Fig. 2d
- **Would settle it:** Absorbed power at each wavelength (from reflectance measurements) and Tc versus absorbed power.

### B-04: 900 nm photon energy matches a vacancy level

**Claim (verbatim).** "the photon energy of the 900 nm laser (1.38 eV) likely matches the energy level of oxygen vacancy defects in YBCO films7, triggering the selective excitation of defect-associated carriers." (p. 10)

**Internal evidence.** Photon energy at 900 nm is 1239.84/900 = 1.378 eV, correctly quoted. The paper's range of vacancy formation energies is 1.35-1.91 eV (p. 2), equal to 918-649 nm, so the 700 nm and 800 nm lines (1.77 and 1.55 eV) also lie inside it, and nothing singles out 900 nm. The anomaly itself is a Tc drop of about 0.15 K from 800 to 900 nm (Fig. 2d), within the dark-baseline variation.

**Literature.** Ref 7 (Hartman, abstract read) reports DFT and STEM evidence that isolated oxygen vacancies are equally favorable in chain and apical sites at optimal doping; its abstract does not mention optical excitation or a 1.38 eV level (C-002). The formation energies quoted (1.35-1.91 eV) could not be confirmed (full text not reached).

**Alternatives.** A formation energy is the energy cost of creating a vacancy, not an electronic level for photoexcitation. The 0.15 K change at 900 nm may be noise or an absorbed-power effect.

**Standard practice.** An assignment of an optical resonance to a defect would be supported by a spectral scan with many wavelengths around 900 nm and an independent measurement of defects. (Checklist items: P-8, P-17.)

**Strongest reading.** The photon energy value is correct; that it matches a defect level, and that this explains a 0.15 K change, is not shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2, Fig. 2d; C-002
- **Would settle it:** A dense wavelength scan around 900 nm at equal absorbed power with uncertainties, and an independent defect probe.

### B-05: 532 nm chosen where Tc is largely suppressed

**Check.** The six wavelengths measured are 400, 500, 600, 700, 800 and 900 nm (Fig. 2b legend); 532 nm is not among them. Fig. 2d shows at most a 0.4 K suppression at any wavelength, while the 532 nm power series later suppresses Tc-onset by up to about 15 K, so 'largely suppressed' does not describe the wavelength data. The choice of 532 nm is not supported by the figure cited.

- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 2b legend, Fig. 2d
- **Would settle it:** State which wavelengths were measured and add 532 nm to the wavelength series.

## Group B summary

- Verdicts: 1 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
