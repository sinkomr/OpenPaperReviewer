# Phase 3: Group A

### A-01: 27 meV inverted gap

**Check.** Fig. 1a shows E1 top ≈ -72 meV and E2 bottom ≈ -44.5 meV, 27 meV apart. The same value is given for the same alloy and structure in ref. 30 [C-001], which describes the eight-band k·p method the present paper omits.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Plotted value matches the text and the group's published calculation.

### A-02: H1 position

**Check.** Read from Fig. 1a at 400 dpi, H1 is ≈ -18 meV at k = 0 and ≈ -20 meV at its minimum, against E2 at ≈ -44.5 meV: H1 lies 25 to 27 meV above the E2 bottom (reading ±1.5 meV), not about 20 meV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 1a
- **Would settle it:** The calculated subband energies at k = 0.
- **Summary:** H1 is above E2 as stated, by about 25 meV rather than 20.

### A-03: Contact separation of the large device

**Claim (verbatim).** "… channel width of W = 20 µm and contact separation length between the voltage probes of L = 10 µm" (p. 4)

**Internal evidence.** The text points to Fig. 1c,e for an exemplary device. With the 20 µm scale bar of Fig. 1c, the W arrow measures ≈ 24 µm and the L arrow ≈ 75 µm (±5 µm). The width agrees with the text; the length does not.

**Literature.** Ref. 30 [C-001] reports large Hall bars of this group with W = 20 µm and separations of 10, 20, 50 and 70 µm, so a 70 µm bar exists in that family. Which bar was measured here cannot be told from the paper.

**Alternatives.** The image may show a different, exemplary bar, or the scale bar may be wrong. Nothing in the paper says which. As a rough consistency check, an edge-limited resistance of order (h/2e2)(L/λ), with λ ≈ 4.7 µm from ref. 30, is ≈ 27 kΩ for L = 10 µm and ≈ 190 kΩ for L = 70 µm; the measured gap values of 150 to 230 kΩ are closer to the latter. This estimate depends on λ at the fields used here and decides nothing.

**Standard practice.** The geometry of the measured device is stated once and matches its image (P-9).

**Strongest reading.** The device is a Hall bar 20 µm wide with separations well above the coherence length under either value.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; Fig. 1c
- **Would settle it:** The lithographic separation of the measured bar, and an image of that bar.
- **Summary:** The stated 10 µm is inconsistent with the scale bar of the paper's own device image, which gives about 75 µm.

### A-04: Origin of the floating-gate behaviour

**Claim (verbatim).** "the floating gate functionality emerges intrinsically[31] due to charge trapping at the semiconductor/oxide interface[28,32]." (p. 4)

**Internal evidence.** Fig. 2 shows a gate hysteresis of 5 to 6 V in top-gate voltage, which establishes charge retention somewhere in the gate stack on the sweep timescale. Where the charge sits is not tested.

**Literature.** Mueller et al. [C-005] attribute InAs/GaSb gate hysteresis 'probably' to charge in the gate insulator or at the insulator-semiconductor interface; ref. 30 [C-001] attributes it to the dielectric/cap interface. Ref. 28's abstract [C-016] does not mention trapping or hysteresis. Ref. 31 [C-010] is a graphene/hBN device with a deliberately patterned metal floating gate, which is not evidence for an intrinsic one.

**Alternatives.** Traps in the bulk of the SiO2/SiN superlattice (silicon nitride is a known charge-storage layer, recollection) rather than at the semiconductor interface; mobile charge in the dielectric. Nothing in the paper separates these.

**Standard practice.** Capacitance-voltage or dielectric-variation data would locate the charge (P-5); not needed for the device to function.

**Strongest reading.** The gate stack traps charge and this produces the hysteresis; the site is probable rather than shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; C-005; C-010; C-016
- **Would settle it:** Hysteresis measured with a second dielectric or without the SiN layers.
- **Summary:** Charge trapping is evident; the stated site is not tested and two of the cited works do not bear on it.

## Group A summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: splits or merges, or none: none
