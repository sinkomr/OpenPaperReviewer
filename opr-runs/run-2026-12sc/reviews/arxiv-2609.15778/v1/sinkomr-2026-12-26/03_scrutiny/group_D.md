# Group D: re-entrance and resonances

### D-01: type-II flux flow

**Claim (verbatim).** "The observed behaviour is indicative of type-II superconductivity" (p. 2)

**Internal evidence.** Peaks in dV/dI above zero-resistance at zero applied field (Figs. 1c, 3a). The paper reads them as flux flow of unpinned vortices.

**Literature.** dV/dI peaks also arise from switching, from phase-slip centres driven by currents above the critical current in one-dimensional wires [C-007], and from the inverse proximity effect of normal leads [C-012], which the paper mentions.

**Alternatives.** Phase-slip centres are not considered. That vortices form in a wire this narrow is not shown (D-03).

**Standard practice.** Test against phase-slip and lead effects (P-17, P-18).

**Strongest reading.** The transition out of the zero-resistance state proceeds in stages. This does not identify the type of superconductor.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a, Supp. C; C-007; C-006
- **Would settle it:** temperature and length dependence of the peaks against phase-slip-centre predictions.
- **Summary:** Staged dissipation at zero field does not identify vortex flux flow; phase slips are untested.

### D-02: not multiple Andreev reflection

**Check.** The integrated peak voltages (about 6, 29, 52, 79, 105 µV) are evenly spaced (Fig. 12c), unlike a 2Δ/n series. The integration in Eq. 7 omits the first peak, as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Even voltage spacing is inconsistent with a 1/n series.

### D-03: resonances are vortex channels

**Claim (verbatim).** "we rather attribute the resonances to vortex dynamics within the superconducting channel." (p. 4)

**Internal evidence.** The paper's own inputs are w = 120 nm and ξD ≈ 160 nm (Supp. C): the wire is narrower than one coherence length, and the data in Fig. 3a are at B = 0.

**Literature.** Current-driven dissipation by vortices crossing a strip is set out for widths much larger than ξ [C-018]. The paper's citation [59] simulates strips of width 6ξ–20ξ under applied field [C-006]; it does show voltage steps, but not in this regime.

**Sensitivity.** The paper's ξD ≈ 160 nm (w/ξ ≈ 0.75) is a rough Drude estimate. The measured Hc2 ≈ 0.12 T gives ξ ≈ 52 nm (ξ = sqrt(Φ0/2πHc2)) or about 80 nm (narrow-strip formula, Hc2 = sqrt(3)·Φ0/(πwξ)), so w/ξ could be 1.5–2.3. None of these is "much larger than ξ". The field-entry threshold of [59] does not settle the point, because the peaks are driven by current at zero field.

**Alternatives.** Phase-slip centres, the standard source of current-driven steps in narrow wires [C-007]; inhomogeneous segments, which the paper rejects only because of the regular spacing.

**Standard practice.** Geometry check and length or temperature dependence (P-17, P-18).

**Strongest reading.** Something in the wire produces a regular sequence of current-driven dissipative states.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Supp. C, Fig. 3a, Fig. 3c; C-006; C-018
- **Would settle it:** evidence for a superconducting layer wider than the vortex-entry width, or a phase-slip analysis of the steps.
- **Summary:** Vortex channels are not shown in a wire about one to two coherence lengths wide; phase slips are not tested.

### D-04: plateaus rise linearly toward the normal state

**Claim (verbatim).** "The resistance values corresponding to the plateaus between adjacent resonances are plotted in Figure 3b, showing a linear dependence (except plateau 4), consistent with the sequential opening of vortex channels." (p. 5)

**Internal evidence.** The points are the local minima of dV/dI, not flat plateaus: about 0.65, 1.65, 2.7, 2.95 and 4.6 kΩ. The normal-state value in Fig. 3a is about 2.85 kΩ (3.0 kΩ in Supp. C). "Plateau" 5 is about 1.6 times the normal value, so it is not a step on the way to the normal state by adding channels.

**Literature.** Not applicable.

**Alternatives.** Peak tails overlapping, which would set the minima by peak width (Fig. 14 shows strong excitation dependence).

**Standard practice.** Fit V(I) slopes and excess currents (P-14).

**Strongest reading.** The first three minima rise roughly linearly with index.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-03
- **Basis:** paper: Fig. 3a,b
- **Would settle it:** differential resistance of each branch compared with the normal value.
- **Summary:** One "plateau" exceeds the normal resistance, against a channel-by-channel approach to the normal state.

## Group D summary

- Verdicts: 1 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
