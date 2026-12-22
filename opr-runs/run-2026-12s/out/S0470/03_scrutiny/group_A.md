# Group A: Setup and model

### A-01: Film and damping

**Check.** The thickness and growth method are sample descriptions. The damping value has no measurement on this film shown and no stated origin beyond the growth reference [26], which was not opened.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 1
- **Would settle it:** an FMR linewidth-versus-frequency fit for this film.
- **Summary:** No data for α = 8×10⁻⁵ on the measured film.

### A-02: Field along the NV axis, parallel to the antenna

**Claim (verbatim).** "An external magnetic field is applied along the NV axis and parallel to the stripline antenna, such that spin waves propagate perpendicular to the magnetization (DE geometry)." (pp. 1–2)

**Internal evidence.** The probe is stated to be (100)-oriented (p. 1). In such a tip the NV axis is at 54.7° to the tip-surface normal, so a field along it has an out-of-plane part of about cos 54.7° = 58 % unless the tip is mounted tilted, which is not stated. The in-plane part is 15.9 mT × 0.816 = 13.0 mT.

**Literature.** Simon et al. use the same probe type and field alignment on YIG, state an angle of about 54° to the sample normal, fit 49°, and include it in the dispersion [C-001].

**Alternatives.** A tilted tip mount would make the statement literally true; nothing says so.

**Standard practice.** State the field angle relative to the film and use it in the dispersion (P-16). Calculation (assumed A = 3.7 pJ/m, µ0Ms = 176 mT, L = 140 nm, γ/2π = 28 GHz/T): the DE wave number at 2.424 GHz is 2.74 rad/µm for 15.9 mT in plane and 3.28 rad/µm for 13.0 mT. Ms from 170 to 180 mT moves these by about ±0.3 rad/µm. The plotted solid contour (3.3 rad/µm) fits the projected field, or a lower Ms.

**Strongest reading.** The magnetization lies nearly in plane (within a few degrees) and parallel to the antenna, so the geometry is essentially DE.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 1, "(100)-oriented diamond scanning probe"; C-001
- **Would settle it:** the measured field angle and the in-plane field used in each calculation.
- **Summary:** DE magnetization holds; the applied field itself is likely 35° out of plane.

### A-03: Contrast from antenna–spin-wave interference

**Check.** This is the established NV imaging contrast [C-002], [C-001], and Fig. 1b shows fringes parallel to the antenna. Fig. 1d is dominated by oblique patterns, which the paper itself goes on to attribute to scattered waves.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1b; C-002
- **Summary:** Established mechanism, visible in the data.

### A-04: Amplitude and phase

**Check.** Fringes against a coherent reference encode relative phase [C-002]. An amplitude needs a calibrated, unsaturated response (contrast is nonlinear in microwave field, and can saturate [C-001]); no calibration or amplitude value is given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3; C-001
- **Would settle it:** a Rabi-frequency or power-series calibration of the maps.
- **Summary:** Relative phase yes; quantitative amplitude not shown.

### A-05: Printed susceptibility matrix

**Claim (verbatim).** "Evaluating Kalinikos and Slavin's formulation [S4] to first order in perturbation theory for the fundamental uniform thickness mode in an infinitely thin film yields the matrix equation" (Supplement p. 2)

**Internal evidence.** Derivation from Eq. S8 as printed, with θ = π/2: the diagonal terms are h + Lex k² + 1 − P and h + Lex k² + P sin²φ, where h = ωH/ωM and P = (1 − e^(−kL))/(kL). The resonance is (ω/ωM)² = product of the two. At k → 0, P → 1, and at φ = 0 this gives ω = ωH, not the Kittel value ω² = ωH(ωH + ωM) that must hold for any φ. P and 1 − P are interchanged: the correct terms are h + P and h + (1 − P) sin²φ (exchange aside). The two give the same resonance frequency only at φ = 90°; the diagonal elements, and so the computed ellipticity, are interchanged at every φ. Also, Lex = sqrt(2A/µ0M0²) is a length, so Lex k² has units of 1/m; it should be Lex² k².

**Literature.** Simon et al.'s susceptibility (with fL = 1 − (1 − e^(−kL))/(kL)) has the correct assignment [C-001].

**Alternatives.** A transcription error with correct code is likely: the Fig. 2b solid curve (lobe maximum 13.3 rad/µm at kx ≈ 19) and the Fig. 2d contour (about 12.6 at 19) match the correct form (13.0 at 19), not the printed one (10.7 at 15). These figures use assumed A and Ms. The Fig. 3b inset also shows a branch falling from the FMR, as the correct form does.

**Standard practice.** Released code would remove the doubt (P-2, P-18).

**Strongest reading.** The plotted curves appear to use the right dispersion; the printed equations do not give it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Supplement Eqs. S8, S13; C-001
- **Would settle it:** the simulation code.
- **Summary:** Eq. S8 interchanges P and 1−P, so its resonance is wrong away from φ = 90°, and it mis-states the exchange term.

## Group A summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-02, A-05
- Registry changes made in this phase: none
