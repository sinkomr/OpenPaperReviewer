# Group B: NS device: rf response at zero field

### B-01: Resonance at 241.1 MHz

**Claim (verbatim).** "This dip corresponds to the resonance of the LCR circuit, with a resonance frequency of 241.1 MHz." (Sec. III, p. 3)

**Internal evidence.** The raw zero-field trace at V_SG = −4 V has its minimum at 241.7 MHz and a fitted centre of 241.85 MHz [C-001]; Fig. 2b and 4a show the same. 241.14 MHz is the fitted centre at B_y = 0.2 T. The difference, 0.6–0.7 MHz, is about 0.2 linewidths. Figs. 2c and 3 were taken at 241.1 MHz at zero field.

**Literature.** Not applicable.

**Alternatives.** Drift between cooldowns or sweeps would also explain it; the paper does not say.

**Standard practice.** P-9.

**Strongest reading.** The zero-field resonance is near 241.7 MHz; operation at 241.1 MHz is slightly off resonance.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b, Fig. 4a; C-001
- **Would settle it:** State which trace defines 241.1 MHz.
- **Summary:** The zero-field data put the resonance 0.6 MHz higher.

### B-02: Dip shrinks with gate voltage

**Check.** Figs. 2a,b and the raw map: the narrow dip weakens from V_SG = −4 V and is replaced above about −2 V by a broad shallow minimum at 246–250 MHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in the map and line cuts.

### B-03: rf evolution arises from the gate-tunable resistance

**Claim (verbatim).** "This rf evolution arises from the gate-tunable Rdevice in the LCR circuit." (Sec. III, p. 3)

**Internal evidence.** The dip depth tracks G (Fig. 2b–d). The minimum also moves from 241.7 MHz (G = 0) to about 246 MHz (G = 2e²/h) and about 250 MHz at V_SG = 0 [C-001]. The Fig. 1b circuit with only R_device changing moves down by about 1 MHz at G = 2e²/h and 2 MHz at twice that.

**Literature.** Reflectometry responds to reactive as well as resistive changes [C-009].

**Alternatives.** A gate-dependent capacitance or quantum capacitance, or a second resonance or background feature that is uncovered as the narrow dip broadens. None is tested.

**Standard practice.** P-5, P-12. The V_rf–G correspondence is measured (Fig. 2c,d) and reproduces the dc map (Fig. 3c,d), so no conclusion about resistive sensing depends on the mechanism.

**Strongest reading.** V_rf is an empirical, monotonic function of G at fixed gate history; the mechanism is not only a variable resistor in this circuit.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a,b, Eq. 2; C-001
- **Would settle it:** Fit the complex response at several gate voltages with R and C free.
- **Summary:** A 4–8 MHz shift that a resistance-only model does not produce accompanies the amplitude change.

### B-04: Polynomial V_rf to G conversion

**Claim (verbatim).** "We find that a polynomial expression up to (Vrf )6 can give precise and satisfactory fit" (Appendix A, p. 7)

**Internal evidence.** Evaluating the printed coefficients gives G = 0.007 at 333.5 µV and 2.58 at 449 µV (units of 2e²/h), matching Fig. 2d.

**Literature.** Not applicable.

**Alternatives.** A sixth-order fit can misbehave outside its range; Fig. 3 stays inside it.

**Standard practice.** P-3.

**Strongest reading.** The fit describes the zero-field, fixed-frequency data over its range.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2d, Appendix A
- **Summary:** The printed coefficients reproduce the curve.

### B-05: Resonance frequency barely changes in resistive sensing

**Claim (verbatim).** "In resistive sensing, the resonance frequency barely changes, whereas the sharpness of the resonance dip varies as the device conductance is tuned." (Sec. V, p. 5)

**Internal evidence.** For the resistive PbTe device the raw minimum moves about 1 MHz (168.2 to 167.0 MHz) on a 167 MHz resonance. For the NS device, also operated in resistive sensing, it moves about 4 MHz by G = 2e²/h and 8 MHz by V_SG = 0 (Fig. 2a,b) [C-001], several linewidths and more than the 1.2 MHz shift reported as the capacitive signal.

**Literature.** Not applicable.

**Alternatives.** The sentence may be meant only for the Sec. V device; it is worded generally.

**Standard practice.** P-9.

**Strongest reading.** It holds for the Fig. 5a device.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a,b; C-001
- **Would settle it:** Limit the statement to the Fig. 5a device.
- **Summary:** The NS device shows a clear frequency shift with conductance.

## Group B summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-04
- Registry changes made in this phase: none
