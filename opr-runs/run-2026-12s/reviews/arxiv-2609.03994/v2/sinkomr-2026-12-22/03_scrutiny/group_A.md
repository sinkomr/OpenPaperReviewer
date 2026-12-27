# Group A: Method and coverage

### A-01: New approach for broadband mK ESR

**Claim (verbatim).** "a new experimental approach that enables the observation of electron spin resonance (ESR) across a broad range of frequencies and fields at very low temperatures" (Abstract)

**Internal evidence.** Table T1 lists 19 modes from 1.50 to 13.40 GHz from three resonators; spectra and fitted data reach about 43 mK (Figs. 1-3). g recomputed from T1 (g = 71.448 nu[GHz]/B[mT]) lies between 3.15 and 3.31 at 300 mK, a smooth trend.

**Literature.** The earlier conference-style article [C-001] showed planar-resonator ESR of YbRh2Si2 at 1.6 K and above and stated that the antiferromagnetic, quantum-critical and Fermi-liquid regions had not been addressed. Broadband coplanar ESR down to 50 mK exists for other materials [C-016].

**Alternatives.** Signals from something other than the sample: the lines move with frequency and temperature as in earlier ESR of this compound, and change at the known phase boundary.

**Standard practice.** An empty-resonator or reference-sample sweep (P-6) is not shown; it is optional for establishing that the approach detects ESR, given the agreement with earlier g values.

**Strongest reading.** As written: the data show ESR detected over 1.5-13.4 GHz, up to about 0.3 T, down to about 43 mK.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table T1; Figs. 1-3; C-001
- **Summary:** Spectra and Table T1 show ESR at 19 frequencies down to about 43 mK.

### A-02: Coverage of three regimes

**Claim (verbatim).** "cover a large part of the phase diagram from the paramagnetic Fermi-liquid phase to the phase with antiferromagnetic order and including the quantum-critical regime" (Abstract)

**Internal evidence.** Fig. 1(a) places the resonance points inside the AF region (1.5 and 2.07 GHz), across the fan above 60 mT (2.65 GHz, 59-66 mT) and in the Fermi-liquid region up to 0.3 T.

**Literature.** Phase boundaries are those of earlier transport work [C-010], abstract only.

**Alternatives.** Sample temperature higher than the thermometer reading would move points out of the AF region; the change of line shape near the known boundary argues against a large offset.

**Standard practice.** Temperature uncertainty of about 3 mK is stated (SM).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(a); Fig. 2(b)
- **Summary:** Resonance points lie in the AF, quantum-critical and Fermi-liquid regions.

### A-03: Sample temperature control

**Check.** Fig. S2 shows Q against VNA power for the first three modes of one resonator; Table T1 powers sit at or below the roll-over, within about 3 dB for 1.5 GHz. Other modes are not shown, and the stated 3 mK uncertainty covers readout scatter; this is a limit, not a fault in the claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Power sweeps and a stated 3 mK uncertainty support the temperature assignment for the modes shown.

### A-04: Earlier ESR did not reach the regime

**Check.** Consistent with the statement in [C-001] that conventional spectrometers on this compound stopped at 500 mK and used 9.4 and 34 GHz (about 200 and 700 mT), and with the high-field study [C-017] (abstract).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Matches the earlier account of the accessible range.

### A-05: Lorentzian fits give resonance field and linewidth

**Claim (verbatim).** "We fitted the background-corrected ESR spectra with Lorentzian line shapes which are asymmetric because microwave dispersion effects occur due to the skin effect." (SM, fitting)

**Internal evidence.** Fig. S5 shows fits at 1.5 and 2.65 GHz and states that they deviate near the phase boundaries. No line-shape formula, asymmetry value, fit window, background function or linewidth definition is given; the background is modelled 'phenomenologically' with details in a dissertation. In Fig. 2(a) (vector paths) the 1.5 GHz dip minimum is 37.0 mT from 59 to 90 mK, while the fitted field in Fig. 2(b) falls from 35.6 to about 33.2 mT between 90 and 59 mK.

**Literature.** For lines whose width is of order the resonance field both circular components of the drive field enter the line shape [C-006]. At 1.5 GHz in the AF phase the width (about 12 mT) is a third of the field (about 33 mT). The paper does not say whether this term was included.

**Alternatives.** The fitted shift can come from the change of width and asymmetry, from the sloping background, or from the step at T_N, rather than from a shift of the resonance.

**Standard practice.** A repeatable description and a test of the AF-phase results against other line shapes and backgrounds (P-8, P-10) would be needed. Raw spectra are shown for one frequency (P-9).

The SM itself notes that the fits deviate near the phase boundaries, and the headline statement about the AF phase rests on the raw broadening, so this calls for a description and a caveat.

**Strongest reading.** Lorentzian fits give usable g and linewidth where the line is narrow and well separated from the boundary (the paramagnetic data); the broad AF-phase values depend on unstated choices.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM Fig. S5 caption; Fig. 2(a,b); C-006
- **Would settle it:** Publish the line-shape formula and background, and refit the AF-phase spectra with both circular components and two or more background models.
- **Summary:** Adequate for narrow paramagnetic lines; AF-phase values depend on an unstated line-shape and background model.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-05
- Registry changes made in this phase: none
