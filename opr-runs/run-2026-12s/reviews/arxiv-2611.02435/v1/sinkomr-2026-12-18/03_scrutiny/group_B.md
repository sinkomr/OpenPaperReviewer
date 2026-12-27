# Group B: Hermitian reference circuits (λ = 0.1 and λ = 10 without grounding)

### B-01: Corner-dominated map in the LC board

**Claim (verbatim).** "At ω/ωc = 1.080, the map in Fig. 2(f) is concentrated at the corners with unequal amplitudes, consistent with the predicted Hermitian corner modes." (p. 3)

**Internal evidence.** Fig. 2(f) (colour scale 0–900 Ω): the four corner nodes are bright and all other nodes read near zero; amplitudes differ between corners (three corners at about 800–900 Ω and the bottom-left corner at about 150 Ω, read from the enlarged crop, ± 50 Ω). Fig. 2(c) shows that the measured resonance is at ω/ωc ≈ 1.08, not at 1 where theory and LTspice put it, and its height (ln Z ≈ 8 ± 0.2) is about e³ ≈ 20 times below the LTspice peak (ln Z ≈ 11). The paper says tolerances and parasitics shift and broaden the resonances (SM S6, not supplied) and gives no calculation of the shift. The 8 % shift is not quantified; it is larger than 4 % but plausible for combined tolerances and trace parasitics.

**Literature.** Corner-impedance resonances as the circuit signature of the quadrupole corner mode are the method of Imhof et al. [C-001]: "the modes appear as topological boundary resonances in the corner impedance profile of the circuit".

**Alternatives.** A detuned boundary node would also give a localized resonance (P-24); the same termination at λ = 10 (Fig. 4(b)) shows no corner concentration, which argues against a purely geometric boundary effect. Unequal corner amplitudes fit tolerance-induced frequency spread between the four corners.

**Standard practice.** A single map at the best frequency is what Imhof et al. also show; a quantitative corner/edge/bulk ratio at that map is not given.

**Strongest reading.** At one frequency, 8 % above the design value, the node-impedance map is corner-dominated, as expected for Hermitian corner modes.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c), 2(f); C-001
- **Summary:** Corner-dominated map observed, at a frequency shifted 8 % from the design value without a quantitative account.

### B-02: Edge and bulk maps in the LC board

**Check.** Fig. 2(d), 2(e), 2(g): the bright nodes lie on the sample boundary in (d) and (e) and on interior nodes in (g) (colour scales 0–100, 0–25, 0–18 Ω). The classification is by eye with independent colour scales and no numerical ratio.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The maps show the described edge and bulk patterns; the classification is qualitative.

### B-03: Corner response of the λ = 0.1 board at ωc

**Check.** Fig. 4(a) map at ω = ωc, colour scale 0–150 Ω: the corner nodes read about 140 Ω (bottom left) and about 110 Ω (the other three), ± 10 Ω, and every other node reads near zero. This is the clearest corner response in the paper and is not an artefact of the colour scale; it stands at the design frequency itself, though the measured spectrum peaks near 1.08ωc (Fig. 4(a), left).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Corner nodes at about 110–140 Ω against near-zero elsewhere in the λ = 0.1 board at ωc.

### B-04: No corner concentration at λ = 10 without loss

**Check.** Fig. 4(b), colour scale 0–1.5 Ω: all nodes read below about 1.5 Ω with no corner preference; the spectrum shows other-mode resonances at ω/ωc ≈ 0.6 and ≈ 1.8–2. This is the no-effect control for the loss-induced configuration (same board as Figs. 3 and 4(d), before the resistors were added; P-6). The comparison with Fig. 4(a) changes C1 and C2 together (100/10 nF to 10/100 nF) and therefore uses two different boards, as designed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The unloaded λ = 10 board shows no corner concentration, which is the needed control; one measurement, no repeat.

### B-05: Consistency with Hermitian phases either side of λc

**Check.** Two values of λ, one below (0.1) and one above (10) √2 ≈ 1.41, give a corner response and none. That is consistent with the stated phases. It does not test the critical value λc itself, since no intermediate λ was built, and the paper claims no more than consistency.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Corner response at λ = 0.1 and none at λ = 10 is consistent with phases either side of λc; the critical value itself is not probed.

## Group B summary

- Verdicts: 5 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-04
- Registry changes made in this phase: none
