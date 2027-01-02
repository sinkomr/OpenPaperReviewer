# Group G: Headline and framing claims

### G-01: rf reflectometry implemented on PbTe-Pb nanowires

**Claim (verbatim).** "We report the implementation of radio-frequency (rf) reflectometry on selective-area-grown PbTe-Pb nanowire devices on a CdTe substrate." (Abstract)

**Internal evidence.** Figs. 2–4: a resonator bonded to the NS device shows a gate- and bias-dependent response that tracks dc conductance; Fig. 3 reproduces the gap features. Raw data are deposited [C-001].

**Literature.** Reflectometry is established on III-V devices [C-004].

**Alternatives.** The response could in principle be a background artefact; its agreement with dc maps excludes that.

**Standard practice.** P-1, P-10: one NS device.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2–4; C-001
- **Summary:** The implementation is directly shown on one device.

### G-02: Resistive sensing compatible with these nanowires

**Claim (verbatim).** "We demonstrate the compatibility of the rf technique, including both resistive ... sensing, with these nanowires." (Abstract)

**Internal evidence.** The NS device (Figs. 2, 3) and one PbTe device (Fig. 5b–d) show rf amplitude responding monotonically to conductance, and the rf bias map matches the dc map.

**Literature.** Consistent with reflectometry practice [C-009].

**Alternatives.** None that would remove the empirical correspondence.

**Standard practice.** P-10: one device of each kind.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2, 3, 5
- **Summary:** Two devices show a usable resistive response.

### G-03: CdTe dielectric loss quantitatively characterized

**Claim (verbatim).** "The effect of dielectric loss from the CdTe substrate is quantitatively characterized." (Abstract)

**Internal evidence.** The only quantity is a single resistor R_dissipation, 4 kΩ (NS) and 2.5 kΩ (resistive PbTe), without uncertainty, fit procedure or, for the second value, any stated basis. The paper itself says it can come from the CdTe substrate, the Si3N4 mask or the Ag paste (p. 3), and calls the agreement qualitative. The underlying model does not reproduce the measured line (A-05).

**Literature.** Loss is normally obtained from internal and external quality factors fitted to the complex response [C-009].

**Alternatives.** Loss in Ag paste, Si3N4, PCB, superconducting spiral or coupler, and line background. No chip without CdTe, no bare resonator and no temperature or power dependence is shown.

**Standard practice.** P-2, P-4, P-12.

**Strongest reading.** The authors' model needs an effective loss resistor of a few kΩ; no loss is assigned to CdTe or measured.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. III, p. 3; Appendix C; C-001
- **Would settle it:** Fit internal Q with the same resonator on and off a CdTe chip.
- **Summary:** Nothing isolates CdTe loss, and the lumped value comes from a model that misses the linewidth.

### G-04: Fast control of PbTe quantum devices

**Claim (verbatim).** "Our results establish the fast control of PbTe quantum devices, paving the way for their applications in topological quantum computation." (Abstract)

**Internal evidence.** No experiment applies a control pulse or changes a device state quickly. Gate voltages are stepped as in dc work; what is faster is the readout of a bias map (C-02). No time-resolved readout, bandwidth or SNR is given.

**Literature.** Single-shot readout claims are quantified by SNR at microsecond times [C-005].

**Alternatives.** Not applicable.

**Standard practice.** P-7, P-13.

**Strongest reading.** rf readout can acquire PbTe conductance maps faster than the dc settings used.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: abstract, Sec. III–VI
- **Would settle it:** Reword to readout, and report SNR against time.
- **Summary:** Readout is demonstrated; control is not.

### G-05: PbTe transport superior to InAs and InSb

**Claim (verbatim).** "PbTe and PbTe-Pb nanowires can now exhibit transport properties superior to those of InAs and InSb nanowires." (Sec. I, p. 1)

**Internal evidence.** Background statement in Sec. I with refs. 19–21.

**Literature.** Gao et al. conclude their results suggest an unprecedentedly low-disorder regime compared with InAs and InSb nanowires, for Andreev conductance plateaus [C-006]. Refs. 19 and 20 were not used to settle a general superiority.

**Alternatives.** Other figures of merit (mobility, induced-gap hardness) may rank differently.

**Standard practice.** P-7.

**Strongest reading.** PbTe-based nanowires show low disorder by some transport measures.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006
- **Would settle it:** Name the property and give the comparison values.
- **Summary:** The cited support is for a narrower property.

## Group G summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: the speed-up statement of Sec. VI was merged into C-02 and the abstract sentence on sensing was split into G-02 (resistive) and F-08 (capacitive)
