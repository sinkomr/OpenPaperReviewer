# Scrutiny, group C: Insulating state at low temperature

### C-01: Insulating state in 6 nm films

**Claim (verbatim).** "an insulating gap opens around the Dirac point, as the conductivity is reduced to a value smaller than a permille of e2 /h" (§V, p.3, Fig. 4a)

**Internal evidence.** Fig. 4a floor is 5e-5 e^2/h; with L/W = 5.8 this is a sheet conductivity below 3e-4 e^2/h. Figs. 4b and S3 (1e-5 e^2/h) show the same kind of region on Au-contacted devices. The region closes with bias and gate.

**Literature.** Insulating behaviour of ultrathin (Bi,Sb)2Te3 has been reported before [C-002].

**Alternatives.** Instrument floor: the conductance rises by two to four decades with bias and gate on the same set-up, so the suppression is a property of the device.

**Standard practice.** Noise floor, amplifier impedance and excitation are not stated (P-10); they do not change the qualitative result.

**Strongest reading.** As written, read as conductance falling below the floor at low bias and 100 mK. The location of the Dirac point in these devices is inferred from the Fig. 3 device.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a, 4b, S3a-b
- **Summary:** Maps from several devices show current at the noise floor at low bias near a gate-tunable point.

### C-02: Superconducting origin of edge peaks

**Claim (verbatim).** "The enhanced conductivity could be due to the enhanced density of states of a superconductor just above the gap edge" (§V, p.3; Fig. 4a)

**Internal evidence.** The Fig. 4a peaks lie at several mV and move with gate voltage. The Au device lacks them, but differs also in contacts, size, probe geometry and film. The paper words this as a possibility.

**Literature.** From recollection, not checked: titanium (Tc below 1 K) has a gap of order 0.1 meV, so a single junction would put peaks far below 1 mV.

**Alternatives.** Sharp onset of conduction at a threshold (Coulomb blockade or breakdown of a disordered insulator) can give a dI/dV overshoot without superconductivity.

**Standard practice.** A field or temperature dependence of the peaks would test it; Fig. 7 says peaks vanish above 200 mT but does not show them for the Fig. 4a device.

**Strongest reading.** Peaks appear in Ti/Pd devices and not in the Au device shown; their origin is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, 4b
- **Would settle it:** dI/dV of the Fig. 4a device versus B and T, with the peak bias followed.
- **Summary:** Peaks sit at millivolt bias, far above plausible superconducting gaps, and no test is offered.

### C-03: Bias drops entirely between the probes

**Claim (verbatim).** "In the gapped region, we observe that Vxx equals Vbias : the bias voltage drops entirely over the (top-gated) region between the voltage probes as visible in Fig. 5" (§V, p.4, Fig. 5)

**Internal evidence.** In the Fig. 5 inset the V_xx traces follow the unit-slope line only up to |V_source| of about 0.008-0.04 V (±0.005), depending on gate voltage, and then level off. On the 80 µm device the gap edge at V_TG ≈ 1 V is about 0.18 V two-terminal (Fig. S3a) but about 0.10-0.12 V four-terminal (Fig. 4b). Device and temperature of Fig. 5 are not stated.

**Literature.** None needed.

**Alternatives.** Finite voltmeter input impedance: at the quoted floor the channel resistance exceeds 1 GΩ, comparable to or above typical amplifier inputs, so V_xx readings there need the input impedance to be stated. The two maps may also be from different sweeps with different gate-bias skew.

**Standard practice.** Amplifier impedance and leakage are normally given for floating-probe readings on GΩ samples (P-10).

**Strongest reading.** Near zero bias V_xx tracks V_bias, so there is no large series drop at the current contacts there.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5 inset; Fig. 4b; Fig. S3a
- **Would settle it:** State the voltmeter input impedance; plot V_xx/V_bias over the whole gapped region for the Fig. 4b device.
- **Summary:** True close to zero bias only; at larger bias still inside the mapped gap, part of the voltage drops elsewhere.

### C-04: Gap is intrinsic to the film, not contacts

**Claim (verbatim).** "the insulating character stems from the ultrathin film itself, and not from an interface/contact effect" (§V, p.4; §VII)

**Internal evidence.** In generation 2 the gate covers only the region between the voltage probes and is separated from the contacts (§III), yet the gap size follows V_TG (Figs. 4b, S3). Au contacts remove titanium. This is stronger evidence than the Fig. 5 argument (C-03).

**Literature.** None needed.

**Alternatives.** Schottky barriers at the current contacts would not follow a gate that does not reach them. Barriers at the ungated-to-gated boundary lie in the film. "Film" includes disorder, holes and roughness, so this does not select hybridization (F-02).

**Standard practice.** A length series on one film would further separate series from distributed resistance; two lengths are given in Fig. S3.

**Strongest reading.** As written: the insulating state is controlled by the gated film region, whatever its mechanism.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, Fig. S3, §III
- **Summary:** The gate dependence in generation 2 devices, where only the central channel is gated, places the insulating state in the film.

### C-05: 9 nm film lacks strong insulation

**Check.** The inset of Fig. 6 reads a minimum of about 0.55 e^2/h rising to 0.95 e^2/h. With L/W = 4.9 the film is conducting. This holds for the one device shown, measured over ±0.12 mV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6
- **Summary:** The device keeps about 0.5 e^2/h at zero bias and 100 mK.

### C-06: Insulating phase only in 6 nm films

**Claim (verbatim).** "measure an insulating phase around the Dirac point for low bias and at sub-Kelvin temperatures only in samples fabricated from the 6 nm films" (Abstract; §VII)

**Internal evidence.** One 9 nm device: 6.1 µm × 1.25 µm, Ti/Pd, current-biased, swept over ±0.12 mV. The 6 nm gap devices are 37.5-148 µm long, Au devices voltage-biased up to ±0.4 V. No 9 nm film data on morphology or number of devices. The 6 nm device of Fig. 7a has no insulating state above about 0.2 T.

**Literature.** A thickness-driven onset of localization in (Bi,Sb)2Te3 is documented [C-002], at smaller thickness (3 QL and below) than here.

**Alternatives.** A thicker film is also likely less perforated, less rough and better screened, so thickness changes disorder and connectivity as well as the hybridization gap. Size alone does not explain it: the 9 nm device conducts at zero bias.

**Standard practice.** A thickness series with matched geometry and biasing, and several devices per thickness (P-3, P-4).

**Strongest reading.** One 9 nm Hall bar is not insulating, while several 6 nm devices are.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6; Fig. 7a; §VII
- **Would settle it:** Several 6 and 9 nm Hall bars of identical design, measured the same way, with AFM of each film.
- **Summary:** The comparison is one 9 nm device of very different size and biasing, and not every 6 nm device shown keeps a non-superconducting insulating state.

### C-07: Reproduced in various devices

**Claim (verbatim).** "This insulating phase is measured consistently in various devices fabricated from a BST film of thickness 6 nm, using either Ti/Pd or Au contacts" (§VII, p.6)

**Internal evidence.** Fig. 7a (Ti/Pd, "a device from a different film"): the only full gap closes at about 0.2 T and the caption attributes it to superconductivity; outside it dI/dV is nonzero at all bias, with a partial zero-bias dip. Fig. 7b,c and Fig. 4 show persistent gaps. Fig. S4c lists five devices whose threshold fields span a factor of about 100. The number made, measured and left out is not given. The thickness of the Fig. 7a film is not stated explicitly; the text treats it as one of the 6 nm devices.

**Literature.** None needed.

**Alternatives.** Film-to-film differences in disorder, as the paper suggests.

**Standard practice.** A device table with thickness, size, contacts and outcome, including non-insulating devices (P-11).

**Strongest reading.** Insulating behaviour recurs in several 6 nm devices with both contact types, with large differences in strength and at least one shown exception.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7a and caption; Fig. S4c; §VII
- **Would settle it:** A table of all 6 nm devices measured, with their zero-bias conductance at 100 mK and B above the superconducting scale.
- **Summary:** Several devices show it, but the Fig. 7a device does not once superconductivity is suppressed, and device yield is not reported.

### C-08: Largest gap near intrinsic chemical potential

**Claim (verbatim).** "The gap size is found to be the largest close to the intrinsic position of the chemical potential, which is tuned by controlling the Bi:Sb ratio" (§VII, p.6)

**Internal evidence.** Maximum at V_TG ≈ -0.5 V (Fig. 4a) and ≈ 1 V (Figs. 4b, S3); on the Fig. 4b device the gap at 0 V is about five times smaller than at 1 V. Only x = 0.72 is reported, so tuning by composition is a design intention here, not a result.

**Literature.** Composition tuning of the Dirac point in this alloy is established work cited as [22].

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** The gap peaks at small gate voltages compared with the ±10 V range.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, 4b, S3; §III
- **Would settle it:** Give the gate voltage of the maximum for each device beside a Hall measurement on it.
- **Summary:** The maximum is near, not at, zero gate, and only one Bi:Sb ratio was studied.

## Group C summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-04, C-05, C-06
- Registry changes made in this phase: none
