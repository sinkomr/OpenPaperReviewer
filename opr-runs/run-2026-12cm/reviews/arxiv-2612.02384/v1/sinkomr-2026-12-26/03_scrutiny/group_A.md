# Group A: Samples and fabrication

### A-01: GaN epistack and roughness

**Check.** Fig. S1c shows a surface with many pits, consistent with a roughness of order 1 nm. Its scale-bar label "2 um x2 um" is unusual and affects nothing.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S1
- **Summary:** AFM image and stated value are consistent; pits are visible in the image.

### A-02: Diamond sheet resistance

**Check.** Calculation: 1.03e-2 ohm cm / 18.14 ohm/sq = 5.68e-4 cm, matching the 5.67 um thickness.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 6
- **Summary:** Resistivity over sheet resistance gives 5.68 um, matching the stated thickness.

### A-03: CMP roughness

**Check.** Fig. S2a shows the scans with the stated values. The removed depth is stated, not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S2
- **Summary:** AFM panels show roughness falling from 1.99 to 0.15 nm.

### A-04: Raman shows single crystals

**Claim (verbatim).** "The single-crystalline nature of diamond and GaN is confirmed by the Raman spectra." (Fig. 1b caption, p. 6)

**Internal evidence.** The lines labelled "GaN" are at about 778 and 965 cm-1 (±5, read from Fig. 1b). The sample is 335 nm of GaN and an AlN layer on SiC, so the substrate is within the probed depth. A weak line near 570 cm-1 is present and unlabelled.

**Literature.** 4H-SiC has E2(TO) at 776, E1(TO) at 796 and A1(LO) at 964 cm-1 [C-008]. The GaN E2 line is near 568 cm-1 [C-009].

**Alternatives.** GaN has no first-order mode near 965 cm-1, and both strong lines coincide with 4H-SiC.

**Standard practice.** Assign each line to a layer (P-11). A polycrystalline film also gives a 1332 cm-1 line, so single crystallinity needs diffraction.

**Strongest reading.** Diamond is present on the transferred area and GaN shows its E2 line near 570 cm-1. Lattice images in Fig. 3c show crystallinity locally.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1b, Fig. S4a; C-008; C-009
- **Would settle it:** Relabel with the SiC modes, mark the GaN E2 line, and show diamond XRD rocking curve or electron diffraction.
- **Summary:** The two lines labelled GaN sit at 4H-SiC substrate positions; the weak GaN line and one diamond line do not by themselves show single crystallinity.

### A-05: Bilayer passivates both surfaces

**Claim (verbatim).** "First, the diamond/GaN interfacial passivation was improved with an Al2O3/SiNx double layer, in which Al2O3 and SiNx serve to passivate the diamond and GaN surfaces, respectively." (p. 4)

**Internal evidence.** Nominal 7 x 0.015 nm = 0.105 nm SiNx, under one monolayer (a Si-N bond is about 0.17 nm), then 0.4 nm Al2O3. No nitrogen co-reactant is stated for the TDMASi step. The supplement calls the result an intermixed layer 5-8 nm thick. Si is seen at the interface (Figs. 3d, S12), which shows presence, not bonding. Passivation rests on C-02, which fails.

**Literature.** Ref 42 reports good SiNx/GaN interfaces for plasma-CVD films, abstract only [C-007]. Ref 43 concerns Al2O3 over NO2-treated hydrogen-terminated diamond [C-006], not the etched back face of a released membrane.

**Alternatives.** A passivation change could come from the lower anneal temperature, lower GaN doping or different release process.

**Standard practice.** Needs film chemistry and a split with and without SiNx (P-3).

**Strongest reading.** Si and Al precursors were applied to GaN before bonding, and Si and Al are detected at the bonded interface.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp. 7-8, Figs. S9, S12; C-006; C-007
- **Would settle it:** XPS of the 7-cycle film on GaN, and Al2O3-only against bilayer diodes processed together.
- **Summary:** A two-precursor sequence was run, but neither a SiNx layer, two distinct layers, nor improved passivation is shown.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05
- Registry changes made in this phase: none
