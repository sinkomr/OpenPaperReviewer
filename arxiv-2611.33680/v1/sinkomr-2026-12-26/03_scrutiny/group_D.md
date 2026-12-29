# Group D: System-level claims

### D-01: Fully remote in situ measurement and calibration

**Claim (verbatim).** "we developed an LLRF system enabling fully remote in situ SRF cavity measurements … This design also enables remote in situ calibrations." (Abstract; Sec. 4; Fig. 1 caption)

**Internal evidence.** Fig. 1 labels the loop element 'Manual Phase Shifter'. Fig. 2 shows, on the PLL box, an OP MODE/CAL MODE toggle, an ATT knob and another knob. Sec. 3 lists the device modules as spectrum analyzer, network analyzer, oscilloscope, power meters and signal generator (plus temperature sensors); none for RF switches, attenuator or phase shifter. Sec. 3 also says the rack "cannot be freely accessed while RF power is applied". Calibration needs the selector and Lvar to be changed.

**Literature.** Ozelis et al. describe software-controlled attenuation and phase with switched RF paths, and still a manual phase shifter [C-002].

**Alternatives.** The knobs could be set once before RF-on, or be overridden electrically; the paper states neither, and no unattended measurement sequence is shown.

**Standard practice.** A list of remotely actuated elements and one end-to-end remote run.

**Strongest reading.** Instruments can be controlled and monitored remotely, and the RF topology allows both ports to be measured without re-cabling.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1, Fig. 2, Sec. 3
- **Would settle it:** Identify the actuator and command for each switch, attenuator and phase setting, or state which are manual.
- **Summary:** Remote instrument control and a re-cabling-free RF path stand; 'fully remote' does not, given a manual phase shifter and front-panel controls.

### D-02: Priority

**Claim (verbatim).** "we developed a new LLRF system design enabling fully remote in situ measurements and calibrations for the first time" (Sec. 4; Abstract)

**Internal evidence.** The priority statement is asserted without a survey of earlier calibration schemes. The paper says the pickup-side circulator and two switches are new (Sec. 2.2; Fig. 4 caption), that the circulator use is inspired by high-power practice (Sec. 1), and that remote |Γin| measurement is typical (Sec. 2.2); none of these compares the design with earlier remote calibration schemes.

**Literature.** Powers (2005) measures the two-way loss of in-cryostat cables with a source, circulator and power meter, including the field-probe path [C-001], with cables moved by hand. Ozelis et al. (2007), cited as [26], describe RF switches, a software cable calibration routine, and calibration without moving the Dewar shielding lid [C-002]. Neither was found to show this exact permanent circulator-after-pickup arrangement.

**Alternatives.** The novelty may be the permanent switching arrangement in a conduction-cooled stand.

**Standard practice.** State precisely what is new against [26] and earlier vertical-test practice.

**Strongest reading.** The paper presents a specific arrangement of switches, attenuator and pickup-side circulator; its priority is not established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Sec. 4; C-001; C-002
- **Would settle it:** A comparison table against existing remote calibration schemes.
- **Summary:** No comparison with earlier calibration schemes is made, and close antecedents exist; a particular, possibly new, arrangement is what remains.

### D-03: Better precision

**Claim (verbatim).** "enhances measurement precision through in situ calibrations" (Abstract)

**Internal evidence.** The paper reports no |Γ|, loss, Pout, Q0 or Eacc value and no uncertainty. The only quantitative data are the bench tracking ranges (Fig. 6), which do not concern calibration precision. The test was made with the cryogenic system not yet implemented; the abstract and summary do not carry that limit into this claim. No narrower form of 'enhances precision' is supported by data.

**Literature.** RF-power measurements carry systematics (directivity, circulator re-reflection) that an added circulator can itself introduce [C-003].

**Alternatives.** The authors could reply that Eqs. 8-10 (Sec. 2.3) refer Pout to the losses as they are at measurement time, so drift in Lcold is corrected. That is the intent of the design, but neither the size of the drift nor the uncertainty of the correction is given. In situ calibration could improve accuracy where cable loss drifts, or degrade it if leakage through the added parts exceeds the drift.

**Standard practice.** Calibration repeatability and an uncertainty budget with and without the in situ step (P-2, P-11).

**Strongest reading.** The design is intended to permit calibrations that might improve precision.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Abstract, Sec. 2.1 (cryogenic system not yet implemented), Sec. 2.3
- **Would settle it:** Pout or cable-loss uncertainty measured with and without in situ calibration over a cooldown.
- **Summary:** No calibration, measurement, uncertainty or before/after comparison is presented.

### D-04: Safety

**Claim (verbatim).** "our LLRF system improves safety through fully remote operation" (Abstract)

**Internal evidence.** No safety assessment or baseline is given. Re-cabling for a calibration would normally be done with RF off, when field-emission radiation is absent; the benefit is then in access time, not dose, unless a calibration with RF on is compared. 'Fully remote' is not established (D-01).

**Literature.** The Fermilab vertical test stand already had personnel-safety interlocks and software control of the RF system [C-002].

**Standard practice.** State the hazard removed and the procedure replaced.

**Strongest reading.** Remote monitoring and instrument control allow operation from outside the hall.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Fig. 1, Sec. 2.3, Sec. 3; C-002
- **Would settle it:** Which manual intervention inside a radiation area is removed.
- **Summary:** Remote instrument control reduces the need to be near the cavity, but full remoteness and a gain over practice are not shown.

### D-05: Why calibration matters here

**Claim (verbatim).** "temperature stability and uniformity in these systems are poorer than those in convection-cooling systems using costly liquid helium and can vary over time and with environmental conditions" (Abstract; Sec. 1)

**Internal evidence.** No temperature or loss data support the statement. Fig. 7b shows traces near 300–385 K with no cryogenic channel and is not discussed. It motivates the work and is not treated as a headline result.

**Literature.** Ciovati et al. measured temperature differences across a conduction-cooled cavity of up to about 0.17 K [C-005]; bath temperature non-uniformity is not compared there.

**Standard practice.** Cable loss against ambient and cryostat temperature.

**Strongest reading.** Conduction-cooled assemblies have temperature gradients.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Abstract; C-005
- **Would settle it:** Measured drift of the in-cryostat line loss over hours to days.
- **Summary:** Gradients in conduction cooling are documented; the effect on these cables is not measured.

### D-06: Applicability to any SRF cavity measurement

**Claim (verbatim).** "it can be used for any other SRF cavity measurement" (Sec. 4)

**Internal evidence.** Footnote 1 (p. 3): "The operating frequency range is approximately 1.3−1.6 GHz, limited by the RF filter". Cavities at 650 and 915 MHz, including the one behind the 23 Hz figure [C-005], fall outside.

**Alternatives.** In context (Sec. 4), "other" may mean measurements outside conduction cooling; those are still bound by the filter band. Changing the filter and circulators would widen the range; that is a modified system.

**Standard practice.** State the band in the conclusion.

**Strongest reading.** The architecture could be rebuilt for other bands; this build covers about 1.3–1.6 GHz.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3 footnote 1
- **Would settle it:** Restate with the frequency band.
- **Summary:** The paper limits the hardware to about 1.3–1.6 GHz.

### D-07: The system was built

**Claim (verbatim).** "We developed an LLRF system for SRF cavity measurements in a conduction-cooling system." (Sec. 4; Abstract)

**Internal evidence.** Figs. 2, 4 and 7 show racks, RF boxes and software; Fig. 6 a bench test. The statement does not by itself say cavities have been measured, and none has been.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2, Fig. 4, Fig. 6, Fig. 7
- **Summary:** Block diagram, photographs, software screenshots and a bench lock test show a built system.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
