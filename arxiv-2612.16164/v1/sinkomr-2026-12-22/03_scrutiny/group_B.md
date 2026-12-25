# Group B: Electrical transport

### B-01: Polarity asymmetry of the resistance

**Claim (verbatim).** "Room-temperature electrical measurements demonstrated rectifying behavior of the metal/semiconductor heterostructure with strong asymmetry between forward and reverse directions." (Abstract, p. 1)

**Internal evidence.** R_f = 2.0±0.9 kΩ and R_r = 7.9±2.3 kΩ over four specimens (Table 1); the one-standard-error ranges do not overlap. The sense (lower with Al positive on n-type Si) is that of an n-type Schottky contact.

**Literature.** A Mo/n-Si Schottky barrier is established [C-007].

**Alternatives.** A multimeter artefact or asymmetric probe contacts could give some asymmetry; reversing probes on a diode is the usual quick test and the sign agrees.

**Standard practice.** An I-V curve would be the ordinary demonstration (P-7); it is optional for the qualitative statement. The kΩ values and factor of 4 are small for a power Schottky die and are not explained.

**Strongest reading.** The specimens conduct more easily in the forward polarity.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Meter readings differ by about 4x between polarities in the expected sense.

### B-02: Resistivity ratio of about four

**Claim (verbatim).** "The average electrical resistivity was about 4 times higher in the reverse direction than in the forward direction." (Abstract, pp. 1-2)

**Internal evidence.** 95±40 and 390±120 Ω m follow from ρ=RA/L: 2000 Ω × 22.8e-6 m² / 4.6e-4 m = 99 Ω m; 7900 gives 392 Ω m. The ratio is 3.95. The junction is non-ohmic, so V/I depends on the current the meter applies, which is not given, and the value includes probe contacts. Dividing by area over wafer thickness assigns a junction and contact property to the bulk.

**Literature.** Standard device physics (not opened): a Schottky diode is described by J(V), not by a resistivity.

**Alternatives.** Meter range changes the test current and hence the ratio; probe contacts.

**Standard practice.** I-V sweep with four-wire contacts (P-3).

**Strongest reading.** Meter resistance is about 4 times higher in reverse, at the meter's own test conditions.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 1, p. 16; p. 6
- **Would settle it:** A four-wire I-V sweep, reporting current at stated voltages.
- **Summary:** Only a two-probe meter resistance ratio at an unstated test current is measured; a diode has no resistivity.

## Group B summary

- Verdicts: 1 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
