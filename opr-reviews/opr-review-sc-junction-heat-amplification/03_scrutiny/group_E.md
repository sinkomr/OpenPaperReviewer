# Group E: Mechanism and significance

### E-01: Heating the larger-gap electrode drives current against the voltage

**Claim (verbatim).** "Heating the electrode with the larger superconducting gap drives a quasiparticle current against the junction voltage" (Abstract)

**Internal evidence.** Fig. 6(a) is a direct heater on/off comparison at 25 mK: at PH = 0 the current between 10 and 90 µV is flat at about -0.15 nA (an apparent offset); at 22-73 pW it falls to about -3.8 nA at 85 µV. Fig. 1(c) shows the opposite sign at negative bias, as bipolar thermoelectricity requires. The gap asymmetry is established (A-02), and the voltage range of the negative current (below Vm ≈ 98 µV) matches where the theory places it [C-003].

**Literature.** [14] predicts ANC for a hot larger-gap electrode [C-003]; [17] observed it in the same materials with tens of pW heating, and deduced the temperature bias from fits [C-002].

**Alternatives.** (i) Heater current leaking into the junction branch: argued against by the coincidence of the 22 and 73 pW curves and the antisymmetry (B-02), not tested directly. (ii) Heating of the cold electrode too: that would reduce, not create, ANC. (iii) Heating-induced gap suppression without thermoelectricity: cannot give IV < 0 in a passive junction. What is missing is a quantitative link: no electrode temperature is measured or fitted, so the paper does not show that the observed current magnitude matches Eq. B1 for a plausible TH (AH-1, P-28). This limits confidence, not the verdict.

**Standard practice.** [17] fitted the I-V with theory to obtain the temperature bias [C-002]; doing the same here would complete the case.

**Strongest reading.** The claim as written for Device A; the quantitative agreement with the tunnelling model is not shown.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a), Fig. 1(c); C-003; C-002

### E-02: Simultaneous power delivery and amplification

**Check.** The 42 µV operating point has IT ≈ -1.3 nA (B-02) and is the operating point for the 7.7-11.4 dB gains of Fig. 3 (C-02, C-03). Both hold at the same point.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(c), Fig. 3

### E-03: First experimental demonstration

**Claim (verbatim).** "To our knowledge, this is the first experimental demonstration of voltage amplification driven by bipolar superconducting thermoelectricity" (Sec. I, p. 2)

**Internal evidence.** The paper cites its theoretical proposal [24] (March 2026) and earlier bipolar-thermoelectric experiments that report power generation and memory, not amplification [17-19].

**Literature.** [24] presents itself as a proposal [C-001]; [17] reports a thermoelectric engine without amplification [C-002]. An arXiv search (abstracts with "bipolar" and "thermoelectric", 50 results, run 2026-12-12) found no earlier experimental report of amplification. The search was limited to arXiv and to these terms, so this is a weak negative.

**Alternatives.** Earlier work on thermally controlled quasiparticle amplifiers (e.g. [10], a SINIS transconductance amplifier) uses a different mechanism; the claim is specific to bipolar thermoelectricity.

**Standard practice.** P-12: the claim is hedged ("To our knowledge").

**Strongest reading.** The claim as written, hedged.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; C-002; paper: Sec. I

### E-04: Establishes bipolar thermoelectricity as an amplification mechanism at mixing-chamber temperatures

**Claim (verbatim).** "These results establish bipolar superconducting thermoelectricity as a mechanism for direct voltage-to-voltage amplification at mixing-chamber temperatures." (Abstract)

**Internal evidence.** Quasi-static gain up to about 15 dB at a 25 mK bath in Device A, gain at 100 and 200 mK, gain in Device B, agreement with the circuit model (C-01, C-05, C-07, C-08), and a heater-dependent NDR attributed to bipolar thermoelectricity (E-01). As a statement that the mechanism produces voltage-to-voltage gain with the junction at mixing-chamber temperature, this holds. The load and heater bias resistor were at room temperature (Sec. II, p. 5), which does not affect the quasi-static mechanism.

**Literature.** Matches the proposal [C-001].

**Alternatives.** As for E-01.

**Standard practice.** Two devices; controls on heating; quasi-static only (stated in the abstract's previous sentences).

**Strongest reading.** The claim as written, read together with the abstract's "quasi-static"; practical viability is a separate claim (E-05).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3-7; C-001

### E-05: Viability for direct voltage-to-voltage amplification at mixing-chamber temperatures

**Claim (verbatim).** "establishing its viability for direct voltage-to-voltage amplification at mixing-chamber temperatures." (Sec. I, p. 2)

**Internal evidence.** Viability as an amplifier rests on figures of merit the paper states it has not measured: "the electrical bandwidth and input-referred noise remain to be measured" (p. 5). The paper also states that the 68 pW "does not represent the total amplifier power consumption or the thermal budget of an integrated device" and that load and heater resistor were at room temperature (p. 5). Further unaddressed points: the output impedance is high (recomputed for the 14 kΩ point: RL,eff|rd|/(|rd| - RL,eff) = 14.7 × 19.2 / 4.5 ≈ 63 kΩ), so a following stage would load it; the input sees a negative series resistance (RL,eff + rd < 0), so it must be driven from a low-impedance source; and operation needs a finite DC bias rather than the zero-bias point of the proposal (p. 3).

**Literature.** The proposal identifies compression, distortion, noise and bandwidth as the amplifier's figures of merit [C-001]; only gain and distortion are measured here.

**Alternatives.** Not applicable.

**Standard practice.** AH-3: noise, bandwidth, compression point and heat budget are the standard minimum for an amplifier claim.

**Strongest reading.** Quasi-static voltage gain above 10 dB is achievable with the junction at a 25 mK bath and about 68 pW of local heating. Viability for practical amplification at the mixing chamber is not yet shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II p. 5 ("remain to be measured"; room-temperature load and heater resistor); C-001
- **Would settle it:** Input-referred noise and small-signal bandwidth measured with the load at the mixing chamber, with the total dissipated power.

### E-06: Particularly attractive for integration at the mixing chamber

**Claim (verbatim).** "Operation at 25 mK, low local heating power, and compatibility with established superconducting fabrication techniques make this approach particularly attractive for integrating voltage amplification directly at the mixing chamber." (Sec. II, p. 5)

**Internal evidence.** The three premises hold: operation at 25 mK (C-12), about 68 pW local heating (B-04), standard shadow evaporation (App. A1). The next sentence of the paper qualifies the heat budget. "Particularly attractive" compares with alternatives (e.g. transistor amplifiers at 0.1-1 µW at the mixing chamber [C-005]) on local heating only; total dissipation of the heater bias and load, noise and bandwidth are not compared.

**Strongest reading.** The premises are established; whether the approach is more attractive than alternatives is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-05
- **Basis:** paper: Sec. II p. 5; App. A1; C-005
- **Would settle it:** A comparison of total dissipation, noise and bandwidth with mixing-chamber transistor amplifiers.

### E-07: RC-limited cutoff of order 100 MHz predicted in [24]

**Check.** [24] predicts a -3 dB cutoff "around 180 MHz, set by the RC time constant of the junction" [C-001]. "Of order 100 MHz" is a fair statement of this, for the proposal's parameters (RL ≈ 1.8 kΩ). For the present device (|rd| ≈ 19 kΩ, loads of 11-17 kΩ, ten times larger), the same RC estimate would give a lower cutoff, since the relevant resistances are about ten times larger; the paper does not claim the 100 MHz applies here.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001

### E-08: Amplification near mK devices limited by cooling power

**Check.** Background. [1] reports HBT amplifiers on the mixing-chamber stage dissipating 0.1-1 µW and 1-20 µW [C-005], which illustrates that amplifier dissipation at the mixing chamber is a design constraint. The statement is general background and is accepted as such.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-005

## Group E summary

- Verdicts: 6 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01 (for C-12)
- Registry changes made in this phase: none
