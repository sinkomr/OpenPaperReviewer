# Group A: Steady-state nonlinear response

### A-01: sign of the readout-current feedback

**Check.** For a soft-spring resonator the sign argument follows from Eqs. 3-6: a tone below the driven resonance sees the current rise as the resonance moves down. The same treatment is in Swenson et al. [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 3-6; C-001
- **Summary:** Follows from the model and matches the established treatment.

### A-02: response is primarily reactive

**Claim (verbatim).** "for the resonators studied for this work, we observed the response to be primarily reactive." (Sec. II B)

**Internal evidence.** No data are shown: no resonance depth, no dissipation-quadrature trace, no bound. Sec. II D repeats that a dissipative response to optical load "was not discernible above measurement uncertainties", and β = 20 is called a placeholder. The Fig. 8 inset shows resonances of similar depth but carries no scale and compares readout states, not optical loads.

**Literature.** Swenson et al. found the readout-current nonlinearity of a TiN resonator reactive up to a device-specific power [C-001]. That is another device. Kinetic-inductance nonlinearity can carry nonlinear loss [C-006].

**Alternatives.** Dissipation below an unstated sensitivity.

**Standard practice.** A fit of Qi against readout power and optical load (P-1).

**Strongest reading.** The authors report seeing mainly a frequency shift; this is plausible for TiN but not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II B and II D, no data shown
- **Would settle it:** Qi and fr against readout power and LED drive, with uncertainties.
- **Summary:** Asserted observation with no data or bound.

### A-03: consistency across devices

**Claim (verbatim).** "Results were consistent across the devices tested." (Sec. II A)

**Internal evidence.** Only one array is shown; no other device appears in a figure or number, and "consistent" has no criterion (P-19).

**Literature.** No outside support is cited.

**Alternatives.** Qualitative agreement only, or agreement on some quantities.

**Standard practice.** At least a summary of the enhancement for one aluminium and one TiN device.

**Strongest reading.** Other devices were studied; nothing shows what agreed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II A; Fig. 1 caption
- **Would settle it:** The measured enhancement and time-constant ratio on the other devices.
- **Summary:** No data from other devices are shown.

### A-04: bifurcation and hysteresis in power sweeps

**Claim (verbatim).** "For larger values of x0 (the generator located further below the undriven resonant frequency, at or beyond the critical point, indicated by a grey shaded region), the response bifurcates and shows a hysteresis" (Fig. 3 caption)

**Internal evidence.** Fig. 3 shows hysteresis at Qr x0 = -1.0 and -1.2 and none at -0.8 and above; -0.9, just beyond -0.87, shows at most a very narrow loop. From the paper's equations the jumps at -1.2 fall at Pg/Pg,c = 1.92 (up) and 1.48 (down); the data read ≈ 1.95 and 1.45 ± 0.05. This is a quantitative success of the steady-state model.

**Literature.** Matches the known behaviour [C-001].

**Alternatives.** Thermal (quasiparticle heating) bistability [C-003] would also give hysteresis; the agreement of jump powers with the reactive model argues for the kinetic-inductance form, although how Qr, K and the power scale were fixed is not stated.

**Standard practice.** State the fit parameters (P-24).

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3; C-001
- **Summary:** Data show hysteresis where the model puts it.

### A-05: critical point

**Check.** Eqs. 8-11 were recomputed from Eq. 6: y0 = -√3/2, y = -1/(2√3), and Pg,c as printed. They agree with the a_c = 4√3/9 of Swenson et al. [C-001] and the critical detuning of a driven Kerr resonator [C-005].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 6-11; C-001; C-005
- **Summary:** Recomputed and consistent with standard results.

## Group A summary

- Verdicts: 3 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05
- Registry changes made in this phase: none
