# Group E: Diffraction and EXAFS

### E-01: θ–2θ XRD unchanged

Same reflections in Fig. S1a and b.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S1a,b
- **Summary:** The two patterns are nearly identical.

### E-02: GIXRD shows Nb–Pt alloy

**Claim (verbatim).** "Grazing-Incidence X-ray Diffraction (GIXRD) measurements, which are more surface-sensitive, reveal weak and broadened features that do not match pure Pt or Nb phases but show partial correspondence with NbPt2 - and NbPt3 -related reflections." (SI A, pp. 23-24)

The reference labelled "Nb (mp-75)" has lines near 36.7, 42.7, 62, 74 and 78°, an fcc pattern with a ≈ 4.23 Å. bcc Nb (a = 3.30 Å, Cu Kα) has (110) 38.5, (200) 55.6, (211) 69.6, (220) 82.5°. The measured peaks near 37.5/39.5, 67.5 and 81.5° are broad and lie near several candidates, including bcc Nb (110) and (220). No bare-film GIXRD is shown. **Strongest reading:** a disordered surface layer differing from crystalline Pt.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S1c
- **Would settle it:** Replot with the bcc Nb reference, add bare-film GIXRD at the same angle, and fit the peaks.
- **Summary:** The Nb reference plotted is not bcc Nb, so the exclusion of Nb is not shown.

### E-03: Grazing incidence for surface sensitivity

**Claim (verbatim).** "extended X-ray absorption fine structure (EXAFS) spectra are collected from the Pt/NbOx /Nb film at grazing incidence, for enhanced surface sensitivity." (Results, p. 10)

Estimate (reviewer): the critical angle of Pt near 11.6 keV is a few tenths of a degree, so at 3° the beam refracts little and probes the whole 110 nm Nb film. Pt L3 is surface-specific only because Pt exists only at the top.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods p. 14
- **Would settle it:** State the computed probing depth at each edge.
- **Summary:** At 3° the beam is far above the critical angle and passes through the whole film.

### E-04: Pt is not fcc Pt

Fig. S9 shows a clear misfit (R = 0.27) across k. With the XPS alloy components and the EDX intermixing this establishes Nb–Pt alloying.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S9
- **Summary:** The fcc Pt model fails badly and an Nb neighbour is needed.

### E-05: NbPt3 dominates, conclusively

**Claim (verbatim).** "These systematic comparisons conclusively establish that the surface Nb–Pt alloy is dominated by NbPt3 , corresponding to the Pt-rich, surface-dominant Alloy-2" (Results, p. 11)

**Internal evidence.** NbPt3 has the lowest R (0.0056), but NbPt (0.0082) and NbPt2 (0.0193) are also small; NbPt is rejected for a 1.99 Å bond. The stated windows (k 3.0–14.5 Å⁻¹, R 1.6–4.1 Å) give 2∆k∆R/π ≈ 18 independent points (≈20 with +2), not 29.52; 14 free parameters would then leave 4-6 degrees of freedom. **Alternatives.** A disordered Pt–Nb solid solution, or a mix of Pt-rich phases with residual Pt, is not fitted [C-011]. GIXRD is broad and DFT predicts "amorphous or ... a combination". Pt averaged over the layer also cannot be tied to Alloy-2 alone. **Strongest reading:** the average Pt environment is Pt-rich Pt–Nb, resembling NbPt3 better than the two other ordered phases tried.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table S6; Figs. S10, S11; C-011
- **Would settle it:** State the windows that give Nind, list fixed parameters, and fit mixtures and a disordered fcc alloy.
- **Summary:** NbPt3 fits best among three ordered models; mixtures and disorder are untested and the fit is weakly constrained.

### E-06: Bond lengths

**Claim (verbatim).** "The refined first-shell bond lengths are (2.756 ± 0.001) Å for Pt–Pt and (2.781 ± 0.003) Å for Pt–Nb" (Results, p. 10; Fig. 5 caption)

The appendix itself says the errors are fit statistics and not experimental errors, which the main text omits. Precision of 0.001 Å is model-conditional.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI E, p. 45
- **Would settle it:** Quote a spread over acceptable models.
- **Summary:** Values are fit outputs for one model; the errors exclude model dependence.

### E-07: Nb bulk intact and alloying confined

**Claim (verbatim).** "The excellent fit quality (low reduced χ2 and R-factor) confirms that interfacial alloying is confined to the near-surface Pt/Nb region" (Fig. S12 caption, p. 45)

The fit shows most Nb is bcc. About 6 nm of 114 nm reacted (≈5 %) would barely change it, so confinement follows from STEM (Figs. 2, 5a), not from this fit.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S12; Methods p. 14
- **Would settle it:** Nothing further needed beyond rewording.
- **Summary:** A bulk-averaging Nb edge cannot locate a few-nm alloy; STEM does.

## Group E summary

- Verdicts: 2 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04
- Registry changes made in this phase: none
