# Group E: Calculated spectra against experiment

### E-01: Agreement of calculation with experiment (L3 and symmetry)

**Claim (verbatim).** "The calculated REXS intensity spectra for LCP and RCP x-rays … are shown in Figs. 4(a)– 4(d) as dashed lines. These spectra are in good agreement with the experimental observations." (Sec. VI, pp.7-8)

**Internal evidence.** At L3 the calculation reproduces the positive ΔI near 710.5 eV, the negative dip near 712 eV and the split RCP peak. It misses the positive lobe near 712.7 eV and has extra structure below 709.5 eV. No goodness of fit or parameter scan is given, and Fig. S3 shows that 0.5° changes in O positions change the L3 dichroism strongly. **Strongest reading.** Qualitative agreement at L3 and in symmetry.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(a)-(d)
- **Would settle it:** A fit with stated parameters and residuals.
- **Summary:** L3 line shapes, the ±Q relation and the sum spectra agree qualitatively; L2 is treated in E-02.

### E-02: Agreement at the L2 edge

**Claim (verbatim).** "These spectra are in good agreement with the experimental observations." (Sec. VI, p.8 (the L2 edge))

**Internal evidence.** Read from a 300 dpi crop of Fig. 4(c) at +QF: measured ΔI ≈ +0.55e3 near 723.5 eV as one positive lobe; calculated ≈ -0.45e3 there, flanked by +0.2e3 (721.5) and +0.25e3 (724.7). The -QF curves show the same conflict mirrored. Fig. 4(a) shows it too: measured LCP exceeds RCP at 723.5 eV, calculated RCP exceeds LCP. A digitization of Fig. 8(b) through Eqs. (A3)-(A4) reproduces the calculated sign pattern, so this is the model itself and not a plotting slip. **Alternatives.** Energy shifts of about 1 eV do not turn a three-lobe curve into one lobe. Strain (Fig. S3) does not change the three-lobe L2 pattern in the cases shown. Saturation or background in the data is not discussed. **Strongest reading.** The calculation does not reproduce the L2 dichroism.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(c)
- **Would settle it:** Show whether any parameter set gives the single-signed L2 dichroism, or identify what else contributes there.
- **Summary:** At 723.5 eV the measured dichroism is positive and the calculated one negative.

### E-03: Only the dual modulation works

**Claim (verbatim).** "Only a dual sinusoidal modulation of spin and AMD moments gives distinct spectral line shapes for LCP and RCP incident x-rays, generating the oscillatory circular dichroism signals." (Sec. VI, p.8; App. C)

**Internal evidence.** Fig. 6 compares six structures; only (f) gives different LCP and RCP line shapes. A tilted spin modulation is not among them, but Fig. 6(a),(c) indicate that spin moments along y and z share a line shape (C-03). The z-axis amplitude used in (f) is not decomposed into spin, orbital and T_z parts (D-05). **Strongest reading.** Among the structures examined, dichroism with distinct line shapes needs a second, z-axis time-odd dipole of different line shape besides the canted spin. Naming it the AMD is judged under G-02. Fig. 6(f) shares the L2 conflict of E-02.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a)-(f), Fig. 8(b)
- **Would settle it:** Add a tilted-spin model and an operator decomposition of f_z.
- **Summary:** Holds among the structures shown; that the second dipole is the AMD rests on the undecomposed model.

### E-04: Not tied to one intermediate state

**Claim (verbatim).** "The persistence of the dichroism across the multiplet structure of the L2,3 edges indicates that it is not associated with a particular intermediate state but reflects the local magnetic symmetry of the underlying magnetic configuration." (Sec. VI, p.8)

Finite ΔI across L3 and L2 makes a single-resonance artefact unlikely. It does not by itself identify which multipole is responsible.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c)
- **Summary:** Dichroism appears at both edges and across L3.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02
- Registry changes made in this phase: the agreement sentence was split into E-01 (L3 and symmetry) and E-02 (L2)
