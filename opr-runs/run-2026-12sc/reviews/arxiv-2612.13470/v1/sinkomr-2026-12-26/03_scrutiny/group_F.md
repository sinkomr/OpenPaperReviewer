# Group F: Crosstalk

### F-01: DC flux crosstalk below 3e-4

**Claim (verbatim).** "DC flux crosstalk below 3 × 10⁻⁴" (Abstract; Sec. IV; App. H, Fig. 9a,b)

**Internal evidence.** Slopes read from Fig. 9 give about 2.7e-4, 0.78e-4, 1.4e-4 and 1.7e-4, matching the text. Values 2.69(26), 0.75(7), 1.40(3), 1.70(8) e-4; the other normalization gives at most 2.86(27)e-4. Four of six off-diagonal elements, one device.

**Literature.** None needed.

**Alternatives.** QB3 responses to line 2 show step-like residuals; they do not approach the bound. Caption says sweeps span +/-7.5 Phi0 while the axis reaches +/-17.5 V, about +/-8.8 Phi0.

**Standard practice.** Sampling is one device (P-7), stated.

**Strongest reading.** Below 3e-4 for the elements measured.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 9a,b; App. H
- **Summary:** All four measured elements are below 3e-4.

### F-02: Comparison with conventional flux lines

**Claim (verbatim).** "well below the 2 × 10⁻³ to 7 × 10⁻² typical of devices with conventional flux lines" (Sec. IV)

**Internal evidence.** The measured values are below the quoted range. The next sentence compares with a 5e-4 average, attributed to tunnel-shielded lines.

**Internal evidence (continued).** Sec. IV and App. H1 themselves set the values below the 5e-4 average of Ref. 49 and note they come from one pair.

**Literature.** C-002: average about 0.05 % both with and without tunnel structures (maximum 0.13 % with tunnels; outliers 0.3 to 0.6 % without), for flux lines and coupler SQUIDs. C-004: average DC crosstalk about 1 % (within the range). C-010: nearest-neighbour average 0.23 %. Ref. 47 is closed access.

**Alternatives.** Different distances, geometry and victim type (couplers in Ref. 49).

**Standard practice.** Like-for-like comparison at matched spacing (P-12).

**Strongest reading.** Below many published conventional devices; comparable to within a factor of a few of good flip-chip conventional layouts.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV; C-002; C-004; C-010
- **Would settle it:** Quote Ref. 49 bare-line figures and compare at matched distance.
- **Summary:** The "typical" range leaves out the 5e-4 flip-chip average, which holds with or without shielding; the values remain below it, as the paper also states.

### F-03: Flux crosstalk suppressed by the XYZ line

**Claim (verbatim).** "while suppressing flux crosstalk and thermal noise from room temperature at the qubit frequency" (Abstract; Sec. V "lower flux crosstalk")

**Internal evidence.** The paper expects suppression because less return current flows, and App. H says crosstalk falls by the same 26 times "for the same stray flux per unit current"; that premise (equal stray flux from a spiral and a single-segment line) is not tested. No two-line device of the same layout was measured. Conclusion states "lower flux crosstalk" than qubits with separate lines.

**Literature.** C-002 gives 5e-4 average for conventional lines; the paper states that its values are below it. No DC comparator of the same layout was found in the sources opened.

**Alternatives.** Low crosstalk could come from the flip-chip layout, the carrier-chip routing and 2.3 mm spacing, not from M.

**Standard practice.** A same-layout control (P-3).

**Strongest reading.** Low DC flux crosstalk on this pair; its cause is not isolated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV; App. H; C-002
- **Would settle it:** DC crosstalk of an otherwise identical layout with a conventional flux line, or a finite-element stray-flux comparison of both.
- **Summary:** No conventional-line control; the reduction against comparable flip-chip layouts is about twofold on one qubit pair. (Flux-crosstalk part; noise part is G-02.)

### F-04: Pulsed flux crosstalk bound

**Claim (verbatim).** "Pulsed flux crosstalk, measured with net-zero flux pulses, is below 9.6 × 10⁻⁶ with 95 % confidence" (Sec. IV; App. H, Fig. 9c,d)

**Internal evidence.** Pulses are two 250 ns rectangles of opposite sign; the Ramsey timing is not stated. If it covered both lobes equally, linear crosstalk phase would cancel (reviewer derivation). The paper's own statements exclude that: it says a target bias error would make the dispersive shift depend on the pulse sign, which cannot happen for equal coverage (g(d+A) + g(d-A) is even in A), and that longer pulses were used to increase the phase shift. The large even dispersive shift (Fig. 9c) also argues against an echo between the lobes. The odd part for QB3 is nonzero (about -1.6 uPhi0 at 0.2 Phi0, Fig. 9d). How the 95 % bound is derived is not given.

**Literature.** C-005 (Ref. 36) also measures crosstalk with a Ramsey sequence and a 60 ns net-zero pulse.

**Alternatives.** Unequal partial coverage of the two lobes would change the conversion from phase to crosstalk.

**Standard practice.** The pulse sequence should be drawn (P-4, P-12).

**Strongest reading.** A sign-dependent response of order 1e-5 or less; the exact figure depends on the unstated sequence.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. H2; Fig. 9c,d
- **Would settle it:** A sequence diagram with Ramsey pulse times and the fit behind the 95 % bound.
- **Summary:** The data show a small sign-dependent response, but the exact bound cannot be checked without the Ramsey timing and the statistical procedure.

### F-05: Pulsed bound against literature

**Claim (verbatim).** "The bound lies more than an order of magnitude below the medians, 3.2 × 10⁻⁴ and 4.6 × 10⁻⁴, of the crosstalk matrices reported for 60 ns net-zero flux pulses" (App. H2)

**Internal evidence.** 3.2e-4 / 9.6e-6 = 33, so the comparison survives a threefold error in the bound (F-04). The paper states that its pulses are longer and why.

**Literature.** C-005 (arXiv v1), Fig. 11a: matrix for a 60 ns net-zero pulse; reviewer median of the 272 off-diagonal entries is log10 = -3.5, i.e. 3.2e-4. C-004 Fig. 9 (100 ns square pulses, rounded to 0.1 %) is consistent with a median near 4.6e-4; not recomputed.

**Alternatives.** Different pulse lengths and shapes.

**Standard practice.** Like-for-like pulses (P-12).

**Strongest reading.** As written, as an order-of-magnitude comparison.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: App. H; C-005; C-004
- **Summary:** The Ref. 36 median is reproduced from its figure and the margin of about 33 is large.

### F-06: Drive crosstalk

**Check.** C-002 gives -37.4 dB average with tunnels and -39.4 dB without, so the XYZ values are lower in either case; the second normalization gives -45.9 and -45.4 dB. One pair, and spacing differs (2.3 mm against 2.0 mm nearest neighbours).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: App. H; C-002
- **Summary:** The values and the cited average agree with the source; the second normalization is consistent.

### F-07: Filter placement and drive crosstalk

**Claim (verbatim).** "This indicates that positioning the filter elements on the carrier chip minimizes the capacitance to the qubits on the other chip sufficiently." (Sec. IV)

**Internal evidence.** No variant with filters on the qubit chip was measured or simulated.

**Literature.** None.

**Alternatives.** Low crosstalk could arise from spacing alone.

**Standard practice.** Simulation of both placements (P-3).

**Strongest reading.** The layout gives low drive crosstalk on this pair.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV
- **Would settle it:** Electromagnetic simulation comparing both placements.
- **Summary:** Low crosstalk shows adequacy on this pair, not that placement is the reason or minimal.

## Group F summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
