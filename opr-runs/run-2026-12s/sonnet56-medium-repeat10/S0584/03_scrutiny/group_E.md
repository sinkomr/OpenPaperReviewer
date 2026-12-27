# Phase 3: Group E

### E-01: Both spin Hall effects oscillate as moments evolve with temperature

**Claim (verbatim).** "in non-collinear IrMn3, both the non-magnetic spin Hall effect (NMSHE) and the magnetic spin Hall effect (MSHE) exhibit oscillations as the triangularly ordered magnetic moments of IrMn3 evolve with temperature." (Abstract, p. 1)

**Internal evidence.** Fig. 6 (300 K, 0.1 mA) is the only case with oscillations. Fig. 3 (10 K, 0.1 mA) and Fig. 4 (75 and 300 K, 0.05 mA) show none. The only same-current temperature comparison is Fig. 3 against Fig. 6. The Py null there is on a scale that could hide the signal (C-03); the Pt trace (Fig. 3(e)) is smooth on a finer scale, so the Pt data do differ between 10 and 300 K, but two temperatures do not identify a cause. Elsewhere current and device also differ (R at 300 K is about 570 Ω in Fig. 4 and 510 Ω in Fig. 6 for nominally the same Py stack). No measurement follows the triangular moments with temperature.

**Literature.** The magnetic spin Hall effect is identified by its sign change when the antiferromagnetic order is reversed [C-003]; no such test is made.

**Alternatives.** See D-01: temperature cycling and instrumental periodicity; a device-to-device difference.

**Standard practice.** P-5, P-6, P-7, P-16.

**Strongest reading.** At 300 K and 0.1 mA, one IrMn3/Py device shows a field-periodic resistance modulation and one IrMn3/Pt device a weak irregular one.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 3, 4, 6
- **Would settle it:** One device of each stack measured at several temperatures and currents with repeated sweeps.
- **Summary:** Oscillations are shown at one temperature only; no temperature series, moment measurement or separation of NMSHE from MSHE exists.

### E-02: Influence of the interface magnetism

**Claim (verbatim).** "These oscillations are strongly influenced by the magnetic properties at the interface between IrMn3 and the adjacent material." (Abstract, p. 1)

**Internal evidence.** Py: regular, about 0.14 Ω. Pt: irregular, about 0.005 Ω. One device each. Py also has a bulk AMR 1700 times larger (C-04), so the difference need not be interfacial.

**Alternatives.** Read-out sensitivity of the adjacent layer; device-to-device variation; thermal sensitivity.

**Standard practice.** P-3, P-4.

**Strongest reading.** The measured modulation depends on which layer (Py or Pt) is on top, in one device of each.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Would settle it:** A Cu spacer between IrMn3 and Py, several devices per stack, and single-layer references.
- **Summary:** The modulation differs between the Py and Pt devices, but attribution to interface magnetic properties is not isolated.

### E-03: Py is MSHE driven and Pt is NMSHE dominated

**Claim (verbatim).** "When permalloy is used as the adjacent layer, the oscillating magnetoresistance is primarily driven by the magnetic spin Hall effect (MSHE), whereas in the case of platinum, the non-magnetic spin Hall effect (NMSHE) dominates." (Conclusion, p. 15)

**Internal evidence.** No reversal of the antiferromagnetic order, current reversal, thickness series or harmonic measurement is shown.

**Literature.** Separating MSHE from SHE relies on its odd parity under reversal of the magnetic order [C-003].

**Alternatives.** Either effect, neither, or an artefact could give the same traces.

**Standard practice.** P-6, P-15.

**Strongest reading.** The Py and Pt devices behave differently.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-06
- **Basis:** paper: Fig. 6, conclusion
- **Would settle it:** Spin-torque measurements after opposite field-annealing of the antiferromagnetic order.
- **Summary:** No measurement separates the two effects; the assignment follows from which adjacent layer is used.

### E-04: Intensity scales with DC current

**Claim (verbatim).** "The intensity of the oscillations is found to scale with the applied DC current." (Conclusion, p. 15)

**Internal evidence.** Fig. 6 uses 0.1 mA only. Fig. 4 uses 0.05 mA on a different device and shows no oscillation, which is not a scaling measurement. Sec. II states that 'A systematic current-dependent study would be required to establish the threshold current and the scaling of oscillation frequency and amplitude with IDC.' The statement that oscillatory behaviour depends on the current 'as discussed in Fig. 4' has no current series behind it.

**Literature.** The 2023 preprint [C-007] reports, in different devices with pulsed current, no oscillation at 2 mA and oscillation at 20 mA; it does not establish a scaling for these DC devices.

**Alternatives.** Not applicable: the measurement is absent.

**Standard practice.** P-13.

**Strongest reading.** No current dependence is established by this paper.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. II p. 14, conclusion, Fig. 6
- **Would settle it:** Amplitude against current, both polarities, on one device.
- **Summary:** No current dependence is shown, and the paper itself says a systematic current study is still required.

### E-05: Spin-torque driven sustained oscillations

**Claim (verbatim).** "Depending on the nature of the adjacent material, spin torques act at the interface either unidirectionally or bidirectionally, leading to sustained oscillations of the interfacial magnetization." (Conclusion, p. 15)

**Internal evidence.** Fig. 5 is a schematic. A DC resistance against field does not by itself show sustained precession, which at tens of kOe would be at many GHz. Estimate: J = I/(w t), t at least 16 nm (IrMn3 plus Py or Pt). For w = 10 µm, J = 1e-4/(1e-5 × 1.6e-8) = 6e8 A/m2 = 6e4 A/cm2; for w = 2 mm, 3e2 A/cm2. The device width is not stated.

**Literature.** A spin Hall driven nano-oscillator threshold of about 0.2 mA in a 1.2 µm × 6 nm Ta strip [C-004] is about 3e6 A/cm2 (my calculation from their dimensions), at 160 Oe. At 0.1 mA the present devices would need w below about 0.2 µm to reach that, and the threshold at tens of kOe should be higher still.

**Alternatives.** Quasi-static causes of a field-periodic resistance (see D-01).

**Standard practice.** P-5, P-7, P-16.

**Strongest reading.** A quasi-periodic resistance variation with field is recorded; no oscillation of magnetisation is shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-06, E-04
- **Basis:** paper: Fig. 6, Fig. 5; C-004
- **Would settle it:** Microwave emission or ST-FMR linewidth against current, with device dimensions.
- **Summary:** No dynamics are measured, and the current density is likely orders of magnitude below demonstrated spin Hall oscillator thresholds.

### E-06: Origin in uncompensated surface Mn spins

**Claim (verbatim).** "The oscillations detected here through anisotropic magnetoresistance (AMR) measurements in IrMn3/adjacent-material heterostructures originate from uncompensated Mn spins at the surface of the IrMn3 layer." (Sec. II, p. 12)

**Internal evidence.** Figs. 2 and 6 are not linked: exchange bias, which reflects uncompensated spins, is nearly gone at 300 K (about 3 Oe) where the modulation is seen and large at 10 K where none is seen.

**Alternatives.** See D-01.

**Standard practice.** P-3, P-15.

**Strongest reading.** None for the origin.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, Sec. II p. 12
- **Would settle it:** Modulation amplitude against interface treatment (spacer, roughness) and temperature.
- **Summary:** No measurement probes surface Mn spins in relation to the modulation.

### E-07: Pioneering nature of the phenomenon

**Claim (verbatim).** "Such experimental analyses demonstrate the pioneering nature of this phenomenon" (Abstract, p. 1)

**Internal evidence.** The paper asserts priority and does not cite the preprint.

**Literature.** arXiv:2311.11401 (November 2023) reports field-periodic magnetoresistance oscillations in Py/IrMn3 and Pt/IrMn3 bilayers under pulsed current, assigns them to NMSHE and MSHE, and calls them new [C-007]. It is a preprint and shares an author with this paper. It used 20 nm IrMn3 and pulsed current.

**Alternatives.** The authors could reply that the preprint is their group's unreviewed, pulsed-current precursor and that the DC observation (Sec. II, p. 14) is new. The sentence claims priority for the phenomenon, not for DC detection, and the data cannot establish priority for either, so no narrower priority claim is shown.

**Standard practice.** P-19.

**Strongest reading.** The DC, 10 nm data are additional to the earlier pulsed-current report.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** C-007; paper: Abstract
- **Would settle it:** Cite the earlier work and state what is new.
- **Summary:** A 2023 preprint, not cited, already reports magnetoresistance oscillations in IrMn3/Py and IrMn3/Pt attributed to NMSHE and MSHE.

### E-08: Validation under different conditions

**Claim (verbatim).** "which is validated through magnetoresistance measurements performed under different experimental conditions." (Abstract, p. 1)

**Internal evidence.** Of the temperature and current settings reported (10 K, 0.1 mA; 75 and 300 K, 0.05 mA; 300 K, 0.1 mA), a modulation appears only in the last. There it is seen in three field directions in the Py device with similar periods (Fig. 6(a-c)) and irregularly in the Pt device (Fig. 6(d-f)). No repeat of the same sweep, second device of the same stack or second method is shown.

**Alternatives.** See D-01; a disturbance tied to time or temperature during a sweep would also recur in all directions.

**Standard practice.** P-4, P-5, P-6.

**Strongest reading.** The Py modulation period recurs in sweeps along three field directions at 300 K and 0.1 mA. This does not validate its attribution to spin Hall effects (E-01).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4, 6
- **Would settle it:** Repeated sweeps on two or more devices and an independent detection method.
- **Summary:** The Py modulation recurs across three field directions at one temperature and current; the other settings show none, and no repeat, second same-stack device or second method exists.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 5 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
