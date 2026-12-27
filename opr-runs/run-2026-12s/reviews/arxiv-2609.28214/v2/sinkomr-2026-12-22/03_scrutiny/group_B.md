# Group B: Ionic motion

### B-01: quadrature diffraction response

**Claim (verbatim).** "From these data, a clear ±π/2 phase shift is observed between the orthogonal diffraction responses for the two helicities of THz excitation, which is a direct observation of circular (elliptical) ionic motion" (p.6, Fig. 2a)

**Internal evidence.** Fig. 2a: (203) and (023) oscillate with a quarter-period offset whose sense reverses with helicity (dotted-line offsets about 0.07 ps against a period near 0.26 ps). The two reflections track x and y displacements. Error bars are small against amplitudes of 0.6 to 1.4%.

**Literature.** Mankowsky et al. use the same two reflections in SrTiO3 [C-004].

**Alternatives.** Noise or a timing artefact cannot reverse the lead-lag with helicity while both peaks are recorded together.

**Standard practice.** Fits are phenomenological (P-2). The motion is strongly elliptical (amplitude ratio about 2:1), as the claim's parenthesis allows.

**Strongest reading.** Elliptical in-plane motion whose handedness follows the drive during the pulse.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a; C-004
- **Summary:** Quadrature with helicity-reversing sense is visible in the data.

### B-02: fitted phonon frequencies

**Claim (verbatim).** "The fitted frequencies are approximately 3.8 and 4.4 THz along the a- and b-axes, respectively." (p.6, ED Fig. 3)

**Internal evidence.** ED Fig. 3 reports f_a 3.8 and f_b 4.4 THz from a global damped-oscillator fit, with no uncertainties. The fit does not reproduce amplitudes: for b under σ− the data reach about -0.021 against about -0.012 fitted; for a under σ+ about -0.023 against -0.017. Data per axis differ between helicities by factors of about 1.5 to 1.8 while the plotted film field has a similar peak (about 300 and 160 kV/cm), though its waveform differs somewhat. If a and b lay along the two linear pulse polarizations (not stated), a linear oscillator with only a relative delay would not do this. The carrier-envelope curves in Fig. 2a have (023) maxima spaced about 0.26 ps (near 3.9 THz), not 4.4 THz.

**Literature.** [19] value for the film near 4.5 THz could not be checked [C-012]. Bulk TO2 is 20 meV, about 4.8 THz [C-003].

**Alternatives.** Cross-axis coupling, drive axes not aligned with a and b, anharmonicity, or drift between helicity runs; none is discussed in the material supplied.

**Standard practice.** Fit uncertainties, residuals and the cause of the amplitude mismatch (P-13, P-4).

**Strongest reading.** A mode response near 4 THz on each axis; the values are model parameters of a fit with visible residuals.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 3; Fig. 2a
- **Would settle it:** A fit with residuals, parameter uncertainties and an account of the helicity-dependent amplitudes.
- **Summary:** Fit misses amplitudes by up to about 1.8 times; no uncertainties.

### B-03: no appreciable TO1 contribution

**Check.** The two-mode fit is only in the Supplemental.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.6
- **Would settle it:** The two-mode fit with amplitudes and uncertainties.
- **Summary:** Evidence is in the missing supplement.

### B-04: oxygen carries no angular momentum in TO2

**Claim (verbatim).** "the TO2 mode which we assume to excite here does not have an angular momentum contribution from oxygen" (p.11)

**Internal evidence.** Fig. 2b has only one oxygen site moving along x, so no oxygen site has both x and y motion. This reproduces Table I of Ellis et al. [C-003], where the other two oxygen sites have zero TO2 displacement. Fig. 2b labels these values in Å; the source gives them in units of the lattice constant.

**Literature.** The vector is a shell-model calculation for cubic bulk EuTiO3 [C-003]. Cubic symmetry allows a nonzero displacement on the other two sites; the zero is a result of that model. In SrTiO3 soft mode, oxygen carries about 90% [C-004].

**Alternatives.** A film eigenvector (strained, non-cubic) with nonzero perpendicular-oxygen motion would give oxygen angular momentum.

**Standard practice.** A sensitivity test with a first-principles eigenvector for the strained film (P-14).

**Strongest reading.** Within the adopted model eigenvector, oxygen carries none.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; C-003
- **Would settle it:** First-principles TO2 eigenvector for the strained film and the moment recomputed with it.
- **Summary:** True for one shell-model eigenvector; presented as a property of the mode.

### B-05: classical ionic moment

**Claim (verbatim).** "we obtain a classical ionic magnetic moment of 3 × 10−8 µB per unit cell, averaged over the magnitudes for the two helicities of the drive" (p.6, Fig. 2c)

**Internal evidence.** Recomputed from Fig. 2c with Eq. 1: (4/47.87)(0.62e-3) + (2/151.96)(0.27e-3), divided by 1822.9, gives 3.0e-8 µB. This agrees with the text. It uses formal charges (+4, +2); Born effective charges would raise the Ti term. No uncertainty is given; the diffraction amplitude mismatch (B-02) and the eigenvector choice (B-04) suggest a factor of a few.

**Literature.** The expression is the standard classical one [C-002].

**Alternatives.** Another mode assignment changes the value (B-06).

**Standard practice.** Uncertainty and effective-charge choice should be stated (P-13, P-14).

**Strongest reading.** A classical moment of order 1e-8 µB per cell under the stated assignment, many orders below the XMCD bounds.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, Eq. 1
- **Summary:** Arithmetic reproduces; good as an order of magnitude.

### B-06: TO1 alternative estimate

**Check.** 3e-8 times 300 is 9e-6, consistent with 'order 1e-5'. The factor itself is derived only in the Supplemental.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.11
- **Would settle it:** The TO1 structure-factor inversion.
- **Summary:** The factor of 300 cannot be checked.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-04, B-05
- Registry changes made in this phase: none
