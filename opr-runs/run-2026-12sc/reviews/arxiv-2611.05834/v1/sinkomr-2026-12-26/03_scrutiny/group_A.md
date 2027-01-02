# Group A: Device and gate control

### A-01: Gate-reconfigurable radiator realised

**Claim (verbatim).** "Here we demonstrate a gate-reconfigurable Josephson microwave radiator based on a graphene weak link integrated with a separately gated graphene shunt resistor." (Abstract)

**Internal evidence.** Fig. 1c shows emission lines linear in V_JJ; Fig. 2a,d show I_c set by one gate and resistance by the other; Fig. 2b,e show emission at fixed frequency.

**Literature.** The AC Josephson relation is established.

**Alternatives.** A junction oscillation is the only ordinary source of lines whose frequency is proportional to V_JJ.

**Standard practice.** P-7: the two gates act as mutual controls (Fig. 2a,d).

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c; Fig. 2
- **Summary:** Emission lines, separate Ic and resistance gating and spectra at fixed frequency are shown.

### A-02: Each gate moves one parameter

**Check.** Fig. 2d curves share the same switching current near 2.5 uA. At I_b = 4 uA the Fig. 2a voltages (about 3.9, 3.5, 2.8 uV) agree with R sqrt(I_b^2 - I_c^2) for R near 1 Ohm and I_c = 0.8, 1.8, 2.6 uA (3.9, 3.6, 3.0 uV).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a, 2d
- **Summary:** I-V curves show Ic fixed under shunt gating and R fixed under junction gating.

### A-03: Shunt dominates the resistance

**Check.** R_N is not reported, but the invariance of the high-bias I-V slope under V_tg,JJ (Fig. 2a) is what the statement requires.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a
- **Summary:** Junction gating does not visibly change the high-bias resistance, as expected if the shunt dominates.

### A-04: Power control at chosen frequency

**Claim (verbatim).** "The bias voltage sets the Josephson frequency, while the local gates tune the Josephson current and the total device resistance, enabling electrostatic control of emitted power at a chosen frequency." (Abstract)

**Internal evidence.** Fig. 2c: 4.5 to 46 fW with I_c at 5.5 GHz. Fig. 2f: 72 to 116 fW with R_total at 5.0 GHz. Holding f requires retuning I_b when the shunt gate moves.

**Literature.** Established Josephson physics.

**Alternatives.** Not needed: the claim is operational.

**Standard practice.** P-21: no uncertainty on P.

**Strongest reading.** The claim as written; the two control ranges differ widely.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b, 2c, 2e, 2f
- **Summary:** Integrated power varies with each gate at fixed frequency, by about 10x (junction) and 1.6x (shunt).

### A-05: Frequency and power tuned largely independently

**Check.** At R near 1 Ohm and I_b near 11 uA, changing I_c from 0.8 to 2.6 uA shifts V by under 3% (RSJ), which I_b retuning removes. The hedge covers this.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Summary:** Stated with the hedge "largely"; junction gating changes power at nearly unchanged voltage.

### A-06: Orthogonal control

**Claim (verbatim).** "This design enables orthogonal control of frequency and power on a single chip, defining a reconfigurable operating space not accessible in conventional Josephson radiators." (Introduction, p. 2)

**Internal evidence.** p. 4 says f1 is held "by fine-tuning Vtg,sh or Ib". Fig. 2e shows the shunt gate changes linewidth by about 3x along with power.

**Literature.** None needed.

**Alternatives.** -

**Standard practice.** P-12.

**Strongest reading.** Frequency and power can be set separately by combining the gates with bias retuning.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; Fig. 2d, 2e
- **Would settle it:** A measured map of f and P over the two gate voltages at fixed bias.
- **Summary:** Control is not orthogonal: the shunt gate shifts V_JJ and linewidth, so bias must be retuned.

## Group A summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none outside this group
- Registry changes made in this phase: none
