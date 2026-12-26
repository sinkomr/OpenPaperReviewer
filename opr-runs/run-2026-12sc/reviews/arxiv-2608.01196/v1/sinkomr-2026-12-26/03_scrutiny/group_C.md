# Group C: transition temperatures and scaling

### C-01: Ttrans⊥ tracks the thermodynamic transition

**Check.** Fig. 3d shows Ttrans⊥ and Tc2 within about 0.2 K of each other over most of the range, which supports using Ttrans⊥ as a measure of where superconducting fluctuations set in; a half-resistance point is an operational marker, not a thermodynamic one. Nothing is built on the difference.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The two temperatures agree closely in Fig. 3d.

### C-02: Ullah-Dorsey collapse

**Claim (verbatim).** See registry.

**Internal evidence.** In Fig. 3c the points collapse for scaled temperature below about 0.1, where each field's Tc2 was chosen to make them do so. Toward 1 the upper branch spreads over more than a decade (about 5×10⁻⁴ to 3×10⁻² at x ≈ 1). The paper attributes deviation to anisotropy and notes convergence near Tc2. The legend marks a 0.00 T trace, which cannot be placed on axes containing (BT)^1/2.

**Literature.** Saito et al. [C-007], which the paper cites for the method, state that the scaling does not hold below Tc0/2 and use a different criterion there. Here Tc2 is assigned down to about 0.8 K, about a quarter of Tc.

**Alternatives.** Adjusting one free temperature per field forces agreement near x = 0.

**Standard practice.** Show collapse over a stated range with a fixed RN and a stated criterion (P-5, P-13).

**Strongest reading.** Curves can be brought together close to their assigned Tc2; they do not collapse over the plotted range.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c; C-007
- **Would settle it:** The plot restricted to the validity range, with Tc2 uncertainties.
- **Summary:** Collapse holds only near the adjusted point.

### C-03: Tc2 uniquely determined

**Claim (verbatim).** See registry.

**Internal evidence.** The paper says Tc2 was found "by manually adjusting" values for the best collapse. No metric or uncertainty is given.

**Literature.** As C-02.

**Alternatives.** A range of Tc2 values may give collapses that look equally good.

**Standard practice.** A quantitative collapse metric and intervals (P-2).

**Strongest reading.** Tc2 is a usable estimate, close to Ttrans⊥.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III B
- **Would settle it:** An automated fit with a goodness measure and intervals.
- **Summary:** Manual adjustment without a criterion does not show uniqueness.

### C-04: Bc2 saturates at low temperature

**Claim (verbatim).** See registry.

**Internal evidence.** The Tc2 points in Figs. 3d and 5 rise roughly linearly to the last one near 0.83 K and 0.28 T. The flattening is drawn by a dashed line that the caption calls an eye guide. The resistance data at 0.4 K reach RN only near 0.36-0.40 T for B1.

**Literature.** Saturation is expected in general; [C-007] notes the scaling used here does not hold in this low-temperature range.

**Alternatives.** Continued rise below 0.8 K.

**Standard practice.** Data below the claimed flattening.

**Strongest reading.** Tc2(B) is roughly linear down to about 0.8 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 3d, 5; C-007
- **Would settle it:** Bc2 measured by field sweeps between 0.4 and 0.8 K with a fixed criterion.
- **Summary:** No measured Tc2 point shows the saturation.

## Group C summary

- Verdicts: 1 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
