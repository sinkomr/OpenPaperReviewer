# Phase 3: Group G, Context and significance

### G-01: Why the earlier readout used low transmon frequency

**Claim (verbatim).** "In the original work, the design frequency of the transmon was limited by the available quantum-limited amplifier, operating at ∼ 9 GHz." (Sec. I, p. 1)

**Internal evidence.** Background only.

**Literature.** Kurilovich et al. v1: they reduced the transmon frequency "and keep the readout in the standard range so that we can use our existing microwave components" [C-007]. A 9.227 GHz readout with a SNAIL amplifier was used.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** The earlier work chose a low transmon frequency so as to keep existing readout hardware near 9 GHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** C-007
- **Would settle it:** Quote the source's stated reason.
- **Summary:** The source says the readout was kept in the standard range to use existing components and electronics; it does not single out the amplifier.

### G-02: Earlier 95 GHz devices

**Claim (verbatim).** "Parametric conversion at 95 GHz has been previously observed [6] but these devices were not optimized to operate as a standalone amplifier and had limited operating bandwidth." (Sec. I, p. 1)

**Internal evidence.** The present largest measured gain is 17.1-17.9 dB (C-01).

**Literature.** Anferov et al. measured degenerate parametric conversion at 95 GHz with forward efficiency up to +16 dB [C-001]. They write that the devices "could easily be redesigned as parametric amplifiers" with some modification, which supports "not optimized". They give no amplification bandwidth and call the measured resonator "high-bandwidth", so "limited operating bandwidth" is not shown by the source.

**Alternatives.** Not applicable.

**Standard practice.** A comparison with the closest prior result should give its numbers (P-7).

**Strongest reading.** Conversion gain at 95 GHz (up to +16 dB) was observed earlier in devices not designed as amplifiers. The present device reaches a similar gain with two pumps and adds compression, phase-sensitive and SNR data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** State the earlier gain and bandwidth beside those measured here.
- **Summary:** The source supports the observation and "not optimized", but gives no figure for limited bandwidth; its +16 dB gain is not mentioned.

### G-03: Sub-30 GHz Josephson amplifiers

**Claim (verbatim).** "Although progress has been made in developing near quantum-limited Josephson parametric amplifiers (JPAs) in the sub-30 GHz regime [12, 13]" (Sec. I, p. 1)

**Internal evidence.** Background only.

**Literature.** Wang et al. present "a junction-free, kinetic-inductance parametric amplifier" at 23 GHz [C-008].

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** Near-quantum-limited parametric amplifiers exist up to K band, both Josephson and kinetic-inductance.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** C-008
- **Would settle it:** Cite [13] as a kinetic-inductance amplifier.
- **Summary:** Ref. [13] is a junction-free kinetic-inductance amplifier, not a Josephson one.

### G-04: 1 K operation requires about 100 GHz

**Claim (verbatim).** "To reach the desired 1 K operation, one has to operate at ∼ 100 GHz." (Sec. I, p. 1)

**Internal evidence.** At 1 K, h f / kB T is 4.4 at 91 GHz and 1.1 at 23 GHz, so 100 GHz is needed for a mode to stay near its ground state without active cooling.

**Literature.** Frasca et al. report a kinetic-inductance amplifier above 20 dB gain at temperatures up to 850 mK at microwave frequencies [C-010].

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** Keeping signal modes near their ground state at 1 K favours frequencies near 100 GHz; amplification itself near 1 K is not restricted to them.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-010
- **Would settle it:** State the thermal-occupation criterion meant.
- **Summary:** Raising frequency lowers thermal occupation, but parametric amplifiers working near 1 K at a few GHz are reported.

### G-05: CADEx motivates quantum-limited amplifiers

**Claim (verbatim).** "W-band (75-110 GHz) axion haloscopes such as CADEx target axion-photon conversion signals near 90 GHz [18], further motivating the development of quantum-limited parametric amplifiers in this band" (Sec. I, p. 1)

**Internal evidence.** Background only.

**Literature.** The CADEx paper specifies detection with Kinetic Inductance Detectors and contrasts them with heterodyne receivers limited by the standard quantum limit [C-011].

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** Axion searches near 90 GHz exist as a proposed application area; the cited design does not use a parametric amplifier.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-011
- **Would settle it:** Cite a W-band haloscope concept that uses a coherent receiver, or reword.
- **Summary:** CADEx targets 90 GHz, but its design uses incoherent kinetic-inductance detectors so as to avoid the quantum noise limit of coherent amplification.

### G-06: Practical route to W-band amplification

**Claim (verbatim).** "These results establish kinetic-inductance nonlinearity as a practical route to resonant parametric amplification in the W-band" (Abstract; Sec. IV)

**Internal evidence.** One device shows about 17 dB gain, about 5 MHz bandwidth at that gain (37 MHz divided by 7.1), compression near -77 dBm and retuning up to 2.4 K.

**Literature.** Consistent with earlier 95 GHz conversion gain [C-001].

**Alternatives.** Not applicable.

**Standard practice.** Reproduction on further devices would strengthen the word practical (P-9).

**Strongest reading.** A working route to resonant amplification in W band is shown on one device, with narrow bandwidth.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 6, 7
- **Summary:** One device gives about 17 dB gain at 91 GHz above 1 K.

### G-07: Pathway to low-noise applications

**Claim (verbatim).** "and provide a pathway toward low-noise mm-wave amplification for high-frequency superconducting-qubit readout, quantum interconnect via mm-wave, and darkmatter detection." (Abstract; Sec. IV)

**Internal evidence.** Sec. III C states that the added noise is not determined and that the hanger geometry adds noise. The abstract words this as a pathway, not an achieved noise level.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** A calibrated noise source would be needed before any low-noise performance claim (P-10).

**Strongest reading.** A prospect, resting on gain and SNR improvement; no noise temperature is established.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III C
- **Summary:** As a prospect it is supported; the added noise is not measured, and the paper says so.

## Group G summary

- Verdicts: 2 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
