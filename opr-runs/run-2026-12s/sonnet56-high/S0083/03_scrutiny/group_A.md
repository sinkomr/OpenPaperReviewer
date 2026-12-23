# Group A: Measurement platform and contacts

### A-01: parasitic delays eliminated

**Claim (verbatim).** "we eliminate external parasitic delays and directly capture the intrinsic interfacial photoresponse in unencapsulated TMDCs under zero bias." (Abstract)

**Internal evidence.** Photoconductive sampling reads the current with a picosecond time base, so external electronics bandwidth does not set the trace. That much follows from Fig. 1a and the Methods. No instrument response, transmission-line geometry, device capacitance, contact resistance or reference device is given. The rise in Fig. 1b takes about 10 ps (MoS2), far from the pulse width of about 100 fs.

**Literature.** Time-resolved photocurrent does reach intrinsic picosecond processes in TMD devices [C-005, C-003], but those studies use two-pulse correlation, and one notes that a device's RC time can set the speed of its electrical output and estimates it [C-005].

**Alternatives.** The decay may be the discharge of the device and line capacitance through contact and channel resistance. For example, 1 kΩ and 50 fF give 50 ps. The paper's different traces for different devices (14.2 ps for MoSe2/Ag, Fig. 1b; no decay by 350 ps for WSe2/Au, Fig. 2b) show that a shared readout does not impose one time constant, but each device has its own resistance and capacitance, so this does not exclude a device RC time. A circuit time constant would also be independent of pump position and nearly independent of small bias.

**Standard practice.** Characterise the sampling circuit and estimate the device RC (P-3, P-17). Neither is done. The claim needs both.

**Strongest reading.** On-chip sampling records the device's zero-bias photocurrent without the bandwidth limit of external electronics. Whether the decay is intrinsic is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1; Methods p. 11; C-005
- **Would settle it:** the instrument response and a measured or modelled RC time of each device, for example from a fast reference element on the same line.
- **Summary:** External electronics are bypassed, but device and line response are never characterised, so "intrinsic" is not shown.

### A-02: sub-picosecond resolution

**Claim (verbatim).** "a 2-μm-thick MBE-grown LT-GaAs layer, whose defect-assisted non-equilibrium carrier lifetime of <2 ps enables sub-picosecond temporal resolution" (p. 4)

**Internal evidence.** A switch lifetime below 2 ps is stated, not measured here. A lifetime of up to 2 ps does not by itself give resolution below 1 ps, and the system resolution also depends on the line. No trace shows a feature faster than several picoseconds.

**Literature.** The abstract of ref. [18], cited for this sentence, describes switches of radiation-damaged silicon-on-sapphire, not LT-GaAs [C-023].

**Alternatives.** Not applicable.

**Standard practice.** Quote a measured system response (P-3, P-17).

**Strongest reading.** Resolution of a few picoseconds.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; Fig. 1b; C-023
- **Would settle it:** an autocorrelation of two switches, or the measured response of this chip.
- **Summary:** A <2 ps switch lifetime does not establish sub-picosecond system resolution.

### A-03: low-defect evaporated contacts

**Claim (verbatim).** "The thermally evaporated contacts ensure intimate metal-semiconductor interfaces with minimal interfacial defect states" (p. 4)

**Internal evidence.** Asserted. No microscopy, spectroscopy or transport data on the interfaces. Deposition rates are given.

**Literature.** The first cited source says the opposite. Ref. [12] imaged thermally evaporated Au on MoS2 by STEM and reports covalent bonding, with defects and midgap states from such deposition; only transferred Au left the lattice intact [C-004]. Its thermal deposition rate (0.6 to 3 nm per minute) is no faster than about twice the 0.03 nm/s used here and starts well below it, so slow deposition is not an obvious way out. In this paper the metal touching MoS2 is Ni (10 nm under the Au), which [12] did not study. Ref. [20] likewise reports chemical disorder and pinning at typical metal-semiconductor interfaces and uses lamination to avoid it [C-006]. Ref. [16] is a review of contact physics [C-007].

**Alternatives.** Not applicable.

**Standard practice.** Show contact quality by transport or imaging (P-19).

**Strongest reading.** Evaporation gives intimate contact. Low defect density is not shown, and published work points the other way for evaporated Au on MoS2; for the Ni layer used here the transfer is by analogy.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-004; C-006; paper: p. 4
- **Would settle it:** cross-section microscopy or contact-resistance data on these devices.
- **Summary:** The cited work [12] reports bonding, defects and pinning under evaporated Au on MoS2.

### A-04: no built-in field or Schottky barrier

**Claim (verbatim).** "thereby eliminating built-in electric fields and parasitic Schottky barrier effects." (p. 4)

**Internal evidence.** No I-V curve, contact resistance, barrier height or gate sweep is shown. Methods say "low-resistance Ohmic contacts" without a number. Fig. 2a is a drawn band diagram. Fig. 3f shows the slow photocurrent linear in bias between -1 and 1 V, which argues against strong rectification of the two-terminal device but says nothing about a local field at one junction, where the zero-bias signal is generated.

**Literature.** Chemical disorder and Fermi-level pinning are reported at typical metal-semiconductor interfaces [C-006]; ref. [16] reviews the physics of such contacts [C-007]. Ref. [10] finds that in multilayer MoS2 the photovoltaic effect at the metal contact dominates in accumulation and the thermoelectric effect in depletion [C-016].

**Alternatives.** A junction field at the evaporated contact would give a fast zero-bias photocurrent localised at the edge. The authors could reply that the fast component changes little between -1 and 1 V (Fig. 3e), which a junction current would not. That is a hint, not a measurement of the field: how much of the applied voltage drops at this junction is unknown, the amplitude does shift (about 155 to 165 pA on average), and the fitted fast lifetime differs between -0.3 and +0.3 V (C-10).

**Standard practice.** I-V curves, transfer-length or four-probe contact resistance, and gate-dependent photocurrent (P-19, P-20).

**Strongest reading.** The two-terminal photoconductive response is linear in bias. Absence of a barrier or built-in field is not shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 4, Fig. 2a, Methods p. 11; C-006
- **Would settle it:** I-V curves against temperature and a contact-resistance measurement on the measured devices.
- **Summary:** No electrical data show that the contacts are Ohmic or field-free.

## Group A summary

- Verdicts: 0 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04
- Registry changes made in this phase: none
