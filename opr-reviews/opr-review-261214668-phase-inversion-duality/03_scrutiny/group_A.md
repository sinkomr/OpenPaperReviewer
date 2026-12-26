# Group A: Sample and measurement

Re-read: SM I (pp. 10-11, Figs. S1-S3), End Matter experimental details (p. 8, Fig. EM1), p. 1-2 text on reflectivity and h, Fig. 1(a)-(b).

### A-01: Film growth, thickness and phase

**Claim (verbatim).** "Epitaxial thin films of VO2 were deposited on sapphire (0001) single crystal substrates ... The thickness of the as-deposited films is about 40 nm. XRD analysis was used to confirm the phase." (SM I)

**Internal evidence.** Growth conditions are given in full (P-32). Fig. S1 is a symmetric 2theta scan showing one film peak indexed monoclinic VO2 (020) at ~39.9 deg plus Al2O3 (0006); Fig. S2 a rocking curve with FWHM ~0.08 deg; Fig. S3 AFM rms ~4 nm. How the ~40 nm thickness was determined is not stated (P-33), and the ~100 nm film of SM IV has no separate growth or thickness description.

**Literature.** No source cited; routine.

**Alternatives.** A single symmetric reflection cannot by itself exclude other VO2 polymorphs or vanadium oxides with a reflection near 40 deg, nor show in-plane registry (epitaxy); no phi scan or pole figure is shown (P-37). The sharp, large resistance transition near 340 K in Fig. 1(a) is, however, characteristic of VO2.

**Standard practice.** Thickness by XRR, Laue fringes or a profilometer step on the measured film; in-plane scan for an epitaxy claim (P-33, P-37). Oxygen stoichiometry not measured (P-34; optional given the transition).

**Strongest reading.** An out-of-plane-oriented, smooth VO2 film with a sharp MIT; "epitaxial" and "about 40 nm" are not demonstrated.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SM I, Figs. S1-S3
- **Would settle it:** an X-ray reflectivity thickness and an in-plane phi scan on the measured film.

### A-02: Measurement chain

**Check.** Fig. 1(a) shows smooth four-probe resistance over roughly three decades with no visible noise, consistent with the lock-in arrangement of Fig. EM1. Excitation amplitude, lock-in time constants and contact geometry are not stated (P-27, P-30, P-58); these do not undercut the cleanliness claim itself.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-03: Reflectivity as metallic phase fraction

**Claim (verbatim).** "As the sample reflectivity (suitably scaled) directly measures the metallic phase fraction p" (Fig. 1 caption)

**Internal evidence.** The paper converts 521 nm reflectivity to p by a linear scaling between the values at the two ends of the hysteresis loop, "where p is presumed to be 0 and 1" (p. 2). No calibration of linearity, no spot size, and no statement of where the optical spot sits relative to the van der Pauw contacts are given (P-22, P-31, Q-1). Every sigma~(p) curve, Eq. 2 and the thresholds depend on this scale.

**Literature.** Rozen et al. [18] use an optical signal (transmittance) as a measure of VO2 surface coverage, but through an effective-medium model, and report an offset between optical and electrical switching temperatures [C-012]. The other cited works ([17], [54]-[56]) were not opened.

**Alternatives.** (i) For a ~40 nm film on sapphire with domains possibly smaller than the wavelength, reflectance is set by an effective dielectric function and thin-film interference, which need not be linear in area fraction. (ii) The optical spot may sample a region whose local transition temperature differs from the current-carrying film between contacts. Nothing in the paper tests either.

**Standard practice.** A check of linearity (e.g. against imaging of the same area, or an optical effective-medium calculation for the film stack) and a stated spot geometry. These are needed, not optional, because the duality test compares p with 1 - p.

**Strongest reading.** Reflectivity is a monotonic proxy for metallic fraction averaged over the optical spot; its linearity and its correspondence to the transport region are assumed.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 2, Fig. 1 caption; C-012
- **Would settle it:** an independent measurement of metallic area fraction (optical microscopy or near-field imaging of the contacted region) plotted against the scaled reflectivity across the loop.

### A-04: Contrast h

**Check.** h ~ 4.7e-4 is consistent with the ratio of the end-point resistances in Fig. 1(a) (roughly 2e4 to 10 Ohm on the log axis). The assumption that h is temperature-independent over 330-374 K is stated as a simplification; its consequences are taken up under D-01.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-05: dc regime

**Check.** At ~9 Hz excitation and sweeps of at most 15 K/min, the measurement frequency is far below any intrinsic transport relaxation, so the dc statement holds. It does not address lock-in filtering lag, which is a separate issue (B-03).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03 (all sigma~(p) curves), A-04 (D-01)
- Registry changes made in this phase: none
