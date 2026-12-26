# Phase 3: Group D, Escape-rate fits and models

### D-01: Zero-gate exponent

**Claim (verbatim).** "the fitted exponent b is constrained strongly and agrees with the literature value for phase slips in a nanowire b = 5/4." (Fig. 3a caption)

**Internal evidence.** Ten points from 15.45 to 15.71 µA; three points between 15.60 and 15.63 µA are non-monotonic (75, 16, 71 Hz). In my refit with a fixed at 5/8 and A, B, b, Ic free, the best b is 1.0 and b = 5/4 fits nearly as well (χ² 71 against 68, stand-in weights; residual rms about 0.4 decades), with B above 1000. b, B and Ic trade off over so narrow a range.

**Literature.** Aref et al. find b = 3/2 for amorphous Mo76Ge24 wires [C-004], at the edge of or outside the posterior.

**Alternatives.** Noise-limited or drifting zero-gate data.

**Standard practice.** Quote b with an interval (P-3).

**Strongest reading.** The zero-gate curve is compatible with b of about 1-1.4.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; C-004
- **Would settle it:** More zero-gate statistics over a wider rate range, with drift checks.
- **Summary:** The posterior spans about 1.0-1.4 from a curve covering 1.7% in current with factor-of-5 scatter, so 5/4 is compatible but not strongly fixed.

### D-02: Literature exponent 5/4

**Claim (verbatim).** "theory predicts b = 5/4 [26], and experiments have shown this exponent to carry over into the quantum regime [14, 15]." (Sec. II, p. 5)

**Internal evidence.** The claim is used to anchor the zero-gate result.

**Literature.** Khlebnikov notes 5/4 from Ginzburg-Landau theory but reports 3/2 (thermal) and 5/4 (quantum) for the discrete model [C-005]. Aref et al. state that their amorphous wires behave like junctions, b = 3/2, and crystallized ones like b = 5/4 [C-004]. Sahu et al. use the 5/4 barrier for MoGe [C-007].

**Alternatives.** Not applicable.

**Standard practice.** Cite the LA/Ginzburg-Landau result for 5/4 and state that experiments differ.

**Strongest reading.** 5/4 is the Ginzburg-Landau value and is used for some MoGe wires; 3/2 is also reported. Both exceed 1.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004; C-005; C-007
- **Would settle it:** Restate with both values.
- **Summary:** [26] finds 3/2 for thermal activation and 5/4 for tunnelling in its model, and [15] finds 3/2 for amorphous MoGe wires.

### D-03: Convex gated curves

**Claim (verbatim).** "for each escape-rate curve, it finds a convex (b < 1) curve." (Fig. 3 caption; Sec. II)

**Internal evidence.** Refit of extracted Fig. 3c points reproduces the trend (b = 0.25, 0.42, 0.61, 0.70, 0.81 against 0.20-0.76). The 5-12 V curves are convex in log Γ; with b fixed at 5/4 and Ic held at or below 18 µA they are fitted clearly worse (χ² higher by 28 or more, stand-in weights). The 13 V curve is a straight line within the scatter, and there b = 5/4 with Ic = 18 µA does nearly as well as b < 1 (χ² 35 against 29). The size of b is not fixed (D-04).

**Literature.** Basset et al. show concave curves under gate [C-001].

**Alternatives.** A sum of two channels (D-07).

**Standard practice.** Stated within the Kramers form.

**Strongest reading.** Within a single Kramers channel with Ic near its zero-gate value, b < 1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Summary:** The 5-12 V curves are convex in ln Γ and the 13 V curve is close to linear; with Ic near the zero-gate value the fits give b < 1.

### D-04: Exponent evolution with gate

**Claim (verbatim).** "The evolution of the switching-current exponent from the conventional quantum phase-slip value b = 5/4 at zero gate voltage to b ≈ 1/4 at intermediate gate voltage and subsequently to b ≈ 3/4 at larger gate voltage" (Sec. II, p. 5; Fig. 3d; App. E)

**Internal evidence.** App. D: A and B are postulated common to all gated curves, a is fixed, and 0 V is fitted separately. So the drop from 5/4 joins two different parameterizations: in my refits the 0 V curve with b = 5/4 needs B above 1000, the gated common fit B ≈ 45, and the gated A and B cannot describe 0 V (χ² 302 against 68). Within the gated fit, B = 55 fits nearly as well as the best value B = 45 (χ² 84 against 75, stand-in weights) and roughly halves every b: 0.13 to 0.54 instead of 0.25 to 0.81, with Ic rising to 17.8 µA at 13 V. B = 90 (χ² 87) gives 0.06 to 0.29, with Ic up to 19.3 µA. b still rises with VG in each variant, but its values are not fixed. The authors' best reply is that Ic should stay near its zero-gate value; the paper does not state such a constraint, and its own 11 V fit puts Ic (16.1 µA) above the zero-gate switching currents.

**Literature.** Not applicable.

**Alternatives.** Gate-dependent A or B, reduced Ic, or a second channel; the paper says free fits are degenerate.

**Standard practice.** Show stability to the sharing assumption (P-16).

**Strongest reading.** Within the chosen parameterization b rises with VG and stays below 1.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: App. D; Fig. 3a, 3d
- **Would settle it:** Profile likelihoods for b(VG) under alternative sharing choices, including one that covers 0 V.
- **Summary:** The values come from a fit that forces one A and one B on all gated curves and excludes the zero-gate curve; changing that shared B changes b about twofold at little cost in fit quality.

### D-05: Theory predicts concave curves

**Claim (verbatim).** "for all known model systems, theory predicts a concave curve in Fig. 3b-c, rather than the observed convex behavior." (Sec. II, p. 5; Abstract)

**Internal evidence.** This is the content of the abstract's 'strong deviation from simple phase slip models'.

**Literature.** Murphy et al. tabulate b = 3/2, 5/4 and, for high-damping quantum escape, 1 (linear, not concave) [C-006]; Khlebnikov 3/2 and 5/4 [C-005]. Basset et al.'s gated curves are concave [C-001].

**Alternatives.** Multi-channel escape gives convex curves without new single-barrier physics (D-07).

**Standard practice.** One device.

**Strongest reading.** As written for single-barrier models.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; C-005; C-006
- **Summary:** Standard single-barrier exponents are 1 or larger, while the gated curves are convex or close to linear.

### D-06: Barrier or Ic change cannot explain

**Claim (verbatim).** "neither a simple lowering of the effective energy barrier nor a heating-induced decrease in Ic could explain these observations." (Sec. II, p. 5)

**Internal evidence.** Within one Kramers channel, changing B or Ic cannot turn b > 1 into convexity unless Ic is far larger than measured. That does not cover Γ = Γ_intrinsic + Γ_other, whose logarithm can be convex even if each term is concave. The 15 and 17 V plateaus show a current-independent contribution directly. The word "simple" covers a static change, but App. B (p. 9) relies on this argument to say that the shape of Γ(I) excludes heating, which would also need to cover rare, transient heating.

**Literature.** Basset et al. model gate-induced switching as the intrinsic rate plus rare heating events [C-001].

**Alternatives.** Rare temperature spikes; emission-triggered switching; two phase-slip sites.

**Standard practice.** Fit a two-channel model (P-7).

**Strongest reading.** A uniform static change of barrier or Ic alone does not explain the shape.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; C-001
- **Would settle it:** Fit of an additive two-channel model to all gate voltages.
- **Summary:** True for a single Kramers channel; rare heating events or a second channel added to the intrinsic rate are not covered.

### D-07: Events are not independent

**Claim (verbatim).** "the switching dynamics cannot be described solely in terms of independent phase-slip events." (Sec. II, p. 5)

**Internal evidence.** The paper words the inference as a suggestion ("suggests"; "tentatively" in Sec. III) and calls its App. E model phenomenological. The inference uses the 5/4 → 1/4 → 3/4 sequence, which is not established (D-04). No measurement probes correlation between phase slips.

**Literature.** The paper cites [13, 27-30] for interacting quantum phase slips; [27-30] were not opened in this run.

**Alternatives.** Independent events from an external source added to the intrinsic rate; inhomogeneous wire with several sites.

**Standard practice.** A direct signature of correlation, or exclusion of additive channels.

**Strongest reading.** Simple single-barrier escape does not describe the gated curves.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: Fig. 2a; App. D
- **Would settle it:** Exclude additive-channel models, or measure a correlation-sensitive quantity such as waiting-time statistics.
- **Summary:** It rests on the non-monotonic b of D-04, and independent events from two or more channels were not tested.

### D-08: Correlated phase-slip model

**Claim (verbatim).** "correlated quantum phase slip configurations can reduce the switching exponent to values as small as b ≈ 1/4" (Sec. II, p. 5; App. E)

**Internal evidence.** Algebra checked: ε^(3/2) ε^(-1/(2σ)) ε^(-1/4) = ε^(5/4 - 1/(2σ)); σ = 1/2 gives 1/4 and σ = 1 gives 3/4. The kernel exponent is not derived from the electromagnetic environment, and no prediction for σ(VG) is made. The paper states this limitation.

**Literature.** Not applicable.

**Alternatives.** Many other kernels.

**Standard practice.** Independent determination of σ.

**Strongest reading.** The model can accommodate b = 1/4 for a chosen σ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. E
- **Would settle it:** A derivation of σ(VG) from the device's electrostatics.
- **Summary:** The scaling gives 5/4 - 1/(2σ), but σ is chosen to reach 1/4; the paper calls the scenario phenomenological.

### D-09: Polarization mode gives linear VG

**Claim (verbatim).** "Integrating over this mode generates a contribution to the effective quantum phase slip action linear in VG ." (Sec. II, p. 6; App. E)

**Internal evidence.** Completing the square gives -(λF + pβVG)²/(2mω²), whose cross term is the one in (E17); a VG² constant is dropped.

**Literature.** Not applicable.

**Alternatives.** Other couplings.

**Standard practice.** The paper presents it as possible, not unique.

**Strongest reading.** As a possibility.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eqs. (E16)-(E17)
- **Summary:** Minimizing Eq. (E16) over X gives the cross term -λpβVG F/(mω²), linear in VG; whether such a mode exists is left open by the paper.

## Group D summary

- Verdicts: 3 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
