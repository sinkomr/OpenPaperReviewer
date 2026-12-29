# Group A: Interferometric method

### A-01: Phase gradient mapped to fringe displacement

**Claim (verbatim).** "we map the local gradient of the phase of the superfluid's wavefunction onto displacement of the interference fringes and reconstruct the 2D velocity field." (Abstract)

**Internal evidence.** Eqs. 2–4 follow from the interference of ψ(r) with a sheared copy. Fig. 2a shows straight, uniform fringes for a stationary cloud (a null), Fig. 2b fringes bending with opposite sense for opposite flow. Two analytically known flows are recovered (B-01, C-02). The carrier q fixes the sign of φ (End Matter). vx and vy come from different pulse sequences (T = 80 µs and 500 µs) in separate runs, so the "2D field" is assembled from shot averages.

**Literature.** Displaced-copy Bragg interferometers are established; they have been used for coherence [C-002]. The paper cites them as such.

**Alternatives.** Fringe shifts from mean-field phases are cancelled by the choice of first pulse (A-04); static beam inhomogeneity is measured on stationary clouds and subtracted (p.4).

**Standard practice.** Missing: a description of phase unwrapping (P-12), of the Fourier window and averaging order (P-6), and a noise floor (P-2). With |rT| ≈ 2.2 µm, vx = 6.3 mm/s corresponds to φ = m vx|rT|/ħ = (6.3×10⁻³ m/s)(2.2×10⁻⁶ m)/(1.63×10⁻⁹ m²/s) ≈ 8.5 rad, beyond ±π, so unwrapping was needed.

**Strongest reading.** The claim as written, for shot-averaged fields.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 2–4, Figs. 2–4
- **Summary:** Derivation, a stationary null and two known flows show the mapping works for shot-averaged data.

### A-02: Quantitative full 2D reconstruction at micrometre scale

**Claim (verbatim).** "we directly measure the local superfluid-phase gradients and quantitatively reconstruct the full 2D velocity field with micrometer-scale resolution." (p.1)

**Internal evidence.** Fig. 4c: measured speed 0.62 mm/s at r = 2.5 µm against ħ/(mr) = 1.63×10⁻⁹/2.5×10⁻⁶ = 0.65 mm/s (5% low), no free parameter. Fig. 3b agrees with hydrodynamics to about 10% (B-02). Fig. 7: q = 2 and 4 average within 4%, q = 3 about 9% low (C-06).

**Literature.** Nothing contradicts it.

**Alternatives.** Agreement with a parameter-free 1/r law excludes a large scale error in rT for the vortex data.

**Standard practice.** No velocity uncertainty is quoted anywhere and single-shot performance is not shown; results are means of 11 to about 300 shots (P-2, P-11). The measured quantity is a finite difference over |rT| ≈ 2 µm; a numerical check for an ideal point vortex gives azimuthal means equal to qħ/(mr) to 0.1% for r ≥ 2.5 µm if the difference is assigned to the midpoint of the two copies, and up to 7% high at 2.5 µm (under 1% beyond 6 µm) if not; the paper does not say which. Neither lowers the speed (P-13).

**Strongest reading.** Quantitative at roughly the 5–10% level for averaged data.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3b, 4c, 7
- **Summary:** Known flows are recovered to about 5–10% with micrometre features; uncertainties and single-shot performance are not given.

### A-03: Resolution of the fringe analysis

**Check.** π/|q| = π/2.5 µm⁻¹ = 1.26 µm, as stated. The interferometer also differences over |rT| ≈ 2 µm; neither is measured with a test object, but Fig. 4c resolves the change of v between r = 2.5 and 5 µm, so "micrometer length scale" holds as an order of magnitude.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.3, Fig. 4c
- **Summary:** The nominal value recomputes and the data resolve structure of a few micrometres.

### A-04: Cancellation of mean-field phase

**Check.** Recomputed from Eqs. 8–9: Z0 = −(129 − (−4))/(129 + (−4) − 2(−57)) = −133/239 = −0.556; the amplitude ratio √((1−Z0)/(1+Z0)) = 1.87, matching η = 1.86 within rounding, and cos²(0.345π) = 0.219 gives Z = −0.56. The result holds where both copies have the same local density; differences over rT are neglected.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The mean-field algebra and pulse area recompute.

### A-05: Pulse-duration correction

**Check.** vx: Teff = 80 + tan(62.1°)·5/(0.69π) + tan(45°)·5/(π/2) = 80 + 4.4 + 3.2 = 87.5 µs (9%). vy: 500 + 4.4 + 25 + 35 = 564 µs (13%, as stated on p.11). With vT = 25 and 4.07 mm/s, |rT| = 2.19 and 2.30 µm, consistent with "≈ 2 µm".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Effective times and displacements recompute.

### A-06: vy protocol is faster than other dynamics

**Claim (verbatim).** In the registry (ref. [103]).

**Internal evidence.** From the paper's parameters, µ/ħ = (ħ/m) g̃ n lies between 1.63×10⁻⁹ × 0.075 × 34×10¹² = 4.2×10³ s⁻¹ and 1.63×10⁻⁹ × 0.090 × 50×10¹² = 7.3×10³ s⁻¹, so ħ/µ = 0.14–0.24 ms, shorter than T = 0.5 ms. The vertical period 2π/ωz is 0.59–0.83 ms, comparable with T. The vortex flow itself is slow: 2πr/v ≈ 2π(2 µm)/(0.8 mm/s) ≈ 16 ms.

**Literature.** Not needed.

**Alternatives.** The pulse changes the mean field from a↑↑ = 129 a0 to an effective value near −15 a0 (µ↑ = 129(0.22) − 57(0.78) a0 per unit density). Fast interaction-scale response of the core and of the vertical profile is therefore not excluded by timescale alone.

**Standard practice.** A vx/vy consistency check by symmetry, or a T scan, would test it (P-14). Fig. 4 shows vy and vx of matching pattern and the 1/r law.

**Strongest reading.** 0.5 ms is short compared with the evolution of the vortex flow field; it is not short compared with every timescale.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.2 parameters, ref. [103], supplement p.11
- **Would settle it:** vortex vy at two or more values of T, or vy compared with vx rotated by 90°.
- **Summary:** ħ/µ is 0.14–0.24 ms, below T = 0.5 ms, though the vortex flow evolves far more slowly.

## Group A summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02
- Registry changes made in this phase: none
