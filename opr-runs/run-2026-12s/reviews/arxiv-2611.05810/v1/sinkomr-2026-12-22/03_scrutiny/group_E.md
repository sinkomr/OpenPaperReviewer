# Scrutiny, group E: Device simulation and significance

### E-01: model, Sec. 2.4, p.8

**Claim (verbatim).** "reduced the simulated peak temperature by approximately 50 K (from 469 to 421 K)" (Sec. 2.4, p.8; Fig. 4c,d)

**Internal evidence.** Fig. 4d at 4 W/mm: ΔT ≈175 K (A) and ≈122 K (Si-A), ±4 K. With a 293.15 K base: 468 and 415 K, a reduction of ≈53 K. Order check: interface drop P/(L_eff G) with L_eff = 0.3 µm + 2 sqrt(κt/G) gives roughly 95 K and 56 K for κ ≈ 11, a difference of ≈40 K, the same order.

**Alternatives.** The outcome scales with the unstated κ of Ga2O3 and with the 50 nm channel assumption.

**Standard practice.** List material properties (P-3).

**Strongest reading.** In a 2D model, doubling G lowers the peak by some tens of kelvin.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d, Sec. 4.4
- **Would settle it:** Material property table and model file.
- **Summary:** Fig. 4d gives about 415 K, not 421 K, and the material properties used are not stated.

### E-02: model, Sec. 2.4, p.8

**Check.** Fig. 4d shows it at all powers; raising G with all else fixed must lower the rise.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4d
- **Summary:** Follows from the heat equation and is plotted.

### E-03: significance, Abstract

**Claim (verbatim).** "These results offer an effective way to manage heat in β-Ga2O3 devices" (Abstract)

**Internal evidence.** Evidence is D-02, D-04 and E-01. No transistor, no thermal test of a device, no check of electrical effects of a conductive-or-not Si layer or of reliability.

**Alternatives.** Practical benefit depends on Ga2O3 thickness, device layout and process temperature budget.

**Standard practice.** Device-level measurement (P-7).

**Strongest reading.** Si-assisted bonding is a candidate route for lowering interfacial resistance under Ga2O3 devices.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Secs. 2.4, 4.4
- **Would settle it:** Thermometry on devices built on both stacks.
- **Summary:** A promising route, shown by material-level values of unquantified accuracy and a simulation; no device is made.

### E-04: significance, Abstract

**Claim (verbatim).** "point to a general approach for building phonon-bridging interfaces that improve heat dissipation in heterogeneous systems" (Abstract; Conclusion)

**Internal evidence.** Only β-Ga2O3/SiC with one Si thickness. Judged not headline: it is an outlook sentence.

**Alternatives.** Benefit may be specific to replacing an oxygen-rich amorphous layer.

**Standard practice.** A second system or a thickness series (P-7).

**Strongest reading.** The idea is worth testing elsewhere.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Secs. 2-3
- **Would settle it:** Demonstration in a second system.
- **Summary:** One material system and one interlayer condition; an outlook, not a demonstration.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
