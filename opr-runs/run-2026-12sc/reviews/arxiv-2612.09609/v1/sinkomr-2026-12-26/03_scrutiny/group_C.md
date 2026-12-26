# Phase 3: Group C, crosstalk and its suppression

### C-01: Consistent with the sources opened.

**Claim (verbatim).** "When current Icl flows through the control line, “return currents” flow from the “turning points”, spread across the entire area of the screen and induce an additional component to the output flux33,39." (p. 4)

**Internal evidence.** The mechanism is standard magnetostatics of a finite superconducting plane.

**Literature.** Ref. 39 abstract [C-004] reports simulated screen currents and non-zero parasitic couplings; Ref. 31 [C-001] describes the same ring currents and their strong dependence on screen size.

**Alternatives.** A direct magnetic coupling independent of the screen is also possible but smaller.

**Standard practice.** Nothing beyond the above.

**Strongest reading.** Screen return currents give a parasitic control-to-readout coupling.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001; C-004
- **Summary:** Consistent with the sources opened.

### C-02: Matches the source.

**Claim (verbatim).** "increasing the screen dimensions from 0.1 × 0.25 mm to 0.4 × 1 mm (see also the lower inset of Fig. 3) reduced Msq by approximately an order of magnitude, but this was still insufficient" (p. 4)

**Internal evidence.** Fig. 3 shows a previous-design sample on the large screen still with a linear term.

**Literature.** Ref. 31 [C-001]: measured Msq 10–20 times less than estimated for the earlier design; its extracted value on the large screen is about 10 fH.

**Alternatives.** Nothing beyond the above.

**Standard practice.** Nothing beyond the above.

**Strongest reading.** A large screen reduced Msq about tenfold and left a visible linear term in the previous design.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** Matches the source.

### C-03: The same-sample comparison shows it, and the refit agrees.

**Claim (verbatim).** "Fig. 3 shows that using CL and CL∗simultaneously (red curve) reduces the slope of the TF. The derivative at the period boundary decreases by nearly a factor of two" (p. 4, Fig. 3)

**Internal evidence.** This review's fit of the digitised curves gives f′(0) = 0.34 (CL) and 0.195 (CL with CL*), ratio 1.76, with the sigmoidal rise unchanged (10.3 and 10.0 µA). The same sample is its own control.

**Literature.** Ref. 41 [C-006] reports a calculated fivefold reduction of Msq by a reverse line, more than the reduction of the linear term seen here.

**Alternatives.** The reverse current also changes the net coupling to the SQUID directly, which is the intended effect.

**Standard practice.** Nothing beyond the above.

**Strongest reading.** On a previous-design sample the reverse line reduces the linear component by nearly half.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** The same-sample comparison shows it, and the refit agrees.

### C-04: The comparison is described but not shown.

**Claim (verbatim).** "For the sample on Fig. 1 target shape of TF was achieved without using CL∗ due to the already sufficiently small RCM-interaction. Therefore, the experimental curves in this case differ only slightly." (p. 4)

**Internal evidence.** No curve with CL* driven is shown for sample 1, and no difference is quantified. Fig. 2 shows only one configuration.

**Literature.** Ref. 31 [C-001] states that 2–5 fH couplings were at the limit of its measurement sensitivity.

**Alternatives.** Slight differences could also reflect the limit of the measurement.

**Standard practice.** Show both curves and the fitted slopes.

**Strongest reading.** Sample 1 reaches f′(0) ≈ 0 without CL*.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** The two sweeps of sample 1, with and without CL*.
- **Summary:** The comparison is described but not shown.

### C-05: Orthogonalisation is changed together with coupling strengths and layout, with no isolating control.

**Claim (verbatim).** "We demonstrate that crosstalk between the readout and control elements can be effectively suppressed by arranging them orthogonally" (Conclusion)

**Internal evidence.** Sample 1 has a near-zero linear term. It differs from the earlier prototypes in several ways at once: SQUID sections parallel to CL removed, shorter arms, control line moved to M3, fourfold smaller Tcl, unequal couplings, and a larger junction critical current (20 µA designed here, 12 µA fitted for the Ref. 31 device [C-001]). There is no device identical but non-orthogonal, and Msq is not reported for samples 1 or 2.

A scaling estimate from the paper's own numbers: the linear fraction is κ ≈ Msq·Tcl/ΔΦ(sigmoid). With Tcl four times smaller than the second prototype's and the output flux step not smaller (assumed), κ falls at least fourfold at unchanged Msq. From f′(0) = 0.29, κ = 0.29/0.71 = 0.41, so κ/4 = 0.10 and f′(0) = κ/(1+κ) ≈ 0.09. The larger output step would lower it further by an amount the paper's numbers do not fix, because Tfb is in current units.

**Literature.** Ref. 31 [C-001] already placed the neuron centrally with the output arm on the screen axis, and reports small Msq there. Ref. 34 abstract [C-002] gives the generalized model. Ref. 41 [C-006] notes that a larger input mutual inductance also reduces the effective asymmetry.

**Authors' best reply.** p. 4: on the symmetry axis return currents have no component across CL, and no SQUID section is parallel to CL. Fig. 4(c) at Δw = 0 gives only 0.08 fH for an orthogonal SQUID with a straight line on a small screen, and about 12 fH once the symmetry is broken; Ref. 41 [C-006] also advises removing parallel SQUID sections. This makes a real drop in Msq likely. It does not settle the attribution: the simulation varies position, not orientation, its Msq is good only to an order of magnitude [C-001], and no measurement separates orientation from the other changes.

**Alternatives.** Larger input coupling; larger output step; compensation between arm imbalance and residual coupling; enlarged screen. None is excluded by a measurement.

**Standard practice.** A control that changes only the SQUID orientation, or a direct measurement of Msq (P-7, P-9).

**Strongest reading.** The redesigned device, orthogonal among other changes, has no measurable linear component, and simulation indicates that the on-axis layout keeps Msq small.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 3–4; C-001
- **Would settle it:** Measure Msq on sample 1 (neuron arms open), or measure a sister device with only the SQUID sections restored.
- **Summary:** Orthogonalisation is changed together with coupling strengths and layout, with no isolating control.

### C-06: Sample 2 is at the symmetric point, where the paper's simulation predicts negligible crosstalk with a straight line too.

**Claim (verbatim).** "Thus, the proposed Ω-CL method allows for the miniaturization of a sample without the need to alter the neuron itself to preserve the target shape of TF." (p. 5)

**Internal evidence.** Sample 2 on a screen of about 140 × 180 µm keeps σ and α near target, which is shown. But Fig. 4(c) gives, for sample 2's design with a straight line and a symmetric screen (Δw = 0, the fabricated case), |Msq| ≈ 0.08 fH; scaling with the paper's 12 fH ↔ f′(0) = 0.15 gives f′(0) ≈ 0.001. So the paper's own simulation predicts that sample 2 would have worked with a straight line (a tenfold error in that value would still leave f′(0) ≈ 0.01), and the measurement cannot test the Ω shape. The Ω and straight lines differ only once the symmetry is broken, which no measured device does. Sample 2 also carries CL*; the paper does not say whether it was driven.

**Literature.** Ref. 39's abstract [C-004] already proposes compensating the parasitic coupling by changing the shape of the control line.

**Authors' best reply.** The claim says the Ω line allows miniaturisation, not that it is the only way, and sample 2 is a small working device. That establishes sufficiency of the whole layout, not that the Ω shape contributed, which the sentence ("Thus, the proposed Ω-CL method") asserts.

**Alternatives.** Small screen with orthogonal, on-axis SQUID is enough (the paper's own Fig. 4c).

**Standard practice.** A straight-line control device on the same small screen, or off-axis devices with both shapes.

**Strongest reading.** A neuron on a small symmetric screen with an Ω-shaped line keeps the target TF.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c), p. 5
- **Would settle it:** Measure straight and Ω lines on off-axis screens (Δw/w0 ≳ 1).
- **Summary:** Sample 2 is at the symmetric point, where the paper's simulation predicts negligible crosstalk with a straight line too.

### C-07: Holds against the 0.4 mm screen.

**Claim (verbatim).** "The distance between “turning points” was reduced tenfold and became smaller than the neuron dimensions." (p. 4)

**Internal evidence.** Read from the Fig. 2 inset: about 43 µm between turning points, against a screen width of about 146 µm (ratio 3.4) and the 0.4 mm screen used before (ratio 9).

**Literature.** Nothing beyond the above.

**Alternatives.** Nothing beyond the above.

**Standard practice.** Nothing beyond the above.

**Strongest reading.** About ninefold relative to the large screen, threefold relative to sample 2's own screen.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2 inset
- **Summary:** Holds against the 0.4 mm screen.

### C-08: Read directly from the plotted simulation.

**Claim (verbatim).** "the dependence |Msq(∆w)| rapidly reaches a plateau at ∼ 12 fH once the displacement exceeds the vertical dimension w0." (p. 5, Fig. 4(c))

**Internal evidence.** Fig. 4(c) shows the plateau (about 11 fH at Δw/w0 = 1, 12 fH at 2). Mesh, screen handling and penetration depth are not stated.

**Literature.** Ref. 31 [C-001] finds full-screen simulations of Msq agree with measurement to an order of magnitude; 12 fH is within the range it studied.

**Alternatives.** Discretisation error.

**Standard practice.** State the mesh and convergence (P-25).

**Strongest reading.** The simulation gives a femtohenry-scale plateau of order 10 fH.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c); C-001
- **Summary:** Read directly from the plotted simulation.

### C-09: The ratio is shown in simulation; the absolute sub-fH value is not validated.

**Claim (verbatim).** "For an Ω-shaped CL (Fig. 4(b)), |Msq| also increases sharply before reaching a plateau at ∆w > w0 (black dots in Fig. 4(c)), but its magnitude is much smaller: 0.40 ± 0.05 fH." (p. 5)

**Internal evidence.** The plotted values match. Absolute sub-fH values rest on an extractor whose Msq was checked only at the fH-to-tens-of-fH scale, to an order of magnitude. The ±0.05 fH is not defined.

**Literature.** Ref. 31 [C-001] used a coarse mesh (ah = 4 µm) for full-screen Msq and reports 2–5 fH as its measurement limit.

**Alternatives.** Discretisation and meshing error at the 0.1 fH level.

**Standard practice.** Mesh-convergence study (P-25).

**Strongest reading.** In the simulation the Ω line lowers the off-axis coupling about thirtyfold relative to a straight line.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c); C-001
- **Would settle it:** Convergence of Msq with mesh and screen handling.
- **Summary:** The ratio is shown in simulation; the absolute sub-fH value is not validated.

### C-10: The plotted points show it, with the accuracy caveat stated by the paper.

**Claim (verbatim).** "In this case, |Msq| < 0.05 fH over the entire range (see the blue dots in Fig. 4(c)). This is one more order of magnitude smaller than that for a single Ω-shaped CL and appears to be comparable to the numerical accuracy." (p. 5)

**Internal evidence.** All blue points are below 0.05 fH and scatter over a decade and more without trend, which supports the statement that they sit at the numerical floor. Typical values (about 0.01 fH) are some tens of times below 0.40 fH.

**Literature.** Nothing beyond the above.

**Alternatives.** Nothing beyond the above.

**Standard practice.** A convergence study would fix the floor.

**Strongest reading.** With CL* the simulated coupling is at or below the numerical floor.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c)
- **Summary:** The plotted points show it, with the accuracy caveat stated by the paper.

### C-11: A single-neuron, one-direction simulation of one coupling does not establish it for arrays.

**Claim (verbatim).** "Thus, neuron placement on the symmetry axis of the superconducting screen is not a limiting factor in the design of flux-based neuron arrays if the CL shape is optimized." (p. 5; Abstract)

**Internal evidence.** Fig. 4 moves one screen boundary for one isolated neuron and computes only Msq. Arrays add neighbouring neurons and their control, feedback and bias lines on the same screen, displacements along the other axis, and couplings other than Msq. No off-axis device was measured, and the sub-fH values are unvalidated.

**Literature.** Ref. 31 [C-001] names covering the substrate with one screen as a way to denser integration, with challenges left to future work.

**Authors' best reply.** The sentence is conditional and concerns only off-axis placement; p. 4 says Msq has the greatest effect on the TF shape. But p. 4 limits that ranking to "at least, for the first prototype", and a neighbour's control line on the shared screen, a further source of the same return currents, is not simulated.

**Alternatives.** Inter-neuron screen currents; other elements of the inductance matrix.

**Standard practice.** Multi-neuron simulation or a small off-axis array measurement.

**Strongest reading.** For one simulated neuron displaced from the axis along one direction, an Ω line keeps Msq below 0.5 fH.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-001
- **Would settle it:** Fabricate two or more neurons off-axis on a shared screen and measure crosstalk and TF.
- **Summary:** A single-neuron, one-direction simulation of one coupling does not establish it for arrays.

### C-12: An earlier proposal of reshaping the line may or may not be the same geometry.

**Claim (verbatim).** "implementing a novel method using a bent control line geometry." (Conclusion)

**Internal evidence.** The experimental device with an Ω-shaped line is new to the accessible record.

**Literature.** Ref. 39's abstract [C-004] proposes compensating the input–readout coupling by changing the shape of the control line. The full text was not reachable, so whether it is the same geometry is unknown.

**Alternatives.** Nothing beyond the above.

**Standard practice.** Nothing beyond the above.

**Strongest reading.** The method is at least newly fabricated here.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-004
- **Would settle it:** The full text of Ref. 39.
- **Summary:** An earlier proposal of reshaping the line may or may not be the same geometry.

## Group C summary

- Verdicts: 6 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
