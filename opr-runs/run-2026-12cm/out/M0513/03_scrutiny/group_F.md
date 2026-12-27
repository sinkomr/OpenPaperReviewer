# Phase 3: Group F, Device and significance

### F-01: No film is described, and the measured bulk value near room temperature is -0.4 µV/K

**Claim (verbatim).** "Experimentally, single-phase thin films exhibit a room-temperature anomalous Nernst coefficient of … = −0.7 μV/K" (Ext. Data Fig. 7 text, p. 28)

**Internal evidence.** Only bulk crystals are grown and measured. Fig. 2c gives -0.40 µV/K at 300 K; -0.7 is reached only near 370 K. Using -0.4, the same model gives 2.3 V rather than 4.0 V. The quoted ρ = 0.2 mΩ cm is the 2 K value; Ext. Data Fig. 3b gives about 0.28 mΩ cm at 300 K, which would lower the power to about 0.62 mW. A film could differ from the bulk, but no film data are shown.

**Strongest reading.** Bulk Co2TiGe reaches about -0.7 µV/K near 370 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2c,d; Ext. Data Fig. 3b; Methods
- **Would settle it:** Film growth and ANE data, or a recalculation with the bulk value.
- **Summary:** No film data are shown; the bulk crystal gives -0.4 µV/K and about 0.28 mΩ cm at 300 K.

### F-02: No module was built; inputs are hypothetical and the assumed gradient of 10^7 K/m is not modest

**Claim (verbatim).** "a 1 cm × 1 cm flexible BANE module yields a record-high open-circuit voltage exceeding 4.0 V under a modest out-of-plane temperature gradient" (Summary, p. 10)

**Internal evidence.** The arithmetic is right: 0.7e-6 V/K x 1e7 K/m x 8.94 mm = 62.6 mV per strip; x64 = 4.00 V. But the gradient is 10 K across 1 µm. Calculation: the electronic thermal conductivity alone from Wiedemann-Franz, L T/ρ = 2.44e-8 x 300 / 2.0e-6 = 3.7 W/(m K), gives q of at least 3.7e7 W/m² (3.7 kW/cm²; 2.6 with the measured 0.28 mΩ cm) through the film, against 0.87 mW/cm² output (about 2e-7). That flux must also cross the 25 µm polyimide substrate; assuming its conductivity is about 0.12 W/(m K) (recalled, not checked) the drop there would be thousands of kelvin. The p-type leg is hypothesized and the film value is unsupported (F-01). Table I prints 1.0e-7 K/m. No comparison supports 'record-high'.

**Alternatives.** A real module would see only a small part of any applied temperature difference across the film.

**Standard practice.** P-15, P-20.

**Strongest reading.** A serpentine of 64 strips with ±0.7 µV/K would give 4 V if 10 K could be held across 1 µm.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Ext. Data Fig. 7; Table I
- **Would settle it:** A built module measured at a stated heat flux.
- **Summary:** No module was built; inputs are hypothetical and the assumed gradient of 10^7 K/m is not modest.

### F-03: No unipolar reference design is calculated

**Claim (verbatim).** "quadrupling the cumulative open-circuit voltage per unit projected footprint and delivering an order-of-magnitude leap in volumetric power density relative to conventional unipolar counterparts" (Results, p. 4)

**Internal evidence.** A factor of two from using both faces and about two from filling the interconnect area would give voltage x4 only if the same temperature gradient acts on both films and the unipolar design fills half the area. No power-density comparison is made.

**Alternatives.** Heat flux, not area, limits output; a second film in series thermally does not get a free second gradient at fixed temperature difference.

**Standard practice.** P-14, P-20.

**Strongest reading.** Alternating legs can raise voltage per area over a design with inactive return lines.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Ext. Data Fig. 7
- **Would settle it:** A like-for-like calculation at fixed heat flux.
- **Summary:** No unipolar reference design is calculated.

### F-04: No Fermi-level shift is measured or computed for the observed reversal

**Claim (verbatim).** "enables clean, intrinsic polarity reversal under minute thermodynamic shifts (ΔEF < 26 meV) without extrinsic chemical doping" (Summary, p. 10)

**Internal evidence.** No ΔEF(T) exists in the paper (E-11). The energies in Ext. Data Fig. 6 show sensitivity to a few meV, which also means small composition changes would move the result; the device section itself proposes off-stoichiometric tuning for the p leg.

**Strongest reading.** The sign reversal is observed with temperature in one composition without deliberate doping (Fig. 2c,d). That narrower form stands; the ΔEF figure does not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-11
- **Basis:** paper: Methods; Ext. Data Fig. 6
- **Would settle it:** Measured or computed µ(T).
- **Summary:** The undoped sign reversal is observed, but no Fermi-level shift below 26 meV is measured or computed.

## Group F summary

- Verdicts: 0 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
