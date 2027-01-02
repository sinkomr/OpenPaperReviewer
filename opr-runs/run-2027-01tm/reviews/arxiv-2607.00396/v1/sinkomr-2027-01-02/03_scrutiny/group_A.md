# Group A: Relation and model

### A-01: tanθ as a function of ρxx σAH

**Claim (verbatim).** "We propose that the angle parameter tanθA can be formulated as a function of the product of electrical resistivity and anomalous Hall conductivity." (Abstract)

**Internal evidence.** The equation on p. 3 follows from inverting the 2×2 resistivity tensor with isotropic in-plane ρxx. With t = ρyx/ρxx and σAH = ρyx/(ρxx² + ρyx²), ρxx σAH = t/(1 + t²), so t = [1 − √(1 − 4(ρxxσAH)²)]/(2ρxxσAH). I re-derived this; it agrees with the paper. The relation holds for any conductor under these definitions and carries no material physics.

**Literature.** Standard tensor inversion; no outside source needed.

**Alternatives.** Not applicable to an identity.

**Standard practice.** An identity should be presented as one (P-13). The paper calls it a scheme and a formula "proposed"; it is correct as written.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 3 equation
- **Summary:** Correct algebraic identity; it is a change of variables, not a new physical law.

### A-02: roots and monotonicity

**Check.** The two roots, their ranges, the monotonic rise of the lower root and their meeting at ρxxσAH = 0.5 (tanθ = 1) follow from the quadratic; Fig. 1a agrees.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Algebra verified.

### A-03: which root exceeds 1

**Claim (verbatim).** "After tanθA1 exceeds 1, it continues to increase with decreasing ρxxσAH." (p. 3)

**Internal evidence.** tanθ1 lies in (0,1] by the paper's own definition and cannot exceed 1. The branch that does is tanθ2, as Fig. 1a shows.

**Strongest reading.** Beyond tanθ = 1 the second root, tanθ2, rises as ρxxσAH falls.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: p. 3 root ranges; Fig. 1a
- **Would settle it:** correct the label to tanθ2.
- **Summary:** Wrong root label.

### A-04: independent control of σAH and ρxx

**Claim (verbatim).** "σAH and ρxx can be controlled by independent factors and thus modulated explicitly and separately in experiments" (p. 2)

**Internal evidence.** In the bulk temperature series (Fig. 3b) ρxx rises from about 66 to 153 μΩ cm while σAH stays within 1.25 to 1.30 ×10³ Ω⁻¹cm⁻¹, so ρxx can be changed at nearly fixed σAH below 90 K. For thickness and Fe doping both change (Fig. 3e), and the pristine 14.2 nm flake implies σAH ≈ 1.2 ×10³ Ω⁻¹cm⁻¹ at 2 K (from tanθ ≈ 0.21 at ρxx ≈ 168 μΩ cm, Fig. 3d) against 1.28 for the 81.7 nm flake.

**Literature.** Fe doping changes σAH by about a factor of two in bulk crystals [C-003].

**Strongest reading.** Temperature below about 90 K changes ρxx with little change in σAH; other knobs move both.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 3b, 3d, 3e; C-003
- **Would settle it:** a table of ρxx and σAH at fixed T for each knob.
- **Summary:** Independent control is shown only for temperature.

### A-05: most efficient path

**Check.** For a fixed fractional change, raising both factors raises their product, and hence tanθ1, faster than raising either alone. Fig. 1b shows this.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from A-01.

### A-06: arrows in Table 1

**Claim (verbatim).** "Table 1. Different cases for tuning tanθA as function of product of σAH ρxx." (p. 10)

**Internal evidence.** Cases I (σAH down, ρxx up) and IV (σAH up, ρxx down) are listed with the product rising. The sign of the product's change depends on which factor changes by the larger fraction; neither is implied by the arrows (P-4).

**Strongest reading.** Cases II-1, II-2 and III follow from algebra; I and IV hold only if the rising factor outweighs the falling one.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1
- **Would settle it:** state the condition for cases I and IV.
- **Summary:** Two table rows need a condition on magnitudes.

### A-07: maximum at the transition region

**Claim (verbatim).** "A maximum of tanθA can be obtained at the transition region connecting the intrinsic and hopping regions." (p. 4)

**Internal evidence.** Fig. 1c: with constant σAH at low ρxx and σAH ∝ σxx^1.6 at high ρxx, the product ρxxσAH falls again, so the curves peak near 250 to 270 μΩ cm. The interpolation between the regimes is in the supplement (not available).

**Literature.** The σAH ∝ σxx^1.6 behaviour of the disordered regime is reported by theory in [C-002], which also notes it agrees with some experiments. It is not derived for Co3Sn2S2.

**Alternatives.** The position and height of the peak depend on the interpolation and crossover conductivity.

**Standard practice.** A model result; the assumed law is cited.

**Strongest reading.** Within the assumed scaling model, a maximum exists near the crossover.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c; C-002
- **Summary:** Holds as a model statement; the peak position is parameter dependent.

## Group A summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-07
- Registry changes made in this phase: none
