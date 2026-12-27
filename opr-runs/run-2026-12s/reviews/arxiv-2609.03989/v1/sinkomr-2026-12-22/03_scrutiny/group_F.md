# Group F: Sensing and generality

### F-01: Angular probe with tens of n deg per root Hz

**Claim (verbatim).** "the same ions resolve angular noise at the few-tens-of-n◦ /√Hz level above the kHz band." (Sec. V)

**Internal evidence.** The number is the noise inferred to be present (E-01), not a measured detection limit. No known angular modulation was applied, no calibration against another sensor, and the sensitivity was not separated from other dephasing terms. Only one frequency band set by T2 is sampled.

**Literature.** Ref. 40 gives a rare-earth vibration benchmark [C-007], in displacement units.

**Alternatives.** The excess rate could contain non-angular noise, which a sensor would misread as tilt.

**Standard practice.** A sensor claim needs response to a calibrated input and a noise floor (P-7, P-15).

**Strongest reading.** The echo decay responds to mechanical disturbance with a sensitivity set by d nu/d theta; this is a proposed sensing principle with an estimated scale.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, V
- **Would settle it:** Apply a calibrated sample rotation or vibration and show the recovered amplitude.
- **Summary:** Sensing principle is plausible; resolution is inferred, not demonstrated.

### F-02: Floor near 5 n deg per root Hz

**Check.** No derivation is given. Raising T2 from about 150 us to the 0.77 ms floor of Table I implies jitter near 0.4 microdegrees, which is about 8 n deg per root Hz at 2.5 kHz and 16 at the 650 Hz that 1/(2 x 0.77 ms) gives, before the sqrt(2) of D-01. Resolving jitter below the floor is not the same as equalling it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, p.10; Table I
- **Would settle it:** Show the calculation.
- **Summary:** The figure is not derived and simple estimates give larger values.

### F-03: Angular noise can always be made dominant

**Check.** The sensitivity grows as Br sin(theta) at fixed frequency and is unbounded only as Br goes to infinity. With a finite magnet, a given small jitter need not exceed the other terms (T1 and Tb spectral diffusion stay constant), and the linewidth also grows (stated in Sec. IV).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 3, 6; Sec. IV
- **Would settle it:** State the smallest jitter that dominates at a given maximum field.
- **Summary:** True only with unlimited field.

### F-04: 0.06 nm below lab floors

**Check.** 2 mm times 1.8 microdegrees (3.1e-8 rad) is 0.063 nm, correct arithmetic. No source or measurement for lab or cryostat vibration floors in this band is given.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, p.9-10
- **Would settle it:** Cite or measure the floor in the kHz band.
- **Summary:** The comparison has no reference value.

### F-05: Applies to any anisotropic spin

**Check.** Any orientation-dependent transition frequency converts orientation noise to frequency noise; this follows from Eq. (6) and its analogue. Whether it matters in a given experiment depends on the noise level.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from g anisotropy.

### F-06: Clock transition protects

**Check.** Both derivatives carry sqrt(nu^2 - Delta^2)/nu, which vanishes at nu = Delta for c-axis components.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from Eq. (6) and the Hamiltonian.

## Group F summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: see registry
- Registry changes made in this phase: none
