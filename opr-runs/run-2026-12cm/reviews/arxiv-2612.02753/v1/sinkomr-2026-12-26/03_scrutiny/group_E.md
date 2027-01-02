# Phase 3: group E, scope, discussion and outlook

### E-01: BCDI reveals defects and relaxation

**Claim (verbatim).** "Bragg coherent X-ray diffraction imaging reveals detailed defect structures and heterogeneous surface relaxation." (Abstract)

**Internal evidence.** Measured maps of two Pt particles show heterogeneous surface strain. No reconstruction of a dislocation, fault or other defect appears; the twin is inferred from one diffraction pattern (Fig. 9) with no real-space image.

**Literature.** The capability to image defects is established elsewhere (refs. 14, 18); it is not shown here.

**Alternatives.** Not applicable.

**Standard practice.** Show the defect or drop it from the abstract (checklist P-6, P-7).

**Strongest reading.** BCDI shows heterogeneous surface strain on two dewetted Pt particles.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 5-10
- **Would settle it:** A reconstruction showing a defect, or removal of the words.
- **Summary:** Heterogeneous surface strain is shown; no defect structure is imaged.

### E-02: Parameters that shape the maps

**Check.** Figs. 4-8 vary potential, size, voxel and boundary condition. Material choice is only in Supplementary Section 9 (not read; see E-03).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4-8; p.9
- **Summary:** Potential, size, voxel and boundary conditions are varied in figures; material choice is deferred to the supplement.

### E-03: Highly strained particles look alike across fcc metals

**Claim (verbatim).** "in highly strained systems, the strain imposed by the substrate often becomes the dominant factor. This explains why different fcc materials can exhibit relatively similar strain distributions in highly strained NCs." (p.13, Discussion)

**Internal evidence.** The main text shows no such comparison.

**Literature.** None cited.

**Alternatives.** Similar shapes give similar fields.

**Standard practice.** Show the materials side by side (checklist P-7).

**Strongest reading.** Base strain dominates the Pt models at about 1 % (Fig. 8e).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.13
- **Would settle it:** Supplementary Section 9.
- **Summary:** No second fcc metal under high strain is compared in the main text.

### E-04: Isosurface choice matters

**Check.** Carnis et al. show that a wrong isosurface visibly changes retrieved surface strain [C-001]. The paper does not state the isosurface values used.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** Independent work shows surface strain depends on the isosurface.

### E-05: Isolating catalytic strain by subtraction

**Claim (verbatim).** "By subtracting the thermal strain at different temperatures, it becomes possible to isolate catalytic strain effects, such as those induced by atomic or molecular adsorption, absorption, desorption, and related processes." (p.13-14)

**Internal evidence.** No temperature series or subtraction is shown.

**Literature.** None cited.

**Alternatives.** Adsorbates and temperature can both change interface and surface strain, so they need not add linearly.

**Standard practice.** Demonstrate on one temperature pair (checklist P-5).

**Strongest reading.** A possible use, not demonstrated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.13-14
- **Would settle it:** One worked example.
- **Summary:** No thermal strain is computed or subtracted anywhere.

### E-06: Full tensor from one reflection

**Claim (verbatim).** "When the simulated projected strain is consistent with the experimental measurement, the remaining components of the simulated field can provide a simulation-based prediction of the full three-dimensional displacement field and strain tensor." (Conclusion; p.14)

**Internal evidence.** No unmeasured component is computed or tested in this paper. The paper says the estimate depends on model accuracy (p.14). Its own comparisons leave some facets with the wrong sign, and one projected component does not fix the other five.

**Literature.** Full tensors need at least three non-coplanar reflections (p.14). The cited single-reflection example [49] could be read only as an abstract, which mentions atomistic support but not this test [C-013].

**Alternatives.** Different models matching u111 equally well could differ in the other components.

**Standard practice.** Validate against a multi-reflection measurement (checklist P-3, P-5).

**Strongest reading.** A model consistent with u111 gives a model-dependent estimate of the other components.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.14; Figs. 7, 8; C-013
- **Would settle it:** Predict two further reflections and measure them on the same particle.
- **Summary:** A model prediction, not validated here; "consistent" has no threshold and the models that are compared disagree.

### E-07: Multiscale reactive MD example

**Claim (verbatim).** "Kim et al. used FEA and RMD to demonstrate methane adsorption at Pt edges, causing significant displacement fields16 ." (p.14)

**Internal evidence.** One sentence.

**Literature.** Kim et al. report contraction at edges from oxygen adsorption that increases during methane oxidation; the direction of the methane force was assumed from experiment in their FEA [C-008].

**Alternatives.** Not applicable.

**Standard practice.** Name oxygen (checklist P-6).

**Strongest reading.** RMD-informed FEA reproduced edge displacements during O2 adsorption and methane oxidation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-008
- **Would settle it:** Reword.
- **Summary:** The cited study attributes the edge strain mainly to oxygen adsorption; methane adds a further, assumed, compression.

### E-08: FLARE training speed

**Claim (verbatim).** "FLARE has already demonstrated success in modeling heterogeneous hydrogen-platinum catalysis, achieving training speeds twice as fast as ReaxFF54 ." (p.14)

**Internal evidence.** One sentence.

**Literature.** The preprint of ref. 54 reports a trained model, obtained within three days of wall time, "that is twice as fast as a recent Pt/H ReaxFF force field" [C-009].

**Alternatives.** The published version could differ; the statement in the preprint abstract is unambiguous about what is twice as fast.

**Standard practice.** Quote correctly (checklist P-6).

**Strongest reading.** The FLARE model for H2/Pt runs about twice as fast as that ReaxFF field.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-009
- **Would settle it:** Reword.
- **Summary:** The source says the trained model is twice as fast as a ReaxFF field, not that training is.

### E-09: Earlier MS agreement with BCDI

**Check.** Ref. 51 reports quantitative agreement for NP650 [C-002] (full text); ref. 52's abstract reports atomistic simulations with BCDI strain [C-014].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002; C-014
- **Summary:** Both cited works report atomistic results consistent with BCDI.

### E-10: Measured facet strain of NC650

**Check.** Fig. 5a shows red (1̄1̄3)-type and blue {1̄11}-type regions; ref. 51 reports the same data [C-002]. Amplitudes of about 1e-4 carry no uncertainty (Topic 1).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a; C-002
- **Summary:** Visible in the map and reported for the same data earlier; no uncertainty is attached.

### E-11: Combined approach presented

**Check.** The pipeline is described and applied. The same comparison for NP650 (measured map beside a 200 nm Foiles model with imposed base strain) was published in ref. 51 [C-002], cited here only in one general sentence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1-10; C-002
- **Summary:** The workflow is presented; its NP650 application appeared earlier, which the text does not say at the figures.

### E-12: Machine-learned potentials as a way forward

**Check.** Ref. 55's preprint reports 0.5 trillion atoms on 4556 GPU nodes [C-010]. No machine-learned potential is run in this paper.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-010
- **Summary:** An outlook statement; cited scaling work supports the size reach. No such potential is used here.

## Group E summary

- Verdicts: 6 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
