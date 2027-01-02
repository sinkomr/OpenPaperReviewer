# Group A: Setup and circuit model

### A-01: Fridge attenuation

**Check.** Fig. 1a: 3+6+6+6+6+6+6 = 39 dB of attenuators plus the 15 dB coupler gives 54 dB, as stated. The filtering statement is routine.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The stated total follows from the wiring diagram.

### A-02: Neglect of the bias tee in Eq. 2

**Claim (verbatim).** "To analyze the circuit behavior near its resonance frequency (ω0 ), we make a rough approximation by neglecting the the bias-tee section" (Sec. II, p. 2)

**Internal evidence.** With L = 605 nH and C = 0.2 + 0.75 = 0.95 pF, Eq. 2 resonates at 1/(2π√(LC)) = 210 MHz (206 MHz with R = 4 kΩ), not at the observed 241–242 MHz. The dropped series capacitor (2.8 pF) has reactance 1/(2π × 241 MHz × 2.8 pF) = 236 Ω, larger than the 125 Ω resonant resistance and the 50 Ω line. Putting it in series with C gives C_eff = 0.71 pF and 243 MHz. At 210 MHz the full Fig. 1b circuit has Z = 149 − 242i Ω, so it is not near resonance there. For the resistive PbTe device the same neglect gives 104 MHz against 167 MHz.

**Literature.** Resonator formulas with a coupling capacitor include it in the resonance condition when it is not small [C-009].

**Alternatives.** None: this follows from the element values the paper lists.

**Standard practice.** P-9, P-12.

**Strongest reading.** Eq. 2, which the paper calls rough, shows qualitatively how R enters Z; it does not give the resonance frequency, and the series capacitor is not negligible for that.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1b values, Eq. 2, Sec. III
- **Would settle it:** Restate Eq. 2 with the series capacitor.
- **Summary:** Being far from the bias-tee resonance does not make the 2.8 pF series capacitor negligible; Eq. 2 misses the resonance by about 32 MHz.

### A-03: Bond wire as the source of 216 nH

**Claim (verbatim).** "Lspiral = 605 nH also differs from our designed value of 389 nH because the inductance of the bonding wire that connects the spiral inductor to the device is included in Lspiral" (Sec. III, p. 3)

**Internal evidence.** 605 − 389 = 216 nH is attributed to the bonding wire. No measurement of the wire or of the inductance is shown.

**Literature.** A thin bond wire has about 1 nH/mm [C-003]. 216 nH would need of order 0.2 m of wire; a few-mm wire gives a few nH.

**Alternatives.** The extra inductance may absorb an error in the assumed capacitances, in the series 2.8 pF value, in the designed inductance, or kinetic inductance of the Nb film. Nothing shown separates these.

**Standard practice.** P-8.

**Strongest reading.** 605 nH is an effective value that makes the model resonate near the measured frequency.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003
- **Would settle it:** Measure the spiral's inductance and resonance with and without the bond wire.
- **Summary:** A bond wire contributes nanohenries, not 216 nH.

### A-04: Parasitic capacitance from independent characterization

**Claim (verbatim).** "Cparasitic = 0.75 pF was extracted based on independent characterization." (Sec. II, p. 2)

**Internal evidence.** The value 0.75 pF is stated; the characterization, its uncertainty and the sample used are not shown. The deposited data hold no file identifiable as this measurement.

**Literature.** Not applicable.

**Alternatives.** A value tuned to the resonance frequency would look the same.

**Standard practice.** P-2, P-3.

**Strongest reading.** A value of 0.75 pF was used.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II
- **Would settle it:** Show the characterization measurement.
- **Summary:** The independent measurement is not shown.

### A-05: R_dissipation = 4 kΩ agrees with the data

**Claim (verbatim).** "we find that Rdissipation = 4 kΩ agrees qualitatively well with our results in terms of the dip variation for G between 0 and 2e 2 /h." (Sec. III, p. 3)

**Internal evidence.** The simulated depth change between G = 0 and 2e²/h (−7.4 to −5.7 dB, 1.7 dB) matches the measured change (−24.6 to −22.8 dB, about 1.8 dB). Other features do not match. (i) Width: the authors' own simulation file has a dip 33 MHz wide at half depth; complex fits to their raw VNA trace at V_SG = −4 V give 3–4 MHz [C-001]. (ii) Depth: 7.4 dB simulated against about 3 dB. (iii) Shift: the simulation moves down by 1 MHz as G rises to 2e²/h; the data move up by about 4 MHz. The review reproduced Fig. 7 from the Fig. 1b values. Independent of the line background: the complex difference between the pinched-off and open traces has a half-power width of 3–6 MHz in the data (with a weaker tail above resonance when the device is open) and about 35 MHz in the model.

**Literature.** For a resonator coupled to a 50 Ω line the external contribution alone to the bandwidth is about Z0/(2πL) = 13 MHz at 605 nH [C-009], already four times the measured width. No choice of R_dissipation removes this.

**Alternatives.** The narrow measured line could come from a different effective coupling or inductance, or from interference of the reflected wave with leakage through the directional coupler (line background). Neither is examined, and no calibration of the background is shown.

**Standard practice.** P-12: a fit of the complex response (frequency, internal and external Q) is the usual way to extract loss.

**Strongest reading.** 4 kΩ reproduces the change in dip depth within this model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2b, Fig. 7; C-001; C-009
- **Would settle it:** Fit the complex S21 with a model that reproduces f0, width and depth, and give R with an uncertainty.
- **Summary:** The model matches the depth change but not the width, absolute depth or direction of shift.

### A-06: Simulated impedance, pinched off

**Claim (verbatim).** "The simulated circuit impedance at the resonance frequency is Zl = 125.2−5.9i (Ω), assuming that the device is pinched off." (Sec. III, p. 3)

**Internal evidence.** The review's calculation of the Fig. 1b circuit gives 125.3 − 5.3i Ω at 241.1 MHz, matching 125.2 − 5.9i Ω within rounding.

**Literature.** Not applicable.

**Alternatives.** Not applicable: a statement about the model.

**Standard practice.** P-9.

**Strongest reading.** The number follows from the listed circuit.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1b
- **Summary:** Reproduced from the listed element values.

### A-07: Small dip caused by C_parasitic and R_dissipation

**Claim (verbatim).** "We attribute the small dip to impedance mismatch caused by Cparasitic and Rdissipation ." (Sec. III, p. 3)

**Internal evidence.** The paper's model with these two elements gives a 7.4 dB dip 33 MHz wide, not the observed 3 dB dip 3–4 MHz wide [C-001]. Depth is read against a sloping line background that is not calibrated out. In the model the dip exists because of loss, so loss does not simply reduce it.

**Literature.** Razmadze et al. report about 21 dB depth change in an InAs charge-sensing circuit [C-004], a different resonator.

**Alternatives.** Uncalibrated background and coupler leakage can set the apparent depth; a different coupling capacitance or inductance can set the mismatch.

**Standard practice.** P-12.

**Strongest reading.** Loss and shunt capacitance affect matching; that they account for the measured depth is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, Fig. 7; C-001
- **Would settle it:** Calibrate the background and fit internal and external Q of the measured line.
- **Summary:** The model that supports the attribution does not describe the measured line.

## Group A summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-05
- Registry changes made in this phase: none
