# Group D: Conductivity, scaling and mechanism

### D-01: Extraction of conductivities

**Claim (verbatim).** "the nonlinear conductivities (χabb and χaaa ) can be rigorously extracted from the measured I ω and V 2ω" (p. 2, SI Note 2)

**Internal evidence.** Eqs. S12-S13 follow from S10-S11. rho_a(T) is never shown, though chi_abb uses rho_a = rho_b and chi_aaa uses rho_a.

**Literature.** Not applicable.

**Alternatives.** In-plane anisotropy would rescale chi_abb.

**Standard practice.** Width, thickness, spacing and amplitude convention are absent (P-2). (P-2, P-3)

**Strongest reading.** Usable estimates under stated assumptions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Note 2
- **Would settle it:** Report dimensions, rho_a(T), rms or peak convention.
- **Summary:** Formulae are dimensionally right but rely on rho_a = rho_b and unreported dimensions.

### D-02: Plotted chi_abb values

**Claim (verbatim).** "The temperature-dependent χabb and χaaa are presented in Figs. 4(a) and Supplemental Note 8." (p. 3, Fig. 4(a))

**Internal evidence.** E_abb/E_b^2 = rho_b chi_abb. Table S1 responsivity over rho (from sigma^2 in Fig. 4(b)) gives |chi| = 0.232, 0.0108, 0.039, 0.179 A/V^2 (100 K warm, 300 K warm, 300 K cool, 400 K); Fig. 4(a) reads 0.163, 0.0075, 0.028, 0.126. Ratios 1.42, 1.44, 1.41, 1.42; 100 K cooling 1.46.

**Literature.** Not applicable.

**Alternatives.** A constant factor close to sqrt(2) is what an rms/peak convention difference would give; the paper does not say.

**Standard practice.** One convention should be used throughout. (P-9, P-10)

**Strongest reading.** The temperature dependence and signs are unaffected; the absolute scale of one set is off.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 4(a,b), 1(d), Table S1
- **Would settle it:** State the convention and correct one figure or the table.
- **Summary:** Fig. 4(a) is about 1.41 times smaller than Table S1 and Fig. 4(b) imply.

### D-03: Scaling law at high temperature

**Claim (verbatim).** "While the high-temperature transport conforms to standard scaling law" (p. 5, conclusion; Fig. 4(b))

**Internal evidence.** Refit of the vector points reproduces slopes and intercepts. In the warming fit five of seven points sit at sigma^2 = 0.9-1.1e3, so the slope is set mainly by the 380 and 400 K points (dropping 400 K changes it from -0.82 to -1.01). Cooling residuals are curved (+0.6, -0.8, +0.1 um/V).

**Literature.** The linear form is a limiting case for one scattering source or low temperature; at finite temperature the general law separates static and phonon terms [C-001]. Hall carrier density of EuTe4 changes about eight-fold between 220 and 350 K [C-003].

**Alternatives.** Domain reconfiguration and carrier-density change along the CDW loop vary chi and sigma together, without any scattering law.

**Standard practice.** Scaling normally changes scattering time at fixed electronic structure, e.g. by thickness (P-17). (P-17, P-18)

**Strongest reading.** An empirical linear correlation in the selected window.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4(b), S6; C-001; C-003
- **Would settle it:** Vary disorder or thickness at fixed temperature, or fit the multi-source law with carrier density measured.
- **Summary:** The plot is roughly linear over a chosen window; the premises that give the fit its meaning are not met or shown.

### D-04: Fit parameters

**Check.** Least squares on the points of Fig. S6 gives eta = -2.72e-4, -3.22e-4 V^-1 cm and xi = -8.2e-8, -5.1e-8, matching. The quoted errors are fit errors only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S6
- **Summary:** Reproduced from the plotted points.

### D-05: Skew scattering dominates

**Claim (verbatim).** "It indicates that the extrinsic mechanism (skew scattering) should dominate the nonlinear transport behaviors at high-temperature region." (p. 4)

**Internal evidence.** At 300 K warming sigma^2 = 0.92e3: xi sigma^2 = 0.75 um/V against eta = 2.7 um/V, so eta is 78%. From 280 to 360 K it is 75-78%. Cooling at 300 K: 60%. The slope term leads only at large sigma^2 (82% at 400 K warming, about 70% at 380 K cooling). The paper assigns eta to Berry curvature dipole and side jump and calls the intrinsic part negligibly small.

**Literature.** Du et al. [C-001] put intrinsic, side-jump and some skew terms together in the constant.

**Alternatives.** eta cannot be split into intrinsic and side-jump from this fit, and may itself contain phonon skew terms.

**Standard practice.** Compare the two terms at the temperature of interest. (P-10, P-17)

**Strongest reading.** Skew-type sigma^2 scaling dominates only near 380-400 K; near room temperature the intercept dominates, and its origin is undetermined.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S6, p. 4; C-001
- **Would settle it:** Disorder-controlled samples to separate the terms.
- **Summary:** By the paper own fit the intercept, not the skew term, is most of the signal at room temperature.

### D-06: Gapped CDW state

**Check.** Lv et al. [C-002] report a gapped Fermi surface and a maximum gap of 196(7) meV at 55 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002
- **Summary:** Matches the source.

### D-07: Berry curvature dipole negligible

**Claim (verbatim).** "the absence of a Fermi surface in this CDW-gapped state naturally dictates that the Berry curvature dipole should be vanishingly small." (p. 4)

**Internal evidence.** An argument from the T = 0 gap, which the paper itself then qualifies with thermal carriers and in-gap states.

**Literature.** Hall data show about 2e19 holes/cm^3 at 300 K [C-003].

**Alternatives.** Dipole from thermally populated band edges.

**Standard practice.** A first-principles dipole estimate would be usual. (P-5)

**Strongest reading.** Small dipole contribution is possible, not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-003
- **Would settle it:** Calculated dipole against doping and temperature.
- **Summary:** No calculation; thermally excited and doped carriers are present at these temperatures.

### D-08: Slopes and domain configurations

**Claim (verbatim).** "Since ξ represents the skew scattering coefficient, it indicates that scattering process may change due to the different configurations of CDW domains between warming and cooling processes." (p. 4)

**Internal evidence.** Slopes differ (-8.2 against -5.1).

**Literature.** See D-03 [C-001].

**Alternatives.** Carrier density differing between branches.

**Standard practice.** No domain measurement. (P-5)

**Strongest reading.** The two branches have different fitted slopes.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. S6
- **Would settle it:** As D-03.
- **Summary:** Depends on reading the slope as a pure skew coefficient.

### D-09: Low-temperature breakdown observed

**Check.** Fig. 4(b) shows the departure and sign change. The inset y ticks (±0.3) are about ten times smaller than the values they correspond to on the main axis and in Table S1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(b)
- **Summary:** The low-temperature points leave the line and change sign.

### D-10: Cause of the breakdown

**Claim (verbatim).** "at low temperatures, the domain evolution mainly involves the realignment of polarization directions across different layers. While such 180◦ polarization flips leave the in-plane mobility largely unaffected, they profoundly alter the symmetry-dependent nonlinear Hall signal" (p. 4)

**Internal evidence.** Offered as "one possible explanation".

**Literature.** No source cited for it.

**Alternatives.** Contacts, competing carriers, thermal voltages.

**Standard practice.** Not tested. (P-5)

**Strongest reading.** A hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4
- **Would settle it:** Temperature-resolved stacking diffraction against chi.
- **Summary:** No measurement of layer polarization is offered.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
