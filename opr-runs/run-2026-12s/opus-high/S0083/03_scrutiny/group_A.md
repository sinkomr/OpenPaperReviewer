# Group A: Devices and measurement platform

### A-01: Evaporated contacts are high-quality Ohmic interfaces

**Claim (verbatim).** "Mechanically exfoliated, unencapsulated TMDC flakes were integrated onto 285-nm SiO2/Si substrates, with source and drain electrodes deposited via vacuum thermal evaporation to establish high-quality Ohmic interfaces (Ni/Au for MoS2 and Ag for MoSe2)" (Results, p. 4)

**Internal evidence.** The fabrication is described (Methods, p. 11: EBL, evaporation below 1 × 10⁻⁴ Pa, slow rates). The Ohmic character is asserted, not shown: no I–V curve, contact resistance, transfer-length or temperature-dependent barrier measurement appears for any device. The only evidence offered for contact type is indirect, the shape of the transients in Fig. 2b, and the "Schottky" comparison there is a different material (WSe2/Au). The linear, sign-reversing slow component of Fig. 3f (C-06) is consistent with non-rectifying transport under illumination over ±1 V, but it is a fitted component, it does not measure a barrier, and the zero-bias current localized at the edge (Fig. 2d) itself implies a built-in asymmetry there (a field or a Seebeck step).

**Literature.** [12] is cited for the Ohmic interfaces; its abstract (C-011) reports that the MoS2/Au response depends on the electrode fabrication method, with a hybridized interface for sputtered Au and a ~150 µs response, which does not establish that evaporated Ni/Au gives an Ohmic contact. [16] is a contacts review (C-017, record only).

**Alternatives.** Evaporated metals on MoS2 commonly give Schottky contacts with Fermi-level pinning; nothing in the paper excludes a barrier at either contact.

**Standard practice.** Two-terminal I–V linearity at several gate voltages and, ideally, a temperature-dependent barrier extraction (P-26). This is needed, because later claims (A-02, C-03) rest on the absence of a barrier.

**Strongest reading.** The devices were made by thermal evaporation of Ni/Au and Ag as described; their contact character is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Results p. 4; Methods p. 11; Fig. 2b; C-011
- **Would settle it:** Two-terminal I–V (and gate-dependent I–V) of the devices measured in Figs. 1–4, with contact resistance.
- **Summary:** Ohmic contacts are asserted; no I–V, resistance or barrier data are shown for any device.

### A-02: Evaporated contacts eliminate built-in fields and Schottky effects

**Claim (verbatim).** "The thermally evaporated contacts ensure intimate metal-semiconductor interfaces with minimal interfacial defect states, thereby eliminating built-in electric fields and parasitic Schottky barrier effects." (Results, p. 4)

**Internal evidence.** No measurement of interfacial defect density, barrier height or band bending. The claim is an expectation from the deposition procedure. Fig. 2d shows a strongly asymmetric photocurrent profile about the edge (98 pA at −4 µm vs 13 pA at +4 µm), which is not evidence for, or against, a built-in field by itself.

**Literature.** No source opened in this run supports the general statement; [12] (C-011) reports interface hybridization that depends on deposition method.

**Alternatives.** A residual barrier or band bending at the contact edge would produce a zero-bias photovoltaic current with the same polarity at all bias values within the measured range; nothing measured excludes it (see C-03, C-08).

**Standard practice.** As for A-01 (P-26); in addition, a photovoltage/photocurrent map under gate sweep to locate band bending (P-27).

**Strongest reading.** The deposition conditions are chosen to favour low-damage contacts.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Depends on:** A-01
- **Basis:** paper: Results p. 4; Methods p. 11; C-011
- **Would settle it:** Barrier height extraction (temperature-dependent I–V) and gate-dependent zero-bias photocurrent maps for the measured devices.
- **Summary:** No measurement of barrier, band bending or defect states supports the elimination of built-in fields.

### A-03: LT-GaAs lifetime <2 ps gives sub-ps resolution

**Claim (verbatim).** "whose defect-assisted non-equilibrium carrier lifetime of <2 ps enables sub-picosecond temporal resolution" (Results, p. 4)

**Internal evidence.** The <2 ps lifetime is stated, not shown (no switch autocorrelation or reference waveform). The measured transients in Fig. 1b rise from ≈ 0.2 to 1.0 over ≈ 10 ps (00_extraction, Fig. 1b), so the effective system resolution in these data is of order several ps, not sub-ps. A carrier lifetime of <2 ps bounds the switch gate width at about 2 ps; it does not by itself give sub-ps resolution.

**Literature.** [18] (record only) concerns sub-ps photoconducting antennas; not opened.

**Alternatives.** The slow rise may be the device or line response; this cannot be told apart without a system impulse response.

**Standard practice.** A measured system impulse response (e.g. the switch-to-switch autocorrelation or a reference photoconductor) (P-5, P-23). Optional for the conclusions here, because the lifetimes claimed (14–70 ps) are much longer than 2 ps.

**Strongest reading.** The sampling resolution is probably a few ps, sufficient for decays of 14 ps and longer.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Results p. 4; Methods p. 12; Fig. 1b
- **Would settle it:** The measured impulse response of the sampling line and switch.
- **Summary:** Sub-ps resolution is asserted; no system response is shown and traces rise over about 10 ps.

### A-04: Parasitic delays eliminated; intrinsic response captured

**Claim (verbatim).** "by combining on-chip terahertz optoelectronic sampling with thermally evaporated Ohmic contacts, we eliminate external parasitic delays and directly capture the intrinsic interfacial photoresponse in unencapsulated TMDCs under zero bias" (Abstract, sentence 2)

**Internal evidence.** The on-chip sampling resolves tens-of-ps transients (Fig. 1b), which conventional external readout could not; that part is shown. What is not shown is that the measured decay is intrinsic to the interface. (i) No device impedance, channel resistance or electrode capacitance is given, so the device's own RC time cannot be compared with 14–48 ps. (ii) The deconvolution kernel and the system response are not stated (A-03). (iii) The lifetime is the same (38–50 ps) whether the pump is on the MoS2 or 2–5 µm onto the 200-nm Au electrode, which is opaque at 680 nm (Fig. 2c inset; 2d); a decay set by MoS2 interfacial carriers would not be expected to persist unchanged when no MoS2 at the edge is directly illuminated, while a circuit-limited decay would.

**Literature.** Wang et al. (C-003) estimate their device's intrinsic resistances and capacitances before calling a ps response intrinsic ("It is instructful to determine whether the intrinsic device resistances and capacitances could…"); that is the step missing here (P-23).

**Alternatives.** (a) RC of the device itself (channel resistance × coplanar-electrode capacitance), which can be tens of ps for kΩ channels and fF electrodes; (b) dispersion of the on-chip line; (c) signal pickup by direct illumination of the Au electrode. None is excluded by a measurement. The thickness and material dependence of the lifetime (Fig. 4c, Fig. 1b) argues against a single fixed circuit time, which is the strongest point for the paper.

**Standard practice.** Measured system response, device impedance and an RC estimate (P-5, P-23); a reference device (e.g. metal-only gap) with the same electrodes.

**Strongest reading.** The platform removes external readout delays and resolves photocurrent transients with 14–70 ps decays that vary with material and thickness. That these decays are intrinsic to the interface is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** A-01, A-03
- **Basis:** paper: Fig. 1b; Fig. 2c inset; Fig. 2d; Methods p. 11; C-003
- **Would settle it:** Device impedance and RC estimate plus the measured system impulse response, and the transient for a metal-only reference gap.
- **Summary:** External delays are removed, but the device's own RC and the system response are not shown, so "intrinsic" is unestablished.

## Group A summary

- Verdicts: 0 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-03, A-04
- Registry changes made in this phase: none
