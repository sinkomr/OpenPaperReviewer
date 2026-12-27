# Phase 3: Group F — Oscillations (Fig. 6)

### F-01: Regular ripple in the Py stack

**Claim (verbatim).** "In these data, the oscillation behavior is well defined and exhibits regular periodicity." (Results, p. 14; Fig. 6(a)-(c))

**Internal evidence.** Digitized from the embedded figure after removing a smooth background: all three Py traces carry a ripple of about 0.13–0.17 Ω peak to peak with a period of about 4.3–4.4 kOe (±0.2) from 4 to 66 kOe. It is visible by eye and in the offset copies. A second reading in Phase 7 gave the same period and about 0.11–0.16 Ω from the marker edges; the plot markers limit the accuracy.

**Literature.** No cited work reports it.

**Alternatives.** What produces the ripple is a separate question (F-05). This verdict covers only the presence and regularity of the structure in the plotted data.

**Standard practice.** One sweep per panel and no repeats are shown, so reproducibility is not established (P-12).

**Strongest reading.** The plotted traces show a regular ripple in resistance against field.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The plotted Py traces carry a regular ripple of about 4.3 kOe period.

### F-02: Irregular ripple in the Pt stack

**Check.** Digitized: peak to peak about 0.006–0.011 Ω (about 12–22 ppm), with no period common to the three directions. The traces have correlated humps spanning many points, but with one sweep each their reproducibility is unknown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The Pt traces show structure without a common period.

### F-03: Independence of field direction

**Check.** In Py the period (about 4.3 kOe) and size are similar for the three directions. In Pt the three traces differ in shape, period and size (0.006 to 0.011 Ω), and without repeats one cannot tell direction dependence from run-to-run change.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Would settle it:** Repeated sweeps per direction with spectra compared.
- **Summary:** Similar period and size in Py; the Pt traces differ between directions.

### F-04: Why Pt differs

**Claim (verbatim).** "This difference arises from the significantly lower AMR amplitude, as the signal is generated primarily by interfacial effects involving IrMn3 and Pt atoms rather than by an ferromagnetic contribution." (Results, p. 14)

**Internal evidence.** The Pt AMR amplitude is about 0.004 Ω (Fig. 3(f), 10 K, 70 kOe). If the signal reflects magnetization direction through AMR, rotation can change R by at most this. The ripple in Fig. 6(d)-(f) is 0.006–0.011 Ω peak to peak. The AMR at 300 K was not measured, which limits this comparison.

**Literature.** None.

**Alternatives.** Temperature wander (about 10–18 mK suffices, from the mean slope of 0.63 Ω/K between 10 and 300 K), electronic noise or pickup aliased by the sweep.

**Standard practice.** The detection mechanism should be able to produce the signal size (P-10).

**Strongest reading.** The Pt trace is smaller and less regular than the Py trace.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(f), Fig. 6(d)-(f)
- **Would settle it:** Pt-stack AMR amplitude at 300 K and the ripple on repeated sweeps.
- **Summary:** The Pt ripple exceeds the whole Pt AMR measured at 10 K; the 300 K AMR was not measured.

### F-05: Spontaneous oscillations under DC bias

**Claim (verbatim).** "the oscillations to which we refer are a spontaneous periodic or quasi-periodic variation in the measured electrical resistance that develops under direct current (DC) electrical polarization" (Results, p. 14)

**Internal evidence.** The only data are resistance against a swept field, one sweep per panel, one current (0.1 mA), one temperature (300 K). No time trace at fixed field, spectrum, current series, sweep-rate change, repeat or control is shown. A ripple against field under a constant sweep is also a ripple against time. Smooth sweeps at 10 K and 0.1 mA (Fig. 3) and at 75 and 300 K and 0.05 mA (Fig. 4) would have shown such a ripple (D-04, E-03). That speaks against a disturbance present in every run, but temperature, current and possibly device differ, so these are not matched controls. The current density is not given; with a 16 nm metal thickness, 0.1 mA reaches 10⁷ A/cm² only if the conductor is narrower than about 60 nm, and no patterned constriction is described.

**Literature.** Reported spin-torque self-oscillators are identified by microwave emission above a threshold current [C-032], and in micromagnetic simulations of a Pt/Py constriction the threshold rises with field [C-030] and is of order 10⁸ A/cm² (estimated here from its current-density map and mA thresholds); current-driven rotation in Mn3Sn acts below 2×10⁷ A/cm² [C-031]. Precession at 70 kOe would be near 200 GHz (about 28 GHz/T), so a DC reading averages over it; it would not trace it out against field.

**Alternatives.** Temperature-regulation wander (about 0.25 K peak to peak would give the Py ripple, using 0.6 Ω/K from Fig. 4), mains or digital aliasing, source or voltmeter range effects, field-ramp pickup. None is tested.

**Standard practice.** Self-oscillation is shown by a time- or frequency-resolved signal with a current threshold (P-17).

**Strongest reading.** A field sweep at 0.1 mA and 300 K shows a ripple in resistance, of unknown origin.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 4, 6, p. 14; C-030; C-031; C-032
- **Would settle it:** Repeat at zero-excitation-equivalent low current, several currents and both polarities, several sweep rates and at fixed field against time, with a non-magnetic resistor or IrMn3-free film and logged temperature; then look for a microwave spectrum.
- **Summary:** Nothing shows the ripple needs the current or is a magnetic oscillation rather than a measurement effect.

### F-06: Onset with current and temperature

**Claim (verbatim).** "The present measurements indicate a current- and temperature-dependent onset of the oscillatory regime" (Results, p. 14)

**Internal evidence.** At 0.1 mA the ripple is in the 300 K sweeps (Fig. 6) and not in the 10 K sweeps (Fig. 3(c),(e)). At 300 K it is not in the 0.05 mA sweeps (Fig. 4(e)), nor at 75 K (Fig. 4(c)). But the Py stack reads about 567–576 Ω at 300 K in Fig. 4 and 506–515 Ω in Fig. 6, so these may be different devices or states; there is one sweep each and no intermediate current or temperature. The paper says no critical current can be determined.

**Literature.** None.

**Alternatives.** Presence or absence can follow from the run or device rather than from current or temperature.

**Standard practice.** Onset needs a controlled parameter series.

**Strongest reading.** The ripple is visible in the 300 K, 0.1 mA sweeps and not in the other sweeps shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4, 6, p. 14
- **Would settle it:** A map of ripple amplitude against current and temperature on one device at fixed sensitivity.
- **Summary:** The ripple appears only in the 300 K, 0.1 mA sweeps; an onset set by current and temperature is not shown.

### F-07: Intensity scales with current

**Claim (verbatim).** "The intensity of the oscillations is found to scale with the applied DC current." (Conclusion, p. 15)

**Internal evidence.** The oscillation figure (Fig. 6) uses one current. The results section states that "A systematic current-dependent study would be required to establish the threshold current and the scaling of oscillation frequency and amplitude with IDC." The 0.05 mA sweeps of Fig. 4 show no ripple, but the Py stack reads a different resistance there, so this is not a current series on one device; presence at one setting and absence at another is not a scaling.

**Literature.** None cited for this.

**Alternatives.** Not applicable: the dependence itself is not measured.

**Standard practice.** A scaling statement needs a series of values (P-8).

**Strongest reading.** A ripple is seen at 0.1 mA and not in the 0.05 mA sweeps.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 14, Figs. 4, 6
- **Would settle it:** Ripple amplitude at five or more currents and both polarities on one device.
- **Summary:** No current series exists, and the paper says such a study is still required.

## Group F summary

- Verdicts: 2 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01, F-02, F-03, F-05
- Registry changes made in this phase: none
