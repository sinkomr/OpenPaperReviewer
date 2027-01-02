# Group F: Sensing, field compatibility and significance

### F-01: Shifts reflect proximity charges

**Check.** The shifts are local to one device channel, follow gate and field and distort the diamonds, as charge near the island would (B-01, C-02).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The SET responds to a strongly coupled nearby charge.

### F-02: Sensitive charge detector

**Claim (verbatim).** "These results establish TI nanowire SETs as sensitive charge detectors and demonstrate their suitability for integration with TI-based hybrid quantum devices." (Sec. I)

**Internal evidence.** The one detected object is an accidental trap shifting the resonances by up to half a period, the largest possible kind of signal. No charge noise, sensitivity in e/√Hz, bandwidth, or detection of a deliberately placed or weakly coupled object is given, and no integration with a hybrid device is shown.

**Literature.** SET electrometers are characterized by a charge sensitivity, e.g. 1.2×10⁻⁵ e/√Hz in [C-007].

**Alternatives.** Not applicable.

**Standard practice.** A noise measurement on a peak flank, and a sensing demonstration (P-18).

**Strongest reading.** The SETs respond to a strongly coupled charge at fields of a few tesla.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. I, Figs. 2, 4; C-007
- **Would settle it:** Charge-noise spectrum and sensitivity on a Coulomb flank, with and without field.
- **Summary:** Detection of a half-electron shift does not quantify sensitivity or show integration.

### F-03: Field-compatible sensor

**Claim (verbatim).** "We present topological insulator (TI)-based single-electron transistors (SETs) as magnetic-field-compatible charge sensing devices" (Abstract)

**Internal evidence.** Device 1 keeps periodic resonances to 6 T for 0-100 mV (to about 5.5 T at 100-250 mV); Device 3 to about 5.5 T (Fig. S3). Peak heights vary strongly with field and gate, which a sensor would have to calibrate. Only axial field is studied.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** Two devices, one cool-down (P-14).

**Strongest reading.** Coulomb blockade survives axial fields up to 5.5-6 T.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2, 4, S3; C-006
- **Summary:** Blockade persists in axial field in the two devices shown.

### F-04: Easy integration

**Claim (verbatim).** "that are easily integrable with TI-superconductor hybrid platforms." (Abstract)

**Internal evidence.** The SETs are etched TI nanowires with lithographic contacts, the same kind of structure as the cited hybrid devices. No device combining an SET with a TI-superconductor structure is shown; sensor-to-target coupling, crosstalk and process compatibility are not tested.

**Literature.** [12], [13], cited by the paper, were not opened; nothing here relies on them.

**Alternatives.** Not applicable.

**Standard practice.** An integrated device, or a stated process flow (P-9).

**Strongest reading.** A material and process basis that could allow integration.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Abstract, Sec. I
- **Would settle it:** One co-fabricated SET and TI-superconductor device with a measured coupling.
- **Summary:** Integration is plausible but not demonstrated.

### F-05: No earlier field study

**Check.** [17] and [18] were read as arXiv versions; neither reports Coulomb-resonance measurements against magnetic field [C-002, C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002, C-003
- **Summary:** Neither cited work studies the resonances in a field.

### F-06: Trap-free regions

**Check.** Fig. 2 has stretches without visible jumps for Device 1 in one cool-down. Raw phase maps show drifts elsewhere, and two of four devices had shifts. 'Always' generalizes beyond this.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2, Sec. II B
- **Would settle it:** Statistics over devices and cool-downs.
- **Summary:** Quiet regions exist in this data set; that they always do is not shown.

### F-07: Side-gate calibration

**Check.** Fig. S4 shows that the side gate tunes the island. No calibration procedure is carried out, and the side gate's effect on traps or on a coupled device is not measured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S4
- **Would settle it:** Trap line and resonances mapped against both gates.
- **Summary:** Tuning is shown; independent calibration is not.

## Group F summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01
- Registry changes made in this phase: none
