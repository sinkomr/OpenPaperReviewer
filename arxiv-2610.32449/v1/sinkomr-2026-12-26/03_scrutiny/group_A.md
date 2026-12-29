# Phase 3: Group A: Samples, structure and spectroscopy

### A-01: single-phase BCC

**Check.** Fig. 1a shows the BCC reflections with a small residual and no visible extra peaks; a = 3.3257(2) Å. A lab XRD pattern would miss minor phases of a few percent, and Le Bail fitting does not test site occupancies (P-4). The text says Le Bail and the caption Rietveld.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** XRD supports a single BCC phase at laboratory-XRD sensitivity.

### A-02: Vegard estimate

**Check.** Recomputed with bcc-element lattice constants recalled from handbook data and not checked in this run [C-008] (Nb 3.30, Ta 3.31, high-temperature Ti 3.28, Hf 3.61 Å): about 3.34 Å, 0.5 % above the measured value.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The Vegard estimate is reproducible to the stated precision.

### A-03: homogeneity and stoichiometry

**Claim (verbatim).** "Structural characterization confirms the formation of a homogeneous single-phase body-centered cubic structure with a nearly stoichiometric elemental distribution." (Conclusion)

**Internal evidence.** EDS maps (Fig. 1c) look uniform. The measured composition is Nb0.46Ta0.27Ti0.12Hf0.16 against nominal 0.45/0.25/0.15/0.15: Ti is 0.03 low, a 20 % relative deficit, and the four values sum to 1.01. No EDS uncertainty is given.

**Literature.** No outside source needed.

**Alternatives.** Ti loss on melting, or EDS quantification error; the paper separates neither.

**Standard practice.** A composition by ICP or with stated EDS uncertainty (P-9).

**Strongest reading.** Elements are uniform at the micrometre scale and Nb, Ta, Hf are near nominal; Ti appears deficient.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.4 EDS composition
- **Would settle it:** ICP analysis of the ingot.
- **Summary:** Ti is 20 % below nominal by the paper's own EDS.

### A-04: Table I parameters

**Claim (verbatim).** "To assess the thermodynamic stability of the alloy, various phase formation parameters are calculated and summarized in Table I." (p.4; Table I)

**Internal evidence.** Recomputed from the nominal composition: ΔSmix = −R Σ c ln c = 1.275 R, not 1.24 R; VEC = 0.45·5 + 0.25·5 + 0.15·4 + 0.15·4 = 4.70, not 4.73. Ω = Tm ΔSmix/|ΔHmix| with the table's own ΔS and ΔH and recalled handbook melting points (Tm ≈ 2.73 kK, not checked, [C-008]) is 2727×1.24×8.314/3290 ≈ 8.5, not 78.03. The table value would need Tm ≈ 25,000 K, so the conclusion does not depend on the recalled melting points. The stated ΔHmix criterion is "≈0" while the value is 3.29 kJ/mol.

**Literature.** No source was opened for the pair enthalpies, so ΔHmix is not re-derived.

**Alternatives.** A different Tm or ΔH convention could shift Ω by tens of percent, not by a factor of nine.

**Standard practice.** State inputs and formulae (P-3).

**Strongest reading.** The parameters still fall in single-phase ranges (Ω > 1.1, δ < 6.6 %), and XRD shows one phase.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I; composition p.4
- **Would settle it:** The inputs used for Ω.
- **Summary:** Ω, ΔSmix and VEC do not follow from the stated composition and table values.

### A-05: metallicity

**Check.** Fig. 2e shows a step at EF, and ρ(T) (Fig. 3a) is metallic. The caption says He II and the text 40 eV synchrotron radiation; the caption also promises black elemental-metal spectra that are not drawn.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Finite weight at EF and metallic resistivity support a metal.

### A-06: spectral weight 0.71

**Claim (verbatim).** "The spectrum exhibits finite intensity at EF , with the corresponding spectral weight estimated to be approximately 0.71." (p.4)

**Internal evidence.** No definition, normalization, unit or uncertainty is given for "0.71"; the text refers to a normalized intensity over 0–2 eV.

**Literature.** [48] not opened.

**Alternatives.** The number depends on background and normalization choices.

**Standard practice.** A stated formula and reference (P-8).

**Strongest reading.** Finite intensity exists at EF.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.4
- **Would settle it:** The integral and normalization that give 0.71.
- **Summary:** The quantity is undefined.

### A-07: Ti 2p1/2 suppression

**Claim (verbatim).** "The peak at 2p1/2 is suppressed due to surface contamination or oxide layer formation." (p.4; Fig. 2c)

**Internal evidence.** Fig. 2c spans 456–450 eV. The Ti 2p spin–orbit splitting is about 6 eV (recalled, not checked, [C-008]), so 2p1/2 of metallic Ti would lie near 460 eV, outside the window.

**Literature.** No source opened.

**Alternatives.** The peak may simply not have been recorded or plotted.

**Standard practice.** Show the full Ti 2p region (P-4).

**Strongest reading.** Ti 2p3/2 is observed; nothing is shown about 2p1/2.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c
- **Would settle it:** A spectrum covering 450–466 eV.
- **Summary:** The plotted window does not include where 2p1/2 would appear.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
