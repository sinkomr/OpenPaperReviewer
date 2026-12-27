# Group A: Samples, measurement and data reduction

### A-01: nearly ideal 1D chain

**Check.** The claim is background taken from earlier work [66]-[69], which this review did not open (record of [65] only checked). The paper's own data support it: Figs. 1b and 3b show a two-spinon continuum within the J = 250 meV bounds with no visible dispersion perpendicular to the chain being needed. The weak interchain coupling is stated in the paper for the effect it has on the physics, not tested.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** standard property of Sr2CuO3, consistent with the measured continuum; cited sources not opened

### A-02: surface checked by XAS

**Check.** SM Fig. 1 shows one XAS spectrum (theta = 63 deg) with a single strongly dichroic Cu L3 peak and a Lorentzian fit; SM S1 argues that extra peaks would appear in an over- or under-oxidised surface. How often the check was done, and for which cleaves, is not stated (the Methods say the XAS was monitored). Routine and adequate for the purpose.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** one XAS spectrum with clean dichroism is shown; monitoring is stated

### A-03: two-spinon continuum visible at 35 meV resolution

**Check.** Fig. 3a shows an elastic peak of fitted width sigma = 13 meV (SM S2C), which is a FWHM of about 31 meV, consistent with 35 meV. Fig. 3b shows the continuum following the J = 250 meV bounds (the lower edge at q = 0.25 r.l.u. is (pi/2) J |sin 2 pi q| = 393 meV, which matches the dashed line at about 0.4 eV). The observation is plain.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** continuum and resolution are visible in Figs. 1b, 3a, 3b

### A-04: self-absorption correction and d-d intensity normalisation

**Claim (verbatim).** "we first correct for self-absorption [95] and normalize each spectrum to the expected angle-dependent intensity of the nondispersing d3z2−r2 orbital, calculated within a single-site cluster, thereby accounting for variations of beam footprint and collection efficiency with sample angle" (Sec. V, p. 4-5)

**Internal evidence.** SM Fig. 2 plots the integrated d(3z2-r2) intensity (2.85 to 3.5 eV) against the atomic-model curve. Read at 200 dpi and re-read at 800 dpi in Phase 7 (+/-0.005 in intensity units, about 3%): the corrected data scatter around the curve by about +/-0.02 (10 to 15%); at q = +0.45 to +0.50 the corrected data are 0.15 to 0.17 against a curve of 0.16 to 0.18 (0 to 15% below it), and at q = +0.51 to +0.52 about 0.15 against about 0.19 (about 20% below); at q = -0.45 to -0.38 the corrected data are 0.175 to 0.19 against a curve minimum of 0.15 (10 to 25% above it); the raw to corrected factor is about 1.4 at q = +0.5 to +0.52 (raw 0.10 to 0.125, corrected 0.15 to 0.17) and about 1.0 at q = -0.5 (0.18 to 0.185). The text says the agreement is good with "some variations only at large momentum transfers ... where either the incoming X-rays or outgoing X-rays are quite grazing". Those are the momenta of the headline value. SM S2B says the spectra are normalised "to the calculated intensity" of the d-d line, so the residual in SM Fig. 2 is either the factor the normalisation applies or an unexplained mismatch; in both cases the point-to-point scatter of about 10% is not carried into the error bars.

**Literature.** [95] (the self-absorption correction) was not opened.

**Alternatives.** A mismatch of 15 to 25% at |q| near 0.5 could come from alignment (the paper says so), from the atomic model for the d-d line (single site, a fixed crystal field), or from a q-dependent phonon or orbiton background in the 2.85 to 3.5 eV window. Nothing in the paper separates these.

**Standard practice.** An intensity calibration across angles normally carries a stated uncertainty that is propagated (P-4, P-5, P-25). Here none is propagated: the nQFI error bars hold Poisson errors only.

**Strongest reading.** The calibration is sound to about 10 to 15% over most of the zone and departs from the model by up to about 20 to 25% near the zone boundary on both signs of q, where nQFI scales linearly with it. A 15% change takes 6.07 to between 5.2 and 7.0.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SM Fig. 2 and its text; paper: Fig. 3c and Fig. 4c captions (error bars)
- **Would settle it:** a systematic uncertainty from this normalisation (for example the spread of the d-d ratio at |q| > 0.4) carried into the nQFI error bars
- **Summary:** calibration agrees to about 10-15% and departs by up to 20-25% near the zone boundary; the uncertainty is not in the error bars

### A-05: elastic and phonon subtraction leaves the two-spinon continuum

**Claim (verbatim).** "After fitting and subtracting the elastic and phonon contributions, the remaining signal is the two-spinon continuum" (Sec. V, p. 5)

**Internal evidence.** SM S2C: four Gaussians (quasielastic, 26 meV and 61 meV phonons, a multiphonon band), shared positions and widths, free amplitudes per spectrum. The paper states that the features are "energetically well-separated from the 2-spinon continuum" only for "0.12 <~ |q| <~ 0.4 r.l.u."; outside that range the widths are held at values from the well-separated momenta. The headline momenta (|q| = 0.48 to 0.5) are outside it. For J = 250 meV the continuum's lower edge is (pi/2) J |sin 2 pi q|: 49 meV at q = 0.48 and 7 meV at q = 0.497 (calculation), against an elastic line of sigma = 13 meV, phonons at 26 and 61 meV and a resolution of 35 meV. Fig. 3a at q = -0.48 shows the spinon peak at about 0.07 eV, on top of the 61 meV phonon.

**Literature.** Hauke et al. [38] note that finite resolution, and a limited frequency range, give a lower bound to the QFI [C-001]. The sign of the effect is therefore in the authors' favour for missing weight, not for weight wrongly assigned to the spin response by an under-fitted phonon or elastic tail.

**Alternatives.** Part of the weight near 0.06 to 0.1 eV at q = -0.48 may be the phonon or the elastic tail; and spin weight below about 40 meV may be assigned to the elastic line. The first inflates nQFI, the second deflates it. The phonon amplitude is a free parameter at each q, so it is not fixed by the data at the zone boundary.

**Standard practice.** Show the result for more than one fit model (P-11) and show raw and fitted spectra at the key momentum (P-10): Fig. 3a does show the fit at -0.48 but no alternative fit.

**Strongest reading.** The subtraction is well constrained for 0.12 < |q| < 0.4 and plausible, not tested, at the zone boundary.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SM S2C text and SM Fig. 3; paper: Fig. 3a, q = -0.48; C-001
- **Would settle it:** the nQFI at |q| >= 0.45 recomputed with the phonon amplitude fixed from a physical model, with different elastic-line shapes, and as a cumulative integral versus an energy cutoff
- **Summary:** subtraction is well constrained only for 0.12 < |q| < 0.4, and the headline momentum lies outside that range

### A-06: four-spinon weight excluded

**Check.** The weak 0.5 eV intensity near q = 0 sits above the two-spinon band in Fig. 3b and is assigned to four-spinon states by the cited work [73], [97] (not opened; the Phase 1 record check of both matched). Excluding it changes the sum-rule normalisation (C-07) but not the zone-boundary value directly. At q = 0.5 the four-spinon weight lies within the two-spinon band and is not separated. The claim as made is a plausible assignment.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** assignment is plausible and follows the cited work; its effect on the scale is discussed under C-07

## Group A summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04, A-05 (used by D-01, E-03, C-07)
- Registry changes made in this phase: none
