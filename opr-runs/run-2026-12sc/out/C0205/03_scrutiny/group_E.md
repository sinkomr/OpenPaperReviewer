# Phase 3: Group E, Polarity

### E-01: Current-direction symmetry

**Claim (verbatim).** "Reversing only the current direction leaves Γ unchanged to high accuracy." (Sec. II, p. 6; Fig. 4)

**Internal evidence.** Extracted circle/square ratios are mostly 0.6-1.4; at 10 V they reach 2.1 at 14.5 µA and 2.5 at 14.75 µA (negative gate).

**Literature.** Not applicable.

**Alternatives.** Drift between sweeps, which would also affect the gate-polarity comparison.

**Standard practice.** State uncertainties and measurement order (P-6).

**Strongest reading.** No systematic current-direction asymmetry above a factor of about 2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Would settle it:** Interleaved repeats of the four sign combinations.
- **Summary:** On average symmetric, but individual points differ by up to a factor of about 2.5.

### E-02: Gate-polarity asymmetry

**Claim (verbatim).** "reversing the sign of VG changes Γ measurably, sometimes by more than an order of magnitude." (Sec. II, p. 6; Abstract; Fig. 4)

**Internal evidence.** Extracted current-averaged ratios: 0.2-1.5 decades at 9 and 10 V; at 12 V mostly 0.2-1.5 decades. The effect exceeds the current-reversal scatter.

**Literature.** Gate-polarity differences have been reported in current-injection experiments [C-003].

**Alternatives.** Drift or charging history between polarity blocks; order of measurement is not stated (P-6). One device.

**Standard practice.** Interleaved polarities and repeats would strengthen it.

**Strongest reading.** As written, for this device and these runs.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Summary:** VG > 0 exceeds VG < 0 by up to about 1.5 decades at three voltages and both current signs.

### E-03: Literature is symmetric

**Claim (verbatim).** "This sign-independence is considered a benchmark for candidate mechanisms [31]." (Sec. II, p. 6)

**Internal evidence.** Used to present the asymmetry as new against the literature.

**Literature.** De Simoni et al. and Rocci et al. report suppression for both signs [C-009, C-002]. Ritter et al. state that an asymmetry would naively be expected under injection and report one: negative polarity about four times more power-efficient [C-003].

**Alternatives.** Not applicable.

**Standard practice.** Report [31]'s asymmetry.

**Strongest reading.** Critical-current suppression is usually reported as roughly symmetric in VG; asymmetry against injected current or power has been reported.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003; C-009; C-002
- **Would settle it:** Restate with [31]'s result.
- **Summary:** [1] and [8] report bipolar suppression, but [31] itself reports and discusses a polarity asymmetry.

### E-04: Ohmic heating is even

**Check.** Power dissipated by an ohmic path goes as VG² and is even in VG.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. II
- **Summary:** Power dissipated by an ohmic path goes as VG² and is even in VG.

### E-05: Emission predicts opposite asymmetry

**Claim (verbatim).** "This is the opposite of the asymmetry expected from field-emission heating." (Sec. II, p. 6)

**Internal evidence.** The heating per electron argument holds, but the rate is current times effect per electron. Emission from the wire edge (VG > 0) and from the gate (VG < 0) have different β and work function; with exponential dependence either sign can dominate. Phonons from electrons landing in the gate also travel through the membrane.

**Literature.** Rocci et al. find simulated emission strongly asymmetric between polarities, by several orders of magnitude, because the electrodes differ [C-002].

**Alternatives.** A sharper emitter on the wire side.

**Standard practice.** Compute or measure the emission for both polarities (P-18).

**Strongest reading.** At equal currents in both polarities, gate-to-wire emission would heat the wire more.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II; Fig. 4; C-002
- **Would settle it:** Emission current for both polarities from the measured geometry or a sister device.
- **Summary:** Only the energy per electron is considered; the emitted current itself differs between polarities with electrode shape and can differ by orders of magnitude.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
