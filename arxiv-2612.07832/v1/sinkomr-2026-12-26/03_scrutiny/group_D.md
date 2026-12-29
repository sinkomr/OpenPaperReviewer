# Group D

### D-01: Mean true gain 13.4 dB over 1.63 GHz

**Claim (verbatim).** "At 10 mK and an estimated input pump power of −47.5 dBm, we measure a mean true gain of 13.4 dB over a 1.63 GHz bandwidth"

**Internal evidence.** Fig. 5(c): smoothed true gain 11.4 ± 0.3 dB at 4.56 and 6.18 GHz, peak 14.4 ± 0.3 dB, so the 3 dB edges and the mean are as stated. Fig. 5(e) gives 14.8 dB at 5.489 GHz, 0.6 dB above the swept smoothed value.

**Literature.** Comparable earlier 3WM devices report larger gain or bandwidth [C-001, C-009]; no comparison is claimed here.

**Alternatives.** A mismatched reference path would shift true gain. The through line uses cables of the same type and length behind the same switches (IV A), and Fig. 6(a) is smooth.

**Standard practice.** Raw traces are shown (P-8). The 200 MHz average hides a ripple of several dB, with spikes to about 20 dB, which the abstract does not mention (P-9, P-16). One device, one bias point, near the switching current (220 µA against 247 µA at 4 K).

**Strongest reading.** As written, as a mean of the 200 MHz-smoothed trace of one device.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Smoothed data in Fig. 5(c) give the quoted band and mean; ripple is averaged out.

### D-02: On-off minus true gain

**Check.** The gap between the smoothed traces of Fig. 5(c) (vector paths) is about 13.7 dB at 4.56 GHz, 17.0 dB at 5.489 GHz and 19.7 dB at 6.18 GHz, following the frequency-dependent insertion loss of Fig. 6(a). The band means quoted (30.1 and 13.4 dB) differ by 16.7 dB. 16.81 dB is the insertion loss at ωq and is close to the band-mean gap, but the sentence does not hold frequency by frequency.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5(c), Fig. 6(a)
- **Would settle it:** State the value as at ωq, or give its range over the band.
- **Summary:** 16.81 dB is about the value at 5.489 GHz; across the band the difference runs about 14–20 dB.

### D-03: Simulation agreement 0.4 dB rms

**Check.** Fig. 5(c) shows close overlap in 4.56–6.18 GHz. The simulation has fitted pump power, χf, inductance scale and pump-branch network, so this is fit quality; outside the band it departs by up to about 4 dB.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Agreement holds in band for a tuned simulation.

### D-04: Simulated map reproduces measured map

**Check.** Fig. 5(a,b) agree in the main gain lobes and negative-gain arcs; a horizontal feature near 13 GHz and detail above 7 GHz differ. 'Including position and extent' is a fair qualitative statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Qualitative agreement visible, after stated adjustments.

### D-05: Adjustments attributed to device variation

**Check.** No measurement supports it: the amplifier's own cell parameters are not measured. Alternatives are bias-dependent effects, unmodelled reflections or a finger model that does not carry over.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV A, p. 6
- **Would settle it:** Uniform or short test lines from the same die or wafer position as the amplifier, or several amplifier chips.
- **Summary:** Device-to-device variation is asserted, not tested.

### D-06: Pump-line attenuation estimate

**Check.** A model-based estimate with ±2 dB, stated as an estimate everywhere. Cross-check: Ip = 29.5 µA in ~50 Ω gives I²Z/2 ≈ −46.6 dBm, within that range of −47.5 dBm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** An estimate, stated with ±2 dB in the body and Table I.

### D-07: Low pump power attributed to linewidth

**Claim (verbatim).** "We attribute the low pump power to the 250-nm linewidth of the ATL, which yields a scaling current of I2* = 1.51 mA despite the modest sheet kinetic inductance compared with previously demonstrated KI-TWPAs [32, 33]."

**Internal evidence.** C-07 supports I2*. No pump-power comparison is worked out.

**Literature.** [32] reports about −31 to −35 dBm at the input with 1 µm lines and about 30 pH/□, and a measured I* of 2.1 mA on those devices [C-003]; [33] uses I* = 2 mA and 30 pH/□ [C-004]. Power ∝ I*² accounts for about 3 dB from 2.1 mA (about 2.5 dB from 2 mA) against a 12–16 dB difference from [32]. Older 20 nm CPW devices had I* about 7 mA and about −30 dBm on-chip pump [C-003], for which the scaling is about 13 dB.

**Alternatives.** Longer line (145 mm against 8.6 cm in [32]), larger bias ratio Idc/I*, dispersion design and pump matching also set the pump power; none is separated. A rough scaling of the pump current as I*²/(Idc × length), this review's estimate, suggests that length and bias together matter more than I* against [32].

**Standard practice.** A scaling estimate including length and bias would support the attribution (P-7).

**Strongest reading.** The narrow, thin line lowers I* and therefore the required pump current relative to thick, micrometre-wide devices; it is one of several factors.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003, C-004; paper: Sec. V
- **Would settle it:** A table of I*, length, bias ratio and pump power for this and the cited devices with the expected scaling.
- **Summary:** The narrow cross-section contributes, but I*² scaling against the measured 2.1 mA of [32] gives only about 3 dB of a 12–16 dB difference.

## Group D summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-04
- Registry changes made in this phase: none
