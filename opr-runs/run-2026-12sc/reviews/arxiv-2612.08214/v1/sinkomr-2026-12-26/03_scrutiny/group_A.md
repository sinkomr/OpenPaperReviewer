### A-01: Device geometry

**Check.** Fig. 1a shows the U-shaped nanowire on the waveguide, fed by taper and grating; the stated 100 nm width matches inset ii within reading error. That the wire absorbs guided light is the standard operating principle of this geometry [C-008]. Whether the counted photons took that path is A-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1a; C-008
- **Summary:** Geometry shown by SEM; absorption of guided light follows from it.

### A-02: Counted photons arrive through the waveguide

**Claim (verbatim).** "For the optical measurements, light was launched into the waveguide through the grating coupler and taper."

**Internal evidence.** p. 3 states that a 0.82 NA objective focused the laser on the grating coupler and that a half-wave plate matched the polarization to it. The Fig. 1a scale bar puts the grating about 110 µm from the nanowire, so a focused spot on the grating does not illuminate the wire directly. No figure shows count rate against spot position or polarization.

**Literature.** A reference port on the same chip is the usual way to tie counts to guided power [C-008].

**Alternatives.** Light scattered at the grating could reach the wire outside the guide. Estimate (derivation): a wire of area 0.1 µm × 20 µm = 2 µm² at 110 µm from a point scattering isotropically into a half space subtends at most 2/(2π·110²) ≈ 3×10⁻⁵ of the scattered light; with tens of percent absorbed this is about 10⁻⁵ or less, at most a few percent of the measured 2.4×10⁻⁴. The estimate does not cover light trapped in the substrate or cladding.

**Standard practice.** Spot-position and polarization dependence, or a device with the waveguide interrupted before the wire (P-4). These are controls the paper could add.

**Strongest reading.** The light was sent into the waveguide through the grating. The geometry makes direct scatter a small route; the guided share was not measured.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 3; paper: Fig. 1a
- **Summary:** Grating launch 110 µm from the wire; no spot or polarization control.

### A-03: Simulated 34 dB attenuation

**Check.** The simulation is in supplementary Sec. II and Fig. S1, which were not supplied. For scale, 34 dB over two 10 µm arms is stronger per unit length than 0.71 dB/µm measured by simulation at 775 nm on a wider waveguide [C-008], which is plausible but not a check.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2
- **Would settle it:** Supplementary Sec. II and Fig. S1.
- **Summary:** Simulation is only in the missing supplement.

### A-04: Grating phase matching at 13.5°

**Check.** Derivation: n_eff − sin θ = λ/Λ. With Λ = 388 nm, the 585 nm, 3.7° design implies n_eff = 1.508 + 0.065 = 1.572; at 532 nm, sin 13.5° = 0.233 gives n_eff = 1.371 + 0.233 = 1.605, a consistent normal dispersion.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 2; paper: Fig. 1a
- **Summary:** Consistent with the grating equation and the measured period.

### A-05: Emitter band

**Check.** The abstract of the cited work states that more than 85% of its CVD-grown few-layer hBN emitters have zero-phonon lines at (580 ± 10) nm [C-011]. The paper's wording "quantum emitters engineered in few-layer hBN" should be read as those of that study.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-011
- **Summary:** Matches the cited abstract.

## Group A summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
