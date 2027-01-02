# Phase 3: Group E, Model, mechanism and energy scales

### E-01: Phenomenological G-L description

**Claim (verbatim).** "This form is captured by a phenomenological Ginzburg–Landau model in which charge order competes with valley polarization" (Abstract)

**Internal evidence.** Setting r_eff = 0 in Eq. (3) with the assumed expansion of r gives Eq. (4) (checked). Six parameters (ν0, D0, T0, Cν, CD, CνD) are fitted per field.

**Literature.** None needed.

**Alternatives.** A second-order expansion of any smooth boundary gives the same form, so the fit does not test the valley coupling λ2.

**Standard practice.** The paper says the coefficients are phenomenological and that Eq. (5) would be the independent test (P-10).

**Strongest reading.** The model is one that accommodates the observed form; the form is not evidence for its mechanism. The claim as worded says no more.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. (2)–(4); Fig. 3
- **Summary:** The expansion of the model reproduces the fitted shape; it is stated to be phenomenological.

### E-02: Predicted polarizability (abstract)

**Claim (verbatim).** "and which predicts a reduced valley polarizability of the solid." (Abstract)

**Internal evidence.** Eq. (5) is correct at balance with λ1 = 0, which Appendix D states. Polarizability is a linear-response quantity, so balance is its natural reference. In the same model, P also stays below the liquid value χh/2 at every field inside the pocket, since h = 2P(1/χ + 2λ2ρQ). The differential response dP/dh is different: minimizing Eq. (2) over ρQ gives d²f/dP² = 1/χ + 2λ2ρQ − 2λ2²P²/u, so dP/dh exceeds χ/2 once |P| > Pc/√3 (Pc² = −r/λ2). With χ = λ2 = u = 1 and r = −0.2 it is 0.83 of the liquid value at balance, 1.0 near 0.65 of the critical field and 1.6 near the edge.

**Literature.** Standard Landau theory of two coupled order parameters; no source needed.

**Alternatives.** A first-order transition, which the paper allows, would add a polarization jump at the edge.

**Standard practice.** A capacitance test measures dP/dh, so it should be compared at balance (P-11).

**Strongest reading.** The claim stands. An experiment sweeping D should expect a dip at the centre of the pocket and an excess toward its edges.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (2); Eq. (5); App. D
- **Summary:** Correct for the linear response at balance, which Appendix D states; differential response differs near the edges.

### E-03: Solid less polarizable than liquid

**Claim (verbatim).** "This implies different valley polarizabilities between the electron liquid and electron solid phases, with the latter being less polarizable" (p. 5)

**Internal evidence.** Appendix D derives the balance value and then says the reentrant state should be less polarizable than its surroundings. The polarization at a given field is lower in the solid everywhere, and so is the response at balance. The differential response is not: toward the D edges it exceeds that of the surrounding liquid (claim E-02).

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** A comparison between phases that is to be tested should state where it holds (P-11).

**Strongest reading.** Less polarizable at valley balance. Appendix D states that condition at Eq. (5) and in its last sentence, so this is a caveat only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (2); Eq. (5); App. D
- **Would settle it:** Say "at valley balance", or plot dP/dh across the pocket.
- **Summary:** True at balance; the differential response exceeds the liquid's toward the D edges.

### E-04: Balance response formula

**Check.** Stationarity in P gives P = h/[2(χ⁻¹ + 2λ2ρQ)], and dρQ/dh = 0 at h = 0, so Eq. (5) holds there for λ2 > 0 and ρQ > 0.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (2), (5)
- **Summary:** Re-derived: Eq. (5) follows from Eq. (2).

### E-05: No abrupt valley switch

**Claim (verbatim).** "We observe no such line at any temperature, whereas the K ↔ K ′ transition line of the surrounding liquid is clearly resolved and ends at the pocket boundary. This suggests that an abrupt valley switch within the solid is unlikely." (p. 6)

**Internal evidence.** Inside the pocket Rxx is at the floor; above melting there is no solid left to show a switch.

**Literature.** Ref. [18] reports a bilayer insulator weakened by imbalance but does not test this [C-003].

**Alternatives.** Both single-valley solids would have the carriers of the partial level immobile and σxy = 2 e²/h. No change of Hall conductance is required between them, so no extended states need appear at the switch; a first-order switch in a pinned solid may show only as hysteresis or a polarization step.

**Standard practice.** Excluding a scenario needs a probe that would respond to it (P-7); hysteresis in D or a capacitance step are not reported.

**Authors' reply considered.** The claim is hedged ("suggests", "unlikely"), and p. 6 later proposes capacitance to separate a gradual change from an abrupt switch. Neither supplies a reason why a switch must conduct, and this is the one place where transport is used to set aside one of the structures raised in the introduction.

**Strongest reading.** Transport shows no conducting channel along D = Dbal inside the pocket. It does not show that there is no valley switch.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; p. 6
- **Would settle it:** D-sweep hysteresis and layer-resolved capacitance through the pocket.
- **Summary:** Two localized phases with equal σxy can switch without any conducting line.

### E-06: Valley-splitting scale

**Claim (verbatim).** "destroying the solid requires a valley splitting of ∼ 1 K > T0 ≈ 0.3 K, estimated from the zero-field interlayer potential [23] and reduced for the n = 1 orbital" (p. 6)

**Internal evidence.** No arithmetic is shown. Ref. [23] gives Ev = gv D with gv = 1.43 K/(mV/nm) [C-004]. At 12 T the D half-width is 4.15/2 = 2.08 mV/nm, so Ev = 3.0 K before the orbital reduction. Ref. [29] finds an n = 1 layer weight of 0.63 at 31 T, larger at lower field [C-006]; a factor 0.6 to 0.9 gives 1.8 to 2.7 K.

**Literature.** As above.

**Alternatives.** If the D axis followed the convention of Fig. 6 (claim A-04), the value would be about 3.4 times larger again.

**Standard practice.** The conversion and factor should be written out (P-21).

**Strongest reading.** The critical splitting is a few kelvin, above T0.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; C-006; paper: Fig. 5
- **Would settle it:** Write the conversion, gv, factor and D used.
- **Summary:** Cited conversion gives about 2 to 3 K; the inequality with T0 still holds.

### E-07: Meaning of T0

**Claim (verbatim).** "The fact that this scale grows with B while T0 barely changes suggests that T0 reflects the melting or depinning of the solid rather than its energy gain over the liquid." (p. 6)

**Internal evidence.** In the paper’s model the critical field is h² = 4|r|/(λ2χ²), so it can grow with B through λ2 or χ at fixed r.

**Literature.** None.

**Alternatives.** Changes of coupling or susceptibility with B explain the trend without reference to melting or depinning.

**Standard practice.** Separating melting from depinning needs non-linear or frequency-dependent transport (P-17).

**Strongest reading.** The D width and T0 have different B dependences.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (3); p. 6
- **Would settle it:** Depinning thresholds and activation energies against B.
- **Summary:** A critical splitting is not an energy gain; it also depends on coupling and susceptibility.

### E-08: Hartree-Fock comparison

**Claim (verbatim).** "The narrowing in ν is consistent with Hartree-Fock calculations for a single-valley n = 1 level in BLG, where fractional liquids become favorable over a growing range of filling as B increases [38]." (p. 6)

**Internal evidence.** No estimate is made of where 8.5 to 14 T falls in the parameter of [38].

**Literature.** Ref. [38] finds solid windows in the N = 1 level only for π/2.4 < θ ≤ π/2 (low field); for smaller θ the liquid is lowest at all fillings considered, and it neglects level mixing [C-010].

**Alternatives.** Not applicable.

**Standard practice.** A consistency statement needs the field range matched.

**Strongest reading.** Qualitatively, [38] favours liquids at higher field.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-010
- **Would settle it:** Map θ to B for this device and compare filling ranges.
- **Summary:** Ref. [38] finds solids only below a field-equivalent threshold, not a steadily growing liquid range.

### E-09: Missing partner

**Claim (verbatim).** "the absence of a reentrant partner at ν > −3/2, in contrast with the pairs symmetric about half filling commonly observed in GaAs, may reflect the particle–hole symmetry breaking caused by strong Landau-level mixing in BLG [13]." (p. 6)

**Internal evidence.** No calculation or measurement addresses the asymmetry.

**Literature.** Ref. [13] reports crystals stabilized by level mixing near orbital crossings [C-002]; no statement about one-sided partners was found in the parts read.

**Alternatives.** Disorder or a stronger competing liquid on one side would also explain it.

**Standard practice.** A speculative cause is acceptable as such (hedged by "may").

**Strongest reading.** The asymmetry is observed; its cause is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002
- **Would settle it:** Calculation with level mixing at this crossing.
- **Summary:** A possibility with no test; [13] shows mixing stabilizes crystals, not this asymmetry.

### E-10: Meaning of the tilt

**Claim (verbatim).** "The small tilt in (ν, D) indicates that electrons added away from ν0 mainly enter one valley, slightly shifting the balance point." (p. 6)

**Internal evidence.** Appendix D says Cν and the tilt come from direct dependences of r on ν and D. A shift of the optimum of 0.2 mV/nm across the pocket does not give the valley of added electrons.

**Literature.** None.

**Alternatives.** Gate-geometry cross-talk, remote hopping or exchange with filled levels (the last two named by the paper for Dbal) can move the optimum with ν.

**Standard practice.** A population claim needs a layer-sensitive probe.

**Strongest reading.** The fitted balance field drifts slightly with filling.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: App. D; Fig. 16
- **Would settle it:** Layer-resolved capacitance against ν.
- **Summary:** No valley population is measured, and the appendix assigns the tilt to the cost term r.

### E-11: Limits of transport

**Check.** Correct, and it applies also to the single-valley case (claim E-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 6
- **Summary:** Transport does not resolve internal structure.

## Group E summary

- Verdicts: 4 Supported, 3 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
