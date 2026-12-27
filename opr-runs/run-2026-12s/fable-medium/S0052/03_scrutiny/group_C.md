# Group C: Field-dependent SAW transmission (Fig. 3)

### C-01: Differential transmission computed in linear units

**Claim (verbatim).** "To ensure a physically meaningful comparison, the measured transmission coefficients were first converted from logarithmic (dB) units into linear transmission coefficients before calculating the differential transmission." (p. 6)

**Internal evidence.** The text says the reference is subtracted from the bilayer in linear units and the result is shown in dB "exclusively for visualization purposes". Away from the peak, Figs. 3(a) and 3(b) have the same height, so the linear difference there is close to zero, and the logarithm of a value close to zero is a large negative number, undefined where the difference is negative. Fig. 4 instead shows a baseline at 0.00 ± 0.05 dB with excursions below zero, and Fig. 3(c) a floor at 0 dB. A baseline at 0 dB is what a ratio of the two transmissions gives, that is a difference of the dB values. The plotted ΔS21 is therefore not the quantity the text describes, or a step is missing. Whether amplitude or power was used is not said.

**Literature.** Normalized transmission is the usual presentation [C-001].

**Alternatives.** An offset added before taking the logarithm would also give a 0 dB baseline; none is described.

**Standard practice.** The formula for the plotted quantity (P-2), with the raw traces (P-9).

**Strongest reading.** A bilayer-against-reference comparison was made and plotted on a dB scale whose zero means "no difference".

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6; Fig. 3(c); Fig. 4
- **Would settle it:** The formula for ΔS21 and the two raw field sweeps it was computed from.
- **Summary:** A linear difference that is near zero off resonance cannot give the 0 dB baseline plotted in Figs. 3(c) and 4; the plotted quantity is undefined.

### C-02: dB-to-power relation

**Check.** P = 10^(dB/10) is the definition of a power ratio in decibels. The citation range [1-12] is not needed for it. The reference power for the positive dB values plotted is not stated (see A-07).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The relation is the definition of the decibel for a power ratio.

### C-03: Field-dependent modulation in the bilayer

**Check.** Fig. 3(a) shows the ridge near 3.5 GHz rising from about 10 dB at the ends of the field range to about 12.5 dB (± 1 dB) in a hump near the middle. That is a field-dependent modulation near the 11th-harmonic frequency, as stated. It is one map of one device; the perspective plot allows only rough reading. Whether the signal is acoustic is a separate matter (A-06).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 3(a) shows a field-dependent rise of about 2.5 dB in the ridge near 3.5 GHz.

### C-04: Transmission maximum agrees with the Kittel curve

**Claim (verbatim).** "The close agreement between the experimental transmission maximum and the calculated resonance curve demonstrates that the observed modulation is directly associated with resonant magnetization dynamics." (p. 6)

**Internal evidence.** At 3.52 GHz the paper's Kittel parameters give a resonance field of 222 Oe; the peak in Fig. 4 is at 221 ± 2 Oe and the FMR dip in Fig. 2(a) at 218 ± 5 Oe. The positions agree at this one frequency. The blue curve in Fig. 3(a) cannot be read quantitatively from the perspective plot: across 3.4 to 3.7 GHz the Kittel field moves from 207 to 244 Oe, and the figure does not let a reader check that the maximum follows it. The widths do not agree: about 10 Oe for the transmission peak in Fig. 4 against about 130 Oe for the FMR line in Fig. 2(a). No uncertainty is carried into the predicted field (P-4).

**Literature.** In Ni/LiNbO3 the SAW-driven linewidth is "very similar to those from waveguide FMR experiment" [C-004], and earlier work found it larger [C-001]. A feature thirteen times narrower than the FMR line is not what that work reports.

**Alternatives.** Any coupling to the Co film's FMR, acoustic or electromagnetic, would put a feature at the same field (see C-09).

**Standard practice.** Tracking the feature along the Kittel curve over several frequencies (P-27).

**Strongest reading.** At 3.52 GHz the transmission maximum lies at the film's FMR field within a few Oe.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a), 2(b), 3(a), 4; C-004
- **Would settle it:** A 2D colour map of ΔS21 against field and frequency with the Kittel curve overlaid, and line cuts at several frequencies.
- **Summary:** The peak field matches the Kittel field at one frequency (221 against 222 Oe), but the peak is about 13 times narrower than the FMR line and tracking is not shown.

### C-05: No field dependence in bare LiNbO3

**Check.** Fig. 3(b) shows a ridge of constant height over the field range, with no visible structure. One reference device, one map; the noise level is not given, and the field range and frequency window are those of Fig. 3(a). As an observation it is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 3(b) shows a field-independent ridge for the bare delay line.

### C-06: The effect needs the ferromagnetic layer

**Check.** The feature is present with the Co film (Fig. 3a) and absent without it (Fig. 3b), which shows that the substrate alone does not produce it and that the film is needed. The claim says no more than that. It rests on one device of each kind, and on the two devices being otherwise alike, which is not documented; Fig. 3(a) and 3(b) have the same off-resonance height, which is consistent with it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The feature appears with the Co film and not on the bare substrate, so the film is needed for it.

### C-07: Enhancement originates solely from phonon–magnetization interaction

**Claim (verbatim).** "A systematic comparison between the Co/LiNbO3 bilayer and the bare LiNbO3 substrate demonstrates that the observed transmission enhancement originates solely from the dynamic interaction between propagating phonons and coherent magnetization precession." (Abstract, sentence 4)

**Internal evidence.** The comparison is Fig. 3(a) against Fig. 3(b): the feature needs the Co film (C-06). That is one step short of the claim. A bare substrate removes the film altogether, so it removes every route by which the film could change S21, not only the magnetoelastic one. The comparison is between one device of each kind, at one harmonic; "systematic" is not borne out by a series.

**Literature.** Work that attributes a transmission feature to magnetoelastic coupling uses the dependence on field angle, which separates it from other couplings [C-001, C-002, C-004]. That test is absent and θ is not given (A-05).

**Alternatives.**
1. Electromagnetic coupling to the film's own FMR: radio-frequency fields of the IDTs and feed lines drive the conducting magnetic film directly, and the film's response changes the electromagnetic feedthrough at the Kittel field. A bare substrate cannot show this. The gate cannot be relied on to exclude it: as stated it does not contain the acoustic arrival, so what was gated is not known (A-06).
2. A device-to-device difference: nothing shows the two delay lines are matched.
3. A feature of the subtraction (C-01).
Nothing in the paper excludes 1.

**Standard practice.** A control that keeps a metal film but removes the magnetism (a non-magnetic film of similar conductivity), or the angular dependence, or the phase of S21 (P-6, P-8, P-12).

**Strongest reading.** The transmission feature requires the Co film.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3(a), 3(b); p. 3 (gate); p. 6; C-001; C-004
- **Would settle it:** The same measurement with a non-magnetic metal film of the same size, and with the field at 0°, 45° and 90° to k_SAW.
- **Summary:** The bare-substrate control shows the feature needs the Co film; it cannot show that the cause is magnetoelastic and not another film-mediated coupling.

### C-08: Localized enhancement in the differential map

**Claim (verbatim).** "A highly localized enhancement of the transmitted acoustic signal appears only within a narrow magnetic-field and frequency window centered at the ferromagnetic resonance condition." (p. 6, Fig. 3c)

**Internal evidence.** Fig. 3(c) shows a raised region of about 2 to 3 dB near the centre of the map on a floor at 0 dB, with a wider low plateau around it; Fig. 4 shows a 3.8 dB peak at 221 Oe. A localized feature is shown. Three things do not fit together. In Fig. 3(a) the hump extends over several tens of Oe of the 160 to 320 Oe axis, while the peak in Fig. 4 is about 10 Oe wide with feet at 212 and 228 Oe. The 11th-harmonic peak is about 10 dB in Fig. 3 and about 7.7 dB in Fig. 1(b). And the plotted ΔS21 is not defined (C-01). That the signal is acoustic depends on A-06.

**Literature.** None needed.

**Alternatives.** As C-07.

**Standard practice.** A map readable in two dimensions with a colour scale, and consistent line cuts (P-15, P-17).

**Strongest reading.** In the bilayer-minus-reference comparison, a positive feature of a few dB appears near 3.5 GHz and 220 Oe and nowhere else in the window measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** A-06
- **Basis:** paper: Fig. 1(b), 3(a), 3(c), 4
- **Would settle it:** The line cut of Fig. 3(a) at 3.52 GHz plotted on the axes of Fig. 4.
- **Summary:** A localized positive feature is shown, but its field width differs between Fig. 3(a) and Fig. 4, and whether the signal is acoustic is not established.

### C-09: Artifacts, crosstalk and substrate excluded

**Claim (verbatim).** "The comparison between Figs. 3(a) and 3(b) therefore demonstrates that the observed transmission enhancement cannot be attributed to instrumental artifacts, electromagnetic crosstalk, or intrinsic properties of the LiNbO₃ substrate." (p. 7)

**Internal evidence.** The comparison excludes the substrate (C-05, C-06) and those instrumental effects that would be the same in both devices. It does not test electromagnetic crosstalk that passes through the Co film: the reference has no film. The gate, which is the paper's protection against crosstalk, is at 145 ns for a 4.2 mm line whose acoustic delay is about 1.07 μs (A-06), so on the paper's own numbers the gated window closes long before the surface wave arrives. Direct crosstalk arrives near zero delay, also outside the stated window, so what the window contained is not identified and the gate cannot be relied on to have removed crosstalk.

**Literature.** Gating at the acoustic delay is how crosstalk is removed [C-001].

**Alternatives.** Field-dependent electromagnetic feedthrough via the film's FMR (C-07, alternative 1). Interference between such a feedthrough and any other signal can raise or lower |S21|, so a peak is as possible as a dip.

**Standard practice.** Time-domain data, gate-position dependence, and a non-magnetic film control (P-8, P-10, P-22).

**Strongest reading.** The substrate alone is excluded as the origin.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-06
- **Basis:** paper: p. 3 (gate, delay line); Fig. 3(a), 3(b); C-001
- **Would settle it:** The feature's dependence on gate position in the time domain, and a non-magnetic film control.
- **Summary:** The bare-substrate comparison excludes the substrate only; crosstalk through the Co film is untested, and the stated gate does not select the acoustic arrival.

## Group C summary

- Verdicts: 4 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04 (D-05), C-08 (E-01, E-05)
- Registry changes made in this phase: none
