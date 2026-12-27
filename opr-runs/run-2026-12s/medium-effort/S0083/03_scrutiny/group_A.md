# Group A: Platform and contact premises

### A-01: Intrinsic response, parasitic delays eliminated

**Claim (verbatim).** "we eliminate external parasitic delays and directly capture the intrinsic interfacial photoresponse in unencapsulated TMDCs under zero bias" (Abstract; p. 4)

**Internal evidence.** The measurement is an LT-GaAs-gated sampling of the photocurrent (Fig. 1a,b). An LT-GaAs gate with a lifetime below 2 ps (stated, p. 4; not measured) removes the lock-in/RC limit of a DC readout. That does not remove the response of the path between the device and the switch: the electrodes in Fig. 1a are long Au lines that act as a transmission line, with pads and bonding, and the MoS2 contact itself has its own capacitance. The paper gives no instrument response function, no reference device (e.g. an illuminated metal-only gap or a device with a known response time), no line length, and no de-embedding, yet it reports "Deconvolution" (p. 4) without a kernel. Two paper observations point toward a response not set by the TMDC at all: the lifetime is the same (≈44.6 ps) with the pump at positions up to 6 µm onto the Au (Fig. 2c inset), and photocurrent of ≈100–200 pA is recorded when the pump is on Au (Fig. 2d, negative positions). The 48.5 ps of Fig. 1b and the 44.6 ps of Fig. 2c differ by 4 ps, and the MoSe2/Ag trace (14.2 ps) is on a different metal and geometry.

**Literature.** Picosecond electrical readout of TMDC heterostructures was done by a different time-resolved photocurrent scheme, with the response discussed in terms of drift and recombination [C-002]; [C-001] also reports a 3 ps intrinsic response by correlation. The paper cites [17,18] for the LT-GaAs technique and [19,20] for "on-chip terahertz time-domain optoelectronic sampling", but [19] is a CW photomixer review and [20] a vdW-contact paper [C-003], so neither supports the platform.

**Alternatives.** (i) A response set by the readout line, pads and electrode geometry; (ii) a thermal relaxation time of the metal/electrode/substrate; (iii) the TMDC carrier or thermal dynamics. The data in Fig. 2c–d (signal from Au; position-independent time constant) do not discriminate (i) and (ii) from (iii).

**Standard practice.** Characterizing the sampler/line response (time zero, rise time of a reference photocurrent, line-length variation) is the standard way to claim an intrinsic device time (P-3, P-4, P-18). None was shown; this gap bears directly on the claim.

**Strongest reading.** A zero-bias photocurrent at the contact edge was recorded with a ps-gated sampling circuit, giving waveforms with decay constants of order 10–50 ps, as the measured waveform of the whole device-plus-line system.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a,b; Fig. 2c inset, 2d; Methods p. 12; C-002
- **Would settle it:** the measured response of the same circuit to a reference photocurrent source of known speed (e.g. a metal-only or LT-GaAs-only excitation at the same electrodes), plus line-length variation.
- **Summary:** Waveforms are real, but "intrinsic" is not shown: no instrument response, no reference.

### A-02: Evaporated contacts remove built-in fields

**Claim (verbatim).** "The thermally evaporated contacts ensure intimate metal-semiconductor interfaces with minimal interfacial defect states, thereby eliminating built-in electric fields and parasitic Schottky barrier effects." (p. 4)

**Internal evidence.** Asserted. No I–V curve, transfer curve, contact resistance, or Schottky-barrier measurement is shown for any device (Ni/Au on MoS2, Ag on MoSe2). Ohmic character is called "yielding low-resistance Ohmic contacts" (p. 12) without data. Fig. 2a is a schematic.

**Literature.** [16] and [20] are the cited sources. The abstract of [20] states that "chemical disorder and Fermi-level pinning" are usual at typical metal–semiconductor interfaces, and that van der Waals lamination of pre-fabricated metal films gives an interface essentially free of them [C-003]. This does not support the claim that thermal evaporation ensures minimal defect states; the abstract does not itself discuss evaporation. A metal/semiconductor work-function difference creates band bending even without pinning; Ohmic contact means low barrier, not the absence of a built-in field.

**Alternatives.** Residual barrier or band bending at the Au–MoS2 and Ag–MoSe2 interface; a dipole layer; a Ni interlayer reaction.

**Standard practice.** Show I–V (and ideally temperature-dependent barrier extraction) for the same devices (P-19).

**Strongest reading.** Thermal evaporation can give low-resistance contacts to MoS2; that these have no built-in field is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4, p. 12 (no I–V data); C-003
- **Would settle it:** I–V and barrier-height data of the measured devices.
- **Summary:** Ohmic and field-free interface asserted, no data; the cited source says deposition causes pinning.

### A-03: Sub-picosecond resolution of the gate

**Check.** The statement is a property of LT-GaAs with a < 2 ps lifetime, quoted from the growth conditions; it is a lifetime of the switch, not a demonstrated temporal resolution of this circuit (no pulse-width measurement). The observed fastest features are of order 5 ps (MoSe2 rise in Fig. 1b), consistent with, but not a demonstration of, the claim.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Summary:** The gate lifetime is stated; circuit resolution is not shown.

### A-04: TMDC detectors limited to µs–ms

**Check.** Fast TMDC photoresponse was already reported: the abstract of [7] reports intrinsic response times as short as 3 ps (bandwidth up to 300 GHz) for a monolayer MoS2 detector [C-001], and [15] reports a 5.5 ps photoresponse [C-002]. "Typical" devices (gated phototransistors, [8]) are slow, so the sentence holds for typical devices, but [7] is cited for the opposite result.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-002
- **Would settle it:** cite [7] and [15] as prior fast-response work and restate "typical".
- **Summary:** True for typical devices; the cited [7] reports 3 ps, so the citation does not support it.

## Group A summary

- Verdicts: 0 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02
- Registry changes made in this phase: none
