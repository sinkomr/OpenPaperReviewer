# Group D: Voltage-state operation, self-heating and bandwidth

Passages re-read: p. 3 col. 2 – p. 5 col. 2; Fig. 4 viewed at 110 dpi and at 220 dpi. Reference read for this group: Hazra et al. 2010 [C-007] (not cited by the paper).

### D-01: I–V curves at three flux values

**Check.** Fig. 4(a,b) show, for the 160 nm sensor at 1.6 K in exchange gas: at 0.36 Φ0 a single kink near 80 µA, no hysteresis; at 0.25 Φ0 a transition near 115 µA followed by a section where It falls as Vt rises (≈115 to ≈112 µA between ~5 and ~90 µV), with up and down sweeps overlapping; at 0.15 Φ0 jumps and a small up/down difference. The text matches the panels.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-02: Negative differential resistance is not an RCSJ feature of a current-biased SQUID

**Claim (verbatim).** "Negative differential resistance is not a feature of a current-biased SQUID within the RCSJ model, implying a different origin for the observed transport characteristic." (p. 4)

**Internal evidence.** The argument is: the long, narrow leads make the SQUID effectively current-biased at the Josephson frequency (ref 39), and a current-biased RCSJ SQUID has a monotonic I–V. No RCSJ simulation with the nSOT's parameters (Ic, Rn, C, loop inductance, lead impedance) is shown, and βC is not estimated, so the reader cannot check that no RCSJ regime (e.g. LC resonances in the loop, which can give structure in dc SQUID I–V curves) produces the observed shape.

**Literature.** Hazra et al. [C-007] state that for lateral junctions such as constrictions "the geometrical capacitance is too small" for the RCSJ capacitance to explain hysteresis, and model weak-link µSQUIDs with a thermal hot-spot description; that supports the paper's direction. Ref 6 [C-002] used βC to describe SOT hysteresis qualitatively. Ref 4 [C-001] attributed the negative differential resistance in its circuit to current flowing through the shunt; the present paper removes that circuit effect by plotting It against Vt = (Iin − It)Rs. Refs 38–39 were not opened.

**Alternatives.** Inductance-related resonances or a non-sinusoidal current–phase relation of long Dayem bridges could alter the I–V; not discussed.

**Strongest reading.** For an overdamped, current-biased SQUID without resonances, the RCSJ I–V has no negative slope, so the observed slope points to another mechanism; that the nSOT falls in this regime is argued, not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4 col. 2; C-007
- **Would settle it:** an RCSJ (or Dayem-bridge) simulation with the measured Ic, Rn and estimated L, C, showing whether any negative slope arises.

### D-03: Transient overshoot and ≳10 µs relaxation in the voltage state

**Check.** Fig. 4(c) at 1.59 K, 0.25 Φ0: for the 110 µA step (current state) It rises in a few µs to a flat value with no overshoot; for 118 and 127 µA It peaks near ~6–7 µs and relaxes to a lower value over ~10–20 µs. The current-state step is a good control that the overshoot is not a response artefact of the readout (P-7). The ~50 kHz instrument bandwidth (time constant ~3 µs) is stated (P-25).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-04: Negative differential conductance results from self-heating

**Claim (verbatim).** "Time-domain measurements reveal that the regime of negative differential conductance results from self-heating rather than the intrinsic nonlinearity of junctions" (Abstract, sentence 6)

**Internal evidence.** Fig. 4(d,e): the It values sampled 7.5 µs after each step ("transient") rise and then saturate with no negative slope, while the steady-state curve (black, 1.59 K) shows the negative slope. Transient curves measured at bath temperatures from 1.59 to 1.85 K form a family that the steady-state curve crosses from the 1.59 K curve to the ~1.85 K curve as the bias rises. This is what self-heating predicts: dissipation in the voltage state warms the tip, lowering Ic and It over a thermal time. The evidence is direct and well designed (the current-state step in Fig. 4(c) is a control). Limits: one sensor, one flux (0.25 Φ0), one bath temperature, in exchange gas; and the "transient" is sampled at 7.5 µs, only a little after the readout settles (~3 µs time constant) and within the relaxation, so it is partly heated already. That makes the negative slope's absence a conservative test, but also means the "intrinsic" I–V is not measured. The abstract generalizes to "the regime" in nSOTs; the body says "strongly suggests".

**Literature.** Self-heating hot spots in superconducting microbridges are established (Skocpol et al. 1974 [C-008, metadata only]; Hazra et al. 2010 [C-007], full text, for weak-link µSQUIDs); the paper cites only ref 40 (not opened). The interpretation fits this established physics.

**Alternatives.** (i) Readout ringing: excluded by the current-state step. (ii) Slow electrical relaxation in the bias circuit (Rs, SSAA input inductance): an L/R time with L of order nH–µH and |Rs + Rd| of order 1 Ω is ns–µs, too short for ≳10 µs unless the circuit is very close to instability; not discussed but unlikely. (iii) Flux creep/vortex motion in the leads: would not depend on bath temperature as the family in Fig. 4(d) does; not excluded explicitly. No thermal model (heat capacity, thermal conductance, expected time constant) is given to show that 10 µs and 250 mK are quantitatively consistent.

**Standard practice.** P-11: one kind of measurement (time-domain) supports the mechanism; the bandwidth data (D-07) are a second, related line but are not shown to share the cause. P-17, P-31: a single sensor and flux.

**Strongest reading.** For one 160 nm sensor at 0.25 Φ0 in exchange gas, the negative differential conductance develops over ≳10 µs after a bias step and its steady state matches the fast response at bath temperatures up to ~1.85 K, which is strong evidence that it arises from self-heating in that sensor; generality across sensors and flux is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c–e), pp. 4–5; C-007
- **Would settle it:** the same transient/steady-state comparison on several sensors and fluxes, with a simple thermal model reproducing the time constant and temperature rise.

### D-05: Tip heats by up to 250 mK

**Claim (verbatim).** "Evidently, the tip heats by as much as 250 mK under typical operating conditions." (p. 5)

**Internal evidence.** The method (intersection of the steady-state curve with transient contours of known bath temperature) is reasonable. In Fig. 4(d), the steady-state curve at the highest bias (~122 µA) reaches ~112.3 µA, close to the lowest (1.85 K) transient curve at ~112 µA, so the estimate sits at the edge of the calibration range (1.85 − 1.59 = 0.26 K): the stated maximum equals the range covered, and a larger rise at higher bias could not be read. Because the transients are themselves partly heated at 7.5 µs (D-04), the inferred rise is relative to that partly heated state and may underestimate the true rise above the bath. The bath thermometer and its relation to the tip (P-28) are not described, and the data were taken in He exchange gas (0.5–2 mbar), whereas the bandwidth data were in vacuum, where the paper expects more heating; "typical operating conditions" is not defined.

**Alternatives.** As in D-04.

**Strongest reading.** In exchange gas, at 0.25 Φ0, the tip of one sensor warms by about 0.25 K at biases up to ~122 µA, at the edge of the calibrated range; the value is a lower-range estimate without uncertainty.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(d,e), p. 5 col. 1
- **Would settle it:** transient curves over a wider bath-temperature range (and in vacuum), with an uncertainty on the intersection.

### D-06: Self-heating should add hysteresis even for βC ≲ 1

**Check.** Stated as a prediction ("should"; "may be responsible"). It follows from the observed slow thermal relaxation (D-03, D-04) and agrees with the established result that hysteresis in weak-link µSQUIDs is thermal [C-007]. As written, it is a reasonable expectation.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-07: 3 dB roll-off at a few kHz, far below the readout bandwidth

**Claim (verbatim).** "We observe pronounced roll-off in the transfer function with a 3 dB point of a few kHz, far below the bandwidth of our readout electronics." (p. 5)

**Internal evidence.** Fig. 4(f): three working points in the negative-slope regime, in vacuum; arrows at ≈2.5, ≈5 and ≈7 kHz. The readout bandwidth is ~50 kHz from the time-domain section (p. 4). The current noise (Fig. 4(g)) rolls off similarly while the referred flux noise (Fig. 4(h)) stays flat, which places the roll-off before the amplifier noise enters, i.e. in the sensor's response, and argues against a frequency-dependent drive in the wire. The wire field calibration and drive amplitude are not given (P-23, P-26) but are not needed for a relative roll-off.

**Strongest reading.** As written, for these working points.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(f–h), p. 5 col. 1

### D-08: Self-heating leads to dramatically reduced measurement bandwidth

**Claim (verbatim).** "the regime of negative differential conductance results from self-heating … leading to dramatically reduced measurement bandwidth." (Abstract, sentence 6)

**Internal evidence.** The roll-off (D-07) is measured only at negative-slope working points and only in vacuum. No bandwidth is shown at a positive-slope working point, in exchange gas, or at a different bath temperature, which would test whether the roll-off tracks heating. In Fig. 4(f) the product of low-frequency gain and cut-off is roughly constant (≈0.75 mA/Φ0 × 2.5 kHz, ≈0.35 × 5 kHz, ≈0.25 × 7 kHz, all ≈1.8 mA Φ0⁻¹ kHz, read from the figure), the signature of a single-pole feedback loop approaching instability: the working points nearest the ∂It/∂Vt = −1/Rs boundary have the most gain and the least bandwidth. Electrothermal feedback produces this, consistent with the paper; but the same signature would come from any slow internal variable coupled to dissipation, and the paper does not model it. The ~10 µs relaxation in exchange gas (D-03) corresponds to ~16 kHz; a slower thermal time in vacuum is plausible but not shown.

**Literature.** Thermal hot-spot dynamics in weak links [C-007] give slow, heating-dominated responses; this supports plausibility.

**Alternatives.** (i) Electrical L/R dynamics of the bias loop near instability: kHz would need |Rs + Rd| extremely small for nH–µH inductance; unlikely but not excluded quantitatively. (ii) Heating by the ac wire current: the vacuum choice was meant to minimize parasitic thermal signal, but no control (wire drive with the tip retracted, or at a flux with zero transfer function) is shown (P-27).

**Standard practice.** P-9, P-11: an interpretation of a bandwidth limit as thermal should be tested by changing the thermal coupling or working point and showing that the bandwidth follows.

**Strongest reading.** At negative-slope working points in vacuum, the sensor's response is limited to a few kHz, with a gain-bandwidth trade-off consistent with electrothermal feedback; that self-heating is the cause, and that bandwidth is reduced relative to other working points, is inferred but not measured.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: Fig. 4(f–h), p. 5 col. 1
- **Would settle it:** the frequency-dependent transfer function at positive-slope working points and in exchange gas, for the same sensor.

### D-09: Flux noise independent of working point

**Check.** Fig. 4(h): above ~300 Hz the three inferred flux-noise spectra overlap at ~0.15–0.25 µΦ0 Hz−1/2, despite transfer functions differing by ~3× (Fig. 4(f)) and current noise by ~2× (Fig. 4(g)). This is as stated, and consistent with input-flux-noise-limited operation in this band. Below ~100 Hz the curves separate somewhat and have spurs; the claim applies to the flat region.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-10: Calibration depends sensitively on self-heating

**Claim (verbatim).** "We also find that nSOT sensitivity calibration depends sensitively on tip self-heating" (p. 5, summary)

**Internal evidence.** Fig. 4(f) shows that at negative-slope working points the transfer function at kHz is lower than at low frequency, so a dc calibration overstates kHz sensitivity there; the advice to calibrate at the measurement frequency (p. 5) follows. That the dependence is on self-heating rests on D-08.

**Strongest reading.** At negative-slope working points the transfer function is frequency dependent above ~1 kHz, so calibration must be done at the measurement frequency; the link to self-heating is inferred.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-08
- **Basis:** paper: Fig. 4(f), p. 5 col. 1
- **Would settle it:** as for D-08.

### D-11: Self-heating induces hysteresis

**Claim (verbatim).** "tip self-heating, which both induces hysteresis and limits the sensor bandwidth." (p. 5, summary)

**Internal evidence.** The body says only that self-heating "may be responsible for the weakly hysteretic behavior shown in Fig. 4(a,b)" (D-06). No measurement tests the cause of the hysteresis at 0.15 Φ0 (e.g. sweep-rate dependence, exchange-gas pressure or bath temperature). The summary states as a finding what the body offers as a possibility.

**Literature.** Thermal hysteresis is established for weak-link µSQUIDs [C-007], which makes the statement plausible.

**Strongest reading.** Self-heating plausibly contributes to the weak hysteresis at 0.15 Φ0; not shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5 col. 1 ("may be responsible"), Fig. 4(a,b); C-007
- **Would settle it:** hysteresis width at 0.15 Φ0 versus sweep rate and exchange-gas pressure.

## Group D summary

- Verdicts: 5 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04, D-08 (E-02)
- Registry changes made in this phase: none
