# Group C: current dependence

### C-01: MoTe2 shifts with power, Al does not

**Check.** Fig. 3E, F show it directly and Fig. 6 shows it at the ppm level against Al and NbSe2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The power-dependent shift is specific to the MoTe2 devices.

### C-02: I^1.12 at 9 mK

**Claim (verbatim).** "at 9 mK δλI2 exhibits power-law scaling I n with a best fit power law n = 1.12 ± 0.02" (p.5)

**Internal evidence.** The 14 points of Fig. 3G, read from the vector graphics, give n = 1.12 over 0.25–3.7 µA, with about 3 % rms scatter. The figure labels this curve 10 mK. The device is not named, and the zero of δλ² (the lowest power, per Fig. 7, not I = 0) is not stated.

**Alternatives.** Concern the cause, treated in C-03.

**Standard practice.** P-3, P-5.

**Strongest reading.** As written, for one device over a factor of 15 in inferred current.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The plotted curve does have slope 1.12.

### C-03: the anomalous nonlinear Meissner effect is measured

**Claim (verbatim).** "to measure the anomalous nonlinear Meissner effect — the current dependence of λ arising from nodal quasiparticles." (abstract)

**Internal evidence.** A current-dependent shift exists (C-01, C-02). Its attribution to nodal quasiparticles meets four problems. (1) Other devices give 1.37–1.48 (C-04). (2) Thermal scale: the nodal |I| term needs v_F p_s ≫ πkT [C-001]. With Eq. 6, δλ²/λ² = v_F p_s/2Δ must then exceed πT/(3.52 Tc) ≈ 0.08 at 10 mK. The plotted δλ² of 213–4400 nm² meets this only if λ(0) ≪ 50–230 nm (lower still after A-03). For λ(0) = 500 nm the ratio is 0.001–0.018. µSR gave about 350–480 nm under pressure, where Tc is higher [C-009]. (3) Self-heating, reviewer model: T_eff⁵ = T⁵ + cI², δλ_I² = D(T_eff) − D(T), D the measured Fig. 2C curve, one constant c. It gives n = 1.11, 1.48, 1.56, 1.81, 1.85, 1.83, 1.92, 1.91 against 1.12, 1.39, 1.52, 1.81, 1.83, 1.95, 2.00, 2.10 from 10 to 60 mK, with magnitudes within 30 % (nine points in ten within 20 %). T⁵ is the normal-metal electron-phonon law [C-004], assumed to apply here; T⁴ and T⁶ fit worse. (4) The inferred currents are inconsistent between devices (C-11).

**Literature.** [C-001], [C-010] predict the nonanalytic term for line nodes, and its loss to thermal excitations below the crossover.

**Alternatives.** Heating: not tested in the paper. Al and NbSe2 controls do not test it, since their frequencies do not depend on T at these temperatures, so heating would not move them. Vortices: C-08. Weak links at contacts: not tested.

**Standard practice.** P-20, P-23: compare frequency and loss under power and under temperature; pulsed or duty-cycled readout.

**Strongest reading.** MoTe2 devices show a power-dependent frequency shift, sublinear to near-linear in power, absent in Al and NbSe2 controls.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Figs. 3G, 6, 7; C-001; C-004
- **Would settle it:** parametric plot of δf against δ(1/Q) under power and under temperature, and λ(0) from the same devices.
- **Summary:** Heating reproduces the data and the Doppler energy appears below kT.

The heating model is a test of discrimination, not evidence that heating is the cause. Its limits: D is taken from KI23 and the Fig. 3G device is not named; the absorbed fraction is held constant; D is extrapolated above 58 mK; p was chosen from 2–6. It also implies T_eff ≈ 19 mK at 0.26 µA and 9 mK, which for KI23 would flatten the low end of the temperature sweep if the sweep's 40 photons carried that current. The Fig. 7 calibration puts the KI23 sweep current nearer 0.05 µA (about 11 mK in the model).

### C-04: linear scaling in all five samples

**Claim (verbatim).** "Five different samples were used for current dependent measurements, and the linear scaling of each is presented in Fig. 7 of the Supplementary Information." (p.5)

**Internal evidence.** Fig. 7B prints m = 1.37 (KI22), 1.48 (KI26), 1.43 (KI18), 1.13 (KI31), 1.00 (KI23). Refitting the plotted points gives the same values. Weighting by the 95 % error bars gives 1.46, 1.44, 1.13, 1.46, 1.07, and forcing m = 1 raises χ² strongly for the first four. Three of five are closer to 1.5 than to 1.

**Alternatives.** Device differences (orientation, Q) could explain a spread; the statement of linear scaling would still not hold.

**Standard practice.** P-14, P-16.

**Strongest reading.** One device is linear, one near-linear, three have exponents 1.37–1.48.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7B
- **Would settle it:** an explanation of the spread, with Q(P) for each device.
- **Summary:** The paper's own fitted exponents run from 1.00 to 1.48.

### C-05: n rises to about 2 at 60 mK

**Check.** Refitted slopes of the eight Fig. 3G curves rise from 1.12 to 2.10, matching the inset.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The inset agrees with the plotted curves.

### C-06: second sample, n from 1.55 to 2.18

**Check.** No figure or table in the PDF, including the SI, shows this; no ancillary files exist.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Would settle it:** the second device's δλ²(I, T) curves.
- **Summary:** The data pointed to as SI are absent.

### C-07: crossover at Tc·Hc1/Hc2 ≈ 10 mK

**Claim (verbatim).** "The temperature at which this crossover is predicted to occur is Tc ·(Hc1 /Hc2 ) ≃ 10 mK for MoTe2" (p.5)

**Internal evidence.** Neither Hc1, Hc2 nor Tc is given.

**Literature.** [C-001] puts the crossover where the flow energy equals πkT, field H_T ≃ (T/Δ0)H0, with H0 of the order of the thermodynamic critical field, not Hc2. The crossover temperature therefore depends on the applied field or current, and the Hc1 version is its value at the largest field without vortices, with H0 in the denominator.

**Alternatives.** Not applicable.

**Standard practice.** P-23: give the Doppler energy at the measured currents.

**Strongest reading.** A crossover from |I| to I² is expected at some current-dependent temperature.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.5; C-001
- **Would settle it:** λ(0), Δ and the current density for each curve.
- **Summary:** No inputs are given and the field ratio differs from the cited theory.

### C-08: temperature dependence rules out vortex flow

**Claim (verbatim).** "the temperature dependence of the I n power law in our data can decisively rule out an alternative explanation of linear I dependence of δλ 2 due to vortex flow [45]" (p.5)

**Internal evidence.** The paper states that a vortex term grows with T; no derivation or measurement is given.

**Literature.** [C-006] studies the nonlinear Meissner effect below the field of first flux entry; in the text opened, no statement that a vortex term grows with T was found.

**Alternatives.** Trapped-flux response could change shape with T; not tested.

**Standard practice.** P-7: field-cooling at different residual fields.

**Strongest reading.** Vortex flow is not obviously expected to turn I into I².

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.5; C-006
- **Would settle it:** current sweeps after cooling in different fields.
- **Summary:** The cited work does not supply the stated vortex behaviour.

### C-09: controls support an intrinsic origin

**Claim (verbatim).** "The absence of a similar effect in the control materials under identical measurement conditions further supports its intrinsic origin in the MoTe2 superconductor." (SI A)

**Internal evidence.** Fig. 6: Al and NbSe2 stay near 1 ppm while MoTe2 rises to 15 ppm. This excludes an artefact of the chain or of the bare Nb resonator.

**Alternatives.** Heating within the MoTe2 device, and contact weak links, are specific to the MoTe2 samples in a way the controls do not probe: a gapped sample with no temperature dependence here cannot reveal a temperature rise.

**Standard practice.** P-6, P-20.

**Strongest reading.** The effect originates in the MoTe2-terminated device, not in the measurement chain.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2A, 6
- **Would settle it:** a control with similar thermal response and contacts.
- **Summary:** Controls localize the effect to the MoTe2 device, not to intrinsic nodal physics.

### C-10: fits restricted below higher-order nonlinearity

**Claim (verbatim).** "Data and fits are restricted to powers well below the onset of higher-order nonlinearities." (Fig. 7 caption)

**Internal evidence.** No criterion for the onset is given. Low-power points are also removed by a rule based on error bar against step size (SI B); Fig. 7A shows 14, 18 and 34 points for KI18, KI26 and KI22 where Fig. 7B shows 6, 11 and 18.

**Standard practice.** P-8, P-17: state both cuts and show the exponent against window.

**Strongest reading.** A window was chosen.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7, SI B
- **Would settle it:** the numerical cuts and m over other windows.
- **Summary:** No onset criterion or excluded-point count is given.

### C-11: currents inferred by input-output theory

**Claim (verbatim).** "(B) its corresponding current I, inferred using input-output theory (see Methods)." (Fig. 7 caption)

**Internal evidence.** By Eq. 13, I²/P = 8Q_l²/(ω0 L0 Q_c). At matched δf/f, the plotted axes give I²/P = 2.8×10⁻⁵ (KI26), 0.055 (KI22), 14 (KI23), 79 (KI18) and 140 A²/W (KI31), a spread of 5×10⁶. This requires Q_l²/Q_c ≈ 2×10⁻⁴ for KI26 and 0.4 for KI22, against about 10³ for KI31; a resonator with Q above 10⁴, as the text indicates (p.5), cannot give the small values. Also, δf/f in Fig. 7A goes as P^0.46–0.58, near the square root. The 7B points are 7A points with I going as P^0.34–0.46, so exponents above 1 come from how Q varies with power, which is not reported.

**Alternatives.** The Fig. 7A power axis may be referred to different points for different devices (unapplied attenuation). That would reconcile the currents but not be what the caption says; the stated 60–80 dB attenuation (Fig. 4) spans only a factor of 100.

**Standard practice.** P-5, P-15: Q_l, Q_c and on-chip power per device.

**Strongest reading.** Currents for some devices may be right; the set is not mutually consistent.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7A, 7B, Eq. 13
- **Would settle it:** a table of Q_l(P), Q_c, attenuation and P for each device.
- **Summary:** Powers and currents in Fig. 7 cannot both satisfy Eq. 13 with resonator-like Q.

## Group C summary

- Verdicts: 3 Supported, 1 Partially Supported, 4 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-03
- Registry changes made in this phase: none
