# Group E: Temperature dependence

### E-01: Amplitude falls without polarity change; echo constant

**Check.** Fig. 4a (-7 T, easy plane): the main pulse shrinks monotonically from 10 to 300 K with the same polarity, and the feature near 3 ps changes little. As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-02: 24% and 16% retained at 300 K

**Claim (verbatim).** "In both orientations, the peak-to-peak amplitude declines monotonically, retaining about 24% and 16% of its 10 K value at 300 K with the kagome plane parallel and perpendicular to the x-axis field, respectively (Fig. 4b)." (p4L; Fig. 4b)

**Internal evidence.** Read from Fig. 4b: easy plane 8.9 a.u. at 10 K and 2.1 a.u. at 300 K, ratio 0.24; hard axis 5.8 and 0.95 a.u., ratio 0.16. Both recomputed. Both series decline monotonically (the isolated symbols at about 230 K and 30 K are legend markers). The plotted quantity is the raw peak-to-peak Ey at a single field polarity, not Eodd; in the hard-axis orientation Eeven is comparable to Eodd at 10 K (C-08), so the hard-axis curve mixes the field-odd emission with the crystal-locked signal. This does not change the numbers as stated.

**Literature.** Not needed.

**Alternatives.** Not applicable to the numbers.

**Standard practice.** No uncertainties (P-3); Eodd(T) would be the cleaner quantity.

**Strongest reading.** As written, for raw peak-to-peak amplitude.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b

### E-03: Emission persists to 300 K under field

**Check.** Fig. 4a,b show a clear signal at 300 K at ±7 T in both orientations (about 24% and 16% of the 10-K peak-to-peak). The claim is limited to an applied field, as written; the mechanism at 300 K is not separately tested (no flip or polarization test at 300 K), which is a limit on interpretation, not on this observation.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-04: Smaller drop than photo-Nernst in heavy metals

**Claim (verbatim).** "The amplitude drop is smaller than the order-of-magnitude quenching of Lorentz-driven photo-Nernst emission in nonmagnetic heavy metals [32]." (p4L)

**Internal evidence.** Drops to 24% (factor 4.2) and 16% (factor 6.1) against about a factor 10 in [32]. The comparison holds numerically; for the hard-axis channel the margin is small, and that curve includes Eeven (E-02).

**Literature.** The authors' preprint [C-007] reports that the THz amplitude from heavy-metal films falls by an order of magnitude from 10 to 300 K.

**Alternatives.** Not applicable to the comparison itself; its weight as evidence against an ordinary-Nernst origin of the hard-axis signal is limited because the Mn3Ga film's own ordinary Nernst temperature dependence (different mobility, resistivity) is not known.

**Standard practice.** Not applicable.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; C-007

### E-05: Mechanism for the temperature dependence

**Claim (verbatim).** "Upon warming, the increased lattice heat capacity and electron–phonon scattering reduce the laser-induced temperature gradient in single-layer metallic films. The intrinsic Berry-curvature ANE in Mn3 Ga is insensitive to carrier scattering, whereas in heavy metals the shortened carrier relaxation time at higher temperatures strongly suppresses the Lorentz-driven current." (p4L-p4R)

**Internal evidence.** Asserted. No thermal model or estimate of the gradient versus temperature, no dc ANE or resistivity of the film versus temperature, and no check that the signal scales with the intrinsic Berry-curvature mechanism (the anomalous Nernst coefficient is itself temperature dependent, independent of scattering).

**Literature.** The authors' own preprint [C-007] reports, from two-temperature-model simulations of heavy-metal films in the same set-up, that the peak out-of-plane electronic thermal gradient shows "a variation of merely 6% increase" between 10 and 300 K, and attributes the amplitude drop to carrier relaxation. In that related system the gradient does not fall on warming, which sits uneasily with the first sentence; the paper gives no estimate for Mn3Ga.

**Alternatives.** Temperature dependence of the octupole order and Berry curvature themselves; the magnetoelastic changes the paper invokes in E-07; a changing demagnetization contribution.

**Standard practice.** A dc Nernst measurement versus temperature on the same film would test whether the THz amplitude follows the intrinsic coefficient (P-42).

**Strongest reading.** A plausible qualitative account, not tested.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p4L-p4R; C-007
- **Would settle it:** dc anomalous Nernst coefficient and resistivity of the same film from 10 to 300 K, compared with the THz amplitude.

### E-06: Kink near 190 K in the easy-plane curve

**Check.** Fig. 4b (green): the slope steepens between about 190 and 210 K (from about -0.015 to about -0.04 a.u./K on average); the hard-axis curve (orange) declines nearly linearly. Visible as described; the location "near 190 K" has no stated uncertainty and the point spacing is 20 K.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-07: Kink from magnetoelastic distortion and spin reorientation

**Claim (verbatim).** "The kink corresponds to the composition-dependent magnetoelastic distortion and spin reorientation in hexagonal Mn3 Ga [27, 42, 43], which partially suppress the anomalous Nernst transport below 190 K and weaken the easy-plane signal variation at low temperatures." (p4R)

**Internal evidence.** No structural, magnetic or transport measurement on this film shows a transition near 190 K. The statement that the distortion "partially suppresses" ANE below 190 K is not tested.

**Literature.** Song et al. [C-008] studied bulk polycrystalline ribbons with x = 0.2 to 0.65 (the film has x = 0.14, outside that range). They report a magnetic transition Td that rises with Mn content (about 260 K for x = 0.2, with a structural transition near 160 K) and, for Mn-rich compositions, that below Td the antiferromagnetic configuration "is completely suppressed, resulting in ferromagnetic-like behavior". Raju et al. [C-005] see only a subtle magnetization feature near 150-175 K in ab-axis films and suggest substrate strain can mask such distortions. Neither source places a transition at 190 K for this composition in film form. [27] and [42] were not opened. If the [C-008] behaviour applied, it would bear on the low-temperature premise of the paper (F-01, B-11) more than on the kink.

**Alternatives.** Temperature-dependent switching or domain population at fixed 7 T; changes in the thermal gradient; any other low-T magnetic change.

**Standard practice.** Characterization supporting an attribution should be taken on the film that shows the effect (P-41, P-27): M(T), XRD(T) or dc transport.

**Strongest reading.** The kink is consistent with a low-temperature magnetoelastic anomaly known in Mn3-xGa, but its link to this film is not shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, p4R; C-005; C-008
- **Would settle it:** M(T) and temperature-dependent XRD on the same film across 150-250 K.

## Group E summary

- Verdicts: 5 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
