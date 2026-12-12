# Group A: Device, measurement and extraction

Re-read: p.1-2, Fig. 1a, SI I-III, Fig. S1, Fig. S2, Fig. S7 caption.

### A-01: Device architecture

**Check.** The stack, etching and MoRe edge-contact steps are described in SI I with layer thicknesses, and Fig. S1 shows the device. The 700 nm lead spacing agrees between p.1 and the Fig. 1a caption (W' = 700 nm). The observed Fraunhofer lobes (first nodes at roughly ±1 mT in Fig. 2c-d) are of the size expected for a 2 µm × ~0.7 µm junction with some flux focusing (Φ0/(2 µm × 0.7 µm) ≈ 1.5 mT), consistent with the stated geometry.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-02: Reproducible fabrication

**Claim (verbatim).** "BLG is particularly advantageous for device integration, in that it is structurally stable and thus fabrication is highly reproducible." (p.1)

**Internal evidence.** Data from one device are shown. The paper does not state how many devices were made, how many were measured, or how many showed supercurrent in PIP1 (P-41, P-13). Nothing in the paper bears on reproducibility.

**Literature.** No reference is cited for this sentence. Structural stability of Bernal BLG (as opposed to twisted or rhombohedral stacks, which can relax) is commonly argued in the field, but no source was opened for it.

**Alternatives.** Not applicable; the claim is about yield.

**Standard practice.** A claim of reproducible fabrication normally reports device yield or shows a second device (P-41).

**Strongest reading.** Bernal BLG is a stable stacking that avoids twist-angle disorder; the paper's one device works.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.1; SI I (single device, yield not stated)
- **Would settle it:** the number of devices made and measured, and whether others showed the same phase diagram and supercurrent.

### A-03: Single-gated buffer regions

**Claim (verbatim).** "A short single-gated region ... serves as a clean SC reservoir to efficiently proximitize the dual-gated region, while buffering it from the charge disorder of the bulk metallic leads." (p.1-2)

**Internal evidence.** The geometry follows from Fig. 1a: W' = 700 nm between leads and W = 300 nm under the finger gate leaves ~200 nm of back-gate-only BLG on each side. That proximitization works is shown by the finite Ic (Fig. 1e). That these regions buffer charge disorder is not tested: no comparison with a device without them, and no disorder measure.

**Literature.** None cited.

**Alternatives.** Supercurrent could equally be attributed to the edge-contacted MoRe interface quality alone; nothing separates the two.

**Standard practice.** A functional claim about a device element is normally supported by a control device or a gate-dependence that isolates that region. Optional here.

**Strongest reading.** The device has heavily doped single-gated regions next to the contacts, and supercurrent passes through them into the dual-gated region.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a, Fig. 1e
- **Would settle it:** a comparison with a junction of the same geometry without the single-gated buffer, or the dependence of Ic on the back-gate-only doping at fixed dual-gated (n, D).

### A-04: Restriction to quadrants that minimize pn junctions

**Check.** With electron-like MoRe contacts, hole doping in the negative-D quadrant leaves the single-gated regions strongly hole-doped by the back gate, so the only pn interface is at the metal contact; in the positive-D hole-doped quadrant the single-gated regions would be electron-doped and add a pn junction inside the junction. The argument is standard for graphene JJs (SI refs [1]-[3]) and the data are taken only in the stated quadrant. Supported as a design choice; whether the residual contact pn junction affects transparency is not quantified, which does not affect this claim.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-05: Capacitance-scale uncertainty does not affect phase assignment

**Check.** An overall capacitance-scale error rescales n and D uniformly and preserves the topology of the phase map, so the assignment of features by their position relative to the resistive boundaries is unaffected, as stated. The size of the uncertainty is not given (P-17), so absolute n and D values should be read as approximate; this matters for comparison with [45] (B-01) but not for this claim.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-06: Ambegaokar-Halperin fits and median 25 mK

**Claim (verbatim).** "In fact, our data is quantitatively captured by the full Ambegaokar-Halperin theory [56] with a median effective electronic temperature of 25 mK over the phase diagram." (p.2)

**Internal evidence.** Fig. S2 shows four fits in weak-supercurrent regions, which follow the data within the visible scatter. No residuals, uncertainties, fit-quality measures, list of free parameters, or examples from strong-supercurrent regions are shown (P-37, P-38). The SI says the fitted temperature "ranges from 10-50 mK", which includes values below the 15 mK SET electron temperature that the SI itself calls "most likely an underestimate" for graphene; temperatures below that bound point to correlation between fitted T and Ic, or to an incomplete model (e.g. no junction capacitance, series resistance or environment). The Fig. S7 caption states that the AH extraction "underestimates Ic by ∼ 1.6", without saying relative to what. Recomputed: the Josephson energy for Ic = 1 nA is ħIc/2e = 3.3 × 10⁻²⁵ J, i.e. 24 mK in temperature units, so with T ≈ 25 mK thermal rounding of the kind seen in Fig. 1d is expected, consistent with the AH picture.

**Literature.** AH theory [56] (C-010, record only, unverified) is the standard model for thermally activated phase diffusion in overdamped junctions.

**Alternatives.** Rounding of the IV by external noise or by the 400 pA excitation (P-29) could mimic a higher effective temperature; the fitted T is "effective" and would absorb it.

**Standard practice.** Show fit residuals, parameter uncertainties and correlations, and the range of fit quality across the map (P-37, P-38).

**Strongest reading.** AH fits reproduce representative weakly superconducting IV curves with an effective temperature of a few tens of mK; the fitted Ic is a model-dependent estimate, possibly low by a factor ~1.6.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S2; SI III; Fig. S7 caption
- **Would settle it:** fit residuals and parameter correlations (Ic, T) across the map, with T fixed to an independently measured value as a check.

### A-07: Electron temperature 20-30 mK

**Claim (verbatim).** "We estimate the temperature of electrons in our BLG JJ to be 20-30 mK, so thermal noise can induce a zero-bias resistance..." (p.2)

**Internal evidence.** The SI gives 15 mK from SET thermometry (another device, same setup, said to underestimate the graphene value) and 10-50 mK from AH fits with median 25 mK. The main text's 20-30 mK is narrower than the SI's 10-50 mK and is not derived anywhere (P-6). The consequence drawn (thermal zero-bias resistance for Ic of a few nA) follows from the EJ ≈ kBT estimate in A-06 and holds for any T in 15-50 mK.

**Literature.** none needed.

**Alternatives.** Not applicable.

**Standard practice.** Quote one temperature estimate with its range and method (P-35).

**Strongest reading.** The effective electron temperature is a few tens of mK (10-50 mK by AH fits), enough for thermally induced zero-bias resistance at Ic ~ 1-2 nA.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.2; SI III
- **Would settle it:** a single stated temperature estimate with its spread and method, reconciled between main text and SI.

## Group A summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-06 (Ic maps in B-02; Ic(B) for DF in E-06)
- Registry changes made in this phase: none
