# Group C: Device realization and control

### C-01: Implementation of the L = 4 network

**Claim (verbatim).** "As illustrated in Fig. 3a, we implement a finite network with L = 4" (p. 6)

**Internal evidence.** Fig. 3a is a schematic with a legend (ohmic contacts, ballistic links). The Fig. 4b inset shows a ladder with about eleven contact pads, the Fig. 4a inset a photograph of the chip. The text does not give the number of sections, the resistor values (the Fig. 3a continued fraction needs R0 and 2R0 elements, not the 3R0 of Fig. 2), which contacts were used, or how bars of quantum Hall gas map onto the links. The measured values at ν = 1 and 2 (about 0.2 % and 0.5 % above √3/ν, from the stated 1.735 and Figs. 4a, 4b) are close to the design value, which is indirect evidence that the device connectivity is the intended one; a wrong topology would give a different number.

**Literature.** Quantum Hall element networks of this kind are built in metrology (C-001), with contact-resistance-rejecting connections not used here (P-24).

**Alternatives.** The pattern could differ from the stated L = 4 (a different number of sections would change the design value only at the 10⁻³ to 10⁻⁶ level, which the measurement cannot see); the measured pair of contacts could differ from the design. Nothing in the paper excludes this beyond the closeness of the measured value.

**Standard practice.** A device description with dimensions, contact labels and the measurement pair, plus a Landauer-Büttiker simulation of the actual layout (P-25, P-16).

**Strongest reading.** A ladder-shaped network of ohmic contacts joined by quantum Hall bars was fabricated and its resistance at ν = 1 and 2 is within about 0.6 % of the design value; that it is the L = 4 pattern of Eq. S14 is not documented.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, Fig. 4b inset, p. 6
- **Would settle:** A labelled layout of the measured device, with the measured contact pair and a circuit-model value for that layout.
- **Summary:** A ladder network was built and measures near the design value, but its mapping to L = 4 is not shown.

### C-02: "High-precision geometric control"

**Check.** Asserted without evidence: no fabrication tolerance, dimensions or image analysis is given. For ideal quantum Hall bars the resistance is set by connectivity and filling factor and not by bar dimensions, so the phrase is neither tested nor needed for the result.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle:** Either removing the phrase or giving the fabrication tolerance and showing how it enters the resistance.
- **Summary:** No evidence of geometric precision is offered, and it is not what sets the resistance.

### C-03: Well-developed IQH plateaus in the Hall-bar control

**Check.** Fig. 4b plots R_H against 1/ν; its points at ν = 1 to 4 lie on y = x within the reading uncertainty (±0.004 h/e²). No field sweep of the control is shown anywhere, although the text points to Fig. 4b for the plateaus. The sentence also gives a temperature (300 mK), and the quantized values are standard for a good 2DEG.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Would settle:** The Hall-bar R_xy and R_xx against B at 300 mK, with the plateau values quoted.
- **Summary:** Values at ν = 1 to 4 are shown, the plateaus themselves are not.

### C-04: The control "establishes the accuracy of the measurement system"

**Claim (verbatim).** "This establishes the accuracy of the measurement system and provides a reference for the network measurements under the same conditions." (p. 7)

**Internal evidence.** Only the points of Fig. 4b. R_H at ν = 1 reads 1.000 ± 0.004 h/e² on the figure (resolution 0.4 %). A pixel-centroid check of the 400 dpi crop puts the four control circles within 0.0013 h/e² of the line y = x (0.13 % at ν = 1, all in the same direction, so partly the reading), which is a plot-level agreement and still coarser than 0.06 %. The network value quoted to ±0.001 (0.06 %) needs a control good to that level; the paper gives no deviation of the control from h/e² at ν = 1, no uncertainty budget, and does not say whether the control used the same terminal configuration, excitation and contacts as the network.

**Literature.** No source opened here sets the accuracy attainable by a Hall bar, so none is relied on. C-001 stresses that contact and wiring resistance must be rejected by design.

**Alternatives.** A well-quantized four-terminal Hall bar does not test the two-terminal contact resistance that the paper itself invokes for the network (D-02); agreement on the control would then say nothing about the network's offset.

**Standard practice.** Report the control's value with uncertainty in the same units and configuration (P-26, P-3, P-5).

**Strongest reading.** The control Hall bar reproduces h/(νe²) for ν = 1 to 4 within about 0.4 % (plot resolution); the accuracy at the ±0.001 level that the network value relies on is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, p. 7
- **Would settle:** The control's measured R_xy(ν = 1) with its uncertainty in the same terminal configuration, and the contact-resistance estimate.
- **Summary:** Control points lie on the line to plot resolution; accuracy at ±0.001 is not shown.

## Group C summary

- Verdicts: 0 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-04
- Registry changes made in this phase: none
