# Phase 3: Group D, Nanoparticle transducer and SiNx

### D-01: Non-percolating coating

**Claim (verbatim).** "The non-percolating nature of the nanoparticle coating was verified by scanning electron microscopy (SEM) and electrical resistivity measurements." (Sec. 3.2; Sec. 4.2)

**Check.** Fig. 3d shows a dense island film with partly merged grains; the resistivity result is only in Sec. S2, which was not supplied, and no value is in the main text.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d
- **Would settle it:** The sheet resistance value and higher-magnification SEM.
- **Summary:** Resistivity evidence is not available.

### D-02: Sample-dominated transport

**Claim (verbatim).** "we introduce an ultrathin, non-percolating gold nanoparticle transducer layer that ensures sample-dominated in-plane heat transport, preserving a single-material analysis for transparent samples" (Abstract; Sec. 4.2; Sec. 5; highlights)

**Check.** Suppressed lateral conduction is plausible for disconnected islands. But the islands still store heat: the membrane diffusivity from a 1D fit is k·d/(C_s d_s + C_Au d_Au). With nominal d_Au = 5 nm, C_Au = 2.48 MJ m⁻³ K⁻¹ (the paper's value) and SiNx ρ = 3000 kg m⁻³, c = 800 J kg⁻¹ K⁻¹ [C-002] over 50 nm: C_Au d/C_s d = 0.0124/0.120 = 0.10. So D measured is about 9 % below the bare-membrane D (10 % correction upward). The highlight "Thermally negligible" holds for conduction at most, not storage. No bare or differently coated control, and no independent D, is shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 4.2, Sec. 3.3; C-002
- **Would settle it:** Measure two or three nominal gold thicknesses and extrapolate D to zero, or correct with the deposited areal heat capacity.
- **Summary:** Lateral conduction is suppressed, but the islands add about 10 % heat capacity that the single-material analysis ignores.

### D-03: Plasmonic enhancement

**Claim (verbatim).** "the probe wavelength of 532 nm lies close to the localized surface plasmon resonance of the gold nanoparticles, which enhances both the optical absorption and the thermoreflectance response" (Sec. 4.2)

**Check.** No absorption spectrum or signal comparison is in the main text; Sec. S2 is missing. The pump is at 405 nm, so absorption of the pump is not set by the probe wavelength.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.2
- **Would settle it:** Extinction spectrum of the coating and signal with and without it.
- **Summary:** No data for it in the material available.

### D-04: SiNx value matches literature

**Claim (verbatim).** "We obtained a thermal diffusivity of 𝐷product = 0.71 mm2 s−1 , which is similar to previously reported values for comparable membranes." (Sec. 4.2)

**Check.** [C-002] gives k = 2.5 W m⁻¹ K⁻¹ and c = 0.8 J g⁻¹ K⁻¹ for its 50 nm low-stress membrane, with density 3 g/cm³: D ≈ 1.04 mm²/s. The paper value is 32 % lower; adding the 10 % storage correction of D-02 gives 0.78, still 25 % lower. Stoichiometry and deposition can differ between suppliers.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 4.2; C-002
- **Would settle it:** Quote the literature D and the difference.
- **Summary:** Same order, but about 30 % below the cited membrane.

### D-05: Optical penetration irrelevant

**Claim (verbatim).** "For a thermally thin sample, however, the temperature is uniform across the thickness, so that the optical penetration depth becomes irrelevant." (Sec. 4.2)

**Check.** 50 nm against μ ≥ 15 µm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 4.2
- **Summary:** Holds for d much smaller than μ.

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
