# Phase 3: Group B, Devices and one-photon photocurrent

### B-01: 1PA-induced photocurrent

**Claim (verbatim).** "Here we report one-photon absorption (1PA) and two-photon absorption (2PA) induced photocurrents in CuScP2S6" (Abstract (1PA part))

**Internal evidence.** The lateral-device PR is flat at zero from 1.15 to about 2.1 eV and rises to 3.5 uA/W at 4.0 eV, with low scatter. This is the behaviour of above-gap photocurrent. This block judges only the 1PA part of the sentence; the 2PA part is C-01.

**Literature.** Not needed.

**Alternatives.** Heating or contact photoresponse under 3 V bias would still be light-induced current after absorption.

**Standard practice.** Dark-current handling is not described (P-5); the near-zero sub-gap level shows it does not matter at the uA/W scale. (P-5, P-7)

**Strongest reading.** Above-gap light produces photocurrent in the biased lateral device.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1a
- **Summary:** 1PA PR is near zero below about 2.1 eV and rises smoothly to 3.5 uA/W.

### B-02: Non-centrosymmetric semiconductor

**Claim (verbatim).** "establishing it as an optoelectronically-active non-centrosymmetric semiconductor." (Abstract)

**Internal evidence.** The paper shows no diffraction or SHG data. The space group Cc is taken from Refs. [3, 4]. The photocurrent data cannot substitute, because zero-bias current also arises from asymmetric contacts (D-12). "Optoelectronically active" is established by B-01.

**Literature.** Neither [3] [C-007] nor [4] [C-008] was opened, so what they show about the space group is not known to this review.

**Alternatives.** SHG can arise from surfaces, strain or local Cu disorder without a bulk non-centrosymmetric space group.

**Standard practice.** A space-group change for a known compound normally comes with the refinement data. (P-9, P-16)

**Strongest reading.** The crystals absorb light and give photocurrent.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: I, p. 2
- **Would settle it:** The single-crystal refinement (with twinning and disorder tests) and polarization-resolved SHG of these crystals, shown in the paper.
- **Summary:** The symmetry evidence is all in two cited works that were not read; the paper shows none.

### B-03: Lateral I-V: Schottky contacts and traps

**Check.** The curve is non-ohmic, which fits blocking contacts. The quasi-periodic 100 pA excursions between -4 and 4 V are read as trap charging from a single sweep; range or instrument effects are not excluded.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b
- **Would settle it:** Repeated sweeps at several rates and the dark current against time.
- **Summary:** Non-ohmic and noisy, but the oscillations could also be instrumental.

### B-04: n-type Schottky from excitation position

**Check.** No currents for the two positions are shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: III.A
- **Would settle it:** The two photocurrent values or a scanning photocurrent map.
- **Summary:** The position comparison is stated but no data are shown.

### B-05: PR fit agrees with PL and reflectance

**Claim (verbatim).** "The fitted transition peaks show close agreement with those fitted in the PL and ∆R/R spectra." (III.A, p. 3)

**Internal evidence.** III.A states the Gaussian fit is "parametrized based on the electronic transitions observed in the PL and ∆R/R spectra". The PR curve has no resolved maxima below 3.3 eV, so positions of DB1 to DB4 are set by the starting parameters.

**Literature.** Not needed.

**Alternatives.** A smooth rise can be fitted by many sets of Gaussians.

**Standard practice.** Independent determination is required before agreement counts as evidence (P-18). (P-18)

**Strongest reading.** The PR spectrum can be described by components at the PL and reflectance energies.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: III.A
- **Would settle it:** A PR fit with unconstrained peak positions, or derivative spectra of the PR.
- **Summary:** The PR fit was parametrized from the PL and reflectance energies, so agreement is built in.

### B-06: Photocurrent to at least 5.0 eV

**Check.** The appendix says spectra were taken from 248 nm, but no plot shows photocurrent above about 4.63 eV.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1a; paper: Fig. 3a; paper: Fig. A4
- **Would settle it:** Plot the measured PR up to 5.0 eV.
- **Summary:** Plotted data end at 4.0 eV (1PA) and about 4.63 eV (zero bias).

### B-07: Cause of the vertical I-V asymmetry

**Check.** Fig. 1c shows asymmetric, hysteretic currents. Barrier height, interface states and trap charging can also cause it. The wording is hedged. The same asymmetry matters for D-12.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c
- **Would settle it:** A device with matched contact areas.
- **Summary:** The asymmetry is shown; contact area is one of several possible causes.

### B-08: Polarization extinction ratio

**Check.** 5.83e-4 W / 6.48e-8 W = 8997.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. A6
- **Summary:** 583 uW over 64.8 nW gives 9.0e3.

### B-09: Monochromator linewidth

**Check.** A.3 reports a Gaussian sigma < 1.75 nm and Fig. A4 shows sigma up to about 1.7 nm; FWHM = 2.355 sigma, about 4.1 nm. Panels b and c are also swapped against the caption.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: II.D; paper: A.3; paper: Fig. A4
- **Would settle it:** State whether 1.75 nm is the FWHM or sigma.
- **Summary:** The appendix gives sigma up to 1.75 nm, which is a FWHM of about 4.1 nm.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 3 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
