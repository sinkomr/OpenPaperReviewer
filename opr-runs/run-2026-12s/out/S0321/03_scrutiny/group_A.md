# Phase 3: Group A: Setup, background and method

### A-01: CF scheme from earlier work

**Check.** [14] (full text) is a model study that reuses earlier measured peaks and lists calculated levels 5.79 and 13.43 meV [C-001]. The INS measurement is reported by O'Brien et al. [C-002]. The values quoted here (5.5, 12.5) match this paper's own 300 K fits better than [14]. The level scheme itself is well established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; C-002
- **Would settle it:** Cite the measurement paper and give the temperature of the 5.5/12.5 meV values.
- **Summary:** [14] is a modelling paper giving 5.79 and 13.43 meV; the neutron measurement is in earlier work.

### A-02: Er3+ ground term

**Check.** 4f11 gives S = 3/2, L = 6, J = 15/2, so 2S+1 = 4. The cited literature writes 4I15/2 [C-003, C-002]. The J value and the splitting into doublets are correct.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** C-003
- **Would settle it:** Correct the superscript.
- **Summary:** The ground term of Er3+ (4f11, S = 3/2) is 4I15/2, not 7I15/2.

### A-03: Fe ordering temperature

**Check.** Wu et al. give Fe order below 640 K [C-004, a preprint]. The difference matters here because with TN near 640 K the 650 K data are paramagnetic while the 300 K data are ordered; the paper does not discuss what that change does to the spectra.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004
- **Would settle it:** A cited value of TN for this crystal, for example from its Bragg intensity.
- **Summary:** An opened source gives about 640 K; both measuring temperatures of 650 and 750 K are then above the ordering temperature.

### A-04: CF energies overlap phonons

**Check.** Standard and consistent with the Er3+ levels of 5.8-131 meV in [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Introduction
- **Summary:** Standard statement.

### A-05: CeAl2 history

**Check.** The abstract of [1] reports two lines where one is expected [C-008]; the abstract of [2] proposes a CF-phonon bound state [C-009].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-008; C-009
- **Summary:** Abstracts of both sources agree.

### A-06: Vibronic states in spin ices

**Check.** [8] reports the bound state in Ho2Ti2O7, Ho2Ge2O7 and Ho2Sn2O7 [C-005]. The abstracts of [9] and [10] describe susceptibility and chemical-pressure studies and mention no CF-phonon coupling [C-006, C-007]. Full texts were not read.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005; C-006; C-007
- **Would settle it:** Cite [8] for all three compounds.
- **Summary:** True for all three compounds through [8]; [9] and [10] are magnetic studies whose abstracts report no vibronic state.

### A-07: Spectrometer configuration

**Check.** Routine. The final energy, monochromator, filter and energy resolution are not given, so peak widths cannot be compared with resolution by a reader (P-4).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: §II
- **Summary:** Routine description; Ef and energy resolution are not stated.

### A-08: Resolution-convoluted fits

**Claim (verbatim).** "The experimental spectra were fitted using resolution-convoluted models implemented in the Python packages TasVisAn and InsPy." (Experimental Details, p. 4)

**Internal evidence.** Curves are shown in Figs. 1 and 3 and follow the sharp peaks closely. Line shape, background form, constraints and the definitions of 'intensity' and 'width' are not given. In Fig. 1c (and q = 0.4 in 1b) the data sit above the curve over about 2-7 meV and below it over about 14-18 meV; for q = 0.5 at 750 K roughly 700-850 counts against about 600 at 2-4 meV, and about 400 against 560 at 16-18 meV. Residuals of one sign over many adjacent points are many counting errors (about 25-30 counts).

**Literature.** [16] describes the software and supports its use [C-011].

**Alternatives.** The excess could be a broad first CF excitation left out of the model, a sloping background, or paramagnetic scattering. No fit with these terms is shown.

**Standard practice.** A resolution-convoluted fit normally states the model and shows that residuals are unstructured, or tests other backgrounds (P-7, P-8).

**Defence pass.** The sentence says only how the fitting was done; §II (p. 4) states it and Figs. 1 and 3 show the fitted curves. The missing model description and the residuals are caveats on the fitted widths and intensities, not a failure of this statement; the narrowing and intensity changes used elsewhere are large compared with the misfit visible in the scans.

**Strongest reading.** The sharp TA peak positions are robust. Widths and intensities of the weak, broad features near 5 and 11-12 meV depend on an undisclosed and visibly imperfect background.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b, 1c; C-011
- **Would settle it:** Refit with a stated sloping background and a 5 meV component, and show residuals.
- **Summary:** Resolution-convoluted fits are stated and shown; the model is not described and residuals are structured, a caveat on weak broad peaks.

### A-09: Crystal check

**Check.** Routine. No Laue pattern or mosaic width is shown; no conclusion depends on it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: §II
- **Summary:** Routine statement; no pattern or mosaic width is shown.

## Group A summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
