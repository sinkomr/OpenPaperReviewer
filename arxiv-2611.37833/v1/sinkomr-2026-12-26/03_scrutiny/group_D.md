# Group D

### D-01: similar trends of C and OD

**Check.** Figs. 3 and 4 both rise steeply between T/Tc ≈ 1 and 0.7 and level off below 0.64; the 0.40 point of OD_eff/N is lower (7.2 ± 0.9 against 9.6 ± 1.2) while C there is highest. The statement is about the two curves; what causes them is E-01 and E-02.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The two plots have the same overall shape.

### D-02: thermal OD near zero

**Check.** OD_eff/N is 0.05 to 1.3×10⁻⁸ for T/Tc ≥ 1.04, against up to 9.8×10⁻⁸ when cold. The subtraction of a 1 µK background forces the hot end toward zero, so only the change relative to that sample is informative.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** True of the background-subtracted quantity.

### D-03: OD rise attributed to bosonic scattering

**Claim (verbatim).** "the increasing thermal de Broglie wavelength leads to greater spatial overlap of the atomic wavefunctions, giving rise to enhanced bosonic scattering" (§III, p. 4)

**Internal evidence.** OD_eff is the loss of power inside a disc of radius 1.17×10⁻² k0, just outside the ring at 1.11×10⁻². Estimate from the paper’s values: n0 ≈ 7.2×10² µm⁻³ and radius ≈ 4.8 µm (Fig. S4) give a column density (4/3)n0R ≈ 4.6×10³ µm⁻²; with σ = (3λ²/2π)/(1 + 4Δ²/Γ²) ≈ 2.9×10⁻⁵ µm² [C-008 for Γ] the absorption OD is about 0.13 and the dispersive phase shift about 3.4 rad. Such an object refracts light by up to about 3.4/(k0 R) ≈ 0.045 rad, four times the disc radius.

**Literature.** Ref. [14], cited for Eq. 5, states that lensing deviates light out of the mode and affects transmission through a finite aperture, and models it by paraxial propagation [C-002] (there, the difference made by the density-profile shape was minor beside the effect of Fermi statistics on transmission). The present paper does not model it.

Loss from the forward beam can also carry statistics: light scattered to large angles, including its Bose-stimulated part, is missing from the disc [C-001] [C-002]. So OD_eff is in principle sensitive to stimulation, but the paper does not separate that loss from refraction.

**Alternatives.** Refraction by the denser, smaller cold cloud; changing overlap of cloud and probe lobe; atom-number change. None is excluded. Each raises OD_eff/N on cooling.

**Standard practice.** Paraxial propagation through the measured density, and a detuning or aperture scan (P-14).

**Strongest reading.** OD_eff/N rises on cooling; how much is absorption, refraction or stimulated scattering is not determined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 5, Figs. 4 and S4; C-002; C-008
- **Would settle it:** Simulate refraction for each density profile, or show OD_eff/N scaling with detuning as scattering (Δ⁻²) and not as refraction.
- **Summary:** Lensing by a cloud with a phase shift of a few radians is not excluded.

## Group D summary

- Verdicts: 2 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
