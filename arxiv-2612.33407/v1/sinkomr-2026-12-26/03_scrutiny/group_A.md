# Group A

### A-01: Single-site imaging

**Claim (verbatim).** "we use a quantum gas magnifier to image ultracold bosons in an eight-fold rotationally symmetric optical quasicrystal with single-site resolution" (Abstract; Figs. 1C, 2A)

**Internal evidence.** Fig. 1C shows separate density peaks, Fig. 2A places them on the fitted Ammann-Beenker vertices, and Fig. S5 compares one site profile with a Wannier function. SM 6.1 gives a Gaussian width of 2.2 pixels, about 0.13 lambda. Own estimate (derivation): vertex density 0.83 per (lambda/2)^2, that is 3.3 per lambda^2 [C-003], gives a tiling edge of 0.60 lambda and a short rhombus diagonal of 0.46 lambda. Even as a standard deviation, 0.13 lambda (FWHM 0.31 lambda) is below that spacing.

**Literature.** The matter-wave magnifier is established for periodic lattices [C-007].

**Alternatives.** Fit-imposed structure: the peaks are visible in images smoothed by one pixel, before any lattice fit.

**Standard practice.** Focusing, astigmatism and anharmonicity are characterised (P-3, P-12). The text does not say whether the 2.2-pixel width is a standard deviation or a FWHM.

**Strongest reading.** Sites of the quasicrystal are resolved in the central cloud; the outer region is affected by aberrations the SM describes.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1C, 2A, S5; C-007
- **Summary:** Images resolve individual quasicrystal sites.

### A-02: Magnification

**Check.** Recomputed: omega = 2 pi x 967 Hz = 6076 rad/s; omega t_TOF = 54.7, M = sqrt(1+54.7^2) = 54.7. A 0.60 lambda = 0.44 um edge maps to 24 um. SM 6 reports a fitted M of about 53, 3% lower.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. S6, SM 6
- **Summary:** Magnification follows from the stated trap frequency and TOF.

### A-03: Dephasing stage preserves occupations

**Claim (verbatim).** "It is also fast compared to the tunneling timescale [40] such that the occupations of all lattice sites remain approximately unchanged." (Sec. Quantum gas magnifier)

**Internal evidence.** A 50 us ramp to 8 Er and 100 us hold, then 50 us of Z-lattice ramp-down. SM 8 includes a real-time evolution of this stage in the mean-field simulation. No measurement varies its duration.

**Literature.** Ref. [40] supplies the Hubbard parameters [C-003]; [C-007] uses a comparable stage to remove coherence.

**Alternatives.** Redistribution during the ramp at shallow depth, where tunneling is fastest, would change the measured occupations. The simulation includes it, and agreement below 2.5 Er limits its effect at the level of the widths.

**Standard practice.** A variation of ramp and hold time would be optional here (P-14).

**Strongest reading.** Redistribution is small at the precision of the ring widths.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SM 8; C-003
- **Summary:** Stage is short and is included in the simulation.

### A-04: Lattice reconstruction

**Check.** Four phases and four affine parameters are fitted by minimising density on tiles without a site (SM 6). With hundreds of sites against eight parameters, the concentration of atoms on vertices in Fig. 2A is a real test. Affine parameters are consistent across shots at +/- 0.003.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2, SM 6
- **Summary:** Few parameters place many observed peaks on vertices.

### A-05: Phase uncertainty of 0.033 rad

**Claim (verbatim).** "This procedure results in typical uncertainties of around 0.033 radians for the fitted phases." (Sec. Quantum gas magnifier)

**Internal evidence.** The value is stated twice (p. 3 and SM 6). Neither place says how it was obtained: scatter over repeats, the spread of the elite set of the cross-entropy search, or a resampling.

**Literature.** No outside source applies.

**Alternatives.** A spread of the optimiser's final population would measure convergence, not the accuracy of the phases.

**Standard practice.** Uncertainties are quoted with their method (P-2).

**Strongest reading.** The fit is reproducible enough that sites fall on peaks; the number itself is not documented. Taken at face value it is 0.033/(2 pi) = 0.005 lambda of displacement, small against widths of 0.1 lambda.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3, SM 6
- **Would settle it:** State the procedure, or test the fit on synthetic images with known phases.
- **Summary:** No method is given for the quoted phase uncertainty.

### A-06: Site occupations from Wannier fits

**Claim (verbatim).** "we can extract the occupation of each site by fitting the measured column densities on each site with the relevant (site-dependent) Wannier function" (Sec. Quantum gas magnifier)

**Internal evidence.** SM 6.1 describes fits of convolved Wannier functions, with one PSF width fitted on central sites at 4 Er. No uncertainty of an occupation, no noise floor and no recovery test on synthetic images is given. The same PSF is used for all positions although Fig. S4 shows position-dependent distortion.

**Literature.** Wannier interpolation over configuration space follows [C-003].

**Alternatives.** Read noise, residual fringes or background assigned to weak sites would add weight far from the octagon centre and widen the measured distribution, most for the low-signal outer ring.

**Standard practice.** Validate the pipeline on images of known answer (P-14, P-6).

**Strongest reading.** Occupations can be extracted and reproduce the expected uniform filling at 1 Er; their accuracy, especially for weak sites, is not characterised.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM 6.1, Fig. S4
- **Would settle it:** Run the simulated ground state, with measured noise and PSF, through the same pipeline.
- **Summary:** Extraction is shown; its accuracy and floor are not.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-06
- Registry changes made in this phase: none
