# Group A: Sample and bulk characterization

### A-01: Cubic structure and ordering

**Check.** Fig. 5 shows a Rietveld fit (Rwp = 9.43) consistent with a cubic double perovskite. No refined Ca/Os occupancy, lattice parameter or uncertainty is given, so 'nearly 100 %' cannot be checked.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, p.13
- **Would settle it:** Tabulated Rietveld parameters with occupancies and esds.
- **Summary:** Cubic pattern is shown; the site ordering has no refined occupancy or uncertainty.

### A-02: Amount of secondary phase

**Check.** The Fig. 5 caption gives ~86% main phase and ~14% BaCO3. That is not a trace amount. It also implies that some Os and Ca are not in the main phase, and the paper does not say where they are.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5 caption, p.13 (~14% BaCO3)
- **Would settle it:** A corrected statement, the unit of the 14% (weight or molar), and a mass balance.
- **Summary:** The paper's own refinement gives about 14% BaCO3, which is not a trace.

### A-03: No effect of BaCO3 on magnetic properties

**Claim (verbatim).** "BaCO3 introduces no parasitic magnetic signals into the measurements and does not obscure the intrinsic magnetic properties of Ba2CaOsO6" (Methods, pp.6-7)

**Internal evidence.** A diamagnetic impurity adds no paramagnetic signal. It does add mass: if 14% by weight of the ~150 mg is BaCO3 and molar quantities use the total mass, chi per formula unit is low by about 14% and mu_eff by about 7%. The paper states no mass correction. The quoted C = 0.3421 emu K/mol agrees with literature, which would then be surprising.

**Alternatives.** The 14% may be a molar fraction, or the mass may have been corrected; neither is stated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods p.7; Fig. 5 caption
- **Would settle it:** State how the sample mass was converted to moles of Ba2CaOsO6.
- **Summary:** Diamagnetic BaCO3 adds no moment, but 14% of inert mass rescales the molar susceptibility unless corrected.

### A-04: Enriched and natural samples identical

**Check.** Fig. 1c shows one ZFC and one FC curve and a Knight shift. Neither Fig. 1c nor the SI figures show a second sample. The comparison is asserted only.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1c shows one sample
- **Would settle it:** Overlay the two samples' susceptibility and M(H).
- **Summary:** No data for the naturally abundant sample are shown.

### A-05: Curie-Weiss constants

**Check.** sqrt(8 x 0.3421) = 1.654 muB. (300 + 160.4)/0.3421 = 1346 mol/emu, as plotted in Fig. 1c. Thompson et al. report C = 0.3361 emu K/mol and theta = -156.2 K [C-006].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Methods p.7; C-006
- **Summary:** Values reproduce from the quoted constants and match the cited report.

### A-06: Small nonlinear M(H), no hysteresis

**Check.** Fig. 6 shows 0.028 muB at 70 kOe and 2 K and no visible loop. The 2 K low-field slope agrees with the susceptibility in Fig. 1c to about 15%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6, p.14
- **Summary:** The plotted curves show this.

### A-07: No secondary-phase contribution

**Claim (verbatim).** "We can thus rule out a conventional ferromagnetic component or detectable contributions from secondary phases" (Results, p.2)

**Internal evidence.** The absence of hysteresis excludes a sizeable ferromagnetic fraction. M(H) cannot exclude non-ferromagnetic secondary phases. XRD detects ~14% secondary phase, and Methods (p.7) attributes the high-temperature ZFC-FC divergence to 'traces of secondary phases or instrumental baseline offsets'.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6; Methods p.7; Fig. 5
- **Would settle it:** Restrict the sentence to the ferromagnetic component.
- **Summary:** A ferromagnetic component is excluded; secondary phases are detected and are invoked elsewhere for the ZFC-FC split.

### A-08: ZFC-FC bifurcation and TRS breaking

**Claim (verbatim).** "A distinct bifurcation between zero-field cooled and field cooled (ZFC-FC) magnetization measurements occurs where χFC >χZFC indicating time-reversal symmetry breaking" (Results, p.3; Fig. 1c)

**Internal evidence.** In Fig. 1c, ZFC and FC already differ up to about 250 K (inverse susceptibility about 0.80 against 0.73 x10^3 near 100 K). It widens sharply near 50 K.

**Alternatives.** Secondary phases, baseline offsets (the paper's own suggestion for T > T*) or glassy freezing give ZFC-FC splits. A split alone does not establish time-reversal symmetry breaking; the muSR oscillations of Thompson et al. [C-006] do show static internal fields below 50 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1c; Methods p.7; C-006
- **Would settle it:** Field-dependence of the split and a sample without BaCO3.
- **Summary:** The split grows at T* but exists far above it; TRS breaking rests on the cited muon work, not on this split.

## Group A summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
