# Group B: experiment and methods

### B-01: crystal growth and check

**Check.** Routine floating-zone growth and Laue check; no Laue pattern, mosaic width or composition data are shown, which would be good to have. Nothing in the data suggests a problem with the crystal.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II
- **Summary:** Routine statement of preparation.

### B-02: resolution-convoluted fitting

**Claim (verbatim).** "The experimental spectra were fitted using resolution-convoluted models implemented in the Python packages TasVisAn and InsPy." (p. 4)

**Internal evidence.** Fitted curves are drawn in Figs. 1 and 3. The line shape, background, number of peaks, constraints and fit ranges are not given, nor whether widths are intrinsic (P-2, P-8, P-21). In several 650/750 K transverse scans (Fig. 1b,c, q = 0.4, 0.5) the data lie systematically above the curve from about 2 to 7 meV and below it above about 13 meV, so the background does not describe the data.

**Literature.** The cited packages are for resolution convolution of triple-axis data [C-017].

**Alternatives.** A sloping or temperature-dependent background, if absorbed imperfectly, changes fitted areas and widths of the broad 11–13 meV feature.

**Standard practice.** State the model and background and show that results survive other choices (P-9).

**Strongest reading.** Spectra were fitted with peak models that follow the main features; the parameter values depend on unstated choices.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II; Fig. 1b,c
- **Would settle it:** the fit function, parameters and residuals for every scan.
- **Summary:** Model and background are unstated and visibly miss some high-temperature scans.

### B-03: phonon calculation

**Check.** VASP finite-displacement phonons with Phonopy are standard, and Fig. 5 shows the result. Magnetic order, supercell, relaxed lattice and treatment of the Er 4f electrons are not stated (P-24); agreement with the data is judged in F-08.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II; Fig. 5
- **Summary:** The calculation is shown, though its inputs are incomplete.

## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03
- Registry changes made in this phase: none
