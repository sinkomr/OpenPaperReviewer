# Phase 3: Group C, Circuit and measurement method

### C-01: Node frequency tuning

**Check.** Fig. S8 shows the method on example reactance curves, but no distribution of the 32 node frequencies, so the 0.05% figure is asserted. Note that 0.05% is about 100 Hz, far wider than the 0.6 Hz line; the model says static mismatch is removed by tuning, so this does not by itself undermine the Q.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: S5.2, Fig. S8
- **Would settle it:** A table of the 32 node resonance frequencies before and after trimming.
- **Summary:** No before-and-after node frequencies are shown.

### C-02: Gain-loss balance

**Claim (verbatim).** "This choice brings the effective gain and loss close to balance once the component ESRs and parasitic series resistances are included." (Methods p.19)

**Internal evidence.** A series resistance adds conductance to every node, gain and loss alike. With the paper's 2 mS: loss = 1/270 + 2 mS = 5.70 mS; gain = 1/180 − 2 mS = 3.56 mS. That is a mean net loss of 1.07 mS, not a slight excess of gain; balance would need 1/Rgain − 1/Rloss = 4 mS, not the 1.9 mS quoted. With these loads the 32-node model has no eigenvalue within 2 mS of the origin at κ = 4.18 nF (min |λ| = 2.5 mS over 196-200.5 kHz). The measured pseudo-spectra (Ext. Data Fig. 2) show the opposite: gain bulk modes at Re λ about −0.007 to −0.02, loss modes about +0.003 (a.u.).

Methods also says the models' 270 Ω corresponds to about 180 Ω in LTspice with parasitics, which fits the gain nodes; it does not say why the same parasitics leave the loss nodes at 270 Ω. Methods and Ext. Data Fig. 2 describe an intentional gain excess.

**Alternatives.** The 2 mS estimate may be wrong, the converters may give much more than 1/180, or the a.u. spectra may not be quantitative. The paper does not decide between these.

**Strongest reading.** The circuit can be brought, by tuning κ, f and V_Amp, to a point with very little net loss at one mode. The effective gain and loss are not established.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Methods p.19; Ext. Data Fig. 2
- **Would settle it:** Measure the effective admittance of an isolated gain node and loss node at 198 kHz and the drive amplitudes used.
- **Summary:** The stated values give loss 5.7 mS against gain 3.6 mS; the measured pseudo-spectra instead show gain well above loss.

### C-03: No self-oscillation

**Check.** Fig. S5 shows sinusoidal waveforms and no oscillation with the drive off. It drives at 198.4 kHz with 0.2 and 1 V, does not state κ, and does not show records at (4.18 nF, 88 mV) or at the Fig. 5c setting, so it covers stability at the sharpest operating point only if the setting was that one. "All measurements" below threshold is broader than what is shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S5, S4.1
- **Would settle it:** Drive-off spectra at each operating point of Fig. 5.
- **Summary:** Shown for a few nodes at 0.2 and 1 V; κ is not given and the sharpest operating amplitude is not covered.

### C-04: Impedance from the 1 MΩ shunt

**Claim (verbatim).** "Near resonance, where Vb → 0 and Z ≫ Rshunt , the impedance is approximately Z ≈ Rshunt Va/Vb" (Methods p.21, Eq. (18))

**Internal evidence.** The current is inferred as Vb/1 MΩ. S5.4 gives 15 pF input and about 15 pF stray capacitance per channel, plus 52.5 pF of cable when the shields are grounded; for Fig. 5 they are not. At 198 kHz, 30 pF is 27 kΩ, far below 1 MΩ. If it sits at the sense node, the current is larger than Vb/1 MΩ, and |Z| smaller, by a factor of roughly 37 (about 100 if the cable also loads).

**Alternatives.** Floating shields could remove part of this capacitance to instrument ground; the paper gives no measurement of it.

**Effect.** A frequency-independent factor does not change the fitted width to first order, so Q is little affected. The plotted 10^6-10^7 Ω values and their comparison with the 10^7 Ω of simulations are not established (P-17).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods p.21; S5.4
- **Would settle it:** Calibrate the impedance setup with a known high-impedance load.
- **Summary:** Cable, input and stray capacitance in parallel with the 1 MΩ shunt is not accounted for, so absolute |Z| is likely overstated.

## Group C summary

- Verdicts: 0 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
