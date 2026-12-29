# Phase 3: Group C, Vortex dynamics and oscillations

### C-01: Oscillation period corresponds to one flux quantum per double layer

**Claim (verbatim).** "The period 0.169 T matches the magnetic field that adds one flux quantum per double layer across the device width w = 5.43 µm, δB·2s·w = 1.03 Φ0" (p. 7; fig. S6)

**Internal evidence.** Recomputed: Φ0/(2sw) = 0.164 T, ratio 1.029. A digitisation of Fig. 3D over 9–12 T gives 0.169 T. The pulsed-field FFT has one dominant peak at 5.92 T⁻¹.

**Literature.** Ooi et al. report the same period rule in BSCCO [C-003].

**Alternatives.** A period of one quantum per junction is excluded by the absent peak near 3 T⁻¹.

**Standard practice.** Only one device width is shown, so the width scaling is not tested. (P-16)

**Strongest reading.** The period matches one flux quantum per two junctions within 3%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: fig. S6; C-003
- **Summary:** 0.169 T × 2 × 11.6 Å × 5.43 µm = 1.03 Φ0, and the period agrees with the Fig. 3D digitisation.

### C-02: Minima at integer flux

**Claim (verbatim).** "The lattice fits the width at integer flux (n·Φ₀, minima) and not at half-integer flux ((n+½)·Φ₀, maxima)" (Fig. 3 caption)

**Internal evidence.** Reviewer's digitisation of Fig. 3D (embedded raster, 200 dpi): on the drawn top axis (period about 0.170 T, w ≈ 5.24–5.25 µm with s = 11.6 Å) the fitted minima lie at n + 0.02, as the caption says. With w = 5.27 µm and s = 11.6 Å they would lie near n + 0.26 (probably a rounding of s: 11.55 Å reproduces the axis), and with the pulsed period 1/5.92 T near n + 0.35. The period fitted over different field windows ranges from 0.1675 to 0.171 T.

**Literature.** Ooi et al. find minima at integer multiples of the period in BSCCO [C-003], so the assignment is plausible from prior work.

**Alternatives.** The effective width differs from the SEM width by 3%, which at n ≈ 62 is about 1.8 flux quanta.

**Standard practice.** The phase can be tested only with an independent width to better than about 0.5%, or with data reaching low n. (P-16, P-10)

**Strongest reading.** The figure is consistent with integer-flux minima for the effective width chosen, and the caption calls that width effective. The period is established (C-01); the assignment rests on the literature, not on an independent test here.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3D and caption, fig. S6
- **Would settle it:** A width known independently to better than 0.5%, or oscillations followed to low flux, or two devices of different width.
- **Summary:** The width is a fitted effective value; at flux near 60 a 0.5% change moves the minima by about 0.3 quanta, so the data do not fix integer versus half-integer.

### C-03: Oscillation amplitude above three times room-temperature resistance

**Check.** Digitised: maximum swing within one period 2.77 Ω cm, 2.96 times the R/R300 unit. 'About three times' is shown; 'exceeds' is within the reading uncertainty of roughly ±0.1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Fig. 3D
- **Summary:** The largest peak-to-trough swing read from Fig. 3D is about 2.8 Ω cm, about 3 times ρ(300 K), marginal at this reading precision.

### C-04: Oscillations persist to 30 T

**Check.** Fig. S6B shows regular oscillations up to about 30 T with shrinking relative amplitude, as described.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: fig. S6B
- **Summary:** Fig. S6B shows periodic oscillations to about 30 T.

### C-05: Vortex velocities far below the Swihart velocity

**Check.** 39 µV per junction / (18 T × 11.6 Å) = 1.9 km/s; cs = cs/(2λab√ε) = 299 km/s for ε = 12. The dielectric constant is cited to ref. 35, whose arXiv version does not state it; ref. 31 gives 11.3 ± 0.5 [C-007], which leaves the result unchanged.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 5, Table S1; C-007
- **Summary:** 255 mV over 6500 junctions gives 1.9 km/s, and cs recomputes to 299 km/s.

### C-06: Linear viscous response

**Claim (verbatim).** "The response is therefore linear and viscous, and the high resistance reflects a low viscosity, not a high velocity." (p. 6)

**Internal evidence.** Fig. S3 shows curvature from critical current at low current and downward bending at high current.

**Literature.** Not applicable.

**Alternatives.** Edge pinning and self-heating shape the I–V curves.

**Standard practice.** A linear branch or a model of the pinning would be needed to call the response linear (P-13). (P-13)

**Strongest reading.** The dissipation is not of relativistic origin; the response is only approximately linear over a limited current range.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: fig. S3, p. 26
- **Would settle it:** I–V data showing a linear branch, or its absence modelled.
- **Summary:** Low velocity rules out relativistic effects, but the supplement says pinning prevents an extended linear flux-flow branch.

### C-07: Edge barrier causes the oscillating critical current

**Check.** Fig. S4 inset shows Jc oscillations; Koshelev 2002 derives them from boundary interaction [C-004].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: fig. S4; C-004
- **Summary:** Fig. S4 shows an oscillating Jc, and edge-barrier theory predicts it.

## Group C summary

- Verdicts: 5 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-05
- Registry changes made in this phase: none
