# Phase 3: Group A, sample, structure and magnetic ground state

### A-01: first sizable crystals

**Check.** Fig. 1c and Fig. S1 show a millimetre-scale crystal with Laue spots. The 2017 study [29] used powder [C-001]. One web search found no earlier single-crystal report; absence cannot be proved.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Fig. 1c, Fig. S1; C-001
- **Summary:** Crystals are shown; a web search found no earlier crystal report.

### A-02: crystal structure

**Check.** Rietveld fit in Fig. S1a (chi-squared 1.14); space group as in [29] [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S1a; C-001
- **Summary:** Powder refinement is shown and agrees with prior work.

### A-03: Neel transition near 10 K

**Check.** Three probes place the transition near 10 K (neutron fit 10.23 K). The powder study reported 11 K [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1d, 3d, S2b
- **Summary:** Susceptibility, heat capacity and neutron intensity agree.

### A-04: Curie-Weiss parameters

**Claim (verbatim).** "Curie-Weiss fitting yields parameters of TCW = -22.3(2) K and μeff = 4.5(3) μB for H ∥ a, and TCW = -14.3(2) K and μeff = 4.6(4) μB for H ∥ c." (Results a, p. 4)

**Internal evidence.** chi^-1 = (T - TCW)/C with C = mu_eff^2/7.997. At 300 K the quoted values give chi^-1 = 322.3/2.53 = 127 for H∥a and 314.3/2.65 = 119 for H∥c. The plot shows about 108 (a) and 128 (c), and the main panel also has chi_a > chi_c. A straight line through the plotted points at 100-250 K gives TCW about -20 K and mu_eff 4.8 for a, and -21 K and 4.5 for c (reading uncertainty about ±4 K and ±0.1). The quoted H∥a pair reproduces the H∥c curve.

**Literature.** None needed.

**Alternatives.** A temperature-independent term in an unstated fit could shift values, but the text names no such term and the quoted pairs still predict chi_a < chi_c.

**Standard practice.** The fit formula and range (100-300 K given) should reproduce the plot (P-13).

**Strongest reading.** The fits show antiferromagnetic TCW and mu_eff above 3.87 μB in both directions; the specific values or their direction labels are wrong.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1d main panel and inset
- **Would settle it:** The fit formula, any constant term, and corrected values per direction.
- **Summary:** The quoted parameters give the opposite anisotropy at 300 K to the plotted data.

### A-05: orbital contribution

**Claim (verbatim).** "effective moments are significantly larger than the spin-only value 3.87 μ B expected for a high-spin Co2+ (S = 3/2) state, indicating a substantial unquenched orbital contribution." (Results a, p. 4)

**Internal evidence.** mu_eff 4.5-4.8 gives g = mu_eff/sqrt(S(S+1)) = mu_eff/1.94 = 2.3-2.5.

**Literature.** No source opened for typical values.

**Alternatives.** For a tetrahedral Co2+ ion (orbital-singlet ground term) second-order spin-orbit mixing raises g above 2 without a large unquenched orbital moment (reviewer's judgement).

**Standard practice.** The quoted uncertainties (0.3-0.4) make the excess only about 2 sigma.

**Strongest reading.** The moment is above spin-only, consistent with some orbital admixture.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d
- **Would settle it:** A g-tensor from ESR or a crystal-field fit.
- **Summary:** The moment exceeds spin-only, but by an amount expected from a g-factor near 2.3.

### A-06: 3D order from heat capacity

**Check.** Fig. S2b shows the peak; neutron Bragg intensity (Fig. 3d) confirms long-range order.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S2b
- **Summary:** A sharp lambda peak is shown.

### A-07: entropy and spin state

**Check.** Fig. S2d reaches 11.5 J/mol/K near 40 K (R ln 4 = 11.53). The value depends on the two-Debye phonon fit, whose uncertainty is not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S2
- **Summary:** Entropy reaches about R ln 4, within a fitted phonon background.

### A-08: planar collinear order

**Check.** Ref. 29 reports G-type order with moments in the ab plane [C-001]; chi(T) shows the anomaly only for H∥a. The single-crystal refinement gives no moment or agreement factors (Topic 1).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1d, 3; C-001
- **Summary:** Prior powder diffraction and the anisotropy of chi agree.

### A-09: a and b equivalent in ordered state

**Claim (verbatim).** "giving rise to four symmetry-related Néel vector orientations with no measurable difference between a and b lattice parameters." (Introduction, p. 2)

**Internal evidence.** Table S1 lists a = b = 7.8855(1) Å, but in an orthorhombic magnetic group this equality is not shown to be a free fit. SI Note 1 says the refined structure is 'slightly orthorhombic' and Table S2 gives nuclear structure factors differing between domains (1.03 and 1.18). The room-temperature value is powder XRD.

**Literature.** Not applicable.

**Alternatives.** An imposed a = b would give the same table.

**Standard practice.** High-resolution diffraction below TN with a resolution limit on |a-b|.

**Strongest reading.** Four orientations follow from tetragonal parent symmetry; the bound on |a-b| is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2; SI Note 1; Table S1
- **Would settle it:** Low-temperature lattice parameters with an upper limit on (a-b)/a.
- **Summary:** No low-temperature a and b measurement is shown.

## Group A summary

- Verdicts: 6 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-08
- Registry changes made in this phase: none
