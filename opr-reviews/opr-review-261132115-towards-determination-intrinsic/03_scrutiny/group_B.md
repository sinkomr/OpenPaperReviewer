# Group B: Line identification and low-field behaviour

### B-01: Electron and hole lines assigned by g-factor

**Check.** With ge = 2.64 and B = 5 mT, geµBB/h = 2.64 × 13.996 GHz/T × 0.005 T = 185 MHz, close to the 190 MHz peak; |gh| = 0.39 gives 27 MHz, close to 30 MHz. At 10 mT the electron line sits near 370 MHz (Fig. 4a; computed 369 MHz). The literature ranges are confirmed in Ref. [29] (C-005, full text) and Ref. [3] (C-006). Linear field dependence over 2.5–20 mT (Fig. 3a) confirms Zeeman origin. The sign assignment rests on theory, as the paper says.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: The hole spectrum needs at least two Voigt profiles

**Claim (verbatim).** "The spectrum of hole spin fluctuations needs at least two Voigt functions with different width and frequencies to be reproduced." (Sec. III, p. 4)

**Internal evidence.** Fig. 2(c) shows a narrow hole peak near 30 MHz on a broad shoulder. The decomposition into h1 and h2 plus two zero-frequency Lorentzians (A-03) is shown only for the chosen model. No single-Voigt fit, residuals or goodness-of-fit comparison is shown, and parameter correlations between h1, h2 and the low-frequency Lorentzians (which overlap them) are not reported. Sec. VIII rightly calls the two-component split an effective description of a distribution.

**Literature.** Ref. [4] (C-001) independently finds two hole populations by Hanle/PR widths in a similar crystal, which makes a two-component description plausible.

**Alternatives.** A single hole line with a non-Voigt shape (e.g. the low-field frozen-field spectrum of Ref. [30], C-004, which is not a shifted Voigt), or a single line plus a differently shaped background, could reproduce the shoulder. Nothing in the paper excludes this, because the comparison is not shown.

**Standard practice.** P-20, P-22, P-23: adding a component normally comes with a model comparison and residuals. Missing; needed for the claim as worded ("needs").

**Strongest reading.** Within the paper's 5-component Voigt-plus-Lorentzian model, two hole components with different widths fit the data; that one hole Voigt cannot is asserted, not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, Fig. 2(c); Sec. VIII; C-001
- **Would settle it:** fits with one hole Voigt and with two, both with residuals and an information criterion, at several fields.

### B-03: g-factors and HF-induced shifts f0

**Claim (verbatim).** "Here gh = −0.39 and ge = 2.64 … f0 is the HF-induced shift equal to 25 ± 10 MHz for electrons, 12 ± 5 MHz for holes with narrow spectrum (h1, orange line) and 35 ± 10 MHz for holes with broad spectrum (h2, green line)" (Sec. III, p. 4)

**Internal evidence.** Reading Fig. 3(b) at 2.5 mT: electrons hfL/µBB ≈ 2.75 gives fL ≈ 96 MHz against gµBB/h = 92.4 MHz, so f0 ≈ 27 MHz; h1 ≈ 0.50 gives f0 ≈ 11 MHz; h2 ≈ 1.07 gives f0 ≈ 35 MHz (5 mT point gives ≈ 32 MHz). The quoted values reproduce the plotted points. The electron f0 and the h1 f0 rest essentially on the single 2.5 mT point; no error bars are drawn in Fig. 3 and the uncertainty method is not stated (P-25). A common hole g is assumed.

**Literature.** Eq. (1) follows the frozen-field picture of Ref. [30] (C-004), approximately.

**Alternatives.** A residual field perpendicular to the applied one (coil offset, remanence) also gives Eq. (1), with f0 ∝ |g|. A common residual field cannot give the hole values (12 and 35 MHz) together with 25 MHz for electrons, so it does not explain the hole shifts; but 25 MHz for electrons corresponds to only about 0.68 mT, which would add only about 3.7 MHz to the holes. The electron f0 is therefore not distinguished from a sub-millitesla residual field; field calibration is not described (P-27).

**Standard practice.** P-17, P-25, P-27: uncertainties with method and field calibration. Partly missing; the stated uncertainties are already large (40%).

**Strongest reading.** The values are what the plotted points give, within the quoted (large) uncertainties.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b), Table I

### B-04: Electrons and holes with different degrees of localization (headline)

**Claim (verbatim).** "The spectra reveal electrons and holes with different degrees of localization." (Abstract)

**Internal evidence.** For holes, h2 has larger f0 (35 vs 12 MHz), broader lines (FWHM 90 vs 30 MHz), larger Ea (4.9 vs 2.3 meV) and smaller aloc (6.2 vs 9.1 nm) than h1 (Table I): two independent indicators (low-field shift and activation energy) agree on the ordering. For electrons, localization is inferred from f0 (25 MHz) and Ea (3.4 meV, aloc 7.5 nm), but the paper itself finds these two inconsistent under the HF model (D-08), and the electron f0 is not separated from a residual-field offset (B-03). The electron "degree of localization" is therefore not fixed by the data.

**Literature.** Ref. [4] (C-001) reports strongly and weakly localized holes and localized electrons in a similar crystal by a different method.

**Alternatives.** Different f0 for h1 and h2 could also reflect different g-factors (the paper assumes a common gh) or a distribution rather than two species (acknowledged in Sec. VIII). Different Ea could reflect different trap depths without different spatial extent if masses differ.

**Standard practice.** P-9: two lines of evidence for the hole ordering exist within the paper. For electrons, both indicators depend on assumptions the paper questions.

**Strongest reading.** Holes come in at least two groups with different localization, ordered consistently by two indicators; electrons are localized (E-01), but their degree of localization relative to the holes is not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I, Fig. 3(b), Fig. 7(b), Sec. VI (electron discrepancy); C-001
- **Would settle it:** a field-offset calibration (e.g. measuring the electron line at reversed field or with a magnetometer at the sample) and an independent electron localization measure.

### B-05: All carriers are localized at 3.5 K

**Check.** The low-field deviations of fL (Fig. 3b) for three lines, Gaussian-dominated line shapes, and identical widths in forward and back geometry (E-01, Sec. VII) all point to localized carriers; the frozen-field interpretation is that of Ref. [30] (C-004). Mobile carriers would broaden the back-scattered line by Dq² (E-01). The electron shift alone is weak evidence (B-03), but E-01 covers electrons too.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-06: Spin dephasing of all carriers is due to nuclear fluctuations

**Claim (verbatim).** "and that their spin dephasing is due to fluctuations of the nuclear spins within the corresponding localization volume." (Sec. III, p. 4)

**Internal evidence.** For holes, the paper's later analysis (Sec. VI) supports this (D-05, D-06). For electrons, the paper itself concludes in Secs. VI and VIII that "HF interaction may not be the main mechanism limiting the electron spin dephasing", and Table I shows FWHM components (γ) not attributed to nuclei. The statement in Sec. III is thus withdrawn for electrons by the paper's own later sections.

**Literature.** C-004 supplies the frozen-field picture.

**Alternatives.** Exchange, probe-induced effects (paper's own suggestion), residual field (B-03).

**Standard practice.** P-3: one statement per quantity throughout.

**Strongest reading.** Hole dephasing at 3.5 K is mainly HF-induced; for electrons the paper's own data argue otherwise.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III vs Sec. VI and VIII (electrons)
- **Would settle it:** restricting the Sec. III statement to holes, or electron data showing HF-limited dephasing.

### B-07: h2 more strongly localized than h1

**Check.** f0 (35 vs 12 MHz) and Ea (4.9 vs 2.3 meV) agree on the ordering, within a shared model (frozen field, hydrogenic binding). Uncertainties (h1 f0 ± 5, Ea ± 0.9) do not overlap h2's. A common gh is assumed; g differences between the two would alter f0 but not Ea.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-08: T2* values in Table I

**Check.** Eq. (4): 1/(π × 45 MHz) = 7.1 ns, 1/(π × 30 MHz) = 10.6 ns, 1/(π × 90 MHz) = 3.5 ns, matching Table I; uncertainties scale with the FWHM ones. Eq. (3) with the tabulated σ0 implies γ ≈ 2, 8 and 25 MHz for e, h1, h2. Eq. (3) is the standard Olivero–Longbothum approximation with γ as Lorentzian HWHM and σ as Gaussian standard deviation (coefficients 1.07 ≈ 2 × 0.5346, 0.87 ≈ 4 × 0.2166, 5.5 ≈ 8 ln 2).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group B summary

- Verdicts: 5 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02 (E-05, F-01), B-03 (D-05, D-07, D-08), B-05 (D-06, F-02)
- Registry changes made in this phase: none
