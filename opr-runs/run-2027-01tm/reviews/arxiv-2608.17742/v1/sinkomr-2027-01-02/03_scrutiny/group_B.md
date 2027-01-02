# Phase 3: Group B, Feature extraction and scoring

### B-01: Automated metric extraction

**Claim (verbatim).** "we developed a suite of automated algorithms to extract physically meaningful, scalar metrics from the XRD and RHEED datasets suitable for small-data machine learning tasks" (Sec. II A, p. 3)

**Internal evidence.** Fig. 2 illustrates the cuts. Background subtraction, fit windows and the normalisation that turns pixel widths into a 0–1 penalty are not in the paper.

**Literature.** Not checked.

**Alternatives.** Not applicable.

**Standard practice.** Steps described well enough to repeat (P-5). Checklist: P-1, P-5.

**Strongest reading.** Scalar widths and a variance are extracted from RHEED and XRD.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II B; paper: Data and code availability
- **Would settle it:** Read the released code, or state window choices, background subtraction and normalisation in the paper.
- **Summary:** Implementation details are only in a repository that was not opened in this run.

### B-02: XRD width and domain size

**Claim (verbatim).** "This line-width is inversely proportional to the out-of-plane crystalline domain size and serves as a direct metric for structural coherence." (Sec. II A, p. 3)

**Internal evidence.** No instrumental width or thickness is given. A finite film thickness alone sets a size-broadening floor.

**Literature.** Scherrer relation (recall, not checked).

**Alternatives.** Strain gradients, composition spread, thickness differences.

**Standard practice.** Instrumental correction (P-3). Checklist: P-3.

**Strongest reading.** The width is a useful relative measure of structural coherence.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II A
- **Would settle it:** Subtract the instrumental width and separate size from strain broadening with two orders of reflection.
- **Summary:** Inverse proportionality holds only for size-limited broadening after instrumental correction.

### B-03: RHEED streaks and morphology

**Check.** Standard qualitative reading of streaks against spots. Streaks indicate a flat surface; they do not by themselves show the layer-by-layer mode.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II B; paper: Fig. 2(c)
- **Summary:** Standard qualitative RHEED interpretation; streaks alone do not prove layer-by-layer growth.

### B-04: Holistic score

**Claim (verbatim).** "we developed a Holistic Additive Scoring framework. This maps the multi-modal characterization data onto a continuous 0–100 scale, defined by a weighted sum of the structural and chemical sub-scores" (Sec. II C, p. 4)

**Internal evidence.** Fig. 2(a), iteration 7: r = 3.06, FWHM = 0.49°, RHEED quality 71.45%, 4.22 W. Eq. (3): S_EDS = 100·exp(−0.06²/0.5) = 99.3; S_XRD = 100·exp(−0.49²/4.5) = 94.8. Eq. (1): 0.5·71.45 + 0.25·99.3 + 0.25·94.8 = 84.2. The only point at 4.22 W in Fig. 3(b) is 71.5, equal to the RHEED quality alone. The XRD width could enter in another Gaussian form; exp(−w²/σ²) gives 83.0, still not 71.5.

**Literature.** Not needed.

**Alternatives.** "RHEED Quality 71.45%" may be a mislabelled total, or Fig. 3(b) may plot a different score. Either reading leaves the target unclear.

**Standard practice.** Reproducible target definition (P-5, P-7). The XRD term also varies little: widths of 0.3° and 0.8° score 98 and 87. Checklist: P-5, P-7.

**Strongest reading.** A weighted score was defined; which quantity the model was trained on cannot be confirmed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (1); paper: Fig. 2(a); paper: Fig. 3(b)
- **Would settle it:** Tabulate sub-scores and totals for all 21 growths and show which column was modelled.
- **Summary:** The formula is defined, but the one worked sample gives 84, not the plotted 71.5.

### B-05: Heater power as input

**Claim (verbatim).** "We deliberately utilize the substrate heater power rather than the measured substrate temperature to eliminate calibration uncertainties inherent to infrared pyrometry." (Sec. II B, p. 3)

**Internal evidence.** Asserted. A fixed heater power gives a temperature that depends on holder, substrate mounting and emissivity.

**Literature.** Not needed.

**Alternatives.** Run-to-run temperature drift at fixed power.

**Standard practice.** Temperature calibration (P-3). Checklist: P-3.

**Strongest reading.** The input is free of pyrometry error.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II B
- **Would settle it:** Log thermocouple or pyrometer readings and show power-to-temperature reproducibility.
- **Summary:** Power avoids pyrometer error but leaves mounting-dependent temperature variation.

## Group B summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
