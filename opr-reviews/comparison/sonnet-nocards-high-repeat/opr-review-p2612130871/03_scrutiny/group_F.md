# Group F: Temperature dependence (Fig. 4)

### F-01: Monotonic decline, 24 percent and 16 percent retained

**Check.** Reading Fig. 4b: easy-plane peak-to-peak 8.9 at 10 K and about 2.1 at 300 K, ratio 0.24; hard-axis 5.8 and about 0.95, ratio 0.16 (07_verification.md). Fig. 4a's 10-K easy-plane pulse (+4.9 and -4.0, peak-to-peak 8.9) agrees with Fig. 4b. The decline is monotonic in the plotted points. No uncertainties. Caveat for the hard-axis curve: it is a single-field raw signal, which includes the field-even component that is about 1.8 for this orientation (Fig. 2d, D-06) and so may not be magnetic; for the easy-plane curve Eeven is about 0.2.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### F-02: Emission persists up to 300 K

**Check.** Fig. 4a shows a clear pulse at 300 K at -7 T in the easy-plane configuration, with peak-to-peak about 2.1 against Eeven of about 0.2 in that configuration (Fig. 2c), so it is magnetic-field-dependent at 10 K; at 300 K the field-odd character is not shown because no opposite-field trace is plotted, but the continuous evolution with temperature of an unchanged waveform with unchanged polarity makes the identification natural. The claim says "under an applied magnetic field" and is limited to that. The nature of the 300-K signal (octupole versus field-induced or ordinary-Nernst part) is a separate matter and nothing here says that the zero-field remanent signal survives to room temperature. For the hard-axis orientation the 300-K amplitude (about 0.95) is below the 10-K Eeven value and cannot be assigned.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### F-03: Smaller drop than the photo-Nernst quenching in heavy metals

**Check.** [32] (C-001) reports that the amplitudes for Pt, Pt0.8Ti0.2 and W "decrease abruptly from 10 K to 75 K ... resulting in an order-of-magnitude attenuation". The Mn3Ga easy-plane amplitude falls by a factor of 4.2 and the hard-axis one by a factor of 6.1 over 10-300 K (F-01), both less than ten. The comparison is correct as stated (different materials and thicknesses; no mechanism follows from it by itself).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### F-04: Explanation of the temperature dependence

**Claim (verbatim).** "Upon warming, the increased lattice heat capacity and electron–phonon scattering reduce the laser-induced temperature gradient in single-layer metallic films. The intrinsic Berry-curvature ANE in Mn3Ga is insensitive to carrier scattering, whereas in heavy metals the shortened carrier relaxation time at higher temperatures strongly suppresses the Lorentz-driven current." (p. 4)

**Internal evidence.** Asserted; no thermal model, no dc transport (σ, ANE coefficient) or heat-capacity data versus temperature for the film, so neither the gradient reduction nor the insensitivity of the ANE is tested. The THz amplitude depends on σ(T), the Nernst coefficient and ∇T(T) together.

**Literature.** The authors' own [32] (C-001) reports a two-temperature simulation in which the peak out-of-plane electronic gradient "exhibits a variation of merely 6% increase across the entire investigated temperature window", and concludes that the strong temperature dependence in Pt, W and Pt-Ti is carried by the carrier relaxation (mobility), not by the gradient. This does not settle Mn3Ga (different heat capacity and magnetic contributions) but runs against the first sentence as a general statement about "single-layer metallic films".

**Alternatives.** Temperature variation of the Berry curvature or of σ_xy^T of the film itself; the magnetic state changing with temperature (A-05, F-06).

**Standard practice.** Compare with the dc anomalous Nernst and resistivity of the same film; run a two-temperature calculation (P-26).

**Strongest reading.** The emission declines smoothly on warming; a mechanism for the decline is proposed without a test.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-03
- **Basis:** paper: p. 4, no model or data; C-001
- **Would settle it:** resistivity and dc Nernst of the film versus temperature, and a two-temperature gradient calculation.

### F-05: Kink near 190 K

**Check.** In Fig. 4b the easy-plane points decline at about 0.014 per K from 10 to about 150-200 K and at about 0.04 per K from about 200 to 300 K, so a change of slope near 190-200 K is visible; the hard-axis points follow a near-straight line. "Clear" is a visual judgement: no fit, no breakpoint estimate, no uncertainty, one film (P-10, P-19, P-21).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### F-06: The kink corresponds to magnetoelastic distortion and spin reorientation

**Claim (verbatim).** "The kink corresponds to the composition-dependent magnetoelastic distortion and spin reorientation in hexagonal Mn3Ga [27, 42, 43], which partially suppress the anomalous Nernst transport below 190 K and weaken the easy-plane signal variation at low temperatures." (p. 4)

**Internal evidence.** No temperature-dependent structural, magnetic or transport characterization of the film is shown. The statement also says that the transition "partially suppress[es] the anomalous Nernst transport below 190 K", which implies that at 10 K the film is in the modified state, in tension with the premise that the antichiral octupolar order is retained (A-05).

**Literature.** [27] (C-010) places the distortion at about 170 K and a change of Hall behaviour at about 100 K in polycrystalline Mn3Ga; [43] (C-002) places a structural transition at about 160 K for x = 0.2 and a distortion/metamagnetic temperature Td of about 260 K, with Td depending on composition and the film's x = 0.14 outside the range studied; [42] (C-019) was not opened beyond its record. No cited source reports a transition at 190 K.

**Alternatives.** A change in the thermal gradient or in σ(T) (F-04); a change of domain state; the background term of unknown origin (D-07).

**Standard practice.** XRD versus temperature, M(T) and transport on the film (P-25).

**Strongest reading.** Related materials show composition-dependent distortions and spin reorientations at 100-260 K; that the kink at about 190 K here is that effect is a possibility.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** A-05
- **Basis:** paper: p. 4, no characterization; C-002; C-010
- **Would settle it:** M(T) and low-temperature XRD of the film.

## Group F summary

- Verdicts: 4 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate. (F-01, F-02, F-03, F-05 Supported; F-04, F-06 Unsupported)
- Claims that other groups depend on: F-01, F-05
- Registry changes made in this phase: none
