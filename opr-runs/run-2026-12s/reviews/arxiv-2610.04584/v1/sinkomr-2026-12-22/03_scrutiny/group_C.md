# Group C: Simulation and optimization

The reviewer recomputed the fields with Magpylib 6.3.0 [C-009] from the stated geometry: two W × L × T cuboids, uniform µ0M = µ0 × 1.4 MA/m = 1.759 T along −y, sampling 40 nm below the magnets, 1 nm steps in x. "Calculation" below means this.

### C-01: gradients concentrate at the corners

**Check.** Fig. 2(c) shows the ≥0.45 mT/nm region next to the gap-facing corner edge; the calculation gives a peak of 1.06 mT/nm and a region from x ≈ −111 to +111 nm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced by independent calculation.

### C-02: y gradient of By negligible

**Check.** The supplementary information was not supplied. By symmetry ∂By/∂y vanishes on the gap midline, and the calculation gives, at x = 0, By changes of about 0.07 mT at y = ±13 nm and 0.4 mT at 39 nm. Towards the edges of the range (|x| up to 111 nm) they reach about 0.4 mT and 3 mT, small beside the x-change of 5.9 mT per 13 nm at the design floor. Bx and Bz reach ±10 mT at ±13 nm; as transverse components added to a larger longitudinal field they matter little for frequency.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Confirmed by symmetry and recalculation, without the missing supplement.

### C-03: monotonic growth with L, W and T

**Claim (verbatim).** "the effective magnetic field gradient range increases monotonically with L, W , and T , albeit with diminishing growth rates" (p.7)

**Internal evidence.** Fig. 3(a) levels off and falls slightly (0.426 to 0.424 µm) at large L; (b) and (c) rise. In the calculation the range is flat in W above 0.8 µm and in L above about 1.2 µm (changes of 1 nm), and rises with T.

**Literature.** Standard magnetostatics.

**Alternatives.** The small downturn in L may be grid resolution.

**Standard practice.** State the grid and resolution (P-10).

**Strongest reading.** The range rises and then saturates with L and W, and keeps rising with T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a–c
- **Would settle it:** The simulation code and grid.
- **Summary:** L and W saturate rather than grow monotonically; the trend in T holds.

### C-04: ranges plotted in Fig. 3

**Claim (verbatim).** "The dependence of this lateral range on the micromagnet length (L), width (W ), thickness (T ), and gap (G) is examined for panels (a), (b), (c), and (d), respectively." (Fig. 3 caption)

**Internal evidence.** At the default geometry all four panels read about 0.42 to 0.44 µm (±0.005). The text gives approximately 222 nm for the same geometry, the conclusion 231 nm, and the Fig. 2(c) contour spans about 0.23 µm. The ratio is 1.9. The calculation gives 225 nm. The gap optimum in (d) is at 0.32 µm against 0.2 µm in the text. The reviewer varied sampling depth (40 to 200 nm) and threshold (0.08 to 0.455 mT/nm) and found no pair that reproduces the panels (best root-mean-square misfit about 50 nm over eight points).

**Literature.** Not applicable.

**Alternatives.** A different plane, threshold or range definition from the one stated; none is documented.

**Standard practice.** The plotted metric at the default point equals the quoted value (P-8).

**Strongest reading.** The panels show qualitative trends of some range metric, not the one defined in the caption at the stated parameters.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2c, Fig. 3, p.7–8, p.10
- **Would settle it:** The script that produced Fig. 3, with its plane, threshold and range definition.
- **Summary:** Fig. 3 shows about 430 nm at the default geometry, nearly twice the 222 nm in the text, Fig. 2c and a recalculation.

### C-05: gap optimum at 0.2 µm

**Claim (verbatim).** "the dependence on G is non-monotonic: the range first increases and then decreases, reaching a maximum at G = 0.2 µm" (p.7)

**Internal evidence.** Fig. 3(d) peaks at about 0.32 µm, not 0.2 µm. The calculation peaks near 0.2 µm (246 nm, against 225 nm at 0.3 µm), so the text agrees with the stated model and the figure does not.

**Literature.** [31] is cited here; it shows that the best gap for field strength depends on depth and reports no 0.2 µm optimum for this metric [C-005].

**Alternatives.** As C-04.

**Standard practice.** Figure and text agree (P-8).

**Strongest reading.** Non-monotonic with a maximum near 0.2 µm under the stated model (reviewer's calculation), not as shown in Fig. 3(d).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3d, p.7; C-005
- **Would settle it:** A corrected Fig. 3(d).
- **Summary:** A recalculation gives the 0.2 µm optimum, but the paper's own Fig. 3d peaks near 0.32 µm.

### C-06: 222 nm effective range

**Claim (verbatim).** "These parameters yield an effective gradient range of approximately 222 nm along the x-axis" (p.7–8)

**Internal evidence.** Fig. 2(c) shows a contour about 0.23 µm wide. The calculation gives 225 nm, within grid and input rounding of 222 nm. Fig. 3 disagrees (C-04). The chosen G = 0.3 µm is not the metric's optimum; the paper attributes this to yield.

**Literature.** Uniform magnetization overstates fields for polycrystalline Co; [31] finds a 23 % lower effective Ms in unprotected Co [C-005], which the paper's measurement section acknowledges qualitatively.

**Alternatives.** Not an observation.

**Standard practice.** Sensitivity to Ms, depth and magnetization state would be given (P-11).

**Strongest reading.** As written, for an ideal saturated magnet at 40 nm depth.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c, p.7
- **Summary:** Reproduced independently for the idealized, uniformly magnetized model.

### C-07: 231 nm in the conclusion

**Claim (verbatim).** "simulations demonstrate that a lateral range of 231 nm is attained on the qubit plane, within which the magnetic field gradient reaches a minimum of 0.45 mT/nm" (p.10)

**Internal evidence.** The body gives 222 nm for the same design; the calculation gives 225 nm; Fig. 3 gives about 430 nm. Nothing in the paper produces 231 nm.

**Literature.** Not applicable.

**Alternatives.** An earlier geometry or grid.

**Standard practice.** One value per quantity (P-8).

**Strongest reading.** About 0.22 to 0.23 µm.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.7–8, p.10
- **Would settle it:** The authors stating which value is intended.
- **Summary:** The conclusion's 231 nm conflicts with 222 nm in the body.

### C-08: thicker magnets add qubits

**Check.** Fig. 3(c) rises with T, and the calculation gives 225, 324 and 359 nm at T = 0.1, 0.2 and 0.28 µm, within the ideal model. Fabrication and domain effects of thicker films are not considered.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The trend is reproduced for the ideal model.

### C-09: "micromagnetic" simulations

**Claim (verbatim).** "Through micromagnetic simulations to optimize micromagnet geometry" (abstract)

**Internal evidence.** p.6 describes magnetostatic calculations with Magpylib on uniformly magnetized cuboids. No magnetization is solved for, and no value of B0 is given.

**Literature.** Magpylib computes fields from analytical source models [C-009]. [31] shows that such uniform-magnetization calculations can miss the stray field appreciably and recommends micromagnetics [C-005].

**Alternatives.** Not applicable.

**Standard practice.** Micromagnetic relaxation at the operating field, or a stated check of the uniform approximation (P-11).

**Strongest reading.** Magnetostatic simulations of ideal saturated magnets.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.6, p.9; C-005; C-009
- **Would settle it:** A micromagnetic run at the intended B0.
- **Summary:** The calculations are analytic uniform-magnetization magnetostatics, not micromagnetics.

## Group C summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-06
- Registry changes made in this phase: none
