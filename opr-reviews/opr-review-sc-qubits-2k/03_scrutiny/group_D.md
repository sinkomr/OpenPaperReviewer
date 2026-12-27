# Group D: Dispersive signature up to 2 K

Re-read before this group: Sec. 5 p. 12, Fig. 5 (page image viewed, and enlarged at 220 dpi), Fig. 3a, S1.

### D-01: PID temperature control and 15 min settling

**Check.** A method statement. Which thermometer is read, its calibration range and its location relative to the chip are not given (P-36, P-37), and no check that the chip follows the plate is shown. Above about 0.5 K the thermal coupling of a chip on a copper mount to the plate is normally good, and the smooth evolution of Fig. 6 with temperature argues against large lags. This is a reporting gap, not a reason to doubt the method statement.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-02: Resolvable dressed-decoupled separation at 50 mK, 1 K and 1.6 K

**Check.** In Fig. 5 the low-power line sits at ≈5.7716-5.7717 GHz and the high-power line at ≈5.7735 GHz in all three panels, with the power at which the high-power line appears falling from ≈−13 dBm (50 mK) to ≈−35 dBm (1 K, 1.6 K). The 50 mK panel matches Fig. 3a in frequencies but is not the same image (different power range and colour scale), so the panels appear to be separate measurements (P-6).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-03: Power-dependent difference identifiable at 2 K

**Claim (verbatim).** "At 2 K, a power-dependent difference between the low-power and high-power resonator response is still identifiable, although the low-power resonance is less well defined." (Sec. 5, p. 12)

**Internal evidence.** In the 2000 mK panel of Fig. 5 the high-power line at ≈5.7733-5.7735 GHz bends down continuously below about −30 dBm toward ≈5.772 GHz at −45 dBm, and faint, broken features appear near 5.7713-5.7716 GHz at −65 to −50 dBm. The low-power line is not resolved as a continuous resonance and no frequency or Q is extracted at 2 K. The power dependence itself is clearly visible.

**Literature.** Not needed for an observation.

**Alternatives.** Covered under D-04.

**Standard practice.** One panel at one temperature is thin for the observation that carries the title (P-11); intermediate temperatures between 1.6 and 2 K or a repeat cooldown would show its stability.

**Strongest reading.** As written: a power-dependent change of the resonator response is visible at 2 K, with a poorly defined low-power resonance.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, 2000 mK panel

### D-04: An identifiable dispersive signature up to 2 K

**Claim (verbatim).** "Power-dependent resonator spectroscopy reveals an identifiable dispersive signature up to 2 K, albeit with substantial deterioration near the highest temperature." (Abstract)

**Internal evidence.** Fig. 5 (D-02, D-03). The decisive features are: (i) at every temperature, including 2 K, the high-power response converges on the same bare frequency, ≈5.7735 GHz, as at 50 mK; (ii) the low-power response at 1 and 1.6 K, and the faint features at 2 K, lie ≈1.8-2.0 MHz below it, the same offset as the 50 mK Lamb shift (B-01); (iii) the transition is a step upward in frequency with power.

**Literature.** The earlier work on the same junction platform also reads its transmons out through a dispersively coupled coplanar-waveguide resonator [C-002]. That a strong drive saturates the qubit and returns the resonator to its bare frequency is the standard punchout picture that the paper itself describes (Sec. 4); no further source is needed for it.

**Alternatives.**
- Kinetic-inductance nonlinearity of the Nb resonator: shifts the resonance downward with power, not upward to a fixed bare frequency. Excluded by (iii).
- Saturation of two-level systems: changes Q and shifts frequency by ~10⁻⁶ fractionally (Fig. 6a scale), far less than 1.8 MHz / 5.77 GHz ≈ 3 × 10⁻⁴. Excluded by magnitude.
- Probe heating at high power: would lower, not raise, the frequency. Excluded by (iii).
- A circuit in which the junction has gone normal: then there is no Lamb shift and no punchout. The persistence of the offset at 1.6 K, above Al's Tc, argues that the junction remains superconducting.
Nothing in the paper tests these by measurement, but the shape and size of the feature rule them out on their own.

**Standard practice.** A quantitative extraction at 2 K (dressed frequency and its uncertainty), more than one device and a repeat cooldown would strengthen the claim (P-11, P-17). They are not needed for the claim as worded ("identifiable", "substantial deterioration").

**Strongest reading.** At 1 and 1.6 K the qubit-induced shift is clear; at 2 K a power-dependent response consistent with the same shift is still identifiable but not quantified. That is what the abstract says.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, Fig. 3a; C-002

## Group D summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04 (G-02, H-05, H-06, H-07, H-09)
- Registry changes made in this phase: none
