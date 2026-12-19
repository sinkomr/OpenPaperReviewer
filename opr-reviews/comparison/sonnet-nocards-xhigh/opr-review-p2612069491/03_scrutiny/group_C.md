# Group C: Wavelength dependence (300 nm film)

Passages and figures re-read before judging: p. 6, p. 10, Fig. 2b-d (rendered at 220-400 dpi). Plotted values below are readings of the figure; the figure carries no error bars. Photon energies are recomputed as E (eV) = 1239.84 / wavelength (nm): 400 nm, 3.10 eV; 500 nm, 2.48 eV; 532 nm, 2.33 eV; 600 nm, 2.07 eV; 700 nm, 1.77 eV; 800 nm, 1.55 eV; 900 nm, 1.378 eV.

### C-01: Tc rises with wavelength to a maximum at 800 nm, then falls

**Claim (verbatim).** "with increasing incident laser wavelength, the superconducting Tc first increases, reaches a maximum at λ=800 nm, and then decreases." (p. 6)

**Internal evidence.** Fig. 2d (onset / 0.5Rn / zero, in K): dark point 87.07 / 86.16 / 85.28; 400 nm 86.68 / 85.74 / 84.85; 500 nm 86.67 / 85.76 / 84.90; 600 nm 86.83 / 85.90 / 84.97; 700 nm 86.85 / 85.98 / 85.10; 800 nm 86.97 / 86.04 / 85.17; 900 nm 86.82 / 85.93 / 85.08. All three definitions are lowest at 400-500 nm, highest at 800 nm and 0.09-0.15 K lower at 900 nm. The illuminated range is 0.30-0.32 K, and the largest change from the dark point is 0.40 K. The power is "constant" but not given. The paper then fixes 532 nm "where a largely suppressed Tc is observed"; 532 nm is not in this series, and the suppression is at most 0.4 K, against 3-15 K in the power series.

**Scale of the effect.** The dark values of this film differ between runs by as much as the effect: Tc(onset) is 86.57 K (Fig. 1g), 86.1 K (Fig. 2g) and about 87.07 K (Fig. 2d), a spread of 0.97 K; Tc(zero) 81.34, about 84.2 and about 85.3 K, about 4 K. No uncertainty or repeat is given.

**Literature.** None cited.

**Alternatives.** Differences in absorbed power or photon flux between wavelengths; a temperature offset (C-03); drift. **Standard practice.** Fixed absorbed power or photon flux, with repeats (P-3, P-20, P-21, P-26).

**Strongest reading.** In one series on one film, Tc fell by about 0.4 K at 400-500 nm, recovered by about 0.3 K at 800 nm and was 0.1-0.15 K lower at 900 nm. Whether this is a trend outside the run-to-run spread is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, 2d, p. 6
- **Would settle it:** the series repeated on two cool-downs at a stated, constant absorbed power, with error bars.

### C-02: Ramp-rate controls "eliminate" the thermocouple-accuracy problem

**Claim (verbatim).** "Control experiments with different ramping rates can eliminate the issue of inaccurate thermocouple temperature measurements (Fig. S5)." (p. 6)

**Internal evidence.** The evidence is in Fig. S5 (title: control experiments at 532 nm and 172.9 mW cm-2), which was not supplied. From the sentence and the title, the control compares R-T curves taken at different temperature-ramp rates.

**Reasoning.** A change of the ramp rate tests the lag between the sensor and the sample, an error that depends on the rate. The error that matters for this paper is a steady offset between the sensor and the film caused by the absorbed light, set by the absorbed power and the thermal link to the sensor, which does not depend on the ramp rate. Curves that agree at different rates are expected whether or not such an offset exists, so this control cannot show it absent. A control that could: a second sensor on the film, a reference superconductor (or the film's own known resistance-temperature relation) measured alongside under the same illumination, or illuminated and dark measurements compared at a fixed sensor temperature with the light applied after thermalization.

**Literature.** The El Hage et al. protocol (C-020) lets the sample thermalize in the dark after illumination before measuring, because of the same concern.

**Alternatives.** Steady light-induced temperature offset (see H-04).

**Standard practice.** P-6, P-8, P-24: show a measurement whose result differs between a thermal and a non-thermal origin.

**Strongest reading.** Thermal lag is probably excluded if Fig. S5 shows rate independence. A steady offset is not excluded by that.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6; Fig. S5 described by its title only; C-020
- **Would settle it:** a measurement of the film's actual temperature under illumination, or a reference superconductor of known Tc mounted alongside.

### C-03: Tc and Rn vary in opposite directions with wavelength

**Check.** Fig. 2c (Rn at 90 K, in ohm): dark 0.6085; 400 nm 0.6145; 500 nm 0.6144; 600 nm 0.6126; 700 nm 0.6108; 800 nm 0.6101; 900 nm 0.6116. Rn is highest where Tc is lowest (400-500 nm), lowest at 800 nm where Tc is highest, and slightly higher again at 900 nm where Tc is slightly lower: the ranking of the seven points by Rn is close to the reverse of their ranking by Tc. The change is small, 0.006 ohm (1 %). For scale: near 90 K the curve of Fig. 2b rises by roughly 0.02 ohm per kelvin (0.57 ohm at 88 K to 0.61 ohm at 90 K), so 0.006 ohm is equivalent to a temperature offset of about 0.3 K, the same size as the 0.4 K change of Tc(onset) at 400 nm. This is the relation a small temperature offset would produce; the observation as stated is correct. What it means is judged in H-05.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-04: Shorter wavelengths "more effectively" break Cooper pairs

**Claim (verbatim).** "A shorter laser wavelength corresponds to higher photon energy, which more effectively breaks Cooper pairs, thereby expectedly suppressing the superconducting Tc." (p. 6)

**Internal evidence.** Fig. 2d is read as agreement (lowest Tc at 400-500 nm). No calculation of the expected size is given.

**Reasoning.** Every photon used (1.38-3.10 eV) exceeds the superconducting gap energy by a large factor, so each absorbed photon breaks pairs; for photon energy well above the gap, the number of excitations generated is expected to follow the absorbed energy, not the photon energy, so at the same absorbed power the shorter wavelength has no obvious extra effect (this is my judgement, not a sourced result). At the same incident power the photon flux is higher at long wavelength (flux is proportional to wavelength), and the absorbed fraction depends on the film's reflectivity at each wavelength, which is not given. The expectation stated in the sentence is therefore not derived, and the observed 0.3 K trend could come from the absorbed power.

**Alternatives.** Wavelength-dependent absorption and reflectivity; temperature offset (C-03).

**Strongest reading.** Tc is slightly lower at the shortest wavelengths in this series; the stated mechanism is not tested.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6, no calculation or absorbed-power data
- **Would settle it:** the series at equal absorbed power, with measured reflectivity at each wavelength.

### C-05: An "anomalous behavior" at 900 nm

**Check.** In Fig. 2d the 900 nm point lies 0.15 K (onset), 0.11 K (0.5Rn) and 0.09 K (zero) below the 800 nm point; it is a single point per definition, with no uncertainty. It is called anomalous relative to a trend (monotonic increase of Tc with wavelength) that is itself only 0.3 K in size (C-01). The 900 nm point is established as lower than the 800 nm point in all three definitions; that it deviates from a trend by more than the run-to-run variation is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium

### C-06: The 900 nm anomaly is a match to an oxygen-vacancy energy level

**Claim (verbatim).** "A preliminary conjecture for this anomaly is that the photon energy of the 900 nm laser (1.38 eV) likely matches the energy level of oxygen vacancy defects in YBCO films, triggering the selective excitation of defect-associated carriers." (p. 10)

**Internal evidence.** The photon energy is correct (1.378 eV, recomputed). The "energy level of oxygen vacancy defects" is taken from ref. 7 (A-04), which, as far as the abstract shows, concerns calculated formation energies (C-002), not an optical level of a defect state. The range 1.35-1.91 eV quoted in the introduction corresponds to 918-649 nm, so 800 nm (1.55 eV), 700 nm (1.77 eV) and 650 nm are inside it as much as 900 nm, yet only 900 nm is called anomalous and 800 nm is the maximum. The sentence in the same paragraph that ties the 900 nm feature to "phonon-resonant effects" is a different explanation: the resonant phonon excitations of refs 12, 13 use mid-infrared pulses (C-006), not 1.38 eV photons.

**Alternatives.** The 0.1-0.15 K deviation is within the unquantified run-to-run variation (C-01, C-05); absorption or reflectivity changes at 900 nm.

**Standard practice.** A defect-level assignment needs a measured absorption or photoluminescence band at the proposed energy (P-13).

**Strongest reading.** The 900 nm photon energy equals about 1.38 eV; no evidence ties it to a defect level, and the paper offers two incompatible explanations for the point.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 10, two explanations for one point; C-002; C-006
- **Would settle it:** an absorption or photoluminescence spectrum of these films showing (or not) a band near 1.38 eV, with the run-to-run spread of the 900 nm point.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03 (H-05), C-01 (C-04, C-05)
- Registry changes made in this phase: none (the sentence "Laser illumination induces a noticeable separation..." is dealt with in C-01 and mapped in the coverage table)
