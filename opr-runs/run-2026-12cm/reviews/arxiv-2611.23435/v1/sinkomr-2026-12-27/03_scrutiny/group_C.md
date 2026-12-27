# Phase 3: Group C, Distance dependence and transfer rates

### C-01: The formula divides the FRET rate by the radiative rate only

**Claim (verbatim).** "assuming other nonradiative rates remain the same" (p. 6)

**Internal evidence.** The text defines the denominator as the radiative rate while 'assuming other nonradiative rates remain the same'. A rate balance gives I_het/I_ref = 1/(1 + γF/(γR + γNR)).

**Literature.** Tebbe et al. use the radiative-only form after explicitly neglecting other nonradiative decay [C-005].

**Alternatives.** Not applicable.

**Standard practice.** The fit's free constant absorbs the difference, so the fitted exponent is unaffected.

**Strongest reading.** The fitted functional form is right; the constant is not γF/γR.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6
- **Would settle it:** State the denominator as the total decay rate and report the fitted constant.
- **Summary:** The formula divides the FRET rate by the radiative rate only; with other decay channels present the total rate belongs there.

### C-02: The seven plotted points are fitted by z^-4

**Claim (verbatim).** "PL quenching efficiencies of different spacer thicknesses can be fitted to a nonradiative decay that follows a ~" (p. 4, Fig. 3b)

**Internal evidence.** Refit of values read from Fig. 3b (±0.5 nm, ±0.01): sum of squared residuals 0.012 (n=3), 0.0055 (n=4), 0.017 (n=5); best n = 3.7, half distance 25 nm. The 17 nm point sits 0.05 above the curve.

**Literature.** None needed.

**Alternatives.** Other forms (exponential in z) were not tried.

**Standard practice.** No fit uncertainty or goodness of fit is given; one device.

**Strongest reading.** The data can be fitted by approximately z^-4.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Summary:** The seven plotted points are fitted by z^-4; a refit here gives an exponent near 3.7, with z^-3 and z^-5 worse.

### C-03: z^-4 is what the cited theory gives for a thin acceptor far from the donor

**Claim (verbatim).** "which is the expected scaling relationship for FRET36-38 between 2D arrays of donor dipoles (monolayer TMD) and acceptor dipoles (finite-thickness molecular crystal)" (p. 6; p. 11)

**Internal evidence.** A refit gives an exponent near 3.7 (C-02).

**Literature.** Selig et al. [C-006] average the momentum-dependent rate over thermal excitons and find e^-z at small spacing and z^-4 at larger spacing (TMD on graphene). Tebbe et al. [C-005] reproduce WS2-graphene data with those rates up to 5.8 nm. Gaudreau et al. [C-004] measure d^-4 for point emitters near graphene.

**Alternatives.** An acceptor thick compared with z would tend to z^-3. A slab estimate made here for 5 to 10 nm of FTBQS gives local exponents of 3.3 to 3.7 at 12 to 30 nm, compatible with the data.

**Standard practice.** The FTBQS thickness of the stepped device should be stated (P-15).

**Strongest reading.** As written, for a molecular flake that is thin compared with the spacer.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; C-004; C-005; C-006
- **Summary:** Cited theory and experiment give z^-4 for two-dimensional acceptors at larger spacing, matching the fit; the flake thickness that would fix the exact exponent is not stated.

### C-04: No estimate links exciton radius to the distance law

**Claim (verbatim).** "The larger spatial extent of the donor TMD dipoles can also contribute to the long FRET decay range" (p. 6)

**Internal evidence.** No calculation.

**Literature.** Zipfel et al. [C-007] give rms radii of about 2 nm (ground) and 5 to 8 nm (first excited state) in WS2; excited states are not what emits in room-temperature MoS2 PL.

**Alternatives.** Momentum-space effects (C-03) are a more direct route.

**Standard practice.** Needs a model.

**Strongest reading.** A hedged suggestion.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6; C-007
- **Would settle it:** A transfer calculation with finite exciton size.
- **Summary:** No estimate links exciton radius to the distance law; the cited source gives radii only.

### C-05: The A/B intensity analysis is only in Fig

**Claim (verbatim).** "Considering the additional nonradiative rates to be the FRET rate, we can obtain an upper bound estimate of the FRET timescale to be 37 ps" (p. 6)

**Internal evidence.** The text gives the logic but not the ratios or the hBN thickness of the device.

**Literature.** The B-exciton lifetime below 2 ps is attributed to ref. 46; the preprint version read [C-009] does not state it in the passages searched.

**Alternatives.** Unequal B-exciton quenching or relaxation changes would alter the bound.

**Standard practice.** The inputs should be in the main text.

**Strongest reading.** Cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 6
- **Would settle it:** Supply Fig. S1 with the fitted ratios.
- **Summary:** The A/B intensity analysis is only in Fig. S1, which is not available.

### C-06: ħ/10 meV is 66 fs, and treating the whole excess width as transfer giv

**Claim (verbatim).** "We can therefore infer a lower bound estimate of FRET time to be ~70 fs" (p. 7)

**Internal evidence.** 6.58e-16 eV s / 0.010 eV = 66 fs. Other contributions to the width make the true time longer.

**Literature.** The linewidth-lifetime method is used by Rigosi et al. [C-010] (abstract).

**Alternatives.** Not applicable to a bound.

**Standard practice.** The bound is very loose: it lies more than 500 times below the 37 ps upper bound.

**Strongest reading.** A valid floor, carrying little information.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 6, Fig. 4c; C-010
- **Summary:** ħ/10 meV is 66 fs, and treating the whole excess width as transfer gives only a floor on the time.

### C-07: The excess width is seen at low temperature but not at 300 K, so it ca

**Claim (verbatim).** "heterostructure region shows a full-width half-maximum (FWHM) increase of ~10 meV, indicating the opening of a substantial nonradiative scattering and decay channel" (p. 7, Fig. 4c)

**Internal evidence.** Fig. 4c: 8 against 18.5 meV at 4 K, but 46±6 against 40.5±5 meV at 300 K (hetero narrower). A temperature-independent extra Lorentzian of 10 meV would add at 300 K too.

**Literature.** None needed.

**Alternatives.** Inhomogeneous broadening from the overlayer explains a low-temperature excess; the paper itself lists extrinsic factors.

**Standard practice.** Separate Lorentzian and Gaussian widths should be reported.

**Strongest reading.** The line is about 10 meV broader at low temperature; the share due to decay is unknown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Would settle it:** Report the Voigt Lorentzian and Gaussian parts against temperature.
- **Summary:** The excess width is seen at low temperature but not at 300 K, so it cannot be read as mainly a decay rate.

### C-08: The order-of-magnitude logic holds if the lifetime does, but the cited

**Claim (verbatim).** "Given the short room-temperature exciton lifetime (<10 ps) of monolayer MoS2 on SiO2/Si substrate45 and the observed efficient quenching, we expect the FRET rate to be on the same order of magnitude" (p. 6)

**Internal evidence.** Quenching by a factor of a few implies a transfer rate comparable to or above the total decay rate.

**Literature.** Palummo et al. [C-008] (abstract) calculate radiative lifetimes of nanoseconds at room temperature; they report no lifetime on SiO2/Si.

**Alternatives.** None.

**Standard practice.** A measured lifetime should be cited.

**Strongest reading.** The inference is sound given a sub-10 ps lifetime, which this citation does not establish.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-008
- **Would settle it:** Cite a time-resolved measurement of MoS2 on SiO2.
- **Summary:** The order-of-magnitude logic holds if the lifetime does, but the cited work is a calculation of radiative lifetimes, not a measurement on SiO2.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
