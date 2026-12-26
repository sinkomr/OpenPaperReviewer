# Group A: Device and transport characterization

### A-01: broad ν = -2 plateau at Deff = 0.69 V/nm

**Claim (verbatim).** "At fixed Deff = 0.69 V/nm, the Hall resistance of Sample-S23 exhibits a plateau that over a broad range of ntot, with the Hall resistance RH close to the quantized value h/(2e 2 )" (p. 2)

**Internal evidence.** Fig. 1d shows RH flat near 12.9 kΩ from ntot ≈ -0.18×10^13 cm^-2 to the right edge. Within the blue band (0.15 to 0.85×10^13) Rxx is near zero on the plot's kΩ scale. Between ntot ≈ -0.18 and +0.1×10^13, however, RH is already flat at about 12.9 kΩ while Rxx is about 7 kΩ falling to 0.6 kΩ (±0.3 kΩ, read from the panel). A Hall resistance pinned at the quantized value alongside kΩ-scale dissipation is not what an ordinary quantum Hall state gives, and the text does not discuss it.

**Literature.** Broad ν = ±2 plateaux in this system were reported before [C-001].

**Alternatives.** Processing or clipping of the RH trace, contact-pair mixing, or separately acquired RH and Rxx traces; nothing in the paper distinguishes them.

**Strongest reading.** A wide ν = -2 plateau with small Rxx within the shaded band, at graphical resolution.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; C-001
- **Summary:** the plateau is shown; flat RH where Rxx is kΩ-scale, outside the shaded band, is left unexplained

### A-02: minimum Rxx ≈ 100 mΩ

**Claim (verbatim).** "a robust ν = -2 Hall plateau is accompanied by a minimum of Rxx ≈ 100 mΩ" (p. 2)

**Internal evidence.** Fig. 1d has a 0-14 kΩ axis, so 100 mΩ cannot be read from it. The temperature, current and contact pair of this value are not stated, and no Rxx is shown at 20, 50, 60 or 100 K at the operating point. If true, the value is large for metrology: 0.1 Ω / 12906 Ω = 7.7×10^-6. With ΔRH = s·Rxx, staying within the claimed 3.4×10^-8 (0.44 mΩ) needs |s| < 0.0044; s is not measured.

**Literature.** The graphene companion guide asks for Rxx at the 10 µΩ level for nΩ/Ω work, or a measured s and a correction [C-002]. The 2002 draft of the general guidelines gives the same logic [C-003].

**Alternatives.** 100 mΩ may be a noise or offset floor of the sweep; a much lower true Rxx is possible but not shown.

**Standard practice.** Rxx on both sides of the bar at the measurement temperature and current (P-11): not done or not reported. The claim of a metrological plateau needs it.

**Strongest reading.** Rxx is small compared with a kΩ scale in the shaded band.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 2, Fig. 1d; C-002
- **Would settle it:** Rxx (both sides) against T at the exact operating gate voltages, at 10 µA, with a nanovoltmeter, and a measured s.
- **Summary:** value not visible in any figure, conditions unstated, and far above what ppb-level work tolerates without a measured correction

### A-03: contact resistances in the tens of ohms

**Claim (verbatim).** "the contact resistance of the QHR device is mostly in the tens of Ohms" (p. 2)

**Internal evidence.** Asserted; no values, method or temperature.

**Literature.** The guides ask for contacts below about 10 Ω for i = 2, measured under operating conditions [C-002]; the 2002 draft reports GaAs deviations below 10^-9 at 0.3 K for voltage contacts under 100 Ω [C-003]. Tens of ohms may therefore be tolerable, but it is above the usual recommendation and unverified.

**Standard practice.** Three-terminal values per contact (P-12).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2; C-002
- **Would settle it:** a table of three-terminal contact resistances at 50 K and 100 K at operating gates.
- **Summary:** no data given

### A-04: ν = -2 and -6 regions

**Check.** Fig. 1f shows broad regions labelled -2 and -6, and Fig. 1e low Rxx over much of the positive-ntot side, with resistive regions at negative Deff; consistent with [C-001]. The sign label (ν = -2 at positive ntot, RH positive) is not explained.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1e,f; C-001
- **Summary:** shown in the maps

### A-05: gate leakage does not affect the precision measurement

**Claim (verbatim).** "Both gates exhibit extremely low leakage currents on the order of 10−11 A, suggesting that these weak leakage currents does not introduce an obvious contribution to the high precision resistance measurements." (p. 4)

**Internal evidence.** Fig. 3b,c were taken at 5 T, not 12 T, with colour scales -6 to 2 and -5 to 10 in 10^-11 A, so up to about 10^-10 A. Against 10 µA, 10^-11 A is 10^-6 and 10^-10 A is 10^-5. A budget of 10^-8 needs the current error below 10^-13 A. The text's "<10−11 A" (p. 2) is tighter than the colour scales. A DC gate leakage that does not change with bias polarity cancels under current reversal, so these numbers do not show that the error is large; they also do not show that it is small, because what matters is the part that follows the bias voltage, which is not measured.

**Literature.** The 2002 guideline draft asks for leakage resistances of at least 5×10^12 Ω, and 10^14 Ω in gate leads when the gate voltage far exceeds the Hall voltage, checked before each precise measurement [C-003].

**Alternatives.** Leakage through hBN or CrOCl that varies with bias; leakage in wiring.

**Standard practice.** Leakage resistance of leads and gates (P-14). No derivation of the 1×10^-8 "leakage and thermal" term is given.

**Strongest reading.** DC gate currents at 5 T are no larger than about 10^-10 A; the static part is removed by reversal.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,c, p. 4; C-003
- **Would settle it:** leakage resistance of each gate and lead (change of gate current with bias polarity) at 12 T and 50 K, at the operating gates.
- **Summary:** the measured currents are 10^-6 to 10^-5 of the bias and the bias-dependent part, which matters, is not bounded

## Group A summary

- Verdicts: 2 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
