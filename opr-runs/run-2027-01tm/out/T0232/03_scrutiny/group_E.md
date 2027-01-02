# Phase 3: Group E, Pressure

### E-01: Suppression of hump and T_N

**Claim (verbatim).** "With increasing pressure, the bad-metal behavior ... is suppressed gradually. Concurrently, the AFM transition temperature TN moves to lower temperatures until it cannot be identified at 2.5 GPa." (p. 6, Fig. 4a)

**Internal evidence.** Fig. 4a shows the hump flattening and the kink moving from about 50 K to 32 K (1.41 GPa) and about 22 K (2.0 GPa); Fig. 4c draws it to zero at 2.5 GPa by a dashed line. The paper says it cannot be identified at 2.5 GPa. Points at 2.0 GPa and above come from a different cell, and CAC pressure is from a room-temperature calibration.

**Literature.** Zhao et al., in a diamond anvil cell, also see the hump suppressed but no longer resolve the kink at 1.5 GPa [C-002].

**Alternatives.** Non-hydrostaticity differences between cells may explain the disagreement with [C-002].

**Standard practice.** Thermodynamic or magnetic detection under pressure would be stronger (P-3).

**Strongest reading.** The resistive transition is suppressed with pressure and is lost by about 2.5 GPa.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,c; C-002
- **Summary:** The resistive signature is followed to 2 GPa and is gone at 2.5 GPa, as stated.

### E-02: No superconductivity

**Check.** Fig. 4a shows no drop down to 2 K up to 9 GPa. The statement is limited to those temperatures and pressures.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** Null result as shown.

### E-03: Exponent minimum

**Claim (verbatim).** "With increasing pressure, interestingly, α rapidly decreases to a minimum of 0.75 at Pc1 = 0.38 GPa." (p. 6, Fig. 4b)

**Internal evidence.** Fig. 4b: alpha = 0.75 +/- 0.03 at 0.38 GPa, with neighbours 0.86 (0.26) and 0.82 (0.64). The trend is smooth across five pressures. Fit window 2-10 K only.

**Literature.** No independent test found: Zhao et al. do not fit exponents [C-002].

**Alternatives.** Disorder, multiband crossover or rho0 correlation can shift alpha [C-009].

**Standard practice.** P-11.

**Strongest reading.** The effective exponent in 2-10 K has a minimum near 0.4 GPa.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Summary:** The effective exponent minimum is in the data, as a fit result over 2-10 K.

### E-04: Maximum of A prime

**Claim (verbatim).** "Concurrently, the coefficient A′ exhibits a maximum at Pc1." (p. 6, Fig. 4b)

**Internal evidence.** A' does peak at 0.38 GPa in Fig. 4b. But A' has units microOhm cm/K^alpha, which change with alpha (the axis says K^-2), so values at different pressures cannot be compared. The comparable quantity is the fitted rise rho(10 K) - rho(2 K) = A'(10^alpha - 2^alpha): 62, 65, 67, 68, 65 microOhm cm at 0, 0.26, 0.38, 0.64, 0.90 GPa, then 59, 53, 23, 14 at 1.15, 1.41, 2.0, 2.5 GPa (reading uncertainty up to about +/-20% if the A' and alpha errors are taken as independent). In other words, the height of the A' peak depends on the temperature unit chosen: with T in units of 10 K it is about 1.3 times the ambient value instead of 3.5, and with 20 K there is none.

**Literature.** Ref. 4 also plots A' from free-exponent fits of CsCr3Sb5 as evidence for a QCP, but supports it with a divergence of A from fixed T^2 fits [C-005]. The paper here has no fixed-exponent check.

**Alternatives.** The peak is produced by the exponent dipping at fixed resistivity rise.

**Standard practice.** Compare at fixed exponent or compare the resistivity rise (P-13).

**Strongest reading.** No enhancement of low-temperature scattering at P_c1 is resolved: the rise is flat to about 0.9 GPa.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4b (values and formula); C-005
- **Would settle it:** Replot the resistivity rise, or A at fixed exponent, against pressure.
- **Summary:** The A prime peak compares unlike units; the fitted 2-10 K resistivity rise shows no resolved maximum at P_c1.

### E-05: Pressure-induced quantum criticality

**Claim (verbatim).** "pressure-induced quantum criticality" (Abstract; p. 9)

**Internal evidence.** Evidence: suppression of the resistive transition towards about 2.5 GPa, and alpha well below 2 at low pressure. Against: at the pressure of the strongest anomaly the transition is still near 45 K; no resolved enhancement of the scattering amplitude on a common scale (E-04); the approach to zero temperature at 2.5 GPa is a dashed extrapolation from 22 K.

**Literature.** The reference review treats quantum criticality as tied to a transition tuned continuously to zero temperature and tested by scaling [C-009].

**Alternatives.** A first-order or simply weakening transition, disorder-affected transport, multiband crossovers.

**Standard practice.** Thermodynamic data, fine pressure steps near the endpoint, measurements to mK (P-13).

**Strongest reading.** Pressure suppresses the transition and changes the transport exponent strongly; a quantum critical regime is a possibility, not a demonstrated result.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-009
- **Would settle it:** Low-temperature C/T or A at fixed exponent and NMR 1/T1 across 1.5-3 GPa.
- **Summary:** Pressure tunes the transition and exponent; quantum criticality is not demonstrated.

### E-06: QCP at 0.38 GPa

**Claim (verbatim).** "The result implies a quantum critical point (QCP) at Pc1, possibly arising from spin fluctuations of V1 atoms." (p. 6)

**Internal evidence.** alpha minimum and A' maximum at 0.38 GPa. T_N there is about 45 K (Fig. 4c), so no observed order ends at this pressure. The A' maximum is not resolved on a common scale (E-04). Fig. 4c places P_c1 near 0.5 GPa, the text at 0.38.

**Literature.** The authors of the Ni3In study hypothesise that its sub-linear exponent reflects nearby quantum fluctuations [C-004], so the alpha minimum is a fair hint; there too it is offered as a hypothesis, not as a located critical point.

**Alternatives.** Crossover between scattering channels; a saturating resistivity in a bad metal lowering the apparent exponent.

**Standard practice.** P-13.

**Strongest reading.** A sub-linear exponent with a minimum near 0.4 GPa, worth following up; its cause is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b,c; C-004
- **Would settle it:** Identify an order or fluctuation that softens at 0.4 GPa (NMR, muSR).
- **Summary:** No observed order vanishes at P_c1 and no maximum of the fitted resistivity rise is resolved there.

### E-07: QCP at 2.5 GPa

**Claim (verbatim).** "There should be another QCP at Pc2 ∼2.5 GPa, where TN is suppressed to zero." (p. 6)

**Internal evidence.** T_N is tracked to 22 K at 2.0 GPa and not seen at 2.5 GPa. alpha = 1.63 +/- 0.11 at 2.5 GPa is one point; the resistivity rise falls through this pressure.

**Literature.** No independent data found.

**Alternatives.** The transition may end first-order or become unresolvable before reaching 0 K.

**Standard practice.** Several pressures between 2 and 3.5 GPa (P-13).

**Strongest reading.** A candidate endpoint near 2.5 GPa.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b,c
- **Would settle it:** Dense pressure points between 2 and 3 GPa with a thermodynamic probe.
- **Summary:** An extrapolated T_N endpoint and one exponent value do not establish a critical point.

### E-08: alpha 1.6 as non-Fermi liquid

**Claim (verbatim).** "Thus, we conjecture that the α value (1.6) at 2.5 GPa still an indication of NFL." (p. 6)

**Internal evidence.** The argument is that electron-phonon scattering raises alpha above 2 at high pressure, so 1.6 at 2.5 GPa implies NFL. The 2-10 K window and error (+/-0.11) allow crossover values between 1 and 2; neighbouring points are 1.86 and 2.05.

**Literature.** Effective exponents in crossover regions need not be meaningful [C-009].

**Alternatives.** Ordinary mixing of electron-electron, magnon and impurity scattering.

**Standard practice.** P-11.

**Strongest reading.** alpha = 1.6 in that window.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; C-009
- **Would settle it:** Local exponent to lower temperature at 2.5 GPa.
- **Summary:** An intermediate effective exponent does not by itself show NFL behaviour.

### E-09: Weakened correlations at high pressure

**Check.** A' values at different alpha are not comparable (E-04), but the fitted 2-10 K resistivity rise falls from about 65 to 3 microOhm cm between 0.9 and 9 GPa, which supports much weaker low-temperature scattering.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,b
- **Summary:** The resistivity rise confirms much weaker low-T scattering at high pressure.

### E-10: NFL-to-FL crossovers

**Claim (verbatim).** "Successive NFL-to-FL crossovers are seen in the low temperatures." (p. 6, Fig. 4c)

**Internal evidence.** alpha at 3.5, 4, 5, 7, 9 GPa is 2.05, 2.19, 2.36, 2.71, 3.23: close to 2 only near 3.5-4 GPa. The 'FL' region of Fig. 4c includes values well above 2. Boundaries are stated to be guides for the eye.

**Literature.** Fermi-liquid electron-electron scattering gives alpha = 2 [C-009].

**Alternatives.** Phonon-dominated regime (alpha up to 5) at high pressure, as the paper notes.

**Standard practice.** P-11.

**Strongest reading.** Near 3.5-4 GPa the exponent is close to 2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b,c
- **Would settle it:** Restrict the FL label to where alpha = 2 within errors.
- **Summary:** Fermi-liquid exponents appear only near 3.5-4 GPa; higher pressures give steeper laws.

### E-11: Two QCPs tied to V1 and V2

**Claim (verbatim).** "Two possible QCPs appear inside the NFL states at Pc1 ≈ 0.38 GPa and Pc2 ≈ 2.5 GPa, respectively, probably associated with V1 and V2 sublattices." (p. 6)

**Internal evidence.** No measurement under pressure resolves V sites. Fig. 4c labels the ordering line 'T_N (V1)' and one region 'NFL (V1)', while the text assigns the 47 K order to V2 (pp. 4, 5) and QCP1 to V1 fluctuations.

**Literature.** None.

**Alternatives.** Any assignment is equally compatible with the data.

**Standard practice.** P-5, P-8.

**Strongest reading.** None.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4c; pp. 4-6
- **Would settle it:** Site-resolved NMR under pressure.
- **Summary:** Site assignment has no measurement behind it and the figure contradicts the text on which site orders.

### E-12: Why no superconductivity

**Check.** Offered without data or calculation; untestable as written ('mutual interference').

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6
- **Would settle it:** A model predicting how Tc depends on V1-V2 coupling.
- **Summary:** Speculation without evidence.

## Group E summary

- Verdicts: 4 Supported, 3 Partially Supported, 5 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03, E-05
- Registry changes made in this phase: none
