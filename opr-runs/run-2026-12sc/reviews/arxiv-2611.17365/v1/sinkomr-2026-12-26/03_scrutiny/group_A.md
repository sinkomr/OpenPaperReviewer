# Phase 3: Group A, Dry detector and calibration

### A-01: Dry resolution and photon calibration

**Check.** The Fig. 4 inset shows separate 0, 1, 2 and 3 photon peaks at about 3.06 eV spacing, with a Gaussian fit to the zero peak. A width of 0.62 eV is consistent with the plot.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** Resolved photon peaks give a direct calibration.

### A-02: Dry collection efficiency

**Check.** Fig. 4 gives 19.19 ± 0.02 %. The quoted error is statistical; the systematic on the bias circuit (about 20 % on P0 in Table I, from the shunt resistor) may enter ECE but largely cancels in wet/dry ratios.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4; Table I
- **Summary:** Measured from the photon-peak calibration.

### A-03: Agreement with earlier devices

**Claim (verbatim).** "in line with previous measurements of similar PPDs given additional losses into the mounting glue and additional inert metal [7]" (III B, p. 3)

The text of arXiv:2603.17964v1 was searched for a collection efficiency and none was found; it says its detector sets have similar aluminium coverage and phonon dynamics to earlier ones [C-009]. No earlier ECE value is given in the paper either, so the comparison cannot be checked from what is cited. Nothing else rests on it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: III B; C-009
- **Would settle it:** The earlier ECE value and where it is reported.
- **Summary:** The cited paper shows no ECE to compare with.

### A-04: Linearity check

**Claim (verbatim).** "Sensor linearity was confirmed by stability of OF’s χ2 goodness-of-fit metric over the range of amplitudes." (III B, p. 3)

A stable χ² shows that the pulse shape does not change with amplitude. It does not by itself show that amplitude is proportional to energy: a gain compression that preserves shape would pass. The 61 eV dry peak sits at about 12 eV collected, and no amplitude-versus-intensity plot is shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: III B
- **Would settle it:** Mean amplitude against relative laser intensity in the dry state.
- **Summary:** χ² tests shape invariance, not amplitude linearity.

### A-05: Earlier resolutions

**Check.** arXiv:2603.17964v1 lists 253 ± 6 meV for a control detector [C-009]; [8] reports 361.5 ± 0.4 meV [C-008]. The number is supported by [7].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-009; C-008
- **Summary:** The figure appears in [7].

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02
- Registry changes made in this phase: none
