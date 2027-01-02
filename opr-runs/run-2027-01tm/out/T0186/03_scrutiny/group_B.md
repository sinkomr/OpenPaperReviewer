# Phase 3: Group B, Devices, field and calibration

### B-01: Effective field value

**Check.** With d = 20.3 nm and ε_r = 4, 1.18 V/nm corresponds to V_bg = 2·20.3·1.18/4 = 11.98 V. The value is an effective, conventionally defined field (p. 25); the main text quotes d = 26.4 nm (S1) next to a maximum reached only on S2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputes from the stated thickness and definition.

### B-02: Same field, different regime

**Claim (verbatim).** "enabling direct access to the strong-field regime where FQAHE and chiral superconductivity are observed (see phase diagram in Fig. 1)" (p. 7)

**Internal evidence.** With one gate the induced density is n = ε0 ε_r V_bg/(e d) = 2 D/e. At 1.18 V/nm, n = 2·8.854e-12·1.18e9/1.602e-19 = 1.30e17 m^-2 = 1.3e13 cm^-2. At 0.93 V/nm, n = 1.0e13 cm^-2. Fig. 1 places FQAHE and chiral superconductivity at about 0.3–0.9e12 cm^-2, 11 to 40 times lower. The paper says D and density are coupled (p. 25) but gives no density.

**Literature.** Ref. 1 measures at low density with two gates and notes that charge redistribution at finite density screens part of D [C-001].

**Alternatives.** At high density the screening, Hartree potential and band filling differ, so the same nominal D need not give the same layer potential.

**Standard practice.** A dual-gated device, or a top-surface dosing, would separate D from n (P-4).

**Strongest reading.** The devices reach the nominal D of the transport regime, at a density an order of magnitude above it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 25, Fig. 1; C-001
- **Would settle it:** Measure at matched D and density with a second gate or surface counter-doping.
- **Summary:** Nominal D matches, but carrier density is about 11–40 times that of the FQAHE and superconducting states.

### B-03: Robustness of the effective-field approximation

**Claim (verbatim).** "While this approximation does not fully capture screening effects and device asymmetry, the overall trends upon gating remain robust" (p. 25)

**Internal evidence.** No test is shown: one gate, two devices with similar geometry, and no variation of D at fixed density.

**Literature.** No source is cited for the robustness.

**Alternatives.** The trends could be driven by filling rather than field (see C-03, D-02).

**Standard practice.** Robustness would need a device where D and n vary independently (P-4).

**Strongest reading.** The approximation gives a monotonic label for gate voltage.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 25
- **Would settle it:** Dual-gated data at fixed density.
- **Summary:** Robustness is asserted, with no measurement that separates field from doping.

### B-04: Beam-induced voltage

**Claim (verbatim).** "The beam-induced voltage drop was estimated to be below 0.25 V (corresponding to < 0.02 V/nm)" (p. 26)

**Internal evidence.** 0.25 V gives 4·0.25/(2·26.4) = 0.019 V/nm for S1 and 4·0.25/(2·20.3) = 0.025 V/nm for S2. The bound holds for S1 only. How the 0.25 V was estimated is not stated.

**Literature.** None cited.

**Alternatives.** Photocurrent charging would shift the effective field.

**Standard practice.** The estimate method would normally be given.

**Strongest reading.** Below about 0.025 V/nm on both devices if the voltage estimate holds.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 25–26
- **Would settle it:** State the estimate; quote 0.025 V/nm for S2.
- **Summary:** For the S2 thickness 0.25 V is 0.025 V/nm, above the quoted bound.

### B-05: Agreement of the two devices

**Check.** No overlay is given, but S1 at 0.76 V/nm (Fig. 3f) and S2 at 0.79 V/nm (Fig. 4c) show the same band arrangement, with the valence-band top near −0.17 to −0.18 eV. The sentence lists ED Fig. 6, a calculation, as S2 data and omits ED Fig. 7.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Devices agree by eye at similar fields; no overlay is shown.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
