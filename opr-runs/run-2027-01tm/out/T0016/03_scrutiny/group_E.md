# Scrutiny, group E: Compiled correlation

### E-01: negative correlation of gamma with ΔT

**Claim (verbatim).** "the magnetochiral anisotropy coefficient γ is insensitive to the top-layer crystal structure, lattice constant, thickness, topology, and magnetism, but exhibits a negative correlation with the superconducting transition width ΔT" (Abstract, p. 1 (correlation part))

(This entry covers the correlation; the insensitivity part is E-02.)

**Internal evidence.** Digitized Fig. 4a (27 heterostructure points): Spearman rank coefficient about -0.84; the 16 circles alone -0.81. For the 15 points with ΔT < 2.6 K it weakens to -0.65 (10 circles: -0.47), and gamma spans 15 to 56e-3.

**Alternatives.** 'Maximum gamma' diverges as (T - TBKT)^-1.5, so it is set by the lowest temperature with a fit of R^2 >= 0.99. In [19] the same film gives 64 at 11.15 K and 42 at 11.20 K [C-002]. Broad transitions also come with low TBKT, higher resistance and different composition (B-05).

**Standard practice.** Compare at equal T - TBKT with uncertainties, and quote a correlation statistic (P-20, P-21).

**Strongest reading.** Films with ΔT above about 3 K mostly show smaller maximum gamma than films with ΔT near 1.5 to 2.5 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a; C-002
- **Would settle it:** Replot gamma at a fixed T - TBKT (or the fitted prefactor) with uncertainties and a stated correlation coefficient.
- **Summary:** A rank correlation exists in the compiled points, but scatter at fixed ΔT is large and the plotted quantity depends on how close to TBKT each film was measured.

### E-02: insensitivity to top-layer properties

**Claim (verbatim).** "we find that none of these material properties primarily determines the magnitude of the nonreciprocal response" (p. 3)

**Internal evidence.** Fig. 4a itself has two points labelled ZrTe2/FeTe at ΔT = 3.2 K with gamma about 6 and 24e-3.

**Literature.** In [23] the higher point is a different structure: a 1-UC CrTe2 layer added on the ZrTe2/FeTe, at equal temperatures, gives a roughly threefold to fourfold larger gamma [C-003]. In [18], reducing Bi2Te3 from 15 to 1.5 nm at almost the same TBKT reduces gamma by about an order of magnitude [C-001]. Both are preprint or published full text read in this run ([23] as arXiv v4).

**Alternatives.** These differences could come with ΔT changes (the paper assigns 4.7 and 6.5 K to the [18] films) or from device variation. For [23] the paper itself plots both at one ΔT.

**Strongest reply.** A factor of 4 to 10 is small beside the span of nearly 100 across Fig. 4a, so these properties need not be 'primary'; and the [18] films are plotted at different ΔT. But the [23] pair is plotted at one ΔT, and the factors are not small beside the scatter the trend rests on.

**Strongest reading.** Within this paper's own Pb1-xSnxTe films, no top-layer property shows a monotonic control of gamma. The general statement of insensitivity does not hold.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-003; C-001; paper: Fig. 4a
- **Would settle it:** Vary one top-layer property at fixed ΔT with several films each; say why the ZrTe2 and CrTe2/ZrTe2 points share a label.
- **Summary:** In cited data, changing only the layers above the interface changes γ by 4 to 10 times.

### E-03: ΔT is the dominant parameter

**Claim (verbatim).** "ΔT, rather than the specific top-layer material or layer thickness, is the dominant parameter governing the magnitude of γ in FeTe-based heterostructures" (p. 8)

**Internal evidence.** As E-01.

**Literature.** The same-ΔT counterexample of E-02 [C-003].

**Alternatives.** TBKT itself, normal-state resistance, carrier density, drive current and T - TBKT of the quoted maximum all vary between points. No multivariate or partial-correlation analysis is given.

**Standard practice.** To call a variable dominant, show that the others explain less (P-8, P-20).

**Strongest reading.** ΔT is correlated with maximum gamma across the compilation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; C-003
- **Would settle it:** A table of all films with TBKT, Tc,m, sheet resistance, current and width, and a regression on all of them.
- **Summary:** ΔT is one correlate; no analysis shows it dominates over TBKT, resistance, measurement temperature or top layer.

### E-04: universality

**Claim (verbatim).** "our results establish a universal relationship: for comparable inversion-symmetry breaking, reduced interfacial disorder sharpens the superconducting transition and strongly enhances nonreciprocal transport" (Abstract, pp. 1-2 (universality part))

(This entry covers universality; the disorder mechanism is F-03.)

**Internal evidence.** At ΔT = 1.4 to 1.8 K, (T - TBKT)^1.5 gamma in Fig. 4b runs from about 6.0 to 14.5e-3, a factor 2.4, and gamma in Fig. 4a from 15 to 56e-3.

**Literature.** Literature points mix devices, currents and selection rules (D-05, E-02).

**Alternatives.** 'Comparable inversion-symmetry breaking' is not measured, so any outlier can be assigned to it.

**Strongest reading.** An overall downward trend holds in this set of films (E-01). The severity is Major because that narrower trend stands; 'universal' does not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-002; C-003
- **Would settle it:** A stated functional form tested on independent films, with an independent measure of inversion breaking.
- **Summary:** A scattered compilation with no measure of inversion breaking or disorder does not establish a universal law.

### E-05: compilation of all studied films

**Check.** The text lists 15 Pb1-xSnxTe films (three SnTe, five compositions, seven thicknesses); Fig. 4a has 16 circles. Both ZrTe2 points are labelled ZrTe2/FeTe although one is CrTe2-capped [C-003]. The largest [19] value is absent [C-002]. [18]'s ΔT = 6.5 K point could not be checked: its Tc is not in the main article.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; C-002; C-003
- **Would settle it:** A sample table giving each point's film, source, ΔT, T and gamma.
- **Summary:** Sample counts and literature labels do not fully match the text and sources.

## Group E summary

- Verdicts: 0 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02, E-03
- Registry changes made in this phase: none
