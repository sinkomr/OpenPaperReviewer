# Group C: Structure at the steps

### C-01: Step height 6.3 Å vs bilayer unit 10.3 Å

**Check.** 6.3 Å is half the SrLaAlO4 c-axis (~12.6 Å) and 10.3 Å is half the La3Ni2O7-type c-axis (~20.6 Å); the arithmetic and the mismatch are consistent with standard lattice parameters (recalled, not opened in this run, so confidence is not High). The ratio 10.3/6.3 ≈ 1.63 is non-integer, so a single step cannot be absorbed by whole bilayer units.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-02: Line defects at steps "unavoidable"

**Claim (verbatim).** "making the formation of line defects at step terraces unavoidable during the initial epitaxial growth." (p.3)

**Internal evidence.** The height mismatch (C-01) requires some accommodation at each step. The paper itself then states that steps can be "locally compensated by the formation of secondary (La,Pr)2NiO4 phases" (Fig. S2a), i.e. without an extended line defect in the bilayer structure, leaving only residual strain. The text is therefore internally qualified: a defect or an accommodating phase is unavoidable, not a line defect per se.

**Literature.** Ref 29 reports step-induced extended defects in SLAO films (C-003); ref 3 notes a frequent interfacial (La,Pr)2NiO4 layer (C-002), one possible accommodation.

**Alternatives.** Accommodation by an interfacial 214 layer or intergrowth, as the paper notes.

**Standard practice.** Not applicable beyond internal consistency (P-3).

**Strongest reading.** Each substrate step must be accommodated by a structural irregularity: a line defect or a local change of phase/strain.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.3 para 5 (both sentences)
- **Would settle it:** a count, from cross-sections, of steps accommodated by line defects versus by secondary phases.

### C-03: ADF-STEM shows disrupted regions between domains

**Claim (verbatim).** "annular dark-field scanning transmission electron microscopy (ADF-STEM) directly reveals structurally disrupted regions separating adjacent crystalline domains in a bilayer nickelate film (also seen in ref. 29)." (p.3)

**Internal evidence.** Fig. 2g (5 nm scale bar) shows two laterally adjacent film domains with a column of disrupted contrast above a substrate step; the yellow box marks lost registry at the interface and a dislocation symbol marks a defect at the top. One image from an unidentified La–Pr sample is shown; S1 (more analysis) is not supplied. FIB preparation is described but whether preparation could create such contrast is not discussed (P-18); the number of steps imaged is not given (P-20). For an existence claim one clear image suffices.

**Literature.** Ref 29 reports "step edges in the substrate leading to extended defects in the film" in a superconducting La3Ni2O7/SLAO film (C-003).

**Alternatives.** FIB damage or projection overlap would not preferentially sit above a substrate step; the location argues for a growth origin.

**Standard practice.** Representativeness (P-20) matters for the mechanism claim, not for existence.

**Strongest reading.** The claim as written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g; C-003

### C-04: Disrupted regions act as superconducting weak links

**Claim (verbatim).** "Such disrupted regions can naturally act as superconducting weak links between neighboring terraces … giving rise to a strong directional dependence of the superconducting transport." (p.3)

**Internal evidence.** The step-oriented anisotropy (B-02, B-04) plus the structural disruption (C-03) make the picture consistent. No measurement probes the weak-link character: no magnetic-field dependence of the lower step, no current or I–V dependence, no Ic anisotropy (P-12). The STEM sample is not the transport device (Fig. 2a is La2SmNi2O7; Fig. 2g legend shows La/Pr).

**Literature.** The YBCO precedent (C-004) showed weak-link behaviour with field dependence as additional evidence.

**Alternatives.** A strip of material with intrinsically lower Tc (e.g. the (La,Pr)2NiO4 or strained material the paper describes, or oxygen-deficient regions at steps, cf. local oxygen variability in C-003) would produce the same resistive anisotropy without Josephson coupling. The two-region model (Group D) treats region B as a lower-Tc material and cannot distinguish the two. If the disrupted region is only 1–5 nm wide, comparable to ξab, a suppressed-superconductivity strip and a weak link become the same thing (an SNS- or SIS-like junction); the distinction matters if the regions are wider, and the width estimate is in unavailable figures (C-08).

**Standard practice.** A weak-link claim is usually supported by field-, current- or frequency-dependent signatures (P-12); here it is needed to choose between "weak link" and "lower-Tc strip".

**Strongest reading.** Step-related disrupted regions are a plausible location for the lower-temperature transition and are consistent with the anisotropy; whether they act as Josephson weak links or as lower-Tc material is not determined.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs 2d–g, 3a
- **Would settle it:** magnetic-field and current dependence of the lower step for current across vs along steps (a weak link should be suppressed by small fields and currents).

### C-05: Step weak links in ultrathin YBCO, weaker effect

**Check.** Ref 30 (C-004, full text) reports a zero-resistance temperature lowered from 81 K (along) to 66 K (across) by step faults in three-unit-cell YBCO, with almost no difference in onset; this is weaker in relative terms than the nickelate case in Fig. 2d.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-06: Steps compensated by (La,Pr)2NiO4

**Check.** The evidence is Fig. S2a, which was not supplied. Ref 3 (C-002) independently reports a frequent interfacial (La,Pr)2NiO4 layer, but not at steps specifically.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p.3 para 5; Fig. S2a not supplied
- **Would settle it:** Fig. S2a.

### C-07: Residual strain at compensated steps likely generates weak links

**Check.** The evidence is Fig. S2b,c (not supplied). The cited ref 29 links strain-dependent octahedral symmetry to electronic structure by DFT but does not measure local suppression of superconductivity (C-003, Supports in part). "Likely" is not tested.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p.3; Fig. S2b,c not supplied; C-003
- **Would settle it:** Fig. S2b,c and any measurement of local superconductivity near such steps.

### C-08: L_strain ~1–5 nm

**Check.** Stated as "estimated from Figure S1b,c and S2b,c", none supplied; no method or uncertainty is given (P-27). Fig. 2g alone suggests a disrupted width of a few nm, consistent in order but not a measurement.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p.3 para 6; Figs S1, S2 not supplied
- **Would settle it:** the lattice-rotation/spacing maps of Figs S1b,c and S2b,c with the width criterion.

### C-09: ξab ~2–3 nm from ref 1

**Claim (verbatim).** "the Ginzburg-Landau in-plane coherence length ξab ~ 2-3 nm of bilayer nickelate thin films grown on SLAO1" (p.3)

**Internal evidence.** Not measured here.

**Literature.** Ref 1 could only be read at abstract level (C-001); the abstract has no coherence length. Ref 3 (C-002, full text), from the same group on La2PrNi2O7/SLAO, gives "approximately 1.7 nm"; ref 34 (C-006) gives 5.2 nm on LAO. So values for SLAO films that could be checked lie slightly below the quoted range, of the same order.

**Alternatives.** Not applicable.

**Standard practice.** Quote the value with its source sample (P-3).

**Strongest reading.** ξab of SLAO films is of order 2 nm (1.7 nm in ref 3).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-002
- **Would settle it:** the ξab value and sample in ref 1, or quoting ref 3's 1.7 nm.

### C-10: Steps act in a Josephson-type weak-link regime

**Claim (verbatim).** "is of the same order of magnitude as the Ginzburg-Landau in-plane coherence length … indicating that individual step terraces function in a regime of Josephson-type weak links." (p.3)

**Internal evidence.** A comparison of an unverifiable barrier width (C-08) with ξab (C-09). Barrier width comparable to ξ is a condition under which Josephson coupling is possible; it does not show that coupling across the step is Josephson-like. No Josephson signature is measured (P-12).

**Literature.** Not cited beyond ref 1.

**Alternatives.** A lower-Tc strip of width ~ξ would be proximitized and give a single, smeared transition or a reduced-Tc strip; the length-scale argument cannot distinguish it.

**Standard practice.** Josephson character is usually shown by field-modulated critical current, I–V characteristics or a field-sensitive lower transition (P-12).

**Strongest reading.** The disrupted-region width, if 1–5 nm, is compatible with Josephson coupling.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-08
- **Basis:** paper: p.3 para 6
- **Would settle it:** field dependence of the lower transition or of Ic for current across steps.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: C-03, C-04 (F-01, F-03, G-01)
- Registry changes made in this phase: none
