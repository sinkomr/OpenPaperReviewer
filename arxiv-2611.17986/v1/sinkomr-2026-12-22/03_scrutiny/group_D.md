# Group D: Electrical behaviour and device outlook

### D-01: TiN metallic after MOVPE

**Check.** The dotted line of Fig. 5 is linear with about 27 mA at 0.26 V, about 10 Ω including probe contacts. Linear, low-resistance conduction shows the layer still conducts; a temperature dependence would be needed to prove metallicity, which is established for TiN.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Summary:** Low-resistance linear I–V on the exposed TiN.

### D-02: Ohmic contact

**Claim (verbatim).** "form an ohmic contact to the metallic TiN substrate." (Abstract)

**Internal evidence.** Fig. 5 shows six traces that are linear to quasi-linear and non-rectifying within ±1 V; resistances at ±1 V are about 50–125 Ω. All are from large Si-doped platelets (p. 8), i.e. the 0.01 µm⁻², 985 °C sample. No contacts were deposited.

**Reply from the paper.** Six traces through several platelets, a TiN–TiN reference (p. 8) and agreement with reported TiN contacts [50–52] support conduction without rectification. None of these fixes the current path or covers the other recipes, while the abstract and conclusion state the contact without that restriction.

**Literature.** Ohmic TiN/Al contacts to N-face n-GaN are reported with (6.0–7.2)×10⁻⁴ Ω cm² [C-010], and TiN work function 3.7 eV [C-011]. For a hexagon 10 µm across (area 6.5×10⁻⁷ cm²), 6×10⁻⁴ Ω cm² would give about 0.9 kΩ, well above the measured values; an epitaxial interface can be better, but this comparison does not by itself confirm the current path.

**Alternatives.** A shunt along the sidewall or through a damaged platelet to the TiN would also be linear. A linear two-probe trace argues against a strongly rectifying junction in either contact, but not for where the current flows (P-4, P-10).

**Standard practice.** Deposited top contacts, two probes on one platelet, area dependence or TLM.

**Strongest reading.** Current passes without rectification between probes on large Si-doped platelets of one ensemble and the TiN.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; p. 8; C-010
- **Would settle it:** Metal-capped platelets of known area from several recipes, with a two-probe same-platelet reference and area scaling.
- **Summary:** Non-rectifying conduction shown for large doped platelets of one sample; the contact is not isolated.

### D-03: Maximum current

**Check.** Fig. 5 shows the largest traces reaching about 19 mA at +1 V and 21 mA at −1 V; others reach about 8–13 mA. "Maximum" is correct.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Summary:** Matches the plot.

### D-04: Current limited by platelet size

**Claim (verbatim).** "the measured current, limited by the platelet’s lateral dimension (diameter ≤10µm), is sufficient to power GaN-based µ-LEDs" (p. 8)

**Internal evidence.** No platelet sizes are given for the traces and no area dependence is shown. At 10 µm across, 20 mA is about 3×10⁴ A/cm², so the device-current remark is plausible in magnitude.

**Alternatives.** Probe contact resistance, GaN bulk resistance or a shunt could set the current (P-10).

**Strongest reading.** Currents of 8–20 mA at 1 V are reached.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5; p. 8
- **Would settle it:** Current against measured platelet area with identical contacts.
- **Summary:** Nothing shows that lateral size sets the current.

### D-06: n-type doping

**Check.** SiH₄ supply is stated; no carrier type or concentration is measured (no Hall, C–V, Seebeck). Si is a known donor in GaN, so n-type is expected but not shown, and the undoped material may itself be n-type.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 3, 5
- **Would settle it:** C–V, Seebeck or Raman measurement of carrier type and density.
- **Summary:** n-type conduction and doping level are expected, not measured.

### D-07: µ-LED platform

**Claim (verbatim).** "the n-type GaN platelets, with diameters of approximately 2 µm, offer a potential platform for the fabrication of vertical InxGa1−xN based µ-LEDs." (Conclusion)

**Internal evidence.** The platelets about 2 µm wide are the 925 °C sample. For exactly that sample the paper reports no near-band-edge emission (Fig. 6a, p. 8), shows no I–V (Fig. 5 is the 985 °C large platelets) and measures no carrier type.

**Alternatives.** Not applicable.

**Reply from the paper.** The sentence says "potential platform", and p. 8 discloses the missing band-edge emission. The conclusion does not carry that caveat, and p. 8 gives no electrical data for this sample.

**Standard practice.** Band-edge emission, conduction and doping on the platelets proposed for devices (P-6).

**Strongest reading.** Their shape and size make them a morphological candidate, subject to improving the optical quality shown in this paper and verifying contact and doping.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Conclusion; Fig. 6(a) red; p. 8; Fig. 5
- **Would settle it:** I–V, carrier type and RT CL with band-edge emission on the 2 µm platelets, or a recipe that gives both.
- **Summary:** The ≈2 µm sample has no band-edge emission and no electrical data; only its geometry supports the outlook.

### D-08: Power-device outlook

**Check.** Offered with "may". The layers have 50–110 nm stated roughness, pits in Fig. 4(c), and no electrical, dislocation or thickness data, so the outlook rests on coalescence alone.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c,d); p. 7
- **Would settle it:** Vertical I–V, dislocation density and thickness for a coalesced layer.
- **Summary:** Coalescence is shown; properties that devices need are not measured.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-06
- Registry changes made in this phase: none
