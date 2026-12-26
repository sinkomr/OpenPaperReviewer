# Group A

### A-01: On-chip calibration separates device from chain

**Claim (verbatim).** "we independently characterize the circuit components and transmission-line properties, extracting key material parameters and separating the device response from the surrounding cryogenic measurement chain."

**Internal evidence.** Figs. 2–4 and 9 show data at the probe reference planes (App. B: TRM standards on the same stage, same cooldown). The fits reproduce inductors, capacitors, filters and lines closely.

**Literature.** The probe-station method is referred to [36]; no outside source is needed for the claim.

**Alternatives.** Residual calibration error is the ordinary alternative for small quantities; no verification standard is shown (P-5). It does not affect the extracted material parameters at the quoted precision.

**Standard practice.** On-wafer calibration as expected. Optional: an independent verification line.

**Strongest reading.** As written, for the 4 K passive parts. The three-port diplexer is simulated, not measured (stated in III B), and the 10 mK amplifier data are referenced to a through line, not to probe calibration.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Probe-tip TRM calibration at 4 K gives chip-level S-parameters for two-port structures.

### A-02: Sheet kinetic inductance 9.5 pH/□

**Check.** Fig. 2(b): three lengths, three copies each, with a simulated geometric term subtracted. Recomputed: 9.5×100 + 30 pH = 980 pH, as plotted. A three-point lever arm is short (80–120 µm) but the quoted ±0.2 matches it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fit and data agree; uncertainty stated.

### A-03: Kinetic inductance constant to mK

**Check.** Eq. (C1) is fitted from 4.1 to 14 K with Tc from the same film; the 0.2 % change to 10 mK is an extrapolation of BCS form, well below Tc/3 where it is flat.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** BCS extrapolation far below Tc; no data below 4.1 K.

### A-04: SiNx permittivity 6.2 ± 0.3

**Check.** Recomputed: 0.455 fF/µm² × 120 nm / ε0 = 6.17. The slope uncertainty (0.7 %) implies only ±0.04, so the ±0.3 must come mainly from the thickness, whose uncertainty (about 5 nm) is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Value recomputes; the thickness uncertainty behind ±0.3 is not stated.

### A-05: Permittivity range in the literature

**Check.** [37] reports ε′ from about 7.2 down to about 6.3 with increasing N/Si, with a slight rise for N-rich films [C-006]; those are 1 Hz–1 kHz capacitor data, not GHz at 4 K. [38] states that the dielectric constant changes with stoichiometry [C-005]. 6.2 ± 0.3 overlaps the range.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-005, C-006
- **Summary:** Cited range is in the source, measured at low frequency.

## Group A summary

- Verdicts: 5 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-04
- Registry changes made in this phase: none
