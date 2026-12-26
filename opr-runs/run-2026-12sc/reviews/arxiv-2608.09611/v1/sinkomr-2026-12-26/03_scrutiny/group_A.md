# Group A: Fabrication and structure

Depth estimates below use the images embedded in the PDF (about 170 × 170 px each). Scale from the 30 nm bar in Fig. 2d: about 0.8 nm per pixel; reading uncertainty about ±2 nm before any uncertainty from display processing or projection through the lamella.

### A-01: no extra etch or tools

**Check.** The process in Sec. I (BHF, 2 nm Pt, 8 nm Ir, one RTA step) matches the statement; it is a description of the authors' own process flow.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The stated recipe has no added etch step.

### A-02: true anneal temperature below 500 °C

**Claim (verbatim).** "the true annealing temperature in our system was likely below 500 ◦ C" (Sec. III, p. 3)

**Internal evidence.** No calibration, pyrometer comparison or melting-point check is given.

**Literature.** Not a literature question.

**Alternatives.** The tool could read low as well as high; nothing in the paper fixes the sign.

**Standard practice.** P-3 asks for the calibration.

**Strongest reading.** The set point was 500 °C and the true temperature is uncertain.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III, p. 3, no calibration given
- **Would settle it:** A temperature calibration of the RTA tool, with its uncertainty.
- **Summary:** The sign of the temperature error is asserted without data.

### A-03: IrSiGe trials reach 1.2 T and damage the SiGe

**Claim (verbatim).** See registry (pp. 3–4).

**Internal evidence.** The data are said to be in the Supplementary Material, which was not supplied. The Zenodo archive has no IrSiGe data [C-001].

**Literature.** [31] and [32], cited for the diffusion mechanism, were not opened.

**Alternatives.** Cannot be assessed.

**Standard practice.** P-1.

**Strongest reading.** Not assessable.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III; C-001
- **Would settle it:** The IrSiGe transport data and STEM images.
- **Summary:** Evidence is in supplementary material that was not supplied.

### A-04: Pt and Ir move down, Ge and Si move up

**Check.** Fig. 2e shows Ir and Pt below the original surface and Ge (with little Si) above it, which fits the description. It is one cross-section and no quantitative EDX composition is given (P-2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** EDX maps show the stated redistribution qualitatively.

### A-05: alloy contacts the quantum well

**Claim (verbatim).** "the Pt/Ir has diffused unevenly into the SiGe, making contact with the Ge quantum well in the region indicated by the red arrow, and in other regions remaining separated from the quantum well by the SiGe barrier." (p. 3; Fig. 2d)

**Internal evidence.** The alloy is visibly uneven. In the embedded HAADF panel (about 0.8 nm per pixel) the middle of the upper QW interface, measured away from the contact, is about 21–23 nm below the surface, and the Si EDX map places the Si-free QW layer at that depth, continuous under the contact. The tip of the red arrow, at the visible edge of the alloy, is about 5 nm above it. That gap is not resolved: a faint tail of extra brightness under the arrow fades out only at about the interface depth, and the reference interface itself is spread over about 5 nm, so the panel cannot tell a thin barrier from contact. Si signal under the arrow is weaker than far from the contact a few nanometres above the well and similar to it just above the well; the maps are sparse, and material in front of or behind a local contact would contribute. The images therefore show neither contact nor a remaining barrier. See figures/fig2d_annotated.png.

**Literature.** Tosato et al. report Pt reaching the QW in PtSiGe devices made by the same kind of process [C-003]; that does not show it for Pt/Ir here. Proximity coupling through a thin SiGe spacer is possible without metallurgical contact, and Fabris et al. use a 4 nm spacer [C-008].

**Alternatives.** The junctions can carry supercurrent through a few-nanometre residual SiGe spacer (D-01 does not need contact). Projection through the lamella could also hide a local contact.

**Standard practice.** P-13: atomic-resolution imaging or an EDX/EELS line profile across the interface at the claimed contact, in more than one place.

**Defence.** The paper's conclusions (Abstract; Sec. V) are about proximitisation, which Fig. 3a, c show electrically whether or not the alloy touches the well, and Sec. V says further process work is needed for a uniform interface. A contact statement that is not shown therefore changes no conclusion: Minor.

**Strongest reading.** The alloy diffuses unevenly into the SiGe and comes to within a few nanometres of the QW, or reaches it, at the arrow.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d and 2e
- **Would settle it:** Quantitative Pt, Ir and Si line profiles through the arrow position, with a higher-resolution HAADF image.
- **Summary:** At the image resolution shown, neither contact with the well nor a remaining barrier is established; the electrical results do not depend on it.

### A-06: quantum well integrity preserved

**Claim (verbatim).** "the buried germanium quantum well remains structurally pristine despite the high annealing temperature" (p. 2; repeated as preserved "integrity" in the Abstract)

**Internal evidence.** The Si EDX map shows an unbroken Si-free layer under the contact, and HAADF shows the lower QW interface unchanged. This rules out gross intermixing or voids at the resolution shown. "Structurally pristine" says more: there is no lattice-resolved image, so dislocations, interface roughness or strain relaxation cannot be seen. Beneath the contact the upper QW interface contrast is hardly distinguishable in Fig. 2d.

**Literature.** The QW growth temperature of 500 °C is supported [C-005]. Tosato et al. showed sharp interfaces and no extended defects by imaging after a 400 °C anneal [C-003], a lower temperature than here.

**Alternatives.** Defects too small to see at this magnification; damage elsewhere than in the one section.

**Standard practice.** P-13: atomic-resolution STEM, strain mapping, several sections.

**Defence.** The paper also offers the Hall-bar mobility as a check of integrity (p. 2; Sec. III), and the Si map is continuous. A mobility of order 10⁶ argues against severe damage to the channel, but it is measured away from the contacts and says nothing about structure beneath them; the word "structurally" rests on the images.

**Strongest reading.** In one cross-section of junction 1, no gross Si in-mixing or voids are visible in the quantum-well layer.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, 2e
- **Would settle it:** Lattice-resolved STEM of the well under and beside the contact in several sections.
- **Summary:** No gross damage seen, but the images cannot show a pristine structure.

### A-07: no voids at the interface

**Check.** Fig. 2d, e show no voids at the alloy–semiconductor interface in the section shown; the claim is worded to those images.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** No voids are visible in the one section shown.

### A-08: AFM morphology

**Check.** The AFM images are in the Supplementary Material, which was not supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III, p. 4
- **Would settle it:** The AFM images.
- **Summary:** Evidence not supplied.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: A-05
- Registry changes made in this phase: none
