# Group C: Two-sublattice arrays: selective switching and readout

### C-01: Four jumps in the two-sublattice loop

**Check.** Fig. 3 (top, θH = 20°) shows four steps: green and blue on the positive branch and blue and green on the negative one, coloured by sublattice, with the states drawn above. The step sizes (blue about 15 mΩ, green about 6 to 7 mΩ, ±1 mΩ) are consistent with the single-orientation values (C-04). SI Fig. 5 and 6 show the other two pairs.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 3 (top) shows four steps, one for each switching of one sublattice at each current polarity.

### C-02: Non-overlapping switching currents allow sequential, independent switching through one channel

**Claim (verbatim).** "This ensures that there is no overlap of critical switching currents between the sublattices, as highlighted by the shaded regions in Figs. 2c and 2d, enabling sequential and independent SOT-induced switching of each sublattice employing a single current channel." (Results, p. 8)

**Internal evidence.** Fig. 2d (read, ±0.7 mA per edge): the ranges over which switching occurs are 13.7–23.0 mA (blue), 24.8–36.2 mA (pink) and 37.3–43.0 mA (green). The gaps are 1.8 mA and 1.1 mA; each gap has a reading uncertainty of about ±1 mA, so by the figure alone a gap is shown only because the authors drew the shaded bands apart. Fig. 2c shows the same ranges for loops (about 16–23, 25–37, 38–44 mA). The decisive evidence is Figs. 3 and 4a: in the two-sublattice array and in the triangular array the three sublattices reverse in the order blue, pink, green with the same current ranges as in the single-orientation arrays (blue +14 to +22 mA and −10 to −20 mA; pink 23 to 35 mA; green 38 to 46 mA, Fig. 4a), with step sizes in the ratio expected for the readout weights, and the protocols of Fig. 4b, 4c use pulses of 24, 35 and 45 or 46 mA that lie between the ranges. So no overlap is shown for the arrays measured, and the dipolar interaction in the lattice does not shift the ranges beyond a mA or so. The limits are: one device per array type, with arrays of about 35 magnets per sublattice (my estimate from the lattice, p. 5); no repeated sweeps are shown; the pulse amplitudes of the protocols are within about 1 mA of a range edge (24 mA is 1.0 mA above the blue range and 0.8 mA below the pink one; 35 mA is 1.2 mA below the top of the pink range); and the MFM image of state ⑤ has "a small number of nanomagnets oriented at θnm = 40°" reversed "as a result of a slightly excessive pulse amplitude" (p. 11), which shows how narrow the margin is. The statement uses "ensures", which in the context refers to the measured arrays.

**Literature.** The orientation dependence of the threshold current of nanodot arrays on a Ta/W Hall bar read by DPHR is known (ref. 37, abstract only, C-003; and the statement of C-001), and that dependence "significantly varies with the pulse width" (C-003), so the windows are specific to the 10 ns pulses used here. The use of the dependence to address three orientations through one channel is the paper's own.

**Alternatives.** Overlap that grows with the number of magnets (extreme-value tails of the distributions); drift with temperature or time; interaction effects. None is tested.

**Standard practice.** Repeated sweeps and a count of the number of devices, and a reported yield of the protocols (P-18, P-20, P-25). Not given.

**Strongest reading.** In the measured arrays the three sublattices switch in separate current ranges, with margins of about 1 to 2 mA, and this is enough to run through the states of Fig. 4 with one channel; the margin is narrow and its reproducibility is not shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, Fig. 2d, Fig. 3, Fig. 4a, Fig. 4b–c, p. 11
- **Summary:** Measured arrays show three separate current ranges, with margins of 1 to 2 mA that the MFM errors suggest are narrow; the reproducibility is not shown.

### C-03: Selective detection of one or both sublattices by θH

**Claim (verbatim).** "Second, with appropriate selection of θH, the switching events of either one or both sublattices can be selectively detected." (Results, p. 9)

**Internal evidence.** Fig. 3 at θH = 20° (both sublattices visible: four steps), −80° (only green: two steps of about 12 mΩ; the blue contribution at −80° is +1.5 mΩ in Fig. 2e, below the noise of about 1 mΩ) and −20° (only blue: two steps of 13.5 mΩ; the green residual at −20° is +1.8 mΩ in Fig. 2e, a leakage of 12% of its amplitude, A-04). SI Fig. 5 and 6 repeat this for the other two pairs, including the opposite sign of the response for θH = ±90° (SI p. 10–11). In the triangular array the same holds (SI Fig. 7 shows stacked loops at ten angles with different step patterns).

**Literature.** The method of ref. 36, 37 (records only; C-003 abstract) is the differential planar Hall resistance.

**Alternatives.** The vanishing of one contribution could also come from a cancellation between two effects; the angle dependence of Fig. 2e rules this out for single-orientation arrays.

**Standard practice.** Measured weights for each sublattice (given in Fig. 2e) and the demonstration in a mixed array (Fig. 3). Done.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2e, Fig. 3, SI Fig. 5, SI Fig. 6
- **Summary:** Fig. 3 shows both, only green, and only blue, at θH = 20°, −80° and −20°, with leakage of about 12% at the nulls.

### C-04: Each sublattice contributes independently

**Claim (verbatim).** "First, the dependence of ∆R on θH observed for single-orientation nanomagnet arrays is preserved in two-orientation nanomagnet arrays, confirming that each sublattice contributes independently to the measured signal." (Results, p. 9)

**Internal evidence.** A direct quantitative test is possible. If each orientation fills half the array, each step in Fig. 3 should equal the single-orientation step at that angle times one half, i.e. the plateau amplitude a(θH) read from Fig. 2e. Read from the figures (±1.5 mΩ): at θH = 20° blue 15 against 14.3, green 6.5 against 7.0; at θH = −80° green 12 against 13.2; at θH = −20° blue 13.5 against 12.7. All four agree within the reading uncertainty (about 10%). The test assumes equal numbers of magnets of each orientation, which the paper does not state. For the triangular array the same scaling by one third gives steps 25 to 60% smaller than observed at θH = −60° (blue 6.7 against 4.2 mΩ, pink −4.0 against −2.9, green 9.5 against 7.5, my reading of Fig. 4a and Fig. 2e, ±1.5 mΩ), which could come from different devices and filling, and the paper makes no such comparison.

**Literature.** None needed.

**Alternatives.** Interactions between sublattices would change the weights; the data show none beyond about 10%.

**Standard practice.** A superposition check, as done above (P-27).

**Strongest reading.** In the two-sublattice arrays the signal is the sum of the single-orientation signals scaled by the share of each orientation, within about 10%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e, Fig. 3
- **Summary:** Step heights in Fig. 3 equal half the single-array values within about 10% at four angle and sublattice combinations.

## Group C summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03, C-04
- Registry changes made in this phase: none
