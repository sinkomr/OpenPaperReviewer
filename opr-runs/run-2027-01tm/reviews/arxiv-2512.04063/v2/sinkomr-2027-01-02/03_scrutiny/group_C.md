# Group C: Dimensionality

### C-01: Tilt scaling

**Claim (verbatim).** "The position of the maximum and minimum of the visible SdHO remains unaffected, while the positions vary with regard to the total field." (p. 3, Fig. 4a)

**Internal evidence.** Traced minima are at 48.4-48.7 T (0-15°), 47.7 T (18°, broad) and 48.2 T at the end of the 24° data; the 30° trace does not reach the minimum. An isotropic 3D pocket would put the minimum at 48.6 cos θ: 46.2 T at 18° and 44.4 T at 24°. Maxima range from 40.8 to 44.1 T.

**Literature.** None needed.

**Alternatives.** See C-02.

**Standard practice.** Positions with error bars (P-2).

**Strongest reading.** The minimum follows B cos θ within about 1 T up to 18-24°; that excludes an isotropic 3D pocket.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Would settle it:** Extrema positions with uncertainties against angle.
- **Summary:** Minima scale with B cos θ to 18°; maxima scatter and 30° gives no test.

### C-02: Two-dimensional nature

**Claim (verbatim).** "A detailed analysis confirms the 2D nature of these quantum oscillations" (Abstract)

**Internal evidence.** Only the tilt data test dimensionality (C-03 shows the density argument is wrong; D-06 that the mass does not test it). For an ellipsoidal pocket elongated along c the minimum moves as 48.6 T / sqrt(1 + ε tan²θ), with ε = m_ab/m_c. For ε = 0.25 (Fermi wave vector twice as long along c) it is 48.0 T at 18° and 47.5 T at 24°: within what Fig. 4a resolves. For ε = 0 it stays at 48.6 T.

**Literature.** MnBi2Te4 is a layered crystal, so anisotropy of a bulk pocket is expected (recollection, not checked).

**Alternatives.** Quasi-2D or elongated bulk pocket; not addressed.

**Standard practice.** Larger tilt range (P-10).

**Strongest reading.** The pocket is not isotropic: 2D, or a 3D pocket with an elongation of roughly 2 or more.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Would settle it:** Tilt to at least 60° (pulsed field permitting) or a thickness series.
- **Summary:** Isotropic 3D is disfavoured; an anisotropic 3D pocket is not excluded.

### C-03: 3D density from the frequency

**Claim (verbatim).** "a magnetic frequency fB = 167 T corresponds to a bulk carrier density of nSdHO 3D = 1/2π^2 (2e/h × fB)^3/2 = 8 × 10^17 cm^−3" (p. 3)

**Internal evidence.** Onsager: kF² = 2 e f/ħ = 2 × 1.602e-19 C × 167 T / 1.055e-34 J s = 5.07e17 m^-2. For a spin-degenerate sphere n = kF³/(3π²) = (7.12e8 m^-1)³/29.6 = 1.22e25 m^-3 = 1.2e19 cm^-3. Using h in place of ħ with the 1/(3π²) prefactor, (2e f/h)^(3/2)/(3π²) = 7.8e17 cm^-3, which matches the printed 8e17. The printed expression itself (prefactor 1/2π², with h) gives 1.2e18, so formula and number also disagree with each other.

**Literature.** Textbook relation.

**Alternatives.** A single spin-split (non-degenerate) pocket halves the value to 6e18 cm^-3; still far above 8e17.

**Standard practice.** Dimensionally and numerically check derived densities (P-6).

**Strongest reading.** A spherical bulk pocket at 167 T would hold about 1e19 cm^-3.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3, the formula and fB
- **Would settle it:** Recompute with ħ.
- **Summary:** The Onsager relation gives 1.2e19 cm^-3, about 15 times more.

### C-04: Density argument against a bulk pocket

**Claim (verbatim).** "which is two orders of magnitude smaller than the total carrier density extracted from the Hall effect" (p. 3)

**Internal evidence.** 6.7e19 / 1.22e19 = 5.5 for a spin-degenerate pocket and 11 for a single spin-split one. In a multiband metal one pocket holding a tenth to a fifth of the carriers is ordinary; the paper's own model has three bulk bands.

**Literature.** None needed.

**Alternatives.** A minority bulk pocket.

**Standard practice.** P-3.

**Strongest reading.** The pocket holds at most a minority of the Hall density.

**Defence pass.** The density argument is offered as "also compatible" support, and the p. 5 summary does not list it. It is still the only stated evidence against a bulk pocket besides tilt, which excludes only an isotropic one.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-03
- **Basis:** paper: p. 3 and Fig. 2b
- **Would settle it:** A bulk model with each pocket frequency compared with 167 T.
- **Summary:** The ratio is about 5 to 11, so this does not argue against a bulk pocket.

## Group C summary

- Verdicts: 0 Supported, 2 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Registry changes made in this phase: none
