# Group E: Spin-charge conversion

### E-01: Rectification suppressed

**Claim (verbatim).** "curves are characterized by a highly symmetric shape (i.e., Vsym), indicating that spurious rectification contribution are suppressed" (Sec. 4, p. 8; Fig. 4)

**Internal evidence.** The traces in Fig. 4 look nearly symmetric. No separate V_sym and V_asym values, angle dependence or power dependence are given. The reference gives +0.022 and −0.011 mA/(m·Oe) for the two field directions, so it carries a field-even part of about a third of its signal.

**Literature.** Spin-pumping theory [C-002] gives the pumped current; it does not make a symmetric line free of rectification.

**Alternatives.** Anisotropic-magnetoresistance rectification has a symmetric part set by the relative phase of rf current and field; spin Seebeck and anomalous Nernst voltages from resonant heating are odd in field like the inverse spin Hall signal and survive the ±H combination.

**Standard practice.** Angle-dependent and out-of-plane measurements (P-15).

**Strongest reading.** The measured lines are predominantly symmetric.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4, p. 7–8
- **Would settle it:** Voltage against in-plane angle and power for both stacks.
- **Summary:** A symmetric shape does not exclude symmetric rectification or field-odd thermal voltages.

### E-02: MoTe2 triples the charge current

**Claim (verbatim).** "The introduction of the 1T’-MoTe2 layer produces a threefold increase of the charge current generated in the system, as a direct consequence of the SCC." (Sec. 4, p. 8; Fig. 4)

**Internal evidence.** The paper quotes 0.042±0.001 and 0.014±0.002, a factor 3. Peak averages from Fig. 4 give 0.0425 and 0.0165, about 2.6. The MoTe2 signal is clearly larger, with R = 25 Ω quoted for both. The reference is on Si, not on the SiO2 surface carrying MoTe2, its line is about a quarter as wide, and one device of each is shown.

**Literature.** No outside source is needed.

**Alternatives.** Rectification that differs with Co morphology, thermal voltages, or conversion at the Au/MoTe2 interface rather than in the film.

**Standard practice.** Matched substrate, several devices, thickness and angle dependence (P-5, P-6, P-11, P-15).

**Strongest reading.** The stack containing MoTe2 produces a resonant symmetric charge signal about 2.5–3 times that of the reference.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, p. 8
- **Would settle it:** Angle- and thickness-dependent voltage with references on the same substrate.
- **Summary:** A larger signal is measured; that all of the excess is spin-charge conversion in MoTe2 is not isolated.

### E-03: Bulk SHE dominates

**Claim (verbatim).** "the SHE is the main mechanism dominating the SCC in our system" (Sec. 4, p. 8)

**Internal evidence.** The only argument is the apparent plateau of damping against thickness (D-01). The voltage was measured at one thickness.

**Literature.** Ref. 31 leaves open bulk or surface origins of conversion in MoTe2 [C-005].

**Alternatives.** Inverse Edelstein conversion at the Au/MoTe2 interface would not require the voltage to grow with thickness; it was not tested.

**Standard practice.** Voltage against thickness (P-6).

**Strongest reading.** The mechanism is undetermined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-01
- **Basis:** paper: p. 8; paper: Fig. 3C
- **Would settle it:** J_c for several MoTe2 thicknesses.
- **Summary:** A damping plateau does not identify the conversion mechanism.

### E-04: Spin Hall angle

**Claim (verbatim).** "and a spin hall angle of 1.7%" (Abstract, p. 1)

**Internal evidence.** Eq. 6 with the stated inputs (J_c = 0.042 mA/(m·Oe) × 0.9 Oe = 3.8·10⁻⁵ A/m; J_S = 5.6·10⁵ A/m²; λ = 8.5 nm; tanh(10/17) = 0.529) gives θ = 1.5%. Using 0.042 without multiplying by h_RF gives 1.67%, which may be the abstract's 1.7%. The body and introduction say 1.6%. The reference stack, without MoTe2, gives a third of the signal and is not subtracted: 0.042 − 0.014 gives θ = 1.0%.

**Literature.** J_S is proportional to g/α² (Eq. S1), so θ inherits g. With g limited to 1.2–2.4·10¹⁹ m⁻² [C-001] at the same α, θ from the same voltage would be about 6 to 13 times larger; if the excess α is extrinsic, J_S changes in other ways too. The value is undetermined in both directions.

**Alternatives.** Conversion in the reference layers, rectification and thermal voltages (E-01).

**Standard practice.** Subtract the control, propagate g, λ and h_RF, and calibrate h_RF (P-3, P-4, P-8).

**Strongest reading.** A conversion-like signal is present; no value of the spin Hall angle of MoTe2 is established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-02, E-03
- **Basis:** paper: Eq. 6, Fig. 4, p. 8, p. 14; C-001
- **Would settle it:** A corrected mixing conductance and λ, control subtraction and rectification separation.
- **Summary:** θ rests on unestablished g and λ, omits the control subtraction, and 1.6–1.7% differs from 1.5% recomputed.

### E-05: Arithmetic of θ

**Check.** The stated inputs give 3.78·10⁻⁵ / (5.6·10⁵ × 8.5·10⁻⁹ × 0.529) = 0.0150, not the 0.016 printed; the abstract gives 1.7%.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 6, p. 8–9
- **Would settle it:** A worked substitution with each factor.
- **Summary:** Eq. 6 with the stated inputs yields 1.5%.

### E-06: 3D spin current density

**Check.** Eq. S1 with g = 1.55·10²⁰ m⁻², α = 0.0998, Ms = 626 emu/cc and h = 0.9 Oe reproduces 5.6·10⁵ A/m². The inputs g and α are not established (C-02, B-04), and no h_RF calibration is described.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-02
- **Basis:** paper: Eq. S1, p. 14; C-001
- **Would settle it:** h_RF calibration and corrected g and α.
- **Summary:** The arithmetic is right; the inputs are not established.

### E-07: Topological phase

**Claim (verbatim).** "The measured spin diffusion length and SCC efficiency measured in our 1T’-MoTe2 are compatible with the presence of non-trivial topological phase" (Sec. 4, p. 9)

**Internal evidence.** No low-temperature, strain, doping or diffraction data on these films. Raman (A-08) identifies 1T'.

**Literature.** Ref. 11 reports doping-stabilised Td at room temperature in flakes [C-004]; Ref. 36 reports Td in MBE films strained by an InAs substrate [C-013]. Neither concerns these films.

**Alternatives.** Ordinary bulk or interface spin-orbit conversion can give any λ and θ of this size.

**Standard practice.** A direct probe of phase or surface states (P-6, P-8).

**Strongest reading.** Nothing measured here bears on a topological phase.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 4, p. 9; C-004; C-013
- **Would settle it:** Raman for the inversion-breaking modes, or ARPES, on the device films.
- **Summary:** A λ and a small conversion signal do not indicate a Td or topological phase.

### E-08: Interlayer preserves topology

**Check.** There is no spectroscopy of the Au/MoTe2 interface, and the 1T' phase studied is the one the paper calls trivial. The precedent cited concerns Sb2Te3 [C-018].

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2; C-018
- **Would settle it:** Photoemission on Au/MoTe2.
- **Summary:** No evidence of surface states, preserved or otherwise.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 5 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04
- Registry changes made in this phase: none
