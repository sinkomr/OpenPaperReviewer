# Group B: Identification of Mg2RhH6

### B-01: First synthesis of Mg2RhH6

**Claim (verbatim).** "Here we report the first experimental synthesis of Mg2RhH6" (Abstract)

**Internal evidence.** Three lines are offered: a cubic XRD pattern with a larger volume than the cubic precursor (Sample 10), a Raman mode at 423 cm-1, and metallic, superconducting transport after laser heating (Samples 1-9). None measures hydrogen content (B-02); the Raman comparison does not hold (B-03); XRD and transport are on different samples (p. 7).

**Literature.** In the Ir analogue, heating Mg2IrH5 with hydrogen near 40 GPa gave an expanded cubic lattice identified as insulating Mg2IrH7, not Mg2IrH6 [C-001].

**Alternatives.** Mg2RhH6-x with unknown x; Mg2RhH7 (expected insulating, so not the metallic phase, but possible in the XRD sample); mixtures of phases. The appearance of a metallic, superconducting state after heating argues against the transport samples being H5 or H7.

**Standard practice.** Structure and superconductivity tied to the same sample, with the composition constrained (P-13, P-16). No prior synthesis claim was found by a web search in this run.

**Strongest reading.** Laser heating the precursor with ammonia borane produces superconducting material, and in one sample an expanded cubic lattice; Mg2RhH6 (possibly H-deficient) is a plausible assignment, not an established one.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 7, p. 13, Figs. 1c, 4; C-001
- **Would settle it:** XRD (and Raman against calculated modes) on a superconducting transport sample, with a volume-per-formula-unit comparison against H5, H6 and H7.
- **Summary:** A new superconducting phase is plausible, but its identity as Mg2RhH6 is not fixed.

### B-02: Volume expansion implies the hexahydride

**Claim (verbatim).** "the volume expands by ~2.4(0) Å3 per Mg2RhHx unit compared with Mg2RhH5-C at 38.97 GPa. This result indicates that Mg2RhH6, the theoretically predicted high-temperature superconductor, may have been synthesized." (p. 13)

**Internal evidence.** The number recomputes: the H5-C equation of state gives 214.0 Å3 per cell at 38.97 GPa, and (223.61 − 214.0)/4 = 2.4 Å3. But (i) the reflection marks in Fig. 1c correspond to about 227.5 Å3, giving 3.4 Å3 (B-06); (ii) the baseline pattern has an unexplained (200) offset worth about 3 Å3 per formula unit (A-04); (iii) the baseline matters: the fitted V0 of "H6" (285.02 Å3) nearly equals the measured ambient H5-C volume (284.52), but is 1.1 Å3 per formula unit above the H5-C fitted V0 (280.66).

**Literature.** The Ir analogue shows that an expanded cubic lattice can be the heptahydride: DFT gives 3.9% more volume for Mg2IrH7 than Mg2IrH5 at 40 GPa, about 2 Å3 per formula unit [C-001].

**Alternatives.** H7, partial H6, lattice strain, mixed phases. A volume step does not count hydrogen.

**Standard practice.** Compare with calculated volumes for each candidate composition (P-13).

**Strongest reading.** The heated sample has a cubic lattice larger than the precursor's, consistent with hydrogen uptake of uncertain amount.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 13, Fig. 1; C-001
- **Would settle it:** calculated V(P) for x = 5, 6, 7 beside the data, with uncertainties.
- **Summary:** Volume shows probable H uptake but does not fix x = 6.

### B-03: Raman mode at 423 cm-1

**Claim (verbatim).** "This mode is in good agreement with the T2g vibrational mode of [IrH6]4- reported in Ref. [32], providing consistent evidence for the formation of Mg2RhH6." (p. 13)

**Internal evidence.** The spectrum is in Fig. S3, not available.

**Literature.** Ref. 32, read as arXiv:2602.23675v1 [C-001], reports no 423 cm-1 mode and no measured spectrum of any [IrH6]4- compound. Its heated product is insulating Mg2IrH7 with [IrH6]3-, with observed peaks at 343, 1174, 1523 and 2029 cm-1 at 38.7 GPa. Its calculated Mg2IrH7 modes at 40 GPa are 310 (T2g), 1139 (T2g), 1687 and 2142 cm-1. It states that Mg2IrH6, which holds [IrH6]4-, has the same four modes at similar frequencies, with the second T2g (bending) mode about 200 cm-1 softer. So its only T2g values for [IrH6]4- are calculated, near 310 and 940 cm-1.

**Alternatives.** The authors could mean the lower T2g: 423 cm-1 is about 110 cm-1 (over 30%) above it, at a somewhat higher pressure and with a different metal. Ref. 32 quotes a spread of up to about 100 cm-1 between functionals, so this is not a good agreement and no Rh calculation is offered. Other origins (another Mg-Rh-H phase, ammonia borane products) are not tested.

**Standard practice.** Compare with calculated Mg2RhH6 (and H5, H7) spectra (P-17).

**Strongest reading.** A mode at 423 cm-1 appears after heating; it does not identify Mg2RhH6.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 13; C-001
- **Would settle it:** calculated Raman modes of Mg2RhH6 compared with the full measured spectrum.
- **Summary:** Ref. 32 has no 423 cm-1 mode; its only [IrH6]4- T2g values are calculated, near 310 and 940 cm-1.

### B-04: Indexing the heated sample as cubic Mg2RhHx

**Claim (verbatim).** "the diffraction patterns after heating became very simple, with only two distinct peaks observed. By comparing the diffraction patterns with those of Mg2RhH5-C at 43.66 GPa in Figure 1(b), the crystal structure can be indexed as the cubic phase of Mg2RhHx" (p. 13)

**Internal evidence.** Fig. 1c shows peaks near 10.1° and 16.5° and a weak one near 20.3°, matching (111), (220), (222) spacings. The (200) mark at 11.66° has no peak and the calculated curve is flat there, although Mg and Rh on these sites give a (200) intensity of roughly 0.15 of (220) for an untextured powder (this review's estimate, with form-factor coefficients from memory). The (111)/(220) ratio also differs from the untextured estimate by a factor of two to three, so preferred orientation is likely and intensities cannot test the model. No refinement statistics are given.

**Alternatives.** Another cubic metal arrangement, or a mixture.

**Strongest reading.** Peak positions are consistent with a face-centred cubic cell; the atomic arrangement is not tested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c
- **Would settle it:** the two-dimensional image and a refinement with stated texture model and residuals.
- **Summary:** Positions fit an fcc cell; intensities do not test the structure.

### B-05: Equation of state of the new phase

**Claim (verbatim).** "Equation of state fitting yields a bulk modulus B0 = 96.13(2) GPa, V0= 285.02(0) Å3." (p. 13)

**Internal evidence.** Fig. 1d has two "Mg2RhH6" points (38.97 and about 47.5 GPa) with error bars of several Å3. A second-order fit has two free parameters (V0, B0), so two points leave no degrees of freedom, and uncertainties of 0.02 GPa and zero cannot follow from them. Evaluating the quoted fit at 38.97 GPa gives 222.6 Å3, not the 223.61 Å3 quoted elsewhere.

**Alternatives.** Other (V0, B0) pairs fit two such points equally well.

**Standard practice.** More pressure points, or V0 fixed from theory and stated (P-3).

**Strongest reading.** Two volumes near 39 and 48 GPa lie above the precursor curve.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1d, p. 13
- **Would settle it:** V(P) at several more pressures with propagated uncertainties.
- **Summary:** Two points cannot give a two-parameter fit with these uncertainties.

### B-06: Lattice constant at 38.97 GPa

**Claim (verbatim).** "measures 2.0601(3) Å at a pressure of 38.97 GPa (a = 6.0697(1) Å, V = 223.61(6) Å3)" (p. 18)

**Internal evidence.** Reflection marks in Fig. 1c, measured at 600 dpi: (111) 10.10°, (220) 16.51° (±0.01°). With λ = 0.6199 Å these give a = 6.10 Å and V = 227.4 Å3. For a = 6.0697 Å they would be at 10.15° and 16.61°. The offset grows with angle as a lattice-constant difference does, not as a constant zero shift. The observed peaks (about 10.11° and 16.47°, ±0.05°) agree with the marks and stay below the positions for 6.0697 Å.

**Alternatives.** Figure and text taken from different refinements or runs; the paper does not say.

**Strongest reading.** a is about 6.07-6.11 Å.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c, p. 18
- **Would settle it:** the refinement file for Fig. 1c.
- **Summary:** The plotted reflection positions imply a lattice constant 0.6% larger than stated.

## Group B summary

- Verdicts: 0 Supported, 3 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-06
- Registry changes made in this phase: none
