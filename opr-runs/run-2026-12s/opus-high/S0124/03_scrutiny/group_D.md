# Group D: Coercivity, ZFC switching and layer-resolved reversal

Passages re-read: Sec. 3.2 (p. 4), Sec. 3.2.2 (pp. 7–9), Figs. 6, 8, 9, 10, Table 1. Fig. 6a was rendered at 800 dpi and the 4 and 6 nm branches read by pixel position (±0.03 kOe, ±20 emu cm⁻³); see `05_methods.md`, topic M-4.

### D-01: 5 nm Ir decouples the layers to first order

**Check.** Interlayer exchange through transition-metal spacers oscillates with a period of ≈ 1 nm [C-004, abstract]; that it is strongest at sub-nanometre spacers and decays with thickness is not stated in that abstract and is taken here from the paper's own statement (p. 1). A 5 nm Ir spacer is far beyond the usual first antiferromagnetic peak. The claim is qualified ("to first order", "apart from weaker magnetostatic (Néel) coupling"). Whether the layers in fact reverse independently is a separate question, taken up in D-10.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-004
- **Summary:** Standard decay of interlayer exchange; qualified for magnetostatic coupling.

### D-02: HC at 175 and 250 K

**Check.** Pixel reading of Fig. 6a gives crossings of −1.08 and +1.18 kOe for 4 nm (HC ≈ 1.13 kOe) and −0.41, +0.42 kOe for 6 nm (HC ≈ 0.41 kOe), matching Table 1 (1134, 410 Oe). Fig. 8 and Table 1 agree at 175 and 250 K. No uncertainties are given and the field step of the loops is not stated (P-3); the differences in question are hundreds of oersted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Loop crossings re-read from Fig. 6a reproduce Table 1.

### D-03: HC falls with T, consistent with thermal activation

**Check.** Fig. 8 shows a monotonic decrease of HC with T in every stack, the ordinary behaviour of thermally assisted reversal over finite barriers. Worded as "consistent with", which is all a four-point HC(T) curve supports.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Monotonic HC(T) shown; hedged interpretation.

### D-04: Thickness dependence of HC from the interfaces

**Check.** The argument that grain size cannot explain a fivefold, non-monotonic HC with a 30% change in D is sound. The positive attribution to "the interfaces" is by elimination, with one film per thickness (P-20), and the 4 nm stack that carries the maximum is also the one whose XRR thickness is 24% above nominal (A-05). Sample-to-sample variation is not excluded. Worded as "more likely".

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 8; Fig. 3b inset table; p. 7
- **Would settle it:** A second 4 nm stack, or a capped 4 nm stack, measured the same way.
- **Summary:** Grain size is plausibly excluded; attribution to interfaces rests on one sample per thickness.

### D-05: ZFC magnetisation rises in sharp steps between 171 and 248 K

**Claim (verbatim).** "On warming in 200 Oe after zero-field cooling, the magnetization rises in sharp steps between 171 and 248 K" (Abstract; p. 8)

**Internal evidence.** Fig. 9a–d and the derivatives in 9e–h show steps at ≈ 248 K (2 nm), ≈ 206 and 236 K (4 nm), ≈ 181 and 246 K (6 nm) and ≈ 171 K (10 nm), agreeing with Fig. 10 and Table 1. The 2, 4 and 10 nm steps are a few kelvin wide. The lower step of the 6 nm stack is broad (rise from ≈ 150 to ≈ 210 K in Fig. 9c, broad hump in 9g), so "sharp" fits three of the four stacks. M is in arbitrary units with no zero shown, so step heights cannot be compared with MS; that does not affect the observation.

**Literature.** Not needed.

**Alternatives.** A temperature-sweep artefact would appear in both branches; the FCW branch is flat.

**Standard practice.** Sweep rate and temperature uncertainty are not stated (P-5); they would matter only for comparing step temperatures to a few kelvin.

**Strongest reading.** ZFC magnetisation measured in 200 Oe rises onto the FCW branch in one or two steps between ≈ 150 and 250 K, with step maxima between 171 and 248 K; all but the lower 6 nm step are sharp.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 9; Fig. 10; Table 1
- **Summary:** Steps and temperatures shown in Fig. 9 and Fig. 10; only the lower 6 nm step is broad.

### D-06: Single steps for 2 and 10 nm, two for 4 and 6 nm

**Check.** Fig. 9e–h show one derivative maximum for 2 and 10 nm and two well-separated maxima for 4 and 6 nm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Directly visible in Fig. 9e–h.

### D-07: Flat FCW branch argues against superparamagnetism

**Check.** A superparamagnetic fraction would make the FC magnetisation rise on cooling below its blocking temperatures; the FCW branches in Fig. 9 are flat from 3 to 380 K and the ZFC curves have no maximum. That is the standard argument [C-006 describes the ZFC/FC phenomenology of nanoparticle ensembles]. The 2 nm stack's 11% MS(T) drop (C-03) is a caveat the paper itself raises.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Flat FCW and no ZFC maximum are the usual evidence against a superparamagnetic fraction.

### D-08: Thermally activated switching of continuous layers, not blocking

**Claim (verbatim).** "marking thermally activated switching of continuous layers rather than superparamagnetic blocking" (Abstract; pp. 8, 10)

**Internal evidence.** Three observations support it: a flat FCW branch with no ZFC maximum (D-07); HC falling through the measuring field in the 175–250 K interval where the steps occur (D-02, D-09); and continuous, densely packed nanocrystalline films (XRR fringes, Fig. 4). One more supports "thermally activated" specifically: the ZFC rises begin at temperatures where the loop coercivity is still well above 200 Oe (6 nm: rise from ≈ 150 K, while HC(175 K) = 410 Oe and the 175 K loop reverses as one step near 0.41 kOe), which is what reversal by thermal activation at a sub-coercive field looks like. The low ZFC level means the remanent state after zero-field cooling was not aligned with the measuring field; that state is not controlled or described, but the conclusion does not depend on it.

**Literature.** The derivative of MZFC − MFCW was developed to extract blocking-temperature distributions of nanoparticles [C-006]; the paper uses it only to locate the step, which is legitimate as a definition.

**Alternatives.** A superparamagnetic ensemble (excluded by the flat FCW branch); an artefact of the magnet's residual field during "zero-field" cooling, which would change the remanent state but not the existence of a field-driven step.

**Standard practice.** Rate- or time-dependence (magnetic viscosity) would test "thermally activated" directly (P-29); it is a good-to-have, not required for the contrast with superparamagnetic blocking, which is the claim's point.

**Strongest reading.** The steps are the field-driven reversal of a ferromagnetic remanent state as the coercivity falls, not the unblocking of independent superparamagnetic particles. For the 2 nm stack, a fraction of the moment is in thin or discontinuous Co, as the paper notes.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 6, 8, 9; C-006
- **Summary:** Flat FCW, no ZFC peak and HC(T) crossing Hm support switching of continuous ferromagnetic films over superparamagnetic blocking.

### D-09: HC reaches 200 Oe at 241, 235, 216 and 187 K, within 20 K of the steps

**Check.** Fig. 8 has HC at 175, 250, 300 and 380 K only, so each crossing is an interpolation across 75 K between two points. The paper's values are reproduced by interpolating ln HC linearly (242, 234, 214, 187 K); interpolating HC linearly gives 245, 245, 226, 193 K. With the linear form the 10 nm stack is 22 K from its step, outside the stated 20 K. For 4 nm the crossing matches the upper step (236 K) but is 28–39 K from the lower one (206 K). The comparison therefore shows only that the steps lie in the interval where the combined HC passes 200 Oe.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 8; Table 1; Fig. 10; p. 8
- **Would settle it:** M–H loops every 5–10 K between 175 and 250 K.
- **Summary:** Two-point interpolation; agreement depends on interpolation form and holds only for one step of each two-step stack.

### D-10: The 4 and 6 nm stacks switch their two layers separately

**Claim (verbatim).** "4 and 6 nm stacks switch their layers separately" (Abstract; pp. 8–9; Conclusion)

**Internal evidence.** The evidence is two derivative maxima in the ZFC curves (Fig. 9f, 9g) and the two-layer model of Sec. 3.2.1. The step heights of the 4 nm stack are roughly equal (≈ 48:52 read from Fig. 9b), not far from the model's 40:60 split of magnetic Co. But the M–H loops at 175 K, the only loops below 250 K, do not show two layers reversing separately. In Fig. 6a about 80% of the 4 nm stack's moment reverses in one continuous step between about −0.5 and −1.5 kOe (re-read at 600 dpi in Phase 7), and about 85% of the 6 nm stack's in one step at ≈ 0.4 kOe; the rest of each reverses gradually at lower field. A step as broad as the 4 nm one could contain two close coercivities, so for the 4 nm stack the loop shows no separate reversal but does not exclude one; the 6 nm loop is the sharper test. For the 6 nm stack, the layer said to switch at 181 K would need a coercivity close to 200 Oe at 175 K, six kelvin lower; the loop instead reverses as a whole at ≈ 410 Oe. The paper concedes that it cannot assign the steps to layers (D-12). No measurement resolves the layers (P-30): no minor loops, no loops between 175 and 250 K, no layer-selective probe, no single-layer references.

**Literature.** None cited beyond the decoupling argument (D-01).

**Alternatives.** Two populations with different HC(T) inside the stack (grains of different size or pinning, the oxide-adjacent part of the top layer versus the rest, an intermixed Co–Ir or Co–Si region), or a remanent state with two domain populations after an uncontrolled zero-field cooling. Each would give two steps without the two layers switching separately.

**Standard practice.** Layer-resolved switching is normally shown by stepped (two-coercivity) M–H loops at temperatures between the two steps, by minor loops, or by single-layer references (P-30).

**Strongest reading.** The 4 and 6 nm stacks contain two magnetic fractions whose zero-field-cooled states reverse at different temperatures in 200 Oe. That these fractions are the two Co layers is consistent with the step heights of the 4 nm stack but is not shown, and the 175 K loops show no separate reversal: for the 6 nm stack they exclude a layer with HC ≈ 200 Oe, and for the 4 nm stack a single broad step could hide two close coercivities.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a; Fig. 9b, 9c, 9f, 9g; Table 1; p. 9
- **Would settle it:** M–H loops of the 4 and 6 nm stacks at temperatures between their two steps (e.g. 210–230 K for 4 nm), or minor loops, showing two separate coercivities with the expected moment fractions.
- **Summary:** Two ZFC steps are shown; their identification with the two layers is not, and the 175 K loops reverse largely in one step.

### D-11: 10 nm layers behave as bulk-like Co and their steps merge

**Check.** A single step at 171 K is observed. That this happens because both layers are "bulk-like" with indistinguishable HC(T) is not tested; strong magnetostatic coupling between two 8–9 nm layers, or one layer's reversal dragging the other, would give the same single step. The paper's own model gives the two layers 8.2 and 9.3 nm and different interfaces, so equal switching temperatures are an assumption.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 9d, 9h; Table 1; pp. 8–9
- **Would settle it:** Minor loops or a layer-resolved probe on the 10 nm stack.
- **Summary:** A plausible but untested explanation of a single step.

### D-12: Steps cannot be assigned to layers from these data

**Check.** The paper sets out the arguments for both assignments and concludes neither; that is an accurate statement of what its data allow.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Accurate statement of a limitation.

### D-13: Lower steps fall from 248 to 171 K with thickness

**Check.** Fig. 10 and Table 1 give 248, 206, 181 and 171 K for the single or lower steps; HC at 175 and 250 K is lowest for the 10 nm stack. Note the 4 nm stack has the highest HC at 175 K but not the highest lower step, so "following the lower coercivity" holds for the trend from 2 to 10 nm, not stack by stack.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Trend shown in Fig. 10; consistent with HC at 250 K.

## Group D summary

- Verdicts: 9 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-10
- Registry changes made in this phase: none
