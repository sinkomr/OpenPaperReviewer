# Phase 3: Group C: Magnetic structure

### C-01: Spontaneous moment along a, two domains

**Claim (verbatim).** "Sharp jumps in the angular dependence of the torque when the field projection along the a-axis changes sign are interpreted as field-induced switching between the two degenerate magnetic domains with oppositely aligned ferromagnetic moments." (Abstract)

**Internal evidence.** The pinned-moment derivation (p. 6) predicts a torque step of 2μ0mH where H·a changes sign and none where H·a stays zero. This is what the ac*, ab and bc* data show. I re-derived the expression; it is correct.

**Literature.** A weak ferromagnetic component below 4.6 K is reported for powder [C-004].

**Alternatives.** Rotator backlash and cantilever artefacts are excluded by the T_N control. Surface or impurity moments would not pin to a crystallographic axis on two planes. The alternative of a ferrimagnet is discussed (C-05). The claim is about domains with opposite net moment, which holds whatever microscopic term produces the moment (see D-02).

**Standard practice.** Torque locates the direction but not the size of the moment here, since units are arbitrary; a magnetization measurement would give m (P-7).

**Strongest reading.** As written: two time-reversed states with net moment along ±a, to within a few degrees.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2–5, eqs. (2)ff.
- **Summary:** A pinned moment along ±a gives the observed sign, angle and linear field scaling of the jumps.

### C-02: Canted AFM, moments near c*

**Claim (verbatim).** "we infer a zero-field canted antiferromagnetic structure, with the magnetic moments almost normal to the honeycomb layers, but weakly canted such as to give rise to a spontaneous ferromagnetic moment along the in-plane monoclinic a-axis" (Abstract)

**Internal evidence.** The net moment along a comes from C-01. The growth of A2 below T_N (Fig. 1b) means χa − χc* increases on ordering, as expected if χ along c* falls because the staggered moments lie near c*.

**Literature.** µSR finds a Néel order with a static moment collinear along c [C-002]; powder neutron modelling favours easy-axis anisotropy [C-001]. Neither detects canting.

**Alternatives.** Torque does not determine the propagation vector or the interlayer stacking: the paper assumes q = 0 (Sec. V) and rejects the (Az, A′z) stacking by a Landau argument. These are stated assumptions.

**Standard practice.** A structure determination normally uses neutron or resonant x-ray diffraction (P-7); no such data exist here, and a powder neutron study saw no magnetic Bragg peaks [C-001].

**Strongest reading.** A canted structure consistent with torque and prior probes; the abstract's "we infer" matches this. Medium confidence because the AFM part rests partly on outside work.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1, 6; C-002
- **Summary:** Torque plus earlier µSR and neutron work make moments near c* with a small a component a sound inference; the stacking pattern is assumed.

### C-03: Single irrep

**Check.** For sites on the 2-fold axis, (Fx, Fz) on each Pr sublattice are odd under 2y and even under inversion, giving mΓ2+ and magnetic space group C2′/c′ as in Table I.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table I
- **Summary:** The parity of the four basis vectors under 2y and inversion places them in one irrep.

### C-04: Calorimetry implies continuity

**Claim (verbatim).** "Previously reported calorimetry data [17] found that entropy was continuous through the magnetic transition upon cooling through TN ." (Sec. V, p. 7)

**Internal evidence.** Citation only.

**Literature.** Ref. [17], read as a preprint, reports relaxation-method heat capacity and an entropy change of about 0.76 R ln 2 between 0.1 and 40 K; the main text makes no statement that entropy is continuous at T_N [C-001]. Its supplement was not read.

**Alternatives.** An entropy curve obtained by integrating C/T is continuous by construction, and relaxation calorimetry can miss latent heat.

**Standard practice.** A second-order transition is usually shown by the absence of thermal hysteresis and latent heat (P-5).

**Strongest reading.** Nothing reported points to a first-order transition, so assuming a single irrep is a reasonable working choice.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** Thermal-hysteresis test of the heat-capacity peak or of the torque upturn on warming and cooling.
- **Summary:** The cited work shows a heat-capacity peak and integrated entropy, which cannot by themselves exclude a first-order step.

### C-05: Ferrimagnet discounted

**Claim (verbatim).** "the calculated angular dependence of the torque for field in the ac∗ plane (not shown) cannot reproduce the additional, large sinusoidal component beyond the jump" (Sec. V, p. 8)

**Internal evidence.** The calculation is described as "not shown". A simple argument supports the direction of the result: a collinear ferrimagnet along a would have χ along a smaller than along c* well below T_N, opposite to the observed sinusoid; at 4.5 K, close to T_N, this argument is weak.

**Literature.** None.

**Alternatives.** Unequal g factors or off-diagonal g terms were not part of this test.

**Standard practice.** Show the rejected fit beside the accepted one (P-5).

**Strongest reading.** The ferrimagnet is implausible, but the comparison cannot be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. V
- **Would settle it:** Plot the ferrimagnet calculation with its parameters.
- **Summary:** The ferrimagnet calculation is not shown.

## Group C summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
