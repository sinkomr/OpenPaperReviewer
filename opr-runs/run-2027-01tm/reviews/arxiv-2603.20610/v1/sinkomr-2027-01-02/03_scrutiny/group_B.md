# Phase 3: Group B, Hexagonal-phase magnetic order

### B-01: Ordering at 485 K

**Claim (verbatim).** "Mn3Ga undergoes a chiral antiferromagnetic transition below 485 K" (Abstract)

**Check.** Fig. 2b (lattice anomaly), Fig. 2c (M/H and 101 intensity) and Suppl. Fig. 2 agree. The vector chirality (inverse triangular) is supported by the intensity-ratio comparison of Suppl. Fig. 2; prior reports of order near 460–470 K are consistent [C-011].

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Susceptibility, lattice anomaly and 101 intensity all change near 485 K.

### B-02: Spin-lattice coupling

**Check.** Fig. 2b shows a change of slope of a_H at T_N1 of order 5e-4, well above the plotted error bars; c_H changes little. "Strong" is not quantified.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A clear slope change in the in-plane lattice parameter coincides with the ordering.

### B-03: Cm′cm′ assignment

**Claim (verbatim).** "Upon cooling into the intermediate temperature range, TN2 < T < TN1 , the symmetry analysis and refinements confirm the Cm′ cm′ (BNS 63.464) magnetic structure with magnetic propagation vector k = 0." (Sec. 2.1, p. 5)

**Internal evidence.** Refinement Rw = 0.0791 (Fig. 2e); the only alternative shown is P6₃′/m′mc′ (Suppl. Fig. 2). Calculation by this review (powder sum of |F_perp|² over all reflections of equal |Q|, Mn at x = 0.836): for the inverse-triangular structure the intensities are identical for a global in-plane spin rotation of 0, 30, 60 and 90 degrees (for example 11.63, 111.63, 47.93 arbitrary units at Q = 1.34, 1.97, 2.32 Å⁻¹ at every angle). The other vector chirality does depend on the angle and differs, which is why P6₃′/m′mc′ can be rejected.

**Literature.** No outside source is needed for the symmetry argument; it is this review's derivation.

**Alternatives.** Cmc′m′ (BNS 63.463) and any intermediate angle give the same powder pattern. Nothing in the paper excludes them.

**Standard practice.** State that the angle is undetermined by powder data and fix it by single-crystal polarised neutrons, torque or magnetisation anisotropy, or by an anisotropy-energy calculation (P-8).

**Strongest reading.** A k = 0 inverse-triangular 120° order with 2.06(25) µB per Mn.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 2.1, Suppl. Fig. 2
- **Would settle it:** DFT+SOC energies for Cmc′m′ against Cm′cm′, or a single-crystal polarised measurement.
- **Summary:** Powder data fix the inverse-triangular order and moment size, but not the in-plane spin angle that distinguishes Cm′cm′ from Cmc′m′ and sets the Hall-vector direction.

### B-04: Better than the previous model

**Claim (verbatim).** "Refinements using Cm′ cm′ (BNS 63.464) magnetic model provide improved agreement with our neutron diffraction data compared to the previously reported P 63′ /m′ mc′ (BNS 194.269) magnetic model based on the early neutron powder diffraction study [23]." (Sec. 2.1, p. 5)

**Check.** Suppl. Fig. 2a,c shows a larger residual at the 100 reflection for P6₃′/m′mc′; the two models differ in vector chirality, which powder data can separate. No R factor is quoted for the rejected model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The 100/110 intensity misfit of the other model is visible in the supplement.

### B-05: Direction of the weak moment

**Claim (verbatim).** "the magnetic order in the TN2 < T < TN1 range is described as a nearly 120◦ triangular AFM structure (Cm′ cm′ ) with a slight canting that produces a weak net moment along the aH axis." (Sec. 2.1, p. 6)

**Internal evidence.** Applying the operations to the moments of Table 1 (calculation by this review): Mx with time reversal and the c-glide My leave the structure invariant; the swapped pair does not. With those operations a net moment is allowed only along y, perpendicular to a_H. Sec. 2.3 says "with the net magnetic moment along the y direction", and Fig. 5b has only σzx (Hall vector along y); Sec. 2.4 instead says σyz.

**Literature.** Not needed.

**Alternatives.** A different axis convention would reconcile the text, but Fig. 1 fixes x ∥ a_H.

**Standard practice.** One direction throughout (P-6).

**Strongest reading.** The weak moment, if present, lies along y for the structure as tabulated.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1, Sec. 2.3, Fig. 5b
- **Would settle it:** Correct the axis in Sec. 2.1 and the tensor label in Sec. 2.4.
- **Summary:** The symmetry of the Table 1 structure allows a net moment only perpendicular to a_H, which also matches the paper's own σzx and its later statement of a moment along y.

### B-06: DFT support for Cm′cm′

**Claim (verbatim).** "This energy difference further validates Cm′ cm′ magnetic structure." (Sec. 2.1, p. 6)

**Internal evidence.** Only P6₃′/m′mc′ is computed against Cm′cm′.

**Literature.** Not needed.

**Alternatives.** Cmc′m′ differs from Cm′cm′ only by spin-orbit anisotropy, which is not computed.

**Standard practice.** Compare the degenerate-irrep partners.

**Strongest reading.** DFT favours the inverse-triangular over the other chirality.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.1
- **Would settle it:** Report the Cmc′m′ energy and the convergence of both.
- **Summary:** The 6 meV difference compares only the opposite-chirality structure; the in-plane angle, which the data leave open, is not compared.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03
- Registry changes made in this phase: none
