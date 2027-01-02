# Group B

### B-01: Linear first-harmonic response

**Check.** Fig. 2c,d show straight U1ω against I up to about 59 mA.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c,d
- **Summary:** Linear I-V is shown.

### B-02: Metallic, electron-dominated transport

**Check.** Fig. 2g shows σ falling with temperature, which supports metallic behaviour. The carrier type and density are in Supplementary Fig. 9, not supplied (P-1).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2g, p. 4
- **Would settle it:** Hall data with n(T) and mobility.
- **Summary:** Carrier sign and density are only in an unavailable figure.

### B-03: Origin of non-zero Uxy

**Check.** A perimeter contact geometry naturally mixes channels, and U_yx exceeds U_xx in Fig. 2d. The simulation that would show this quantitatively is Supplementary Fig. 10, not supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a,b,d
- **Would settle it:** Simulated and measured voltages for all contact pairs, with contact positions.
- **Summary:** Plausible, but the supporting simulation is not available.

### B-04: Gradients excluded by linear simulation

**Claim (verbatim).** "we can exclude any carrier density and mobility gradients in our samples even after cleavage." (p. 8)

**Internal evidence.** The argument is that a COMSOL model with uniform isotropic conductivity reproduces the linear data after "Slight lateral adjustments of the contact locations ... to match the experimental and modelled voltages". Contact positions are free parameters fitted to the data being explained, and no residuals or sensitivity to a gradient are given.

**Literature.** None cited.

**Alternatives.** Gradients of n or mobility could be absorbed by the adjusted contact positions.

**Standard practice.** A stated bound: the largest gradient compatible with the residuals, with contact positions fixed by microscopy (P-6).

**Strongest reading.** A uniform conductivity model can be made consistent with the linear voltages.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods, Linear transport simulations
- **Would settle it:** Fit with measured contact positions and a sensitivity analysis for imposed gradients.
- **Summary:** Contact positions were tuned to match, so the fit cannot exclude gradients.

## Group B summary

- Verdicts: 1 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
