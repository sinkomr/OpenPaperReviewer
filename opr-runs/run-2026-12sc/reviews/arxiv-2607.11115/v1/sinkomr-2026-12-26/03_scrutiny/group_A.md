# Phase 3: Group A: Strain application and measurement

### A-01: Elastic, reversible strain confirmed in situ

**Claim (verbatim).** "Crucially, we explicitly confirmed this perfectly elastic and reversible relation in situ prior to every Tc and NQR measurement at each temperature" (End Matter, p. 6)

**Internal evidence.** Fig. 6b shows strain (from the gap capacitance) against piezo voltage, with a narrow loop and ε ≈ 0.00461 V.

**Literature.** No outside source needed.

**Alternatives.** Slip in the epoxy or a crack in the crystal would leave the capacitance relation unchanged, because the capacitor sits on the cell.

**Standard practice.** A transfer check uses a property of the sample that returns after cycling (P-15). No returned zero-strain trace is shown.

**Strongest reading.** The cell moves reversibly with voltage.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6b; paper: End Matter, Strain cell and method
- **Would settle it:** A strain gauge or optical measurement on the crystal, or a repeated Tc trace after a full strain cycle.
- **Summary:** The capacitor shows reversible cell displacement, not that the crystal deforms elastically.

### A-02: +0.90% faithfully transferred to the crystal

**Claim (verbatim).** "This in situ capacitance monitoring provides a direct and quantitative measure of the actual macroscopic deformation, ensuring that the large strain of up to +0.90% is faithfully transferred to the bulk crystal." (End Matter, pp. 6–7)

**Internal evidence.** The capacitance gives ΔL of the cell; the paper divides it by the gap or strained length. The crystal is 1.00 mm long and the gap 1.00 mm (pp. 2, 6), which leaves the glued overlap unexplained. The paper also points to the Sb(1) narrowing (p. 7, "effectively and homogeneously penetrates the sample") and to the change of 1/T1 below Tc (p. 3); both show that the crystal responds, neither gives the size or uniformity of the strain.

**Literature.** Ref. [35] used a finite-element model of its glued crystal and found the average sample strain to be 0.9 of the apparatus strain [C-002]; the factor depends on geometry and cannot be carried over.

**Alternatives.** Partial transfer through the glue, strain gradients along and through the 80 μm plate, or unstrained parts under the epoxy inside the coil would each give a smaller or non-uniform strain.

**Standard practice.** P-15 and P-16: no transfer model, no uncertainty on ε, no homogeneity test. Sb(2) frequencies and widths do not change at all (Fig. 7), which gives no independent gauge. The shift of the ac-χ onset (Fig. 1) shows that some strain does reach part of the crystal.

**Strongest reading.** Some strain reaches at least part of the crystal; +0.90% is the nominal cell value.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: End Matter, Strain cell and method; C-002
- **Would settle it:** A finite-element transfer factor for this mounting plus a sample-level strain or homogeneity measurement.
- **Summary:** A sensor across the cell gap cannot show how much strain reaches the crystal or how uniform it is.

### A-03: Sb(1) narrowing is evidence of CDW detwinning

**Claim (verbatim).** "this symmetric line narrowing provides compelling microscopic evidence for the detwinning of the CDW domains" (End Matter, p. 7)

**Internal evidence.** Sb(1) FWHM falls from about 0.115 to 0.09 MHz at −0.46 and +0.90% (Fig. 7d). The Sb(2) widths are flat (Fig. 7b).

**Literature.** No source opened bears on this.

**Alternatives.** Relief of residual glue or cooling strain, or a change between runs, could narrow the line. The text also says the line stays sharp after strain is released (SM Sec. 3, not available), so the broad zero-strain point depends on the order of measurement, which is not stated.

**Standard practice.** A before-and-after zero-strain pair would test it.

**Strongest reading.** Uniaxial strain of either sign is accompanied by a narrower Sb(1) line, which also shows that the cell acts on the crystal.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7b, 7d
- **Would settle it:** Domain imaging or a repeated zero-strain spectrum before and after straining.
- **Summary:** A 20% narrowing of one line fits domain alignment but does not single it out.

### A-04: T1 from I = 5/2 recovery fit

**Check.** Standard saturation-recovery analysis, also used in Ref. [19] [C-001]. No curves are shown, so single-T1 behaviour below Tc cannot be checked here (noted in Methods).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard procedure for this nucleus; recovery curves are not shown.

## Group A summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
