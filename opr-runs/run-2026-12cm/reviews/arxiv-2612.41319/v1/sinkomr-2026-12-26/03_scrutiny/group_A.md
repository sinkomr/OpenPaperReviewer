# Group A: Instrument and method

### A-01: the method

**Claim (verbatim).** "Here we introduce an experimental method to probe the mutation of complex fluids via transmission imaging through a transparent, conical interface on a torsional rheometer in both bright-field and birefringence imaging modes, while measuring the (homogeneous) total principal stress response simultaneously." (Abstract, p.1)

**Internal evidence.** Fig. 2 shows the built optical train; Fig. 3a has bright-field frames through the cone and Fig. 5c-d has birefringence frames with N1 and shear stress. Camera-rheometer synchronisation and timing uncertainty are not described.

**Literature.** Shear-induced polarized light imaging with a full sample view in cone-and-plate geometry already exists on rotational rheometers [C-008]; the claim is of a method, not of priority.

**Alternatives.** Not applicable to the existence of the method. Its quantitative performance is judged under E-01 to E-04.

**Standard practice.** A resolution target, an extinction-ratio figure and a retardance standard would be expected (P-2, P-3); their absence does not affect that the method was run.

**Strongest reading.** The instrument records images through a transparent cone while the rheometer logs forces. That is the claim.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3a, 5
- **Summary:** Images and rheometer data through a transparent cone are shown.

### A-02: priority

**Claim (verbatim).** "To our knowledge, the present work is the first report of full-field polarized-light imaging in transmission through a transparent cone during cone-and-plate shear on an SMT rheometer." (Introduction, p.4)

**Internal evidence.** Asserted.

**Literature.** Full-field polarized imaging in cone-and-plate geometry is reported for SIPLI [C-008, abstract] and by ref. 60 [C-010] (title only; unverified). Neither record shows transmission through a transparent cone on a separated motor-transducer instrument. A web search found no earlier instance, which is not proof.

**Alternatives.** Not applicable.

**Standard practice.** A short comparison table against ref. 60 and earlier cone-and-plate imaging would support it.

**Strongest reading.** The authors know of no earlier instance.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p.4; C-008
- **Would settle it:** A comparison with ref. 60 and SIPLI stating what differs.
- **Summary:** Priority cannot be established or refuted from what was opened.

### A-03: refraction angle

**Claim (verbatim).** "However, by reversing that assumption and using a transparent cone, which is a standard optical component, an axicon, we can show that the induced angular shift from the conical element shrinks from 2θ to approximately n2/n1 θ" (Results, p.6)

**Internal evidence.** The printed fraction is n2/n1 (p.6 as rendered; n1 glass, n2 fluid). For a ray along the axis meeting the conical face at small angle θ, Snell gives n1·θ = n2·θt, so the deviation is θt − θ = (n1/n2 − 1)θ. With n1 = 1.46 and n2 = 1.50 its size is 0.027θ per pass; the printed expression gives 1.03θ. The next sentence ("scales in proportion to the difference in index") agrees with the correct form, not the printed one. In reflection the face is crossed twice, which also needs stating.

**Literature.** None needed: textbook refraction.

**Alternatives.** A slip of notation, (n2/n1 − 1)θ, which has nearly the same size, is the simplest reading.

**Standard practice.** A two-line derivation with the double pass.

**Strongest reading.** The transparent cone deviates rays far less than a reflective one. That conclusion stands, and is stronger with the corrected formula.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.6
- **Would settle it:** Correct the formula to (n1/n2 − 1)θ per pass.
- **Summary:** Snell’s law gives a deviation of (n1/n2 − 1)θ per pass, not (n2/n1)θ.

### A-04: aberrations

**Claim (verbatim).** "Using these optical design methods, the aberrations from the presence of the cone in the optical system are minimal – indeed, nearly unobservable." (Results, p.6)

**Internal evidence.** Fig. 2g gives simulated spot diagrams at two radii; the spot at 11 mm spreads well beyond the drawn circle, unlike the one at 2.95 mm. No image of a target with and without the cone is shown. Fig. 3a(iv-vi) shows rings and a streak that are fixed in time; their origin is not stated.

**Literature.** None cited.

**Alternatives.** Simulated performance can differ from the built system through cone tip rounding, alignment and fluid index.

**Standard practice.** A measured point-spread or resolution target at several radii (P-2).

**Strongest reading.** The design model predicts aberrations small enough for millimetre-scale patterns and 20 µm particles near the centre.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g-h, Fig. 3a
- **Would settle it:** Resolution-target images through cone plus fluid at several radii.
- **Summary:** Only ray-trace simulations are shown; no measured resolution or distortion.

### A-05: precision in arbitrary histories

**Claim (verbatim).** "This non-trivial optomechanical instrument design allows for precision multi-modal measurement of both the mechanical response (in two separate directions) and the optical response of complex fluids at high strain rates and amplitudes – in arbitrarily complex flow histories." (Results, p.6)

**Internal evidence.** Two flow histories are shown: steady shear and exponential shear. No optical quantity carries an uncertainty, no retardance standard or Newtonian null is shown, and the inversion from intensity to birefringence is absent (E-02).

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Noise floor, extinction ratio, a known retarder and repeat runs (P-2, P-3, P-9).

**Strongest reading.** Forces and qualitative optical patterns can be recorded together in the histories tried.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 5, 6
- **Would settle it:** A retardance calibration with a known waveplate and a Newtonian null under load.
- **Summary:** Operation is shown for two histories; optical precision is not characterised.

### A-06: no fitting parameters

**Claim (verbatim).** "This modality enables the direct construction of calibration curves between the polarization response and force response of materials across scales, under extreme strain rates with no fitting parameters." (Introduction, p.1)

**Internal evidence.** The intensity model (Eq. 30) contains a parasitic amplitude |a| and phase χ, instrument constants that are never reported, and the inversion from intensity to birefringence is not given. Eq. 13 uses N2/N1 = −2/7 taken from theory. Neither is stated to be fitted to the stress data, but a reader cannot check that the curves are built without any adjustable value.

**Literature.** Not needed.

**Alternatives.** |a| and χ might be measured rather than fitted, and N2/N1 is an assumption rather than a fit; the claim may well be true.

**Standard practice.** State each calibration constant, how it was measured and its uncertainty (P-2, P-11).

**Strongest reading.** No parameter is stated to be fitted to the stress data. That the optical conversion needs none is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 13, Eq. 30, p.10
- **Would settle it:** Report |a|, χ, E0, λ, h, how each was obtained, and the inversion.
- **Summary:** The optical conversion and its constants are not given, so freedom from fitting parameters cannot be checked.

## Group A summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other claims depend on: A-01
- Registry changes made in this phase: none
