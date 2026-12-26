# Phase 3: Group C, Depth structure and model

### C-01: Strain through both membranes

**Claim (verbatim).** "the Exy field is not confined to the interface but extends through nearly the full thickness of both membranes." (p. 4; Fig. 3A-F)

**Internal evidence.** Fig. 3A-F shows E_xy at z = 7.0, 4.2, 1.4, -1.4, -4.2, -7.0 nm: strong near +1.4, sign-reversed at -1.4, weak at -4.2, zero at -7.0. The top membrane is about 6 nm thick (p. 4) and the bottom one about 5-6 nm (read from Fig. 2E). If z = 0 is the interface, both end positions lie about 1-2 nm outside the specimen, yet Fig. 3A still shows strain. The caption calls the positions nominal; the z zero and its uncertainty are not given. Page 4 itself gives 'most of the bottom membrane (~4–5 nm)' and cites fig. S5 and text S1, which are not available. The lower membrane is described as decaying to nearly strain-free, which is not the same as strain through nearly its full thickness.

**Literature.** Optical depth of field is about 2λ/α². For 300 kV and 30 mrad this is 4.4 nm, a value quoted in [C-006], which finds that through-focal HAADF of such bilayers has limited depth resolution and can miss an interfacial gap. The paper's voltage and angle are not stated (assumption; at smaller α the depth of field is larger).

**Alternatives.** A distortion confined near the interface, blurred over several nm of focus and weighted by channeling, would also give contrast that fades with defocus.

**Standard practice.** P-23 is not met in the main text. Ptychographic slices, which resolve depth better, are not used to map E_xy against depth here.

**Strongest reading.** Shear distortion of opposite sign on the two sides of the interface, seen over a range of focus; its extent in nm is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3A-F, p. 4; C-006
- **Would settle it:** Stated depth resolution and z zero, with a through-focal simulation of a model distorted only within 1 nm of the interface.
- **Summary:** Strain contrast varies with focus, but the HAADF depth resolution is unstated, likely coarser than the steps, and z = ±7 nm lies outside the specimen.

### C-02: Sign reversal across the interface

**Claim (verbatim).** "across the interface, it reverses sign and decays through the bottom membrane to a nearly strain-free state." (p. 4; Fig. 3; abstract)

**Internal evidence.** The cell centre is negative at z = +1.4 nm and positive at -1.4 nm, and the lobes change sign. Fig. 3J-K gives opposite patterns for the two model planes.

**Literature.** Opposite rotation on the two sides is expected for a twisted bilayer relaxing at its interface.

**Alternatives.** Depth blur would mix the two signs and reduce, not create, the reversal. A projection artefact would be expected to follow the layer in focus, which could also flip with twist sense; the model planes and the weak E and F maps argue for a real lattice effect.

**Standard practice.** No uncertainty on amplitudes; one region shown.

**Strongest reading.** The strain sign reverses across the junction and the amplitude falls in the bottom membrane.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3C-D, J-K
- **Summary:** Maps on the two sides have opposite sign, and the model planes above and below agree.

### C-03: Continuous rotation

**Claim (verbatim).** "Superposing the unit cells extracted along the Exy = 0 contours (yellow) reveals a continuous lattice rotation through the thickness (Fig. 3G)." (p. 4; Fig. 3G; abstract)

**Internal evidence.** Fig. 3G is captioned a schematic overlay. It gives no angle, depth or uncertainty. The text refers to yellow contours; the maps in Fig. 3A-F show no yellow contour lines distinct from the colour scale.

The relaxed model does show a lattice rotation through the thickness (p. 4; Fig. 3I, fig. S7C), which supports the picture but is not the measurement the claim describes.

**Literature.** Depth-resolution limits for through-focal HAADF are discussed in [C-006].

**Alternatives.** Images taken near the interface collect signal from both lattices; weighting that shifts with focus gives apparently intermediate orientations between 0° and 15.2° with no real twisting of either crystal.

**Standard practice.** P-20 and P-23: angle versus depth with a stated resolution is what the claim needs.

**Strongest reading.** The top and bottom lattices are rotated by the twist angle and there is distortion near the junction. Gradual rotation within each membrane is not quantified.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3G; C-006
- **Would settle it:** Measured cell orientation versus depth from ptychographic slices, with error bars and a rigid-bilayer simulation for comparison.
- **Summary:** The two membranes differ by the imposed twist; a continuous measured rotation is shown only as a schematic with no angles.

### C-04: Ptychographic confirmation of rotation

**Check.** The only evidence is movie S1, which is not supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** Movie S1 with the slice depths and measured angles.
- **Summary:** Movie S1 is not available.

### C-05: Lateral shift of the coincidence lattice

**Check.** Not shown. Scan drift between focal images and specimen mistilt are ordinary causes of a depth-dependent lateral shift.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** Fig. S6, with scan drift and specimen tilt quantified.
- **Summary:** Fig. S6 is not available; drift and tilt could also shift the pattern.

### C-06: Extent in nanometres

**Check.** The main-text maps (C-01) do not fix these extents; the analysis said to do so is in the supplement.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** Supplementary text S1 and fig. S5.
- **Summary:** The quantitative extent rests on supplementary material that is not available.

### C-07: Interface termination

**Check.** No energies are given in the main text, and no check of Orb-v3 against first-principles results for NaNbO3 is reported there.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** Fig. S7B, and a DFT check of the interatomic potential for this interface.
- **Summary:** Energies are only in the supplement.

### C-08: Model reproduces the strain texture

**Check.** Fig. 3J-K shows the moiré period and alternating-sign lobes seen in Fig. 3C-D. No quantitative measure or amplitude comparison is given; as a qualitative statement it holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Period and alternating sign match by eye.

### C-09: Origin of the strain texture

**Claim (verbatim).** "This agreement indicates that the moiré-locked strain texture originates from reconstruction rather than from the geometric moiré structure alone." (p. 4-5)

**Internal evidence.** The model maps (Fig. 3J-K) are taken from the single atomic planes above and below the interface (p. 4 and caption). A rigid superposition leaves each plane undistorted, so in that analysis the geometric moiré alone gives no E_xy: the model strain is from relaxation. What is not shown is an image simulation of the rigid bilayer run through the experimental pipeline.

**Literature.** None.

**Alternatives.** Moiré-periodic apparent strain in the experimental maps from fitting peaks of two superposed or depth-blurred lattices. The opposite signs on the two sides (C-02) and the agreement with single model planes make a real distortion the more likely reading, but the size of any projection contribution is not measured.

**Standard practice.** P-7: a simulated rigid-bilayer image is the direct null for the experimental maps. For polar maps such a control was used for twisted SrTiO3 [C-002].

**Strongest reading.** Reconstruction in the model produces the observed pattern and geometry alone does not; how much of the measured amplitude is projection is open.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3J-K, fig. S7A
- **Would settle it:** Run the rigid unrelaxed bilayer through the same image simulation and strain analysis and show that the lobes are much weaker.
- **Summary:** Single model planes show that relaxation gives the pattern; a projection contribution to the experimental maps is not excluded by a rigid-image simulation.

### C-10: Contrast with twisted SrTiO3

**Check.** Ref. 25 states the reconstruction is confined to a few atomic planes and the modelled polar texture to about 2 nm [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-003
- **Summary:** The cited preprint says this, with polarization confined to about 2 nm.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 4 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
