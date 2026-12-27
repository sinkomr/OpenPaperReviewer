# Group E: Temperature dependence

### E-01: Retention of 24% and 16% at 300 K

**Check.** I digitised Fig. 4b (axis calibration from the tick labels, about 2 pixels, or 0.05 in amplitude). Easy plane (green): 8.89 at 10 K and 2.14 at 300 K, a ratio of 0.241. Hard axis (orange): 5.81 at 10 K and 0.96 at 300 K, a ratio of 0.165. These agree with "about 24% and 16%". A second reading of the stored marker positions in Phase 7 gave 2.15 and 0.97 (ratios 0.242 and 0.167); the differences are below the 0.05 tolerance, which is 0.6 percentage points of the easy-plane ratio and 0.9 of the hard-axis ratio. Both series decline at every step (15 temperatures from 10 to 300 K). No uncertainty or repeat is shown (P-3, P-20); each point is a single peak-to-peak value, and the definition of the peak-to-peak amplitude (time window) is not given.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-02: Emission persists up to 300 K under field (headline)

**Claim (verbatim).** "Under an applied magnetic field, the THz emission persists up to 300 K." (Abstract; p. 4)

**Internal evidence.** Fig. 4a shows a field-odd pulse at 300 K at -7 T whose size is about a quarter of that at 10 K, while the window echo near 3 ps is unchanged (E-03); Fig. 4b gives 2.1 (easy plane) and 0.96 (hard axis) at 300 K. The statement is explicitly for the field case; no remanent emission above 10 K is shown. At 300 K the 7 T emission mixes the octupole-driven part with any ordinary Nernst part and field-linear terms (C-04, C-06), so persistence of emission is shown, not persistence of octupole-driven emission.

**Literature.** [32] (C-005): ordinary photo-Nernst emission in heavy metals also persists to 300 K after an order-of-magnitude fall. So persistence by itself is not specific to the octupole.

**Alternatives.** Not needed for a statement of persistence; for interpretation see B-13.

**Standard practice.** Shown with the temperature series at the same field; uncertainty and repeat would add value (P-3).

**Strongest reading.** As written: a field-odd THz pulse is still detected at 300 K at 7 T.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-03: Waveforms against temperature

**Check.** Fig. 4a shows the main pulse shrinking from 10 to 300 K without sign change, and the echo near 3 ps of nearly constant size, as stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-04: Smaller quenching than in heavy metals

**Check.** [32] (C-005) reports for Pt, W and Pt0.8Ti0.2 "an order-of-magnitude attenuation" from 10 to 300 K. Here the retained fractions of 0.241 and 0.165 correspond to factors of 4.2 and 6.1, both smaller than 10; the hard-axis value is the closer one. The comparison is between different materials, thicknesses and thermal environments, and the paper does not say what it follows from. The claim as written is correct.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-05: Heat capacity and electron-phonon scattering reduce the gradient on warming

**Claim (verbatim).** "Upon warming, the increased lattice heat capacity and electron–phonon scattering reduce the laser-induced temperature gradient in single-layer metallic films." (p. 4)

**Internal evidence.** Asserted; no heat-flow or two-temperature calculation is given for the Mn3Ga film, and the sentence is not applied quantitatively.

**Literature.** The authors' own two-temperature simulation in [32] (C-005) finds that "the peak out-of-plane electronic thermal gradient exhibits a variation of merely 6% increase across the entire investigated temperature window" for a Pt film on MgO, and that "these steady-state transport coefficients fail to reproduce the massive signal enhancement at cryogenic temperatures". That is a different film (Pt, 5 nm), but it does not support the general statement made here for single-layer metallic films, and the paper does not say why Mn3Ga would differ.

**Alternatives.** A temperature dependence of the Nernst response itself (the next claim), of the film's conductivity, or of the ordinary Nernst contribution.

**Standard practice.** A temperature-dependent heat calculation or a measurement of the film's absorption, conductivity and Nernst coefficient (P-28). None.

**Strongest reading.** The temperature trend is not explained; a gradient decrease is one possibility, in tension with [32].

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, no calculation; C-005
- **Would settle it:** a two-temperature calculation for this film with measured optical and thermal parameters, compared with the measured trend.

### E-06: The intrinsic ANE is insensitive to scattering

**Claim (verbatim).** "The intrinsic Berry-curvature ANE in Mn3 Ga is insensitive to carrier scattering, whereas in heavy metals the shortened carrier relaxation time at higher temperatures strongly suppresses the Lorentz-driven current." (p. 4)

**Internal evidence.** Asserted; no estimate of the anomalous Nernst coefficient of this film against temperature. The previous sentence (E-05) already assigns the same decline to a decreasing gradient.

**Literature.** [32] (C-005) states that "the ANE in the metallic ferromagnets displays only a marginal low-temperature THz enhancement, constrained by the vanishing intrinsic Nernst coefficient as the temperature approaches absolute zero", whereas "the order-of-magnitude cryogenic enhancement in standalone heavy-metal films" is called a hallmark of the Lorentz-type photo-Nernst effect. Here the emission rises by factors of 4.2 (easy plane) and 6.1 (hard axis) on cooling to 10 K, closer to the second pattern, so the trend by itself does not favour the ANE. [9] (C-001) reports that the transverse Seebeck coefficient of Mn3Sn varies with temperature (0.35 µV/K at room temperature, 0.6 µV/K at 200 K).

**Alternatives.** A decreasing ordinary-Nernst contribution; a temperature-dependent anomalous Nernst coefficient.

**Standard practice.** Independent DC anomalous Nernst/Hall data against temperature on the same film (P-28, P-29). None.

**Strongest reading.** An unquantified suggestion; two explanations are offered for one trend.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, no calculation; C-005; C-001
- **Would settle it:** the temperature dependence of the DC anomalous Nernst coefficient of the film.

### E-07: Kink near 190 K

**Check.** I fitted two straight lines to the digitised easy-plane series with a free break. The best break is at 190 K, with slopes of about -0.014 per K below and -0.038 per K above; the sum of squared residuals of the two-line fit (0.052) is far below that of a single line (3.75). The hard-axis series changes slope only from about -0.015 to -0.019 per K (sum of squares 0.134 against 0.340), a smaller change (a free fit puts its best break near 150 K, not at 190 K), so "almost linearly" is fair. The kink in the easy-plane series is a feature in a series of 15 single values with no error bars.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-08: The kink and the magnetoelastic distortion

**Claim (verbatim).** "The kink corresponds to the composition-dependent magnetoelastic distortion and spin reorientation in hexagonal Mn3 Ga [27, 42, 43], which partially suppress the anomalous Nernst transport below 190 K and weaken the easy-plane signal variation at low temperatures." (p. 4)

**Internal evidence.** No structural, magnetic or transport data on the film locate the transition. The suppression is asserted.

**Literature.** [27] (C-008): the structure distorts below 170 K with a larger deviation from the triangular state; the abstract of [42] (C-020): distortion below 170 K with a steep increase of spontaneous magnetization; [43] (C-006): Td of about 260 K and a structural transition near 160 K for x = 0.2, with composition-dependent behaviour. A feature near 190 K in a more Mn-rich film is within the range of reported distortion temperatures, and no source gives 190 K.

**Alternatives.** A feature in the thermal response of the film or substrate; a change in the ordinary Nernst contribution.

**Standard practice.** Temperature-dependent diffraction and magnetization on the film (P-29, P-30).

**Strongest reading.** The kink lies in the range of reported distortion temperatures of Mn-rich Mn3Ga; the assignment is not demonstrated for this film. The same cited work implies that below that temperature the film is in a distorted state, which bears on A-04.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; C-006; C-008; C-020
- **Would settle it:** temperature-dependent diffraction and magnetization of the film.

## Group E summary

- Verdicts: 5 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01 (E-02, E-04), E-07 (E-08)
- Registry changes made in this phase: none
