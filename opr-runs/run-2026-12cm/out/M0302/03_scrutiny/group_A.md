# Group A: device and method foundations

### A-01: device

**Check.** Text, Fig. 1a and Methods agree on a 2×4 overlapping-gate array, 28Si with 800 ppm 29Si.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Methods
- **Summary:** Described consistently in text and Methods.

### A-02: occupancy assignment

**Claim (verbatim).** "The electron occupancy of each dot is set by the plunger and barrier voltages and assigned by counting charge transitions from the fully depleted dot" (p. 3, Fig. 1b)

**Internal evidence.** Fig. 1b (cropped at 400 dpi) shows transition lines for all four dots. At P1 and P4 there is a line-free region at low plunger voltage. At P2 and P3 the signal already varies at the low-voltage edge, so the panel alone does not show where the dot empties.

**Alternatives.** An offset in the electron count would change the labels 1/3/5 by one or two. Rabi oscillations show an odd-like spin, not the absolute number.

**Standard practice.** A wider scan showing no further transitions settles it (P-15).

**Strongest reading.** Occupancy changes in steps of two between settings; the absolute number is asserted for some sites.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b
- **Would settle it:** Stability diagrams extended to lower voltage for each site.
- **Summary:** The panels shown do not all display an evidently empty-dot region.

### A-03: line matching

**Claim (verbatim).** "The two lines are nearly identical, differing only in that the antenna’s wiring has 10 dB less attenuation than the gates’ wiring" (p. 3; Methods)

**Internal evidence.** The attenuation difference is stated. The gate path also has on-PCB bias tees that the text does not say the antenna path has, and no 17 GHz transmission of either line to the device is given in the main text.

**Alternatives.** Unequal loss at 17 GHz would change every antenna-versus-gate power comparison.

**Standard practice.** Measured or estimated transmission per line (P-4). Fig. S1 and Section S2 were not supplied.

**Strongest reading.** Nominal cryogenic attenuation differs by 10 dB.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, Methods
- **Would settle it:** Fig. S1 and measured S21 per line at 17.4 GHz.
- **Summary:** The wiring diagram and line transmission are in missing Supplementary material.

### A-04: Dresselhaus-like interface SOC

**Check.** Tanttu et al. state that interface inversion asymmetry has Dresselhaus form and is expected to dominate at Si interfaces [C-008]. Refs [22, 38, 39] not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-008
- **Summary:** Agrees with the cited angle-dependence work.

### A-05: field along [110]

**Check.** [C-008] reports sin 2ϕB behaviour and that T2* is shortest along [110], where the Stark-shift derivative is largest. That concerns g-factor and noise; the angle dependence of the EDSR Rabi frequency need not be the same, which the paper does not claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-008
- **Summary:** Consistent with cited measurements, including shortest T2* along [110].

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-03
- Registry changes made in this phase: none
