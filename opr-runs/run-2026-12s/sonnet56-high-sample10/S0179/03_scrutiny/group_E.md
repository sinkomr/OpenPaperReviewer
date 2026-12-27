# 03 Scrutiny, group E: First-principles calculations

### E-01: The calculated structure model

**Claim (verbatim).** "A supercell structure based on the Co2MnGa was constructed by replacing 25% of the Co atoms with Mn atoms to obtain Mn1.5Co1.5Ga [Fig. 4(a)]." (p. 8; Fig. 4(a); S6)

**Internal evidence.** The model is Mn1.5Co1.5Ga; the films are Mn1.6Co1.4Ga. a = 5.77 Å is held while c changes, with no measured a. Fig. 4(a) draws mixed Mn/Co sites, so whether this is an ordered supercell or an averaged potential is unclear. Functional, k-mesh and convergence are in S6 if anywhere.

**Literature.** Intrinsic spin Hall conductivity converges slowly with k-mesh [C-017].

**Alternatives.** Not applicable.

**Standard practice.** Structure file, relaxation choice, k-mesh, convergence. (P-15)

**Strongest reading.** A nearby composition was modelled; the calculation cannot be checked from the main text.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8, Fig. 4(a); C-017
- **Would settle it:** S6 and the input files.
- **Summary:** Model details are in missing S6; composition and in-plane constant differ from, or are unknown for, the films.

### E-02: Calculated Ms within experiment

**Claim (verbatim).** "As shown in Fig. 4(b), the calculated MS falls within the experimental range shown in Fig. 1(f)." (p. 8)

**Internal evidence.** Calculated: 150, 264, 268, 269 emu/cm³. Measured: 194-367. The cubic value of 150 lies outside; the distorted values lie inside.

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** State which structures agree. (P-7)

**Strongest reading.** The calculated values for the distorted structures fall within the measured range.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 1(f), 4(b)
- **Would settle it:** Reword to the distorted structures.
- **Summary:** True for c ≥ 6.05 Å; the cubic value is below the range.

### E-03: Calculated Ms about 8 % low at 6.21 Å

**Check.** At c ≈ 6.205 Å (10 nm) the measured M_s is 294 emu/cm³: (294 − 269)/294 = 8.5 %. The 6 nm film (c = 6.16 Å, 367) differs by about 27 % and is not mentioned here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Arithmetic agrees for the 10 nm film.

### E-04: Disorder explains the 3 nm discrepancy

**Claim (verbatim).** "This discrepancy likely arises from strong structural disorder in the ultrathin film, which suppresses the effective magnetic moment." (p. 9)

**Internal evidence.** At c = 6.05 Å the calculation gives 264 against 194 measured. No disorder measurement or disordered-cell calculation is shown. The 6 nm film deviates the other way (367 against about 268).

**Literature.** Not needed.

**Alternatives.** Composition, dead layers or interdiffusion, thickness calibration.

**Standard practice.** A disorder calculation or measurement.

**Strongest reading.** The difference is unexplained.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 1(f), 4(b)
- **Would settle it:** Calculations with antisite disorder, and a dead-layer analysis.
- **Summary:** No test of the proposed disorder.

### E-05: Calculated KU agrees with experiment

**Claim (verbatim).** "Both the magnitude and the evolution of the calculated KU agree well with the experimental observations." (p. 9)

**Internal evidence.** Calculated against measured (10⁶ erg/cm³): at c ≈ 6.05 Å 1.06 against 2.2; at 6.15-6.16 about 3.1 against 3.8; at 6.21 3.1 against 3.9. The 40 nm film (c = 6.13 Å) has 1.8 where interpolation gives about 2.6-3.

**Literature.** Not needed.

**Alternatives.** Interface anisotropy and order differences.

**Standard practice.** State a tolerance and compare all five films. (P-2, P-7)

**Strongest reading.** Order of magnitude agrees, and the rise from 6.05 to 6.2 Å is reproduced for 3-20 nm; the 40 nm film does not follow.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 1(f), 4(b)
- **Would settle it:** Plot measured and calculated K_U against c for all films.
- **Summary:** Within a factor of about two for 3-20 nm; the 40 nm film does not follow c.

### E-06: Sizable SHC, enhanced without sign change

**Claim (verbatim).** "First-principles calculations reveal a sizable intrinsic spin Hall conductivity (SHC) in MCG … which is enhanced by the tetragonal distortion without changing sign." (Abstract; p. 9; Fig. 4(b))

**Internal evidence.** Fig. 4(b) gives 238, 492, about 508 and 656 Ω⁻¹cm⁻¹ at c = 5.77-6.21 Å: all positive and increasing. The tensor component and whether the unit is ħ/e or ħ/2e are not stated, and the values are quoted to five figures with no convergence test. The model is Mn1.5Co1.5Ga with uniform strain.

**Literature.** Calculated spin Hall conductivities of this order are reported for Co2-based Heusler compounds [C-012]; convergence needs very dense meshes [C-017].

**Alternatives.** Numerical noise is unlikely to flip a value of several hundred; disorder and composition could change the result and are not modelled.

**Standard practice.** Convention, component, convergence, Fermi-level sensitivity. (P-15)

**Strongest reading.** In the model used, the intrinsic conductivity is several hundred Ω⁻¹cm⁻¹, larger at larger c, with one sign.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b); C-012; C-017
- **Summary:** The computed values show it for the model; conventions and convergence are not reported.

### E-07: The SHC originates from topology

**Claim (verbatim).** "a sizable intrinsic spin Hall conductivity (SHC) in MCG originating from its topological band structure" (Abstract; p. 9; S7)

**Internal evidence.** Fig. 4(c-f) shows projected bands on one path. No Berry-curvature map or decomposition of the conductivity by k-point or band appears in the main text; Weyl points are said to be in S7.

**Literature.** Band and k-resolved decompositions are the usual way to attribute a conductivity [C-017].

**Alternatives.** Ordinary spin-orbit-split band crossings away from any topological point.

**Standard practice.** Band- or k-resolved spin Berry curvature. (P-15)

**Strongest reading.** The conductivity is calculated from the band structure; which features dominate is not shown.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c-f); C-017
- **Would settle it:** k-resolved spin Berry curvature and S7.
- **Summary:** The attribution to topology needs S7 or a Berry-curvature decomposition that is not shown.

### E-08: Spin-resolved band shifts

**Claim (verbatim).** "The majority-spin t2g and eg bands gradually shift toward lower energies, while the minority-spin bands move upward (see S7 in Supporting Information)." (p. 9; S7)

**Internal evidence.** Fig. 4(c-f) is not spin resolved.

**Literature.** Not assessed.

**Alternatives.** Not applicable.

**Standard practice.** Spin-resolved bands.

**Strongest reading.** Cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9, Fig. 4(c-f)
- **Would settle it:** S7.
- **Summary:** Spin-resolved bands are only in the missing S7.

### E-09: Fermi level meets t2g and eg at L and X

**Claim (verbatim).** "the Fermi level progressively intersects the t2g and eg manifolds at the high-symmetry points L and X, as highlighted by the white dashed circles in Figs. 4(c) to 4(f)." (p. 9; Fig. 4(c-f))

**Internal evidence.** The circled branches near L and X sit near +0.2 eV at c = 5.77 Å and reach about 0 eV at 6.05 Å. They change little from 6.05 to 6.21 Å, while the conductivity rises a further third. The circles mark single branches, and t2g and eg are not distinguished.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** Orbital-resolved bands.

**Strongest reading.** Bands near L and X move down to the Fermi level on going from 5.77 to 6.05 Å.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c-f)
- **Would settle it:** Separate t2g and eg weights.
- **Summary:** A shift is visible from 5.77 to 6.05 Å, not a progressive one through 6.21 Å.

### E-10: Prior work on t2g/eg positioning in Heusler compounds

**Claim (verbatim).** "Previous studies have shown that positioning the Fermi level within the t2g and eg manifolds in Heusler compounds favors a large SHC [38]." (p. 9)

**Internal evidence.** Used to explain why the conductivity rises.

**Literature.** [38] derives design principles for the spin Hall effect in 5d transition-metal oxides, including where the Fermi level should lie relative to mixed d bands; no mention of Heusler compounds was found in it [C-007]. Its authors say the principles may apply to other transition-metal compounds.

**Alternatives.** The authors may intend the general principle.

**Standard practice.** Cite Heusler work, or say that an oxide principle is being transferred.

**Strongest reading.** A design principle proposed for oxides may apply here.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-007
- **Would settle it:** A Heusler study, or reworded attribution.
- **Summary:** [38] is about 5d oxides, not Heusler compounds.

### E-11: Weyl points and band changes enhance the SHC

**Claim (verbatim).** "The combined effects of band structure reconstruction and the emergence of Weyl points enhance the SHC with increasing tetragonal distortion." (p. 9; S7)

**Internal evidence.** No Weyl points or decomposition are shown in the main text.

**Literature.** Tetragonal distortion moves Weyl points and changes the conductivity in Co2MnGa [C-001, C-019].

**Alternatives.** Band shifts alone.

**Standard practice.** Decomposition of the conductivity.

**Strongest reading.** Plausible; not shown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9; C-001
- **Would settle it:** S7 and a k-resolved decomposition.
- **Summary:** Weyl points and their contribution are only referred to S7.

## Group E summary

- Verdicts: 2 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 4 Cannot Evaluate
- Claims that other groups depend on: E-06
- Registry changes made in this phase: none
