# Group A: Samples and setup

### A-01: Crystal quality

**Check.** No XRD, composition or magnetization is shown (P-9), but the ±4 µΩ cm Hall plateaus in Fig. 1b agree with the 7.6 µΩ cm jump reported for Mn3Sn crystals [C-006], which is enough for this routine claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b; C-006
- **Summary:** The AHE magnitude matches published Mn3Sn crystals; no structural or compositional characterization is shown.

### A-02: Independent thermal control

**Check.** The heating current does not pass through the sample (Methods), so no current-induced torque acts during annealing apart from the readout current. An order-of-magnitude field from the 24 mA heater lead at 1 mm, mu0 I/(2 pi r) = 4.8 µT, is 5% of 0.1 mT and is off while the sample cools through TN.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1a; paper: Methods
- **Summary:** A heater isolated by insulating glue passes no current through the sample; its stray field is small compared with the applied fields.

### A-03: Thermal equilibrium

**Claim (verbatim).** "The sample was heated to 438 K (above TN) for 10 s to ensure thermal equilibrium." (p. 2)

**Internal evidence.** The T traces show a flat plateau at 438 K lasting most of a 10 s pulse.

**Literature.** Diffusion across the 0.5 mm bar takes about L²/D ≈ 0.1 s with D = kappa/(rho C) ≈ 7.5/3e6 = 2.5e-6 m²/s, using kappa from [C-006] and rho C from the paper. Internal equilibration is therefore fast.

**Alternatives.** A gradient across the glued heater contact, or a thermocouple offset, would not show in a single flat trace (see D-02).

**Standard practice.** No thermometer calibration or gradient estimate (P-4).

**Strongest reading.** The thermocouple reading was stable at 438 K for most of 10 s.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 3; C-006
- **Would settle it:** Two thermometers on opposite faces, or the zero-field rho_xx(T) of the sample used as its own thermometer.
- **Summary:** The 10 s pulse is shown; one thermocouple cannot show that the sample is uniform or the reading accurate.

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
