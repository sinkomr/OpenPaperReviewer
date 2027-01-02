# Scrutiny, group A: Device, fabrication and platform

### A-01: Junction-free shunted-nanowire architecture

**Claim (verbatim).** "a Josephson junction-free superconducting device architecture based on a thermally coupled, resistively shunted nanowire" (Abstract)

**Internal evidence.** The fabrication sequence (p. 3) and Fig. 1b-c show an NbTiN wire, SiO2 spacer and Ti heater with no tunnel junction. The shunt is external to the cryostat (p. 2), which the paper states.

**Literature.** Heater-cryotrons without junctions are established [C-002, C-003]; shunted nanowire oscillators were reported earlier [C-001].

**Alternatives.** None bear on the absence of a junction.

**Standard practice.** A layout and process description suffice (P-13). Dimensions are not printed, which is a gap for reproduction, not for this claim.

**Strongest reading.** As written: the measured circuit is a junction-free heater-nanowire with a resistive shunt.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 3 fabrication; Fig. 1
- **Summary:** Fabrication and images show a junction-free heater-switched nanowire with an external shunt.

### A-02: Relaxed constraints and tolerance

**Claim (verbatim).** "By avoiding Josephson junctions the architecture relaxes fabrication constraints ... providing a compact and tolerant platform for integrated cryogenic electronics." (Abstract, last sentence; conclusion)

**Internal evidence.** One process flow is given (p. 3). No device count, no variation of width, thickness or heater geometry, no yield or spread (P-15). The conclusion adds that the design "improves tolerance to design variations"; no design variation is measured. "Compact" refers to a system whose shunt and amplifiers are off-chip or at room temperature.

**Literature.** Of the references for relaxed constraints, [27] is a fluxonium paper that reports a Josephson-junction fabrication process [C-005]; it does not support the point. Junction-free nanowire switches are established [C-002].

**Alternatives.** A single working device can come from a tightly controlled process as easily as from a tolerant one.

**Standard practice.** A tolerance claim needs several devices with deliberately or naturally varied dimensions and the spread of their operating points.

**Strongest reading.** The device needs no Josephson junction and is made with a few lithography steps. Tolerance to variation and system compactness are expectations, not measurements.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3; conclusion; C-005
- **Would settle it:** Yield and operating-point spread over devices of varied geometry.
- **Summary:** A junction-free process is shown; tolerance to variation and compactness are not measured.

### A-03: Operation at about 3 K

**Claim (verbatim).** "achieving all demonstrated functionality at 3K" (Abstract)

**Internal evidence.** The temperature is stated three times (abstract, p. 2, conclusion). No thermometry or temperature-dependent data are shown.

**Literature.** 3 K operation of NbTiN nanowire devices is ordinary; Toomey et al. ran a shunted NbN nanowire at 4.2 K [C-001].

**Alternatives.** None material; an experimental condition.

**Standard practice.** Stating the bath temperature is normal; the sensor position would be good to have (note).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: abstract; p. 2
- **Summary:** Stated experimental condition, unremarkable for NbTiN.

### A-04: Fabrication

**Check.** Routine process description, consistent with Fig. 1. Wire and heater dimensions, Tc and Ic are not given (P-13, P-15), which limits reproduction but does not put the statement in doubt.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Routine process description.

### A-05: Junction process sensitivity

**Check.** The abstracts of [15] [C-008] and [16] [C-009] report work on reducing junction-to-junction variation, and the statement is well established. [17] proposes a proximity-junction sensor and praises its 'ease of fabrication' [C-006], so it does not support the sentence; this is a citation-form point.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Established; one of the four citations does not bear on it.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
