# Group B: Domain-wall motion (Sec. 3.2)

### B-01: The DW moves with the oscillatory excitation

**Claim (verbatim).** "As seen in the images, the DW moves following the oscillatory excitation, consistent with the effect of the Œrsted field." (Sec. 3.2, p. 12; Fig. 3a)

**Internal evidence.** Fig. 3a shows 12 frames at 236 ps spacing (12 × 236 ps = 2.83 ns, one RF period of 2.839 ns, so the frame spacing fits the stated period). The contrast boundary moves out and back in a smooth sequence, by about 320–340 nm if the dashed guide of the figure is read against the 500 nm bar and by about 450 nm if the half-contrast edge of the right-hand domain is followed (Phase 7 re-reading of the embedded 950×300 px frames, which puts the DW near the left edge of the field in the tenth frame); the size depends on the DW definition, the periodic out-and-back does not, and the sequence closes on itself within the period. A DW excursion that tracks the drive and returns is hard to produce by drift. The frames are not independent exposures of an uncontrolled state: they share the same wire and field of view. The direction relative to the Œrsted field sign is not shown (no current polarity in the figure), so "consistent with" is a qualitative statement; the motion being periodic at the drive frequency is what the figure establishes.

**Literature.** DW motion driven by the Œrsted field in cylindrical wires has been reported [C-007, abstract read]. The step from the cited work to the wire here is within its regime (vortex-state wires, Bloch-point walls).

**Alternatives.** Thermal or optical drift: excluded by periodic closure. Spin-transfer torque contribution: the adiabatic estimate u = P μB J/(e Ms) with P = 0.7, Ms = 8×10^5 A/m, J = 4×10^10 A/m² gives about 2 m/s, small against hundreds of m/s.

**Standard practice.** The expected check is a time series that closes over a period, and the paper has it (P-25). A raw-position plot would help (P-10).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a; C-007
- **Summary:** A periodic DW excursion of about 320–450 nm (depending on the DW definition) over twelve frames at 236 ps is shown.

### B-02: Two DWs move in opposite directions

**Check.** In Fig. 3b the left dashed line moves left and the right one moves right over six frames at 250 ps, which matches the sign expected if the walls have opposite circulation sequences. It rests on six frames and two hand-drawn guides, no positions are listed, and the current polarity is shown only as a schematic. The statement is qualitative and what the figure shows.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The two guides in Fig. 3b diverge, as stated.

### B-03: Maximum DW velocity of 640 m/s

**Claim (verbatim).** "From this series, the maximum velocity is determined to be v = 640 m/s, reached during around 500 ps when the DW is in its central position." (Sec. 3.2, p. 12)

**Internal evidence.** The only data are the 12 frames of Fig. 3a; no position-against-time plot, no definition of the DW position and no uncertainty are given. I read the DW position in each frame from the 400 dpi crop (scale 2.63 nm per px, bar edges ±2 px). With the position taken as the point where the dipolar contrast falls to half its far-side value, the largest frame-to-frame displacement is about 105 ± 20 nm in 236 ps, i.e. 445 ± 90 m/s; the largest displacement over two intervals (472 ps) is about 220 ± 30 nm, i.e. 470 ± 60 m/s. The excursion is about 340 nm peak to peak in 1.42 ns on the guide (see B-01). At 640 m/s the DW would cover 320 nm in 500 ps, nearly the whole excursion on the guide; the frames show the DW at intermediate positions in six consecutive frames. A sinusoidal DW motion of the guide's amplitude has v_max = 2π f A = 2π × 352.2×10^6 × 170×10^-9 = 376 m/s (with the 225 nm amplitude of the threshold reading, 498 m/s). The dashed guide drawn on the figure corresponds to 250–350 m/s. **Phase 7 re-reading.** An independent re-measurement of the 12 embedded frames (1.09 nm per px from the 500 nm bar; DW taken as the half-contrast edge of the right-hand domain, positions about 285, 415, 510, 505, 439, 395, 367, 281, 201, 62, 121, 159 nm, each ±25 nm) gives single-interval speeds of up to about 550–590 m/s (frames 1–2 and 8–9; the tenth frame is at the edge of the field, so the last may be clipped) and about 475 m/s over two intervals (473 ps). The figure therefore supports several hundred m/s; 640 m/s is within about 10% of the largest single-interval speed on that reading, but 1.35 times the two-interval value, and 1.4 to 2.5 times the earlier readings. The result depends on the DW definition and on whether the value is an interval average or an instantaneous maximum; the paper states neither, so the value cannot be checked, though it is not shown to be wrong. The earlier conclusion that 640 m/s lies outside the reading uncertainty is withdrawn: with a different but equally plausible DW definition the reading comes within about 10%.

**Literature.** Speeds above 600 m/s have been reported in this class of wires with spin transfer plus the Œrsted field [C-007], so the order of magnitude is not implausible. This is not a check of the value.

**Alternatives.** Different DW position definition (DW core against periphery contrast); speed between frames faster than the 236 ps sampling.

**Standard practice.** A quoted velocity needs the position-time data, the way the position was determined, and an uncertainty (P-3, P-21).

**Strongest reading.** DW speeds of several hundred m/s (about 400–590 m/s over single frame intervals, about 475 m/s over 473 ps, depending on the DW definition) are shown; 640 m/s lies at or above the top of that range and cannot be checked from Fig. 3a with the information given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; Sec. 3.2 p. 12
- **Would settle it:** the DW position against time with its definition and uncertainty.
- **Summary:** Fig. 3a gives about 250–590 m/s depending on the DW definition and interval; 640 m/s is at or above the top of that range, and its definition is not given.

### B-04: Exchange-spring origin of the high DW speed

**Claim (verbatim).** "We believe that the unusually-high speed for field-driven DW motion under these two protocols arises from an exchange-spring effect between the DW at the wire periphery, and magnetization robustly lying along the longitudinal direction on the wire axis." (Sec. 3.2, p. 12)

**Internal evidence.** No data bearing on the mechanism are shown here; the paper refers to a separate paper. No speed is given for Fig. 3b, so "these two protocols" is only quantified for Fig. 3a, and that value is B-03. No measurement tests the mechanism (for example speed against current density, or against wire structure).

**Literature.** The same group's paper reports that "the topology of the magnetization distribution may intrinsically and robustly delay the Walker breakdown due to an exchange-spring effect" [C-006, abstract read]. This supports the mechanism as a hypothesis for this class of wires, and says nothing about the speed here.

**Alternatives.** Spin-transfer torque (about 35 m/s at J = 7×10^11 A/m² with P = 0.7, calculated as for B-01; the paper does not make this estimate), heating changing the effective damping, pinning and inertia, and an overestimated v (B-03).

**Standard practice.** A mechanism claim needs a dependence that discriminates it from alternatives (P-8).

**Strongest reading.** A mechanism that the authors consider likely, with a plausible published basis; no test in this paper.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.2 p. 12; C-006
- **Would settle it:** speed of the DW against J, or its comparison across wires with and without the axial core.
- **Summary:** A hedged mechanism with no data here; the cited work supports it only as a hypothesis.

### B-05: Time-resolved imaging tracks DW motion directly

**Check.** Fig. 3a and 3b show DW positions as a function of delay. The statement concerns the advantage over before/after imaging, which the paper describes accurately (the speed is inferred from distance over pulse length). "More reliable" needs the repetition-averaging caveat that the paper states in the same paragraph (the dynamics must be reproducible "billions of times").

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Figs. 3a and 3b show direct tracking, with the reproducibility condition stated.

### B-06: Fine DW structure resolved during motion

**Claim (verbatim).** "The high spatial resolution of ptychography may help identifying fine changes in the internal structure of the DW during its dynamics, such as distortion and change of width." (Sec. 3.2, p. 12)

**Internal evidence.** A prospect. In Fig. 3 the DW appears as a smooth contrast boundary tens of nm wide with no analysis of its width or shape against time, and the spatial resolution of these images is not measured (A-05). The authors' own statement of possible non-reproducibility (p. 12) would also blur such changes by averaging.

**Literature.** Not applicable. **Alternatives.** Not applicable.

**Standard practice.** A resolution figure and a width analysis (P-24).

**Strongest reading.** Possible in principle; not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; Sec. 3.2 p. 12
- **Would settle it:** DW width against delay with an error estimate.
- **Summary:** A hedged prospect; no DW width analysis is shown.

### B-07: Composition label of the wire in Fig. 3

**Claim (verbatim).** "Series of ptychography XMCD images of a nanowire with composition Fe70Ni30 and diameter 245 nm." (Fig. 3 caption, p. 13)

**Internal evidence.** Sec. 2.2 (p. 7) defines series 1 as 245 nm wires of Fe20Ni80 with Fe70Ni30 modulations, and Sec. 3.2 says the wires of Fig. 3 are "from series 1". Fig. 5 calls the 245 nm wire "Fe20Ni80 … (series 1)". Fe70Ni30 and Fe20Ni80 differ in magnetization and exchange parameters. The caption could mean a modulation, a wire of a different composition not listed in the sample section, or an error. The composition matters for the exchange-spring interpretation (B-04) and for the comparison between Figs. 3 and 5.

**Strongest reading.** A 245 nm wire from series 1 is imaged; its composition is stated inconsistently.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3 caption p. 13; Sec. 2.2 p. 7; Fig. 5 caption p. 27
- **Would settle it:** the sample table with composition, diameter and which figure each wire is shown in.
- **Summary:** The Fig. 3 caption's composition does not match series 1 as defined.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
