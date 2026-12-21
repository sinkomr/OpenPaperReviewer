# Group E: Temperature dependence

### E-01: emission persists to 300 K

**Check.** Fig. 4a shows a clear main pulse at 300 K at -7 T in the easy-plane geometry, with the window echo near 3 ps almost temperature independent. In this geometry the field-even component is at the window background level (C-07), so the 300 K signal is predominantly field-odd. The statement is limited by the paper to "under an applied magnetic field" (7 T). No zero-field emission is shown above 10 K, and no field-odd decomposition is given for the temperature series.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-02: retention of 24% and 16% at 300 K

**Check.** Read from Fig. 4b: easy-plane (green) about 9.0 at 10 K and about 2.2 at 300 K, 2.2/9.0 = 24%; hard-axis (orange) about 5.8 at 10 K and about 1.0 at 300 K, 1.0/5.8 = 17%. These agree with "24%" and "16%" to the precision of the figure. The values are raw peak-to-peak amplitudes at one field sign, not field-odd amplitudes. In the hard-axis geometry the field-even part is comparable with the field-odd part at 7 T and 10 K (Fig. 2d, about 1.8 against 2.4), and its temperature dependence is unknown, so the hard-axis 16% is not a pure ANE retention. The words "monotonically" and the numbers are accurate as plotted. No uncertainties are given (P-3).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-03: smaller drop than in heavy metals

**Check.** [32] (full text [C-003]) states that the THz amplitudes of Pt, W and Pt0.8Ti0.2 films "decrease abruptly from 10 K to 75 K, followed by a more gradual linear reduction up to 300 K, resulting in an order-of-magnitude attenuation". Here the amplitudes fall by factors of about 4.1 and 6 (1/0.24 and 1/0.17), so the statement is correct as a comparison. The comparison is between a 30 nm magnetic film and 2 to 5 nm heavy-metal films, so it does not indicate mechanism by itself.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-04: explanation of the temperature dependence

**Claim (verbatim).** "The intrinsic Berry-curvature ANE in Mn3 Ga is insensitive to carrier scattering, whereas in heavy metals the shortened carrier relaxation time at higher temperatures strongly suppresses the Lorentz-driven current." (p. 4)

**Check.** The paper also says that on warming "the increased lattice heat capacity and electron–phonon scattering reduce the laser-induced temperature gradient in single-layer metallic films". Neither statement is tested: no two-temperature model, no conductivity data for the film, no comparison material, and no evidence that Mn3Ga is in the intrinsic regime. The cited [32] (full text [C-003]) argues the opposite for Pt: its two-temperature simulations "reveal that the peak out-of-plane electronic thermal gradient exhibits a variation of merely 6% increase across the entire investigated temperature window", and it attributes the temperature dependence to the nonequilibrium carrier mean free path, not to the gradient. [32] also notes that the ANE in ferromagnetic films "displays only a marginal low-temperature THz enhancement, constrained by the vanishing intrinsic Nernst coefficient as the temperature approaches absolute zero". The 4- to 6-fold rise on cooling in Mn3Ga is not reconciled with that. These are results for other materials and do not contradict the sentence, but they show the explanation is not obvious.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, no calculation; C-003
- **Would settle it:** a two-temperature model with the film's measured conductivity and heat capacity, or the dc anomalous Nernst coefficient against temperature for the same film.

### E-05: kink near 190 K

**Check.** Fig. 4b (green): the curve falls slowly from 10 K to about 150 to 200 K and more steeply above, which is visible as a change of slope near 190 K. It is read by eye; there is no fit, no uncertainty and one scan, so "clear kink" is a modest description of a smooth change in slope. The hard-axis points are close to linear. This is a single-film, single-run feature.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** a denser temperature scan with repeat runs and a piecewise-linear or smooth fit with uncertainties.

### E-06: the kink corresponds to magnetoelastic distortion and spin reorientation

**Claim (verbatim).** "The kink corresponds to the composition-dependent magnetoelastic distortion and spin reorientation in hexagonal Mn3 Ga [27, 42, 43], which partially suppress the anomalous Nernst transport below 190 K and weaken the easy-plane signal variation at low temperatures." (p. 4)

**Check.** The cited sources locate transitions at other temperatures and compositions. [27] (abstract [C-005]): weak distortion below 100 K. [42] (abstract [C-011]): orthorhombic distortion below 170 K at 71.4 at.% Mn (about Mn2.5Ga), with an increase in spontaneous magnetization. [43] (full text [C-002]): Td depends on composition and is about 260 K for x = 0.2, a monoclinic transition near 160 K for x = 0.2 only; this film (x = 0.14) is outside the range studied. No magnetic or transport data on this film locate its own transition. The statement that the distortion "partially suppresses the anomalous Nernst transport" below 190 K is a hypothesis for which none of the three sources reports a Nernst measurement. The proposal is consistent in kind with the cited work (a low-temperature distortion exists in Mn3Ga) but the coincidence with 190 K is not shown. It also sits uneasily with A-05, which relies on the order being retained at cryogenic temperature.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. 4b; C-002; C-005; C-011
- **Would settle it:** M(T) and a dc transport or Nernst measurement of this same film showing a transition near 190 K.

## Group E summary

- Verdicts: 3 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01 (F-05)
- Registry changes made in this phase: none
