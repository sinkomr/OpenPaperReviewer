# 03 Scrutiny, group C: Die-level temperature comparison

### C-01: Peak mobility rise on cooling

**Check.** Split C-V 797/253 = 3.15; Hall 20 K 808/265 = 3.05; Hall 4 K 858/265 = 3.24 to 3.4 using the individual points. No Hall-bar split C-V at 20 K is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Ratios follow from Fig. 6b.

### C-02: Low-density slopes diverge at 100 K and above

**Claim (verbatim).** "the low-Ninv slopes diverge noticeably for temperatures ≥ 100 K. This significant discrepancy in the low-Ninv slope is present for Split C-V performed both on the MOSFET and the Hall bar" (Sec. IV-B, p. 5, Fig. 6c)

**Internal evidence.** Fig. 6c: 100 K Hall 90 to 110 against 138 to 165; 200 K about 33 against 125 to 140; 300 K 10 to 25 against 105 to 115. Fit ranges are not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6c
- **Summary:** The gap is large compared with die spread.

### C-03: Peak mobility, peak density and high slope agree

**Claim (verbatim).** "the peak mobility (µmax ) is in good agreement between the two methods, and peak-Ninv and high-Ninv slopes show decent overlap even at warmer temperatures" (Sec. IV-B, p. 5, Fig. 6)

**Internal evidence.** mu_max differs by 4 to 9 % at 100 and 200 K. Peak N_inv differs at 300 K (5.5 against 3.2 to 4.5e12) and the high-N slope by about 20 % at 100 K; 'decent' covers this.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Summary:** Peak mobility agrees within about 10 percent; the other two agree loosely.

### C-04: Full curve reproduced by 50 K

**Claim (verbatim).** "By 50 K, the Split C-V extracted on MOSFETs reproduces, within experimental error, the full µef f (Ninv ) behavior measured by the Hall Effect on Hall bars." (Sec. IV-B, p. 5)

**Internal evidence.** Fig. 6 at 50 K: mu_max about 720 to 735 both; low slope 185 to 205 (Hall) and 190 to 198 (C-V). The only overlay is at 20 K (Fig. 5d). The 'experimental error' is not defined: Fig. 5 states no Hall error and the two Hall dies at 50 K differ visibly below 3e12 cm-2.

**Alternatives.** Agreement judged against die-to-die spread would pass curves differing by 10 to 15 %.

**Standard practice.** An overlay with an uncertainty band from the same dies (P-2, P-7).

**Strongest reading.** At 50 K and VB = 0, MOSFET split C-V matches Hall in peak value, peak position and linearised low and high slopes to within the spread of the Hall dies.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 5, 6
- **Would settle it:** Residual (C-V minus Hall) against N_inv at 50 K on one die, with both uncertainties.
- **Summary:** Peak and slopes agree at 50 K, but no overlay or error band supports the full curve.

### C-05: Convergence at low density for both device types

**Claim (verbatim).** "contrary to room temperature, the two methods converge at cryogenic temperatures, even at low carrier densities (0.5 - 3 × 1012 cm-2 ), irrespective of the device type studied." (Abstract, p. 1)

**Internal evidence.** Convergence of the low-N slope between 100 K and 50 K is clear (Fig. 6c). Three limits. (1) Hall-bar split C-V exists only at 50 K and above (Figs. 5c, 6c). (2) Hall-bar C-V was shifted in V_GS by up to 50 to 55 mV below 100 K (p. 3); C_ox x 0.050 V / e = 2.23e-6 x 0.050 / 1.602e-19 = 7.0e11 cm-2 (7.7e11 at 55 mV), larger than the 5e11 lower bound of the claimed range. The shift is stated for the Hall bar, not the MOSFET. (3) At 0.5 to 1e12 the Hall curves in Figs. 5a, 5d and 8a are sparse, noisy or split between dies. In the 20 K overlay (Fig. 5d) the MOSFET curve lies within the two Hall dies there, which are themselves far apart, so the agreement is only loosely tested.

**Alternatives.** An alignment shift chosen to match V_TH moves the C-V curve along N_inv where mu_eff is steep.

**Standard practice.** Show the result with and without the shift and with a lower density limit set by the Hall data (P-4).

**Strongest reading.** MOSFET split C-V and Hall agree in low-density slope at 20 to 50 K, VB = 0, from about 1e12 cm-2.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 5c, 5d, 6c; Sec. III
- **Would settle it:** Same-die overlay at 20 K and 4 K on a log or ratio scale from 0.5 to 3e12, with unshifted C-V.
- **Summary:** Slopes converge for MOSFET split C-V; below about 1e12 and for Hall-bar C-V below 50 K it is not shown.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05
- Registry changes made in this phase: none
