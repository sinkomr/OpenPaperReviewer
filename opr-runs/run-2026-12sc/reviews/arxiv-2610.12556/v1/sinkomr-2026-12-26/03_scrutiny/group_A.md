# Group A: samples, fabrication and design

### A-01: devices fabricated and measured

**Check.** Table I lists 16 resonances and Figs. 3 and 4 show data from both chips. This verdict covers that Nb resonators were made on an MBE-treated chip and a bare chip and measured; the structure of the film is judged in A-02.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Data from both chips are shown; film structure is judged separately.

### A-02: film structure

**Claim (verbatim).** "Cross-sectional scanning transmission electron microscopy imaging revealed well-ordered layers of hBN with estimated 3 nm total thickness." (Sec. II.A, p. 2)

**Internal evidence.** STEM, Raman, RHEED and AFM results are stated in Sec. II.A with a 3 nm thickness and 0.3 nm roughness. No image, spectrum or map of the MBE film appears. Fig. 7 shows exfoliated flakes, not this film.

**Literature.** Details are deferred to Ref. [46], listed as in preparation, which cannot be opened.

**Alternatives.** The film as buried under sputtered Nb could be damaged, intermixed, partly amorphous or discontinuous; nothing shown rules this out for the device chip.

**Standard practice.** A materials-loss paper shows the structure of the tested film, ideally a cross-section of a witness or diced device after Nb deposition (P-20).

**Strongest reading.** A film was grown by the stated recipe.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II.A; reference [46] in preparation
- **Would settle it:** A cross-sectional STEM image with scale bar of the Nb/film/sapphire stack from the measured wafer, plus the Raman and RHEED data.
- **Summary:** The only evidence is in an unavailable manuscript; no data on the tested film are shown.

### A-03: 50 W sputtering mitigates damage

**Claim (verbatim).** "reducing the sputtering power to 50 W is effective in mitigating sputtering damage to the hBN" (App. B, Fig. 7, p. 12)

**Internal evidence.** Fig. 7 compares 400 W and 50 W on exfoliated flakes. It has no scale bar, so the stated several-nm damage depth cannot be checked. In the 50 W image the region next to the interface is blurred, which the caption attributes to FIB preparation; that is the region where damage would sit.

**Literature.** No reference is cited.

**Alternatives.** Damage within the blurred layer at 50 W is not excluded. The MBE film, about 3 nm thick, could be affected over its whole depth.

**Standard practice.** A scale bar and an image that resolves the interface; the same test on the MBE film (P-20).

**Strongest reading.** At 50 W the layers of an exfoliated flake a little below the interface remain ordered.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. B, Fig. 7
- **Would settle it:** An interface-resolving cross-section of Nb on the MBE film.
- **Summary:** Shown only for flakes, without scale bar and with the interface itself unresolved.

### A-04: layout design intent

**Check.** The mask paper states the design raises metal-substrate participation and found it the largest interface term [C-003]. The paper's own simulation gives a different ordering, which is judged in D-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The cited mask paper states this design aim.

### A-05: same layout gives a 1:1 comparison

**Claim (verbatim).** "An open-source device layout featuring eight coplanar waveguide resonators coupled to a common feedline [45] was selected to enable 1:1 comparison of material stacks" (Sec. II, p. 2)

**Internal evidence.** The chips share a mask. Their resonance frequencies (Table I) do not scale together: hBN/control is 0.999, 1.006, 1.020, 1.054, 1.040, 1.020, 1.007, 0.999 for R0 to R7. Adjacent control spacings run from 0.19 to 0.48 GHz; hBN spacings from 0.35 to 0.38 GHz.

**Literature.** The mask paper simulates resonators evenly spaced by 400 MHz [C-003]. Measured over simulated frequency is 0.925 ± 0.003 for all eight hBN resonators but falls from 0.927 to 0.880 (R3) and back to 0.924 across the control chip. The paper does not say which mask revision it used; the comparison assumes this one.

**Alternatives.** Possible causes include a spatially varying Nb kinetic inductance, etch depth or line width on the control chip, or a mask revision with other spacing (which would not explain the smooth chip-to-chip ratio). The paper discusses none.

**Standard practice.** A material comparison normally shows that the two chips are electrically equivalent apart from the layer under test, or explains the difference (P-6, P-10).

**Strongest reading.** The two chips were made from one nominal layout and sputtered in one batch.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I; C-003
- **Would settle it:** Line-width, trench-depth and Tc or sheet-inductance measurements on both chips, or a repeat pair.
- **Summary:** Control frequencies depart from the design pattern by up to 5%, unexplained, so the chips are not shown to be equivalent.

## Group A summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-01, A-05
- Registry changes made in this phase: none
