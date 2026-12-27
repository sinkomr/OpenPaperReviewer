# Group C: Fringes and their origin

### C-01: Fringes appear in 1D

**Check.** Fig. 3b shows ridges below about -3.6 V, reproduced in Figs. S13b and S14. The maps above that voltage also oscillate, so 'emerge' means they separate into regular ridges.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Summary:** Fringes are visible below the channel-formation voltage in both maps.

### C-02: Fringes shift with confinement

**Check.** The cuts at -4.19, -4.26 and -4.33 V shift to later times by several ps, much more clearly for V_L (30 µm) than V_S (10 µm), in the ratio expected from length. Gate-dependent velocity in a quasi-1D wire is established [C-003]. A change of effective segment length with gate voltage would contribute but is implausibly large as the sole cause of a 10-ps shift on 30 µm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c; C-003
- **Summary:** Arrival delay grows as the gate narrows the channel, matching earlier time-of-flight work.

### C-03: δ behaviour

**Check.** Fig. S16c shows two smooth curves with no extracted points, errors or method. At the nominally identical setting (short 11 G0, long 5 G0) the two configurations give 15.4 and about 16.0 ps, which indicates at least 0.6 ps of extraction scatter. The trend (flat in (i), 16 to 19 ps in (ii)) is large compared with that.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S16c
- **Would settle it:** Plot the extracted fringe positions with uncertainties and the extraction rule.
- **Summary:** Trend is shown only as smooth curves; no data points or uncertainty.

### C-04: Origin of the fringes

**Claim (verbatim).** "As discussed below, the observed fringes originate exclusively from reflections between the interface separating the short and long electronic waveguides and the left ohmic contact." (SI IV, p.20)

**Internal evidence.** δ independent of V_L in configuration (i) excludes a round trip through the long segment. It does not choose between cavities that exclude it. The main text (p.4) places the fringes in 'multiple reflections within the short waveguide' with 'additional reflections' at the contact; Eq. (7) assigns one round trip from the contact to the B/C interface, with no reflection at the A/B 2D-to-1D step.

**Alternatives.** (a) A cavity bounded by A/B and B/C gives δ = 2L_B/v_B; with δ = 15.4 ps, v_B(11 G0) = 1.30×10^6 m/s instead of 1.73. (b) In configuration (ii) at V_S = -4.4 V the short segment is near the long segment's 5 G0. A transmission-line reflection coefficient at B/C, r = (sqrt(G_B) - sqrt(G_C))/(sqrt(G_B) + sqrt(G_C)) for Z ∝ 1/v ∝ 1/sqrt(G) and equal geometry, is then zero (0.19 at 11 G0 against 5 G0), yet fringes with δ ≈ 19 ps remain. A junction discontinuity between the two gate pairs could reflect, but none is shown or modelled. A/B, where a wide sheet meets a narrow channel, is the larger impedance step.

**Standard practice.** A simulation of the multiple reflections, or a device with a different L_B or L_A, would test the assignment (P-4).

**Strongest reading (the narrower statement established).** The fringe spacing is set by segments on the short-wire side, not by the long wire (SI IV p.21; Fig. S16c). Which cavity, and "exclusively", are not established. The authors can add that a cavity of the short wire alone would break the √G trend (α ≈ 0.32 on recalculation); that relies on the √G model (D-01) and does not test the assignment.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI IV pp.20-21; paper: p.4; paper: Fig. 3b
- **Would settle it:** Devices or gate settings that change L_A or L_B independently, or a transmission-line simulation of all four interfaces against Fig. 3.
- **Summary:** Constant δ excludes the long segment but does not fix which cavity remains.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-04
- Registry changes made in this phase: none
