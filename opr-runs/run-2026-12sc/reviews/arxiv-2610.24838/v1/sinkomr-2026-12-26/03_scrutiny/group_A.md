# Group A: Premises and method framework

### A-01: losses matter

**Check.** Loss ahead of the mixer attenuates the signal and adds thermal noise (Friis); this is textbook and consistent with Sec. I.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard receiver-noise reasoning.

### A-02: hot/cold data alone mix the contributions

**Check.** A single Y-factor gives one total noise temperature (Sec. I, Eq. 1), so it cannot by itself separate absolute contributions. Relative loss between two configurations is a different matter; see E-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** One total noise temperature cannot separate three contributions.

### A-03: direct loss measurements are difficult

**Claim (verbatim).** "Direct component-by-component loss measurements at millimeter and terahertz frequencies are often difficult, especially when the relevant losses are only a few percent" (Sec. I)

**Internal evidence.** Only the citation to [6].

**Literature.** The abstract of [6], a 22 GHz radiometer design paper, says nothing about this [C-006]. The full text could not be opened. [C-004] and [C-007] show that such components can be measured directly (quasi-optical VNA, time-domain spectroscopy), which does not rule out that it is often difficult.

**Alternatives.** Not applicable.

**Standard practice.** A source on measuring low losses at millimetre wavelengths would be expected.

**Strongest reading.** Plausible; not shown by anything read here.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. I; C-006
- **Would settle it:** The passage of [6] that is meant, or a source on low-loss measurement.
- **Summary:** The only support is a 22 GHz paper whose full text was not reached.

### A-04: loss without calibrated IF or loss model

**Claim (verbatim).** "The straight line method gives access to RF/input loss without calibrated IF components or loss model of every optical element." (Sec. I)

**Internal evidence.** The crossing needs only the two-load powers. But the paper's Eqs. 6-8 show the crossing gives TRF,eff = TRF + T1/GRF, not TRF.

**Literature.** [C-002] determines the noise temperature of the RF input section by this route. [C-003] reports that quantum noise and mixer input match contribute to the intersecting temperature. [C-005] reports that the method tends to overestimate input noise.

**Alternatives.** Mixer terms proportional to gain appear in the same number as optical loss.

**Standard practice.** State the residual terms (P-20).

**Strongest reading.** It gives an effective input-referred temperature without IF calibration; turning that into optical loss needs T1 and the match contribution to be bounded.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. 6-8; C-003; C-005
- **Would settle it:** A bound on T1/GRF for this mixer.
- **Summary:** It gives an effective temperature that includes gain-proportional mixer terms, as Eq. 8 itself says.

### A-05: Ke and Feldman

**Check.** The abstract of [8] presents a technique for the noise temperature of the RF input section from hot/cold measurements, with correction terms small against the quantum temperature for most receivers [C-002]. The "quantum mixer theory" and low-pumping wording could not be checked beyond the abstract.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The abstract of [8] matches the use made of it.

### A-06: component loss from the change in TX

**Check.** The abstract of [10] says loss tangents were confirmed with intersecting lines by measuring the additional input noise due to a dielectric sample [C-004].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** [10] used the with/without technique.

### A-07: Eq. 1

**Claim (verbatim).** "the low-LO receiver noise can be written in a form that separates the RF input noise from gain-dependent mixer and IF-chain contributions" (Sec. I, Eq. 1)

**Internal evidence.** Eq. 1 is TRX = TRF + T1 + (T0+TIF)/Gmix. Calculation: with an RF section of gain GRF ahead of the mixer, referring to the receiver input gives TRX = TRF + T1/GRF + (T0+TIF)/(GRF Gmix). Eqs. 6-8 use this form (T1/GRF); Eq. 1 drops GRF.

**Literature.** [11] could be read only as an abstract, which says the mixer output noise is not constant with LO power [C-005].

**Alternatives.** Not applicable.

**Standard practice.** One definition of the gain throughout.

**Strongest reading.** The separation holds, with GRF restored.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 1 and Eqs. 6-8
- **Would settle it:** Restating Eq. 1 with GRF, or defining TRX and T1 so that it is not needed.
- **Summary:** Eq. 1 omits the RF-section gain that Eqs. 6-8 carry.

## Group A summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
