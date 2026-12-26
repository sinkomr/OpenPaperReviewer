# Group A: observations

### A-01: Transverse attenuation rises towards Tc

**Claim (verbatim).** "We observed an increase in the in-plane transverse ultrasonic attenuation coefficient as the temperature approached Tc ." (Abstract)

**Internal evidence.** Figs. 1(a) and 2(a) show the rise at 150, 121, 72 and 40 MHz, far above the scatter. Temperature differences remove any constant background: from 14 K to 1.7 K the rise divided by f^2 is 0.40, 0.49, 0.42, 0.53 dB/m/MHz^2 (150 to 40 MHz; computed from the figure's marker positions).

**Literature.** Lupien et al. report a large normal-state attenuation of this mode (their T110) below 4 K [C-001].

**Alternatives.** An instrumental background would not scale as f^2 nor break at Tc.

**Standard practice.** Sound for the temperature dependence; the absolute zero is not established (P-16).

**Strongest reading.** As written, for the (C11−C12)/2 mode. "In-plane transverse" also fits C66, which does not rise.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1(a), 2(a); C-001
- **Summary:** The temperature-dependent rise of the (C11−C12)/2 attenuation is clear and scales roughly as frequency squared.

### A-02: Size of the increase

**Claim (verbatim).** "…increase in ∆αT from approximately 4000 dB/m at 15 K to about 16000 dB/m near Tc = 1.42 K." (p. 2)

**Internal evidence.** The vector data of Fig. 1(a) give a median of 4560 dB/m at 14.5 K and 13,800 dB/m at 1.45 K; the highest single markers are about 15,200. The difference, about 9,200 dB/m, is the meaningful number. Fig. 1's caption says the traces are offset, so neither end value is a measured change from a stated reference.

**Literature.** Pulse-echo work usually fixes only relative attenuation [C-001].

**Alternatives.** Not applicable.

**Standard practice.** A change should be quoted with its reference point (P-3, P-5).

**Strongest reading.** αT rises by about 9,000 dB/m at 150 MHz between 15 K and Tc.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(a) and caption
- **Would settle it:** Quote the change and state the zero of the plotted values.
- **Summary:** The rise is about 9,200 dB/m; the quoted end values carry a plotting offset and the peak value is rounded upward.

### A-03: No increase in the other modes

**Claim (verbatim).** "No significant increase was observed in ∆α11 , ∆α44 , or ∆α66 ." (p. 2)

**Internal evidence.** α66 changes by about 50 dB/m (335 at 14.5 K, 384 at 1.45 K) and α44 by about 300 dB/m without a comparable peak. α11 does rise, from 2970 to 3570 dB/m, with a sharp drop below Tc that is visible in Fig. 1(a).

**Literature.** Lupien et al. find that the L100 (C11) and T110 ((C11−C12)/2) viscosities have nearly the same amplitude and temperature dependence, about 1000 times T100 (C66) [C-001].

**Alternatives.** A B1g strain coupling predicts a rise in α11 as well, because a [100] longitudinal wave carries the same ε_x2−y2 as the [110] transverse wave. With equal coupling, α11/αT = (vT/v11)^3 = (2.94/6.28)^3 = 0.103 (velocities from [C-001]). From 9,240 dB/m at 150 MHz this is about 950 dB/m, or 490 dB/m at 108 MHz (about 270 dB/m if the paper's own CT is used for vT). Observed: 600 dB/m. [C-001] also finds the L100 and T110 viscosities nearly equal in size.

**Standard practice.** The comparison across modes is a good control (P-7), but it needs a number (P-20).

**Strongest reading.** α66 is essentially flat, α44 shows no comparable peak, and α11 shows a smaller but clear anomaly of the size a B1g coupling predicts.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1(a); C-001
- **Would settle it:** Plot Δα11 on its own scale and compare with the B1g prediction.
- **Summary:** α66 is flat, but α11 rises by about 600 dB/m, which is what a B1g strain coupling predicts.

### A-04: CT hardens to Tc, then softens

**Check.** Figs. 1(b), 2(b) and 2(d) show the hardening and the kink at Tc (about 0.2 % scale bar). Two-component studies discuss the same modes [C-004, C-007]. The absolute value is treated in A-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1(b), 2(d)
- **Summary:** The relative temperature dependence of CT is shown directly.

### A-05: Absolute value of CT

**Claim (verbatim).** "Panels (c) and (d) show the temperature dependence of the change in the ultrasonic attenuation coefficient ∆αT and the elastic constant CT , respectively, measured at an ultrasonic frequency of 121 MHz" (Fig. 2 caption)

**Internal evidence.** Fig. 2(d) places CT at 3.42 to 3.45 ×10^10 J/m3 at low T and the inset at about 3.75 ×10^10 J/m3 near 270 K.

**Literature.** (C11−C12)/2 = 53.1 GPa at 4 K from resonant ultrasound [C-004]; 52(2) GPa below 4 K from pulse echo and 63(1) GPa at 300 K from resonant ultrasound [C-003]; a T110 velocity of 2.94 km/s [C-001], which with ρ = 5.96 g/cm3 gives 51.5 GPa. The paper's 34.5 GPa is lower by a factor of 1.5 (velocity 2.41 km/s). [C-003] notes that the earlier values of Matsui et al. and Okuda et al. were about a factor of 2 lower than theirs; its Table II lists 37 GPa at 250 K and 31 GPa at 4.2 K for this modulus from them, close to the paper's values. The paper therefore agrees with that earlier pulse-echo series (its refs. 28, 29 are by those first authors) and disagrees with resonant ultrasound and the other pulse-echo work.

**Alternatives.** A different crystal or temperature cannot account for 35 %. A sample-length or echo-delay calibration could; nothing about it is stated (P-15).

**Standard practice.** Compare absolute moduli with independent determinations (P-18).

**Strongest reading.** The relative changes of CT stand; the absolute scale does not agree with the more recent independent measurements. It matters little for the conclusions: with Eq. (1), τ ∝ v^3/(C∞−C0), so rescaling all moduli by 1.5 changes τ by about 1.2.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d); C-001; C-003; C-004
- **Would settle it:** Report sample length, echo delays and the velocity, and reconcile CT with 52–53 GPa.
- **Summary:** CT of 34.5 GPa disagrees with independent values of 52–53 GPa for this modulus.

### A-06: Decrease below Tc agrees with earlier work

**Check.** Lupien et al. report power-law, not exponential, decrease below Tc for all in-plane modes, including this one [C-001]. Matsui et al. (ref. 32) was not opened [C-008].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** Earlier pulse-echo work found a non-exponential decrease below Tc.

### A-07: Frequency and visibility of the CT anomaly

**Claim (verbatim).** "This behavior may reflect the enhanced sensitivity of the sound velocity at high frequencies." (p. 2)

**Internal evidence.** The preceding sentence says CT is independent of frequency except at the anomaly. Fig. 2(b) shows a kink that is clearer at 150 MHz; scatter differs strongly between traces (17 MHz is noisiest).

**Literature.** None cited.

**Alternatives.** Different noise levels or traces from different runs would give the same impression.

**Standard practice.** A frequency dependence of a velocity anomaly needs a noise estimate.

**Strongest reading.** The kink is easier to see at some frequencies. What "sensitivity" means is not said, so the sentence cannot be tested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b)
- **Would settle it:** State the velocity resolution at each frequency and the mechanism meant.
- **Summary:** Too vague to test; differing noise levels are not excluded.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
