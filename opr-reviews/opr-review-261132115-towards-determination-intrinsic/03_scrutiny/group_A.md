# Group A: Sample, setup and fitting model

### A-01: Orthorhombic phase and exciton energy of similar samples

**Check.** Cited to similar crystals. Ref. [4] (opened as arXiv preprint, C-001) reports an orthorhombic low-temperature phase and EX = 1.636 eV for an inverse-temperature-crystallized MAPbI3 crystal of 30 µm; the present 15.9 µm crystal is not characterized structurally here, which is a note (P-34), not a reason to doubt a standard property of the compound. The PL maximum below EX is visible in Fig. 2(b).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-02: Homodyne detection allows fixed-field acquisition and low probe power

**Check.** Homodyne detection of SN at low power is established (cited [23]–[28]); the paper works down to 7 W/cm2 (about 25 µW for a 21 µm FWHM spot), against 8 mW in the self-homodyne experiment of Ref. [7] (C-002). Fixed-field acquisition is shown (spectra at single fields in Figs. 2–8).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-03: Two zero-frequency Lorentzians are needed and are field independent

**Claim (verbatim).** "two zero-frequency contributions with Lorentzian shape, need to be taken into account (red and lilac curves in Fig. 2(c)). These contributions do not depend on the magnetic field, but are power and detection energy dependent. Their origin is not very clear" (Sec. III, p. 4)

**Internal evidence.** Fig. 2(c) shows a broad low-frequency background extending beyond 300 MHz that the three Voigt lines cannot account for, so some background term is needed. That the two terms are field independent, and power and energy dependent, is asserted; no figure shows them against B, P or Ep. Their amplitudes are not tabulated.

**Literature.** Ordinary SN practice removes field-independent background by a reference spectrum (e.g. zero field or a field shifting the line out of the window) [C-010]; the paper instead fits it.

**Alternatives.** Generation–recombination noise, laser intensity noise leaking through the 1/1000 polarization extinction, or electronic 1/f-type background would all give field-independent low-frequency terms. The paper lists these possibilities itself; nothing distinguishes them, which matters because the terms overlap the hole lines (B-02).

**Standard practice.** P-11, P-29, P-42: a measured background spectrum is normally shown or subtracted. Not done; optional for the claim's first part, needed for the field-independence statement.

**Strongest reading.** The fit model needs a broad low-frequency background, represented by two Lorentzians of unclear origin; their field independence is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, Fig. 2(c); C-010
- **Would settle it:** spectra at two or more fields with the zero-frequency terms' fitted amplitudes and widths plotted against B, or a subtracted reference spectrum.

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03 (background terms enter every fit; B-02, E-02)
- Registry changes made in this phase: none
