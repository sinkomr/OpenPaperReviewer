# Group C: Angle dependence of D3

### C-01: Loops broaden on tilting

**Check.** In Fig. 3a the field at which the branches rejoin grows with tilt: Bc3 from 7.4 T (0 degrees) to 9.5 T (75 degrees) in Fig. 3d, consistent with the traces.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Closure field rises with angle in Fig. 3a and 3d.

### C-02: Maximum hysteresis near 30 degrees

**Claim (verbatim).** "resulting in a maximum hysteresis area around θ ∼ 300" (p. 3; Fig. 3c; abstract (angular anisotropy))

**Internal evidence.** Fig. 3c gives 381, 697, 854, 981, 1157, 1130, 1016, 558, 200 Ohm.T from 0 to 90 degrees. My integration of the Fig. 3a paths gives relative areas 1, 1.6, 2.4, 2.8, 3.3, 2.2, 1.9, 0.85, 0.74, so the maximum at 30 degrees holds. Between 45 and 75 degrees Fig. 3c is higher than the traces imply by 1.3-1.7 times relative to the 0 degree ratio (P-6).

**Literature.** Ge et al. report strong angle dependence of Chern-insulator transport in thinner devices [C-003]; no source tests this hysteresis maximum.

**Alternatives.** Angle-dependent spin-flop and canting fields in a uniaxial antiferromagnet could also make the loop area vary non-monotonically (not computed here); this affects the interpretation (E-06), not the observation.

**Standard practice.** One device, one cooldown, no repeat or error bar on A (P-2, P-9).

**Strongest reading.** In D3 the Rxx loop area is largest near 30 degrees.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a; Fig. 3c
- **Summary:** The 30 degree maximum is reproduced from the Fig. 3a traces.

### C-03: Suppression at large angle

**Check.** Both Fig. 3c and the Fig. 3a traces show the area falling beyond 45 degrees, to below the 0 degree value at 90 degrees. The hysteresis does not vanish at 90 degrees.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in Fig. 3a and 3c.

### C-04: Angle dependence of the critical fields

**Check.** Fig. 3d (from paths): Bc1 falls 1.95 to 0.71 T, Bc2 rises 2.83 to 7.0 T, Bc3 rises 7.36 to 9.48 T, with error bars about ±0.5-0.7 T. The assignment of closures among many branch crossings relies on a rule that is only briefly stated, and was not re-derived.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The plotted values show the stated trends.

### C-05: Opposite trend of the two intervals

**Claim (verbatim).** "While ∆Bc21 increases monotonically with angle, ∆Bc32 shows the opposite trend" (p. 4; Fig. 3d)

**Internal evidence.** Fig. 3d values of ΔBc32 at 0-75 degrees are 4.53, 4.51, 4.46, 4.58, 4.63, 4.36, 4.36, 2.49 T; ΔBc21 rises 0.88 to 6.29 T. Each Bc carries about ±0.6 T, so each interval about ±0.9 T. ΔBc32 is constant within that up to 60 degrees and drops only at 75 degrees.

**Literature.** No outside source applies.

**Alternatives.** A single drop at 75 degrees could come from the assignment of Bc2 where loops are small.

**Standard practice.** A trend needs more than one point outside the uncertainty (P-2).

**Strongest reading.** ΔBc21 grows with angle; ΔBc32 is constant up to 60 degrees and smaller at 75 degrees.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3d
- **Would settle it:** Finer angle steps between 60 and 85 degrees with repeats.
- **Summary:** ΔBc32 is flat up to 60 degrees; only one point is lower.

### C-06: Intervals exclude coherent rotation and metamagnetism

**Claim (verbatim).** "Such contrasting angle dependence of ∆Bc21 and ∆Bc32 cannot be explained by simple coherent spin rotation or a bulk metamagnetic transition" (p. 4)

**Internal evidence.** The argument is that both would vary monotonically with the field projection on the easy axis. But Bc1, Bc2, Bc3 and ΔBc21 are each monotonic in angle, and ΔBc32 is flat then falls (C-05). The premise is also not derived.

**Literature.** Bulk MnBi2Te4 has a spin flop near 3.5 T [C-010], and surface spin flops near 1.85 and 3.1 T [C-009], close to Bc1 = 1.95 T and Bc2 = 2.83 T at 0 degrees. The surface transitions in that study, on bulk crystals, showed no up-down hysteresis [C-009], so the resemblance is of field values only. In a linear-chain model the first-order spin flop of a thin stack carries no or only a small loop for MnBi2Te4 [C-008].

**Alternatives.** Surface and bulk spin-flop followed by saturation gives several field scales, which need not share one angle dependence. The reply from Fig. 3d, that Bc1 falls while Bc2 and Bc3 rise and so no single projection of the field explains them, shows that not all three scale alike; it does not show that different metamagnetic transitions must.

**Standard practice.** A quantitative model of the angle dependence of each transition would be needed (P-4, P-11).

**Strongest reading.** The data show several field scales; they do not discriminate between the mechanisms.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-05
- **Basis:** paper: Fig. 3d; C-008; C-009; C-010
- **Would settle it:** A linear-chain (macrospin per layer) calculation of Bc(θ) for the measured layer number, compared with Fig. 3d.
- **Summary:** The plotted intervals do not show the non-monotonicity the argument needs.

### C-07: Metamagnetic transitions would be thickness independent

**Claim (verbatim).** "Such transitions typically occur at characteristic fields that depend only weakly on thickness and would be expected to produce a more uniform hysteretic response." (p. 4)

**Internal evidence.** Asserted without data or reference.

**Literature.** In flakes of 1-9 septuple layers the spin-flop and coercive fields depend on layer number and, strongly, on parity (about 4 T odd, 2.5 T even); within one parity the spin-flop change is modest [C-008]. The flakes here are thicker (roughly 9-15 layers).

**Alternatives.** Layer parity and odd-even uncompensated moments can change metamagnetic loops from flake to flake [C-008].

**Standard practice.** The number of septuple layers would have to be known (P-10).

**Strongest reading.** Bulk spin-flop fields of thick crystals vary little with thickness; this does not carry over to 10-20 layers without a calculation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-008
- **Would settle it:** Measured or computed thickness dependence of the spin-flop field for N = 9-15 layers.
- **Summary:** Few-layer metamagnetic behaviour does depend on layer number.

## Group C summary

- Verdicts: 4 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05 (C-06, E-03)
- Registry changes made in this phase: none
