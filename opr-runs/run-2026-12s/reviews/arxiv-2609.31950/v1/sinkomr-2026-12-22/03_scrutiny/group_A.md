# Group A: Sensors, reference data and fitting method

### A-01: ND sensors see reversal fields

**Claim (verbatim).** "Here we demonstrate nanodiamonds (NDs) hosting an ensemble nitrogen vacancy (NV) centers as local quantum sensors of domain-reversal stray fields in a CoFeB strip." (Abstract)

**Internal evidence.** Figs. 2b-d and 3a-b show steps in ND1 and ND2 spectra near |H| = 22-23 mT in both sweep directions. A ridge fit to Fig. 3a,b gives +35.0 and +33.4 MHz (+/-1.4) for ND2.

**Literature.** Field-driven stray-field steps seen with a positioned nanodiamond were reported before [C-003]; this bears on novelty, not on the demonstration.

**Alternatives.** A step from the microwave or optical chain would also appear in ND3 or ND5 at the same field; ND5 shows none of comparable size, so a sample-field origin is favoured.

**Standard practice.** P-3: both directions shown. P-7: one device, one sweep per direction.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2d, 3a, 3b
- **Summary:** ND1 and ND2 resonances show steps at reversal in both sweep directions.

### A-02: MOKE coercive field

**Check.** Fig. 1b switches between 20 and 22 mT on both branches. How the 0.4 mT was obtained is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1b
- **Summary:** The square loop switches near 21 mT in both directions.

### A-03: Parameter count of the fit

**Check.** 2 (D, E) + 3 (field) + 3 (y0, C, linewidth) + 2 (modulations) = 10; D, E, linewidth and two modulations are fixed, leaving |B|, theta, phi, y0, C.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: pp. 5-6
- **Summary:** Ten stated parameters less five calibrated leaves the five listed.

### A-04: Robustness of the constrained fit

**Claim (verbatim).** "We further implement a fully constrained fitting procedure for optically detected magnetic resonance spectra, enabling robust field extraction even when resonances are partially resolved." (Abstract)

**Internal evidence.** The main text gives the Hamiltonian and parameter list (pp. 4-6) but no fitted spectrum, residual, uncertainty or comparison with multi-peak fitting. 'Robust' and 'stable' are asserted; the SI is cited for justification.

**Literature.** A constrained Hamiltonian-plus-lineshape fit of this kind is described for superconductor imaging [C-007]; that supports the technique being usable, not its accuracy here.

**Alternatives.** With one strong resonance in the window at high field (as for ND5), |B| and theta can trade off; nothing in the main text shows how this degeneracy is excluded.

**Standard practice.** P-8 asks for data-model overlays and uncertainties; none are in the main text.

**Strongest reading.** A constrained fit was defined and used; its performance is not shown in the material reviewed.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp. 4-6; C-007
- **Would settle it:** A fit overlaid on spectra with few resonances in the window, with residuals and uncertainties, compared with a case where all resonances are measured.
- **Summary:** No fit, residual, uncertainty or test of robustness is in the main text; the SI was not available.

### A-05: Sensitivity value

**Check.** The value appears once, with no derivation; contrast, linewidth and count rate are not given. No conclusion rests on it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 11
- **Would settle it:** The formula and measured contrast, linewidth and count rate used.
- **Summary:** No data, formula or dwell time is given for the number.

### A-06: ND3 as field reference

**Check.** Order of magnitude: mu0 Ms t/(2 pi) = 2e-7 T m/A x 1.3e-3 A = 2.6e-10 T m; at d = 5.5 um, |Bz| = 0.047 mT, less the far edge (0.024 mT) about 0.02 mT, so a step of about 0.05 mT. Small against 0.6 mT. ND3 data are in the SI.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a
- **Summary:** At about 5.5 um from the strip the expected stray-field step is below about 0.1 mT.

## Group A summary

- Verdicts: 4 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-04
- Registry changes made in this phase: none
