# Group E: Novelty, literature and outlook

### E-01: Novelty of the architecture and design degree of freedom

**Claim (verbatim).** "Here, we introduce a memory-configurable readout (MCR) architecture that treats the electrical memory time of the AC-coupled readout circuit as an independently configurable design parameter." (Abstract; Secs. 1, 4)

**Internal evidence.** The introduction says earlier RL approaches do not treat memory time as a design parameter.

**Literature.** Cahall et al. (ref. [25]) place an L-R path to ground (about 220 nH, 100 ohm) in front of a capacitively coupled amplifier to damp ringing, shorten the pulse and give a DC path [C-001]. The DSOC readout was tuned so the undershoot occurs within the detector recovery time [C-003]. Li et al. (ref. [27]) report an R-L filter that raises count rate and lowers high-flux jitter (abstract read) [C-005]. Ref. [18] varies the coupling capacitance as a design variable [C-004].

**Alternatives.** Not applicable.

**Standard practice.** P-7: the difference from these is not stated.

**Strongest reading.** The paper gives and demonstrates a matched design rule (R_RL = R_L, L_RL = R_L^2 C_tot) that lets C_tot be chosen without disturbing the detector current; among the sources opened, none states this rule.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 1; C-001; C-003; C-005
- **Would settle it:** A statement of what differs from refs. [25], [27] and the DSOC readout, with a direct comparison.
- **Summary:** The topology and the idea of shortening memory precede; the matched rule and its demonstration remain.

### E-02: Prior RL networks cited

**Claim (verbatim).** "parallel RL networks have also been employed to improve the transient response of high-speed SNSPD readout circuits[9, 24-28]." (Sec. 1)

**Internal evidence.** Not applicable.

**Literature.** [25] uses an L-R path to ground [C-001]; [27] an R-L filter (abstract) [C-005]. The versions read of [9] and [24] connect unexposed wires with series resistors (RL branches) in parallel with the active nanowires, on chip, to limit crosstalk and latching at high rates [C-006, C-007]. [26] and [28] were not judged.

**Alternatives.** In [9] and [24] the branches sit at the detector rather than in the external readout; the sentence still covers them loosely. Only preprints were read.

**Standard practice.** Not applicable.

**Strongest reading.** As written: parallel RL branches have been used to improve high-rate transient behaviour.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; C-005; C-006; C-007
- **Summary:** [25], [27] and the on-chip RL branches of [9], [24] bear out the sentence; [26], [28] not judged.

### E-03: Easier amplifier design

**Check.** 1/(2 pi x 50 ohm x 100 pF) = 32 MHz; the amplifier need not pass much below this. The further benefit for amplifier design is stated only as possible.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows directly from the smaller capacitor.

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
