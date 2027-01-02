# Group B: Raw transmission and waveforms

### B-01: ohmic transmission falls with frequency

**Check.** Fig. 2(a) shows a fall from about 0.59 % near 0.3 MHz to 0.11–0.23 % at 50 MHz for all six offsets.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Directly visible in Fig. 2(a).

### B-02: fall attributed to wiring and edge dissipation

**Check.** Both are ordinary losses and the paper does not try to separate them. Ref 15 describes frequency-dependent edge attenuation from charge puddles [C-011]; ref 19 treats dissipation through a local conductivity [C-012].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A two-part attribution to ordinary losses, without apportioning them.

### B-03: ohmic transmission differs across pinch-off

**Check.** At 47 MHz the values read from Fig. 2(a) are 0.12–0.16 % above pinch-off and 0.23–0.24 % below. The −0.1 V curve lies above the other three above-pinch-off curves below about 22 MHz but stays under the depleted ones.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Directly visible in Fig. 2(a).

### B-04: reduction attributed to gate screening

**Check.** The reduction appears only when the 2DEG remains under the gate, although the depleted path around the gate is longer. Capacitive coupling to a gate as a source of dissipation is discussed in ref 11 [C-013]; ref 9 reports that a gate modifies scattering of edge plasmons (abstract) [C-002]. A change of edge path is the other ordinary explanation and would act in the opposite direction on distance alone.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The bias dependence points to the gate, and the cited work has the mechanism.

### B-05: gate-excitation spectrum changes across pinch-off

**Claim (verbatim).** "In the frequency domain, we observe that the frequency dependence of the gate excitation changes significantly as the offset voltage crosses the pinch-off voltage." (abstract)

**Internal evidence.** Fig. 2(b): above pinch-off the transmission rises steeply to a broad maximum near 15–22 MHz; at −0.2 and −0.4 V it rises slowly over the whole range and is several times smaller. Fig. 2(c) shows the same step in 0.1 V rows, and Fig. 3(a) keeps it after division by the ohmic reference.

**Literature.** Gate-bias control of edge-plasmon coupling is established [C-001, C-003].

**Alternatives.** Crosstalk was subtracted by field reversal (A-05). A change in the measurement chain with bias is unlikely, since the ohmic reference changes far less.

**Standard practice.** One device, one cooldown as far as stated (P-8). The effect is very large compared with the trace noise.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A large, clear change between −0.1 and −0.2 V in Figs. 2(b), 2(c) and 3(a).

### B-06: pulse-like at +0.4 V, derivative-like at −0.4 V

**Claim (verbatim).** "At Voff = +0.4 V, the signal shows a pulse-like response, whereas at Voff = −0.4 V, it resembles the first derivative of the input pulse." (p. 3)

**Internal evidence.** Fig. 2(d): the −0.4 V trace is bipolar (about −0.13 mV then +0.27 mV), the +0.4 V trace is mainly one negative lobe about 6 ns wide.

**Literature.** Derivative-like gate response is reported for capacitive gate drive [C-006, C-010].

**Alternatives.** The −0.4 V negative lobe stays near −0.1 mV for about 4 ns and does not return to zero between the edges, unlike an ideal derivative with a sub-nanosecond time constant; limited bandwidth along the chain could account for this and was not modelled.

**Standard practice.** An input trace through the same chain, or a predicted waveform, would normally be overlaid (P-12).

**Strongest reading.** As written, qualitatively ("resembles").

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The bipolar versus single-lobe contrast is clear, as a qualitative statement.

### B-07: waveform becomes proportional to the input

**Claim (verbatim).** "we observe that the excitation waveform changes from a first-derivative-like response to a response proportional to the input waveform in the time domain." (abstract)

**Internal evidence.** Only two offsets are shown in the time domain, and no input waveform. The +0.4 V trace is a single negative lobe followed by a weak positive baseline (about +0.05 ± 0.03 mV, 28–45 ns) against a lobe of about −0.25 mV. Its polarity is not related to the input polarity, which is not stated.

**Literature.** No outside work bears on this device's trace.

**Alternatives.** The paper's own fit gives τ = C_gZ0 ≈ 8.7 ns at 2 T. A single-pole high-pass with that τ, driven by a 5 ns rectangular pulse, falls to e^(−5/8.67) = 0.56 of its step by the end of the pulse and then swings to −0.44 of it. So by the paper's model the output is a partly differentiated pulse, not a proportional one; the positive baseline is consistent with such a tail. The amplifier's 20 MHz lower cut-off (time constant 1/(2π × 20 MHz) = 8 ns) would also reshape a 5 ns pulse.

**Standard practice.** Proportionality needs the input, or a reference measurement through the same chain, overlaid and compared (P-12).

**Strongest reading.** Raising V_off changes the response from bipolar to a predominantly single-lobe pulse of about the input's duration. Proportionality to the input is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d), p. 2 settings, Eq. (3)
- **Would settle it:** the input pulse recorded through the same chain, overlaid on traces at several offsets, with the Eq. (3) prediction computed for that input.
- **Summary:** A single-lobe pulse is shown, but no input comparison, and the fitted time constant implies partial differentiation of a 5 ns pulse.

## Group B summary

- Verdicts: 6 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-06
- Registry changes made in this phase: none
