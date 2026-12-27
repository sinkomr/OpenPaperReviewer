# Group G: Comparison and significance

### G-01: higher frequency than the listed earlier rectifiers

**Check.** NbSe2 antenna: 5–900 MHz [C-006]. CsV3Sb5 Josephson diode: rectification tested from 0.2 to 4 GHz in the preprint version [C-007], which also shows Shapiro steps at 5.7 GHz. Vortex rectenna: environmental fluctuations, at most a few MHz [C-008]. 34.6 GHz exceeds these, with the reservation of F-01 about what the 34.6 GHz signal is.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-006; C-007; C-008; paper: Fig. 5
- **Summary:** The named devices were run at lower frequencies.

### G-02: extends superconducting conversion into tens of GHz

**Claim (verbatim).** "the present demonstration of rectification at frequencies up to 34.6 GHz extends nonreciprocal superconducting microwave-to-DC conversion into the tens-of-gigahertz regime." (§3)

**Internal evidence.** Fig. 5, subject to F-01.

**Literature.** A 2025 preprint reports threshold-free wireless rectification at 75 GHz by a niobium Josephson-junction diode whose field dependence is qualitatively like its transport rectification, though its authors attribute the wireless effect to antenna impedance asymmetry [C-005]. It is not peer reviewed. Also, the paper's own 34.6 GHz signal is not shown to be nonreciprocal (F-01). The cited comparisons [C-006, C-007, C-008] are all lower.

**Alternatives.** Not applicable.

**Standard practice.** Compare with the highest reported, not representative, frequencies (P-6).

**Strongest reading.** This would add a nickelate, epitaxial-film example at tens of GHz; it is not the first nonreciprocal superconducting conversion there.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-005; paper: Fig. 5
- **Would settle it:** restating the advance as material-specific and citing the 75 GHz work.
- **Summary:** Superconducting-diode rectification at 75 GHz had already been reported in a preprint.

### G-03: platform for broadband, ultralow-power sensing

**Claim (verbatim).** "These results establish infinite-layer nickelates as a versatile materials system for nonlinear superconducting transport and for broadband, ultralow-power cryogenic electromagnetic sensing" (abstract)

**Internal evidence.** Nonlinear transport and RF-to-DC response are shown on an unstated number of devices (P-8). "Broadband" holds in the narrower sense of F-01; "ultralow-power" rests on missing Figure S8 (F-06). Operation needs cryogenic temperature and a multi-tesla in-plane field; no noise-equivalent power, response time or comparison with bolometers or diode detectors is given.

**Literature.** Nonreciprocity in a related nickelate system is already reported [C-002].

**Alternatives.** Not applicable.

**Strongest reading.** An Nd0.8Sr0.2NiO2 film shows field-odd nonlinear transport and produces a DC voltage under RF at several frequencies.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** F-01, F-06
- **Basis:** paper: Figs. 2, 4, 5; C-002
- **Would settle it:** calibrated noise-equivalent power and controls on more than one device.
- **Summary:** A working response is shown; broadband, ultralow-power and versatile are not yet quantified.

### G-04: promise for ambient-RF energy harvesting

**Claim (verbatim).** "with promising applications in ambient-RF energy harvesting." (abstract)

**Internal evidence.** The largest delivered power is about 5.8 pW (Fig. 4f) with a driven emitter millimetres away or less, at 4 K and 9 T, with source power and frequency for that figure unstated. No conversion efficiency is given; even relative to a 1 mW source it would be of order 10⁻⁸ (calculation; the actual source power is unstated). Ambient RF with no applied drive was not measured. The claim is forward-looking and no headline result depends on it, so it is not treated as headline.

**Literature.** The vortex rectenna work rectified environmental fluctuations [C-008]; nothing similar is shown here.

**Alternatives.** Not applicable.

**Standard practice.** State efficiency and an energy balance including what supplies the field and cooling (P-6).

**Strongest reading.** Picowatts can be delivered to a load from a nearby driven emitter. §3 says that better coupling, matching, architecture, power and efficiency "will be essential for practical applications", and no result depends on the harvesting prospect.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4f, §2.3
- **Would settle it:** conversion efficiency against incident power and an operating point that does not need tesla fields.
- **Summary:** Picowatt output at 9 T and 4 K from a nearby emitter does not indicate ambient harvesting.

## Group G summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
