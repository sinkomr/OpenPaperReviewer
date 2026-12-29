# Group D: Contactless flange measurement

### D-01: A WR6 pin flange was made and tested

**Check.** Photographs (Fig. 5b,c) and S21 traces (Fig. 5a) show it.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Part and measurement are shown.

### D-02: The circular wall prevents reflections

**Claim (verbatim).** "The wall acts as an impedance transformer, transforming an open circuit to a short circuit and preventing reflections between the waveguide and the device to be measured." (§3)

**Internal evidence.** None: no S11, no simulation, no flange without the wall.

**Literature.** This is the usual choke idea; no source for this geometry is given.

**Alternatives.** Low ripple in S21 may come from the pins alone, or from the wall acting as a raised boss that reduces the contact area.

**Standard practice.** S11, or a simulation with and without the wall (P-8).

**Strongest reading.** The wall is intended as a transformer.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §3, Fig. 5
- **Would settle it:** S11 measured or simulated with and without the wall.
- **Summary:** The stated function is not measured or simulated.

### D-03: Improvement across the band

**Claim (verbatim).** "With the pin flange (blue lines), transmission is significantly improved across the band, compared to transmission without the pin flange (red lines)." (§3)

**Internal evidence.** Fig. 5a. Without the flange there are losses up to 3 dB near 142 GHz and beyond 4 dB near 153 GHz at 50 µm; with it these vanish. Near 158–163 GHz the order reverses: all no-flange traces lie within about 0.05 dB of 0, while the flange traces dip by 0.18, 1.17 and 2.55 dB. Over parts of 120–138 GHz both are near 0 dB. No-flange traces rise to about +0.65 dB, which shows that the normalization to the no-gap joint leaves standing-wave structure of that size. The text names "red" and "blue" lines for orange-red and teal-to-purple sets; the reading is unambiguous.

**Literature.** Pin flanges outperforming open joints at a gap is established [C-013, abstract].

**Alternatives.** Resonant features in the no-flange traces could depend on the particular adapters and extender spacing; the flange also changes the reference-plane spacing by its thickness. No repeat mounts are reported.

**Standard practice.** Repeat connections, gap zeroing with uncertainty, S11 (P-7, P-8).

**Strongest reading.** The flange removes the large gap-induced losses over most of 110–170 GHz and adds a loss around 160 GHz that the open joint does not have.

The paper states the dip and its size in the next sentence (§3) and in the Fig. 5 caption, and §5 makes no band-wide claim. A stated limitation is at most Minor under the rubric; what the text does not say is that the open joint does better there. The sentence is in §3 only: the abstract and §5 report that the transition was measured (D-01), not this result.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5a
- **Would settle it:** band-resolved insertion loss with and without the flange over repeated mounts.
- **Summary:** Large improvement over most of the band, but worse than no flange near 160 GHz.

### D-04: Loss grows with gap

**Check.** Fig. 5a shows deeper features at 30 and 50 µm than at 10 µm, both with and without the flange. How zero gap was found and its uncertainty are not stated, so the absolute gap values carry an unquantified offset (P-2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Monotonic in the three gaps shown.

### D-05: Dip of 0.1–2.5 dB near 160 GHz

**Check.** Read from Fig. 5a: 0.18, 1.17 and 2.55 dB (±0.05) at 160.8, 160.6 and 160.3 GHz, matching the stated range. Single data set with no repeats (P-7).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Values read from the figure agree with the text.

### D-06: Dip matches simulation

**Claim (verbatim).** "…which matches a dip we found in simulation." (§3)

**Internal evidence.** No flange simulation is shown anywhere; Fig. 5 caption repeats "we see a similar result in simulation". No frequency or depth is quoted.

**Literature.** None cited.

**Alternatives.** A cavity or pin-lattice resonance, a property of the adapters, or coincidence. From Fig. 5b the pin pitch appears to be about 0.9 mm (estimate from the photograph, ±10 %), near half the free-space wavelength at 165 GHz, so a lattice resonance is a candidate (hypothesis).

**Standard practice.** Overlay simulated and measured S21 (P-5, P-11).

**Strongest reading.** The authors report seeing a similar dip in a simulation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §3, Fig. 5
- **Would settle it:** the simulated S21 for the built dimensions overlaid on the data.
- **Summary:** The agreement is asserted and no simulation is shown.

### D-07: The dip can be moved out of band

**Claim (verbatim).** "This dip is an artifact of the pin dimensions and can be adjusted outside of the band." (§3)

**Internal evidence.** No simulation or measurement with other pin dimensions. The spacing "0.59 mm" also does not say whether it is pitch or edge-to-edge; the photograph suggests edge-to-edge.

**Literature.** None cited for this geometry.

**Alternatives.** The dip may come from the circular wall (2.14 mm), the flange-to-screw-face geometry or the adapter faces.

**Standard practice.** A parameter sweep, or a second part (P-3).

**Strongest reading.** A dimension change may move the dip; which dimension is not shown.

The dip itself is disclosed (§3, Fig. 5 caption). The missing sweep leaves the measured result and §5 as they are, so the finding calls for a caveat: the remedy is an expectation, not yet shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §3, Fig. 5 caption
- **Would settle it:** simulated S21 against pin height, width, pitch and wall diameter showing the dip leaving 110–170 GHz without a new one entering.
- **Summary:** Cause and remedy of the dip are asserted, with no sweep or simulation shown.

## Group D summary

- Verdicts: 3 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
