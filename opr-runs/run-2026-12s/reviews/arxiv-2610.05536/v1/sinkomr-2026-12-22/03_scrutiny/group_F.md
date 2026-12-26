# Group F: Headline framing and significance

### F-01: A limited search found no earlier experiment doing both.

**Check.** A search in this run found no earlier experiment showing both diode types in one tunnel junction. A search cannot prove absence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Abstract
- **Summary:** A limited search found no earlier experiment doing both.

### F-02: Both diode behaviours are shown in Device 1.

**Claim (verbatim).** "we demonstrate a dynamically reconfigurable dual-function superconducting diode based on a conventional Al/AlOx /Al tunnel junction" (Abstract)

**Internal evidence.** Figs. 2 and 3 show phase-reversible quasiparticle and supercurrent rectification in the same device.

**Literature.** Supercurrent version predicted by C-003.

**Alternatives.** Instrumental asymmetry is excluded by polarity reversal with θ and by symmetric single-tone data.

**Standard practice.** Met for a demonstration.

**Strongest reading.** A biharmonically driven Al SIS junction rectifies in both channels.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Abstract
- **Summary:** Both diode behaviours are shown in Device 1.

### F-03: One amplitude and one phase set both channels; they are not independently adjustable.

**Claim (verbatim).** "we exploit multi-tone photon-assisted tunneling to independently control dissipationless (Cooper-pair) and dissipative (quasiparticle) transport channels" (Abstract)

**Internal evidence.** The channels are accessed at different drive amplitudes (0.03–0.13 and about 2 Δ/e), and at a given θ their polarities are locked opposite (D-04). The quasiparticle data are mostly taken at 17 mT. No experiment varies one channel with the other fixed.

**Literature.** None bears on this.

**Alternatives.** Selecting a regime by amplitude is not independent control.

**Standard practice.** A two-parameter map showing independence (P-11).

**Strongest reading.** The same drive settings can select either regime.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.6; Figs. 2, 3
- **Would settle it:** A demonstration that one channel can be changed with the other unchanged.
- **Summary:** One amplitude and one phase set both channels; they are not independently adjustable.

### F-04: Both regimes appear at different amplitudes.

**Claim (verbatim).** "Varying the microwave drive amplitude induces a transition from a supercurrent diode to an ideal quasiparticle diode" (Abstract)

**Internal evidence.** Supercurrent asymmetry at ≤0.13 Δ/e and quasiparticle rectification at about 2 Δ/e (labels subject to B-03); intermediate amplitudes between them are not mapped for diode efficiency.

**Literature.** Expected from the drive dependence.

**Alternatives.** The 17 mT field used for Fig. 2 also removes the supercurrent, but Suppl. Fig. 9 shows the quasiparticle regime at zero field.

**Standard practice.** A continuous amplitude map would be good to have.

**Strongest reading.** Low drive gives a supercurrent diode, high drive a quasiparticle diode.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Abstract
- **Summary:** Both regimes appear at different amplitudes.

### F-05: Polarity reverses between θ = ±π/2 in all regimes.

**Check.** Figs. 2a,b, 3a–e and 4 show reversal.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Abstract
- **Summary:** Polarity reverses between θ = ±π/2 in all regimes.

### F-06: Both configurations are shown at 10–101 Hz.

**Check.** Fig. 4a (voltage bias) and 4b (current bias).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Abstract
- **Summary:** Both configurations are shown at 10–101 Hz.

### F-07: No Schottky device was compared; 100% supercurrent efficiency was already reported.

**Claim (verbatim).** "achieving rectification efficiencies exceeding those of conventional Schottky diodes and contemporary superconducting diodes" (Abstract)

**Internal evidence.** Efficiencies near 1 are shown. No table or comparison with other superconducting diodes is given, and the Schottky curve is a fit to the paper's own data (C-05).

**Literature.** Reference [4] reports up to about 40% for its quasiparticle diode (C-002). The paper's reference [3] already reports 100% supercurrent efficiency (C-001).

**Alternatives.** Definitions of efficiency differ between works and between the voltage-window quasiparticle figure and switching-current figure.

**Standard practice.** A comparison with stated definitions and windows (P-12).

**Strongest reading.** Near-unity efficiency in both channels, above the about 40% of [4], equal to (not above) the best supercurrent result in [3].

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-001; C-002; paper: Fig. 2 caption
- **Would settle it:** A comparison table with definitions, and a real semiconductor benchmark.
- **Summary:** No Schottky device was compared; 100% supercurrent efficiency was already reported.

### F-08: Cited review states this more strongly.

**Check.** [1] says semiconductors 'cease to work' at sub-kelvin temperatures (C-004).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Abstract
- **Summary:** Cited review states this more strongly.

### F-09: A proof of concept is shown; low power is not assessed.

**Claim (verbatim).** "This tunable approach provides a versatile building block for low-power cryogenic electronic architectures." (Abstract)

**Internal evidence.** Rectification is shown at 10–101 Hz with nV–µV-scale to hundreds-of-µV signals. No microwave power at the chip, dissipation, speed, loading or cascading is measured; the calibration constant is about 0.05 W at the generator.

**Literature.** None.

**Alternatives.** The continuous microwave drive may dominate the power budget.

**Standard practice.** A power and load analysis (P-11).

**Strongest reading.** A tunable cryogenic rectifier demonstrated in the laboratory.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Abstract; SI 3
- **Would settle it:** Delivered power at the junction and dissipation per rectified signal.
- **Summary:** A proof of concept is shown; low power is not assessed.

### F-10: Only dilution-refrigerator operation is shown.

**Claim (verbatim).** "this platform offers immediate compatibility with transmon qubit architectures, RSFQ digital logic, and dilution refrigerator environments" (p.9, Conclusions)

**Internal evidence.** No qubit or RSFQ circuit is measured or modelled.

**Literature.** None cited.

**Alternatives.** Strong multi-GHz drive can create quasiparticles and disturb neighbouring qubits.

**Standard practice.** Integration measurement or estimate (P-11).

**Strongest reading.** The junction uses a fabrication process common in those technologies and works in a dilution refrigerator. It is an outlook sentence in the Conclusions (p.9); no result depends on it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.9
- **Would settle it:** Coherence or logic-compatibility measurement, or a drive-leakage estimate.
- **Summary:** Only dilution-refrigerator operation is shown.

### F-11: No qubit dephasing is studied.

**Check.** No static field is needed for the zero-field data, but no qubit measurement or estimate supports an effect on dephasing.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.9
- **Would settle it:** A dephasing estimate or measurement.
- **Summary:** No qubit dephasing is studied.

## Group F summary

- Verdicts: 6 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: see Depends on lines
- Registry changes made in this phase: none
