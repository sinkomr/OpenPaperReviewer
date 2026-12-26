# Group E: phase rotation and interpretation

### E-01: Phase rotation formula

**Check.** From I = 2e dn/dt and dphi/dt = 2eV/hbar, dphi/dn = 4e^2/(hbar G) = 4 pi G0/G (P-8). Fig. 4(c) is labelled "2pi/e-", but its values match 2 G0/G_ZB, cycles per Cooper pair.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The algebra is correct; the axis unit label looks off by a factor of two.

### E-02: Indicator of charge or phase dominance

**Claim (verbatim).** "which serves as a transport indicator of where the junction sits between the charge- and phase-dominated regimes" (p. 4)

**Internal evidence.** By Eq. S53 the quantity is the inverse of the measured zero-bias conductance. At low G_N that conductance is set by the broadening: the reimplemented Eq. S43 gives about 48 cycles per pair at 0.007 G0 with 4.4 uV broadening (as in Fig. 4(c)) and about 0.0075 without, a factor of about 6000. The junction's own value in the model would not show a charge-dominated limit.

**Literature.** [C-003], [C-006] treat this broadening as external to the junction physics.

**Alternatives.** Instrumental or thermal voltage noise sets the slope; nothing excludes it.

**Standard practice.** Show that the indicator is independent of the resolution (P-13).

**Strongest reading.** It indicates where the measured, noise-broadened I(V) sits between a finite slope and a step, for this setup.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. S53; Eq. S43; SM VI parameters
- **Would settle it:** Unbroaden the slope, or show Fig. 4(c) unchanged at a second noise level.
- **Summary:** The plotted rotation is set by the voltage broadening, not by the junction's phase dynamics.

### E-03: Phase rotation becomes constant

**Claim (verbatim).** "so the phase changes much less with increasing current and eventually becomes constant, i.e. independent of the current, as expected in the Josephson (DCT) regime." (p. 4)

**Internal evidence.** In Fig. 4(c,d) data bend below the G^-2 line between about 0.2 and 1 G0 and end at the dashed sensitivity line near 1 G0. No points exist above it, so no constant value is observed; "within resolution zero" is what the data allow. The line's origin is not given (P-3).

**Literature.** A vanishing differential resistance is expected for a supercurrent.

**Alternatives.** The drop follows the broadening (E-02).

**Standard practice.** Plot upper limits for setpoints below sensitivity (P-2).

**Strongest reading.** The rotation falls faster than G^-2 and is zero within resolution above about 1 G0. The paper marks the sensitivity limit (Fig. 4(c)) and shows vertical steps at high G_N (Fig. 1(c), p. 2 "within our resolution").

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2; p. 4; Fig. 1(c); Fig. 4(c,d)
- **Would settle it:** Upper limits at high G_N and the basis of the sensitivity line.
- **Summary:** Zero within resolution at high conductance, as the paper's steps show; upper limits and the basis of the sensitivity line are missing.

### E-04: Slowing seen at 0.1 G0

**Claim (verbatim).** "The first indications of a slowing phase can be seen around 0.1 G0 already." (Fig. 4 caption)

**Internal evidence.** In Fig. 4(d) the data scatter by about +-10 % around one up to 0.2 G0 (values 1.04 at 0.1, 1.00 at 0.14, 0.97 at 0.17) and the model departs from one by about 2 % at 0.1 G0. A clear drop starts above 0.2 G0.

**Literature.** Not needed.

**Alternatives.** Scatter.

**Standard practice.** Error bars (P-2).

**Strongest reading.** Departure is visible from about 0.25 G0.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(d)
- **Would settle it:** Uncertainties on the points of Fig. 4(d).
- **Summary:** The departure at 0.1 G0 is inside the scatter.

### E-05: Quadratic dependence of the rotation

**Claim (verbatim).** "In the DCB, the phase rotation depends quadratically on the junction conductance" (Fig. 4 caption)

**Internal evidence.** The caption writes rotation proportional to G_N^2. Fig. 4(c) falls two decades per decade of G_N, and Eq. S53 with I proportional to G_N^2 gives G_N^-2.

**Literature.** Not needed.

**Alternatives.** "Quadratic" may mean an inverse square.

**Standard practice.** P-7.

**Strongest reading.** The rotation varies as the inverse square.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(c); Eq. S53
- **Would settle it:** Write G_N^-2.
- **Summary:** The rotation goes as G_N^-2, not G_N^2.

### E-06: Charge becomes the well-defined variable

**Claim (verbatim).** "the charge at the junction turns into the appropriate and well-defined degree of freedom." (p. 4)

**Internal evidence.** Asserted. The environment is 67 Ohm, rho = R/R_Q = 0.0104. No charge or phase fluctuation is measured. At 0.007 G0, beta E_J* = 1.4, and classical phase diffusion reproduces the model's I_S within 18 %.

**Literature.** Classical phase dynamics is the valid description in a low-impedance environment; quantum fluctuations of the phase become important when R approaches R_Q, and well-defined quasicharge needs R well above R_Q [C-004]. [C-007] did see classical theory fail, in a 377 Ohm STM setup at higher conductance.

**Alternatives.** Incoherent pair tunnelling as thermal phase diffusion of an overdamped junction; nothing excludes it.

**Standard practice.** Distinguish from classical phase diffusion (P-16).

**Strongest reading.** At low G_N, E_J << E_C and pair transfer is well described perturbatively (P(E) theory), which is the usual meaning of the DCB.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SM VI; C-004
- **Would settle it:** A high-impedance environment, or a measurement sensitive to charge fluctuations.
- **Summary:** With R far below R_Q nothing shown makes charge the good variable.

### E-07: Environment dependence fades

**Claim (verbatim).** "These results also confirm that the dependence of the Cooper pair current on the electromagnetic environment fades away towards the phase-dominated regime." (Conclusion)

**Internal evidence.** The environment is not varied (P-4). What is seen is that its resonances are no longer visible at high G_N.

**Literature.** Theory expects I_S to approach I_C independently of R.

**Alternatives.** Features can also disappear from view because a much larger, step-like current swamps them on a normalized scale. In the model, I_S at high G_N does become nearly independent of the broadening.

**Standard practice.** Vary the environment (P-4, P-9).

**Strongest reading.** The environmental resonances fade from the measured spectra towards high conductance (p. 2, Fig. 1(c)), as expected if the environment loses influence; this is consistent with, not a confirmation of, independence from the environment.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 2; Fig. 1(c)
- **Would settle it:** The same sweep with a different environmental impedance.
- **Summary:** Resonances fade from the spectra, but the environment was never changed, so the general statement is not confirmed.

### E-08: Quantum-to-classical transition

**Claim (verbatim).** "we monitor the smooth transition between incoherent and coherent Cooper pair flow in a single junction, revealing the quantum-to-classical transition in a controlled way." (Abstract)

**Internal evidence.** The smooth change of I(V) with G_N is shown (B-01). "Quantum-to-classical" rests on the DCB end being quantum and on E_J/E_C setting the change. At the DCB end a classical theory with no charging energy differs from the quantum model by 18 % in I_S; the bend is set by the broadening (D-03).

**Literature.** [C-004], [C-007].

**Alternatives.** Crossover of thermally diffusing phase into a resolved supercurrent; not excluded.

**Standard practice.** An observable that separates quantum from classical behaviour (P-16), independent of resolution (P-13).

**Strongest reading.** A controlled, continuous change of one junction's measured I(V) from the incoherent-tunnelling form to the supercurrent form.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. S43; SM VI; C-004
- **Would settle it:** An environment or resolution in which the classical and quantum predictions differ well beyond the fit freedom.
- **Summary:** The smooth change is shown; its identification as quantum-to-classical is not.

### E-09: Tuning the charge-phase uncertainty

**Claim (verbatim).** "Continuous Tuning of the Charge-Phase Uncertainty in a Josephson Junction" (Title)

**Internal evidence.** No charge or phase uncertainty is measured; page 4 says the uncertainty product "is not directly accessible". The proxy is the inverse zero-bias conductance (E-02). What is tuned is E_J.

**Literature.** Varying E_J/E_C changes fluctuations in an isolated junction; with a low-impedance environment the environment also controls them [C-004].

**Alternatives.** Not applicable.

**Standard practice.** A title names what was measured or tuned (P-9).

**Strongest reading.** E_J, and so the model parameter E_J/E_C, is tuned continuously in one junction.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4; Eq. S53
- **Would settle it:** A measurement of charge or phase noise against G_N, or a title naming E_J/E_C.
- **Summary:** E_J is tuned; no charge-phase uncertainty is measured.

## Group E summary

- Verdicts: 1 Supported, 4 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
