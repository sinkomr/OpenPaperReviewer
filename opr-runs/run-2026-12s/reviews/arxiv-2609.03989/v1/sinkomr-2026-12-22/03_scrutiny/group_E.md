# Group E: Noise value and alternatives

### E-01: 36 n deg per root Hz

**Claim (verbatim).** "angular amplitude noise spectral density of overall order 36 n◦ /√Hz from global external vibrations (ranging from 10 to 66 n◦ /√Hz ...) estimated at ∼2.5 kHz" (Abstract)

**Internal evidence.** 36 = 1.8e-6 deg / sqrt(2500 Hz), and 66 follows from 3.3. The lower value 10 follows from 0.5, which is the MD5 total including the phonon part; the paper's own external estimates there are 0-0.4 microdegrees (0-8 n deg). The missing 1/2 (D-01) raises all values by sqrt(2). The 1/f shape is assumed (D-03), and the value at one frequency depends on it.

**Literature.** [C-001] for the formula.

**Alternatives.** Part of the rate may be other noise; then the value is an upper bound.

**Standard practice.** No uncertainty on the headline value; no independent vibration measurement (P-2, P-15).

**Strongest reading.** If the whole excess rate is 1/f angular noise, its amplitude near a few kHz is of order tens of n deg per root Hz (about 50 for the global fit).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 11-12, App. K; C-001
- **Would settle it:** A frequency-resolved dynamical-decoupling spectrum, checked against an independent vibration or tilt measurement.
- **Summary:** Order of magnitude only: low by sqrt(2), and the range mixes total and external values.

### E-02: Field noise would fall with Br

**Check.** With g_perp = 0 the frequency depends on the field component along c. Noise along the static field gives sensitivity proportional to cos(theta); noise transverse to it gives sin(theta), which rises toward 1. So the stated reason is incomplete. The conclusion that field noise cannot give the rise still holds: above 1 kG sin(theta) lies between about 0.8 and 1, which cannot give a rate proportional to Br.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III D (iii); Eq. 3
- **Would settle it:** Write the sensitivity to all three noise components.
- **Summary:** Only the longitudinal component falls with Br; the transverse one saturates.

### E-03: Field-noise bound from ref. 30

**Check.** Ross et al. report that T2 was obtained after accounting for magnetic field noise [C-003], using magnitude detection that removes common phase noise. A T2 with field noise removed cannot bound that noise. The same paper says the phase noise appears for 2 tau of about 1 ms or more, so at 100 us it is still unlikely to matter.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003
- **Would settle it:** Use the echo phase scatter or a standard sample measured on this spectrometer.
- **Summary:** The borrowed T2 had field-noise effects removed, so it gives no bound.

### E-04: Phase noise excluded by magnitude detection

**Check.** Magnitude detection removes phase noise when the magnitude is taken shot by shot [C-002]. The paper does not say whether it does this or averages first, and shows no comparison.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III D (ii); C-002
- **Would settle it:** State the averaging order and show the two decays.
- **Summary:** The required shot-by-shot protocol and the comparison are not reported.

### E-05: Unmodelled bath improbable

**Check.** No estimate of the concentration or species that would be needed is given. The pump and tightness tests show an added mechanical term but cannot exclude a bath contribution to the baseline, which also differs between series. Perpendicular CW spectra limit paramagnetic species with visible lines.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III D (v)
- **Would settle it:** Give the concentration needed and compare with the CW detection limit.
- **Summary:** Plausible but argued without numbers.

## Group E summary

- Verdicts: 0 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: see registry
- Registry changes made in this phase: none
