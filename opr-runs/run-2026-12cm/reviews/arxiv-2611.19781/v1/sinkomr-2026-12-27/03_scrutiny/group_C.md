# Group C: HERFD-XAS and electronic structure

### C-01: HERFD-XAS spectra and reference [44]

**Claim (verbatim).** "analyzing the LIII (2p → 5d) high energy resolution fluorescence detected x-ray absorption spectroscopy (HERFD-XAS) spectra [44]." (p. 3)

**Internal evidence.** The only experimental details are the two temperatures and a 0.68 eV resolution (Fig. 3 caption). No sample, beamline, emission line or processing is described.

**Literature.** The abstract of [44] is a resonant emission study of β-YbAlB4 at 2 K with a derived absorption spectrum; it does not mention YbInCu4 [C-004]. The full text was not reached.

**Alternatives.** [44] may be meant as the source of the technique; or the spectra are new and unpublished; the acknowledgments report SPring-8 experiments.

**Strongest reading.** YbInCu4 spectra at 10 and 70 K are shown; their provenance cannot be established from the paper.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3, Fig. 3 caption; C-004
- **Would settle it:** a statement of where the spectra were measured, with a methods description and the correct reference.
- **Summary:** The data behind Ufd have no usable description, and the cited paper's abstract concerns another compound.

### C-02: Calculated HERFD-XAS reproduces the evolution

**Claim (verbatim).** "the calculations reproduce the spectral evolution across the transition, including the relative energy positions of the Yb2+ (8941 eV) and Yb3+ (8947 eV) features and the small energy shift of the Yb2+ peak." (p. 4)

**Internal evidence.** Fig. 3(a): the lower peak near 8940.5 eV grows at 10 K in data and calculation, and positions agree to within a few tenths of an eV. Above 8947 eV the calculation has two well separated peaks with a deep minimum, and a strong peak near 8964 eV; the data do not. No edge continuum is included.

**Strongest reading.** Positions of the two valence features and the transfer of weight between them are reproduced; the lineshape above the main peak is not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(a)
- **Would settle it:** a calculation with continuum step and residuals.
- **Summary:** Positions and weight transfer agree; lineshape does not.

### C-03: Best agreement at 2.8 eV

**Claim (verbatim).** "The best agreement with the experimental spectrum is obtained for Ufd ≈ 2.8 eV." (p. 4)

**Internal evidence.** Fig. 3(c), where this is stated, holds only calculated curves (0 to 4 eV and 2.8 eV). No measured spectrum, residual or fit criterion appears. Fig. 3(a) shows one calculation per phase against data, not a comparison between values of Ufd.

**Standard practice.** The data overlaid on the trial values, or the fit residual against Ufd (P-10).

**Defence check (Phase 7).** Fig. 3(c) shows the lowest feature moving about 1 eV per eV of Ufd with the other parameters fixed, and Fig. 3(a) shows the 2.8 eV calculation placing it on the measured peak. Read together, a value differing by some tenths of an eV would visibly misplace that feature within this parameter set. What is missing is the display of the comparison, a fit criterion and the dependence on the other parameters (judged under C-04).

**Strongest reading.** With all other parameters fixed, 2.8 eV is the value at which the calculated peak positions match.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c)
- **Would settle it:** residual versus Ufd against the measured 10 K and 70 K spectra.
- **Summary:** Figs. 3(a) and 3(c) together select 2.8 eV for fixed other parameters; no fit criterion or overlaid scan is shown.

### C-04: HERFD-XAS yields Ufd ≈ 2.8 eV

**Claim (verbatim).** "the HERFD-XAS analysis yields Ufd ≈ 2.8 eV." (p. 5)

**Internal evidence.** In Fig. 3(c) the only clear effect of Ufd is a shift of the lowest features by about 1 eV per eV. A separation of features therefore fixes Ufd only if everything else that moves it is fixed. The core-hole potentials for the 2p final state are not stated; Ufc = 10.2 eV is given for the 3d XPS calculation only. In the usual f-count energies, the core-hole attraction and Ufd nf enter with opposite signs, so the two are correlated. No uncertainty is given.

**Literature.** L3 analyses include Ufc, −Udc and Ufd in the final state [C-007]; Ufd of about 3.0 eV has been obtained for CeO2 by this kind of analysis [C-008], so the size is reasonable.

**Alternatives.** Another 2p core-hole potential with another Ufd may fit equally well; nothing shown excludes it.

**Standard practice.** All final-state interactions stated and the correlation shown (P-9, P-2).

**Strongest reading.** With the unstated remaining parameters, Ufd = 2.8 eV is a model value consistent with the measured peak positions, and of plausible size.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3(a), 3(c); C-007; C-008
- **Would settle it:** all 2p final-state parameters, and a Ufd–Ufc error surface.
- **Summary:** A plausible model value, not a demonstrated measurement.

### C-05: DOS nearly identical

**Check.** Fig. 3(b) and its insets show nearly identical LT and HT Yb 5d DOS with a minimum near +0.5 eV. The structures used match [45] [C-009]. Functional, k-mesh and 4f treatment are not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(b); C-009
- **Summary:** Shown directly in the figure.

### C-06: Fermi level and pseudogap

**Check.** [43] concludes that the Fermi level moves out of a quasigap in the LT phase [C-002]; the abstract of [42] reports a Fermi-level shift of the conduction states across TV [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002; C-003
- **Summary:** The cited studies report such a shift.

### C-07: 0.5 eV shift has a minor effect

**Check.** In Fig. 3(a) the purple and green curves nearly coincide. This is a null result: it shows the spectra do not constrain the Fermi-level position, so they neither support nor test the reconstruction.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(a)
- **Summary:** The calculated difference is small, as stated.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-04
- Registry changes made in this phase: none
