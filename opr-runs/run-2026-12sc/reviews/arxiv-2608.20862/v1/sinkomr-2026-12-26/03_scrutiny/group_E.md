# Group E: Delay analysis and thermal-wave model

### E-01: Harmonics damp and travel differently

**Check.** Damping and phase both scale as √n in Eq. 8. Ref. [36] [C-004] concerns the related point that thermal waves transport no energy.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 8; C-004
- **Summary:** Standard thermal-wave result, visible in Eq. 8.

### E-02: Waveform distorts with distance

**Check.** Read from Fig. 6b: the ordering is monotonic with distance.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Discussion, p. 8, Fig. 6b
- **Summary:** Curves 1 to 5 change monotonically from near-square to near-triangular.

### E-03: Delay of a few percent of the period

**Check.** 0.25 ms / 5.56 ms = 4.5% (Fig. 6d plateau).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Discussion, p. 8, Fig. 6b,d
- **Summary:** About 0.25 ms of a 5.6 ms period.

### E-04: Heat propagation speed

**Check.** The dashed line rises about 0.32 ms over 100 µm, giving about 3.1 ms/mm and 310 µm/ms, in agreement. The ±4 is the line-fit error; the scatter grows strongly beyond 70 µm, one line is used, and the delay definition (two-exponential fit) is not given in full. Narrower statement: an apparent delay slope of about 0.31 m/s along that line.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Discussion, p. 9, Fig. 6d
- **Would settle it:** Slopes along several directions and the fit function.
- **Summary:** The slope matches the figure; it is an apparent delay slope along one line, with only a fit error.

### E-05: Delay equals fundamental phase delay

**Claim (verbatim).** "The speed at which the fundamental propagates, given by v = √2Dω with ω = 2πf1, is, to first approximation, the one that gives rise to the measured delay." (Discussion, p. 9)

**Internal evidence.** With D = 41.7 mm²/s and f1 = 180 Hz, λ = √(2D/ω) = 272 µm, so the fitted range r ≤ 100 µm has r/λ ≤ 0.37, the regime where the Annex says the response follows the drive. Damping of harmonic n is exp(-√n r/λ): 0.69 at n = 1, 0.33 at n = 9 at 100 µm, so higher harmonics are not negligible. Summing Eq. 8 to n = 599, the maximum at r = 100 µm follows switch-off by 0.006 ms; the fundamental alone would give r/v = 0.33 ms (Methods, Topic 4).

**Literature.** v = √(2Dω) is the phase speed of one sinusoidal component, as the paper itself words it (p. 9).

**Alternatives.** A line-shaped sensitive region gives ≤ 0.01 ms too. The paper obtains the delay from a two-timescale fit; such a fit with a free time offset, applied to the model waveform at 100 µm, gives 0.02 ms. The model's mid-level crossing does lag by 0.17 ms there, but the paper defines the delay by the maximum, and the mid-level lag grows roughly as r², not linearly. Boundary resistance or a lower D could produce the measured delay.

**Standard practice.** Fit the measured quantity with the model's prediction of that same quantity (P-13).

**Strongest reading.** v = √(2Dω) is the phase speed of the fundamental; it is not the speed of the square-wave response maximum.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 8; paper: Annex; paper: Fig. 6d
- **Would settle it:** Fit each pixel's first-harmonic phase against distance, or fit the full waveform with a forward model.
- **Summary:** Within 100 µm the paper's own model damps harmonics little and puts the maximum within 0.01 ms of switch-off, not 0.3 ms.

### E-06: Diffusivity value

**Claim (verbatim).** "a diffusivity of 41.7 ± 1.2 mm2/s is found" (Discussion, p. 9)

**Internal evidence.** Arithmetic reproduces: (0.307 m/s)²/(2 × 1131 s⁻¹) = 41.7 mm²/s. The premise is E-05. Forward calculation with Eq. 8 and this D gives 0.006 ms at 100 µm against about 0.31 ms measured. At that distance the model waveform has completed 77% of its swing 0.5 ms after switch-on (55% for a line-shaped region), where curves 4 and 5 of Fig. 6b, deep in the ground plane, have completed about 10%. A point source reaches about 0.29 ms at 100 µm for D ≈ 2 mm²/s, but its delay is not linear in r, so no replacement value is offered.

**Literature.** No independent LSAT diffusivity was obtained.

**Alternatives.** Geometry, film conduction and interfaces all enter the lag.

**Standard practice.** Independent check against κ and c (P-13).

**Strongest reading.** An apparent delay slope (E-04); no diffusivity follows from it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-05
- **Basis:** paper: Eq. 8; paper: Fig. 6b,d
- **Would settle it:** A forward fit of the waveforms with D as a parameter, or a first-harmonic phase analysis.
- **Summary:** The inversion compares a delay of the maximum with a phase delay; the quoted error omits this.

### E-07: Saturating delay inside the meander

**Check.** The red profile levels at about 0.26 ms beyond roughly 90 to 100 µm, between parallel arms (Fig. 6c,d).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Discussion, p. 8, Fig. 6d
- **Summary:** A plateau at constant distance to the straight arms follows from the geometry.

### E-08: Point-source temperature at the surface

**Check.** For power I0 entering an insulated half-space surface, heat crosses hemispheres of area 2πr², so ΔT = I0/(2πκr). Eq. 6 has 1/(4πκr), the infinite-medium result, a factor 2 low. "W ≫ d" describes a thin plate, not a semi-infinite body. Normalized waveforms in Fig. 7 are unaffected.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Annex, Eq. 6, p. 10
- **Would settle it:** Correct prefactor and geometry statement.
- **Summary:** The radial and phase dependence is right; the prefactor for a surface source is 1/(2πκr).

### E-09: Separating κ and D

**Check.** Holds within the model and needs the absorbed power. A sinusoidal drive with amplitude and phase would also separate them.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Annex, p. 11
- **Summary:** In Eq. 8 the amplitude scales with 1/κ and the shape with D, given known absorbed power.

## Group E summary

- Verdicts: 5 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-06
- Registry changes made in this phase: none
