# Phase 3: Group E (Correlations and Luttinger-liquid analysis)

### E-01: Small low-energy dip

**Claim (verbatim).** "all spectra show, in addition, a small dip at low energies" (Sec. II D, Fig. 5e)

**Internal evidence.** Visible in all four curves of Fig. 5e and in the edge curve of Fig. 5f. Its width is comparable to the 29 mV broadening expected for 12 mV rms modulation, so its shape is not resolved.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5e-f
- **Summary:** The four curves share a narrow minimum.

### E-02: Dip associated with TLL behaviour

**Claim (verbatim).** "such a zero-bias suppression was associated with a TLL-behavior due to electronic correlations within edge states (SI, Fig. 5) [20, 25, 40]" (Sec. II D)

**Internal evidence.** Imported statement.

**Literature.** Stühler 2020 establishes it [C-004]. Reis 2017 mentions possible Luttinger behaviour as requiring further study [C-001]. Li et al. concern ZrTe5 edge states and contain no Luttinger-liquid analysis in the preprint read [C-010].

**Strongest reading.** Supported by [25] for uncapped bismuthene.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004; C-001; C-010
- **Would settle it:** Drop [40] here, or cite it for edge states only.
- **Summary:** [25] supports it; [20] only hints at it and [40] does not address it.

### E-03: Exponent 0.85 needed

**Claim (verbatim).** "To capture the spectral line shape over a wider voltage interval, a larger exponent of α = 0.85 is required (Fig. 5f, inset)." (Sec. II D, Fig. 5f)

**Internal evidence.** In the inset the three curves coincide for |V| below about 15 mV, so α is set by larger bias. There, beyond about ±20 mV, the data lie on the paper's own dashed curve for the graphene phonon gap. The data lie slightly above the α = 0.85 curve from about +15 to +35 mV and leave it clearly beyond about ±50 mV. Fit range, offset, amplitude and uncertainty are not given, and the data were shifted by hand to zero. The curves show sharp cusps, so they appear not to be broadened.

**Literature.** With 12 mV rms modulation the resolution is a semicircle of 17 mV half-width, FWHM √3 × 17 = 29 mV (2.5 × 12 = 30 mV by the rule in [C-004]; kernel form in [C-005]); thermal width 3.5 kT = 1.4 meV. Stühler 2020 obtained α = 0.41 with 1 mV modulation, broadened model and temperature scaling [C-004].

**Alternatives.** The steeper apparent power law is the product of a weaker anomaly (or none) with the inelastic gap of graphene.

**Standard practice.** Divide out or model the inelastic line shape, broaden the model, fit several spectra, and show temperature scaling (P-8, P-9).

**Strongest reading.** The edge spectrum has a V-shaped minimum; no exponent can be extracted from it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5f, Sec. IV; C-004; C-005
- **Would settle it:** Temperature-dependent spectra with sub-mV to few-mV modulation, fitted with the graphene response included.
- **Summary:** The window where the curves differ is where the data follow the graphene-gap line shape.

### E-04: Enhanced correlations relative to uncapped

**Claim (verbatim).** "the one-dimensional edge channels exhibit signatures of enhanced electronic correlations relative to freestanding bismuthene" (Abstract, p. 1)

**Internal evidence.** The comparison is the α of E-03 against 0.41 from another study taken with different modulation, doping and no graphene in the tunneling path. No uncapped edge was measured here. The paper states that the graphene gap precludes detailed quantitative analysis, and then draws the comparison anyway.

**Literature.** Stühler 2020 establishes TLL behaviour through scaling in bias and temperature [C-004]; neither is done here.

**Alternatives.** Graphene inelastic gap; 29 mV broadening; bulk valence states at E_F; dynamical Coulomb blockade or disorder pseudogap, which [25] excludes by scaling.

**Standard practice.** Universal scaling and a like-for-like uncapped reference (P-9).

**Defence (Phase 7).** The central dip falls below the gap-line-shape curve, so the edge has a suppression beyond graphene's, and the authors themselves say a detailed quantitative analysis is precluded. The dip is narrower than the stated broadening and the three exponents nearly coincide there, so it does not rank them; the abstract and Discussion still assert the enhancement, so the stated limitation does not lower the severity.

**Strongest reading.** Capped armchair edges show a low-bias suppression, of undetermined origin and strength.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-03
- **Basis:** paper: Fig. 5f, Sec. II D; C-004
- **Would settle it:** Same tip and settings on capped and uncapped edges, at several temperatures.
- **Summary:** Rests only on an exponent that the spectra do not determine.

### E-05: Screening promotes correlations

**Claim (verbatim).** "graphene not only protects the bismuthene from environmental influences but, through its screening properties, also appears to promote stronger electronic correlations in the one-dimensional channels" (Discussion, p. 8)

**Internal evidence.** No calculation or control of screening is given. The Results section calls the enhancement 'likely arising from a modified dielectric screening by the SiC substrate and the graphene overlayer'.

**Literature.** In a helical Luttinger liquid K ≈ (1 + W(q=0)/πħv_F)^(-1/2) and α = (K + 1/K − 2)/2 [C-004, C-008]. Screening by a nearby conductor reduces W, raising K and lowering α. Jia et al., the reference cited, find WTe2 edges on metallic HOPG less correlated (α ≈ 0.45) than on bilayer graphene/SiC (α ≈ 0.98) and summarize it as screening raising K [C-008]. SiC is present for capped and uncapped bismuthene alike.

Stühler 2020 likewise has the interaction set by screening, Fermi velocity and confinement length [C-004].

**Defence (Phase 7).** The sentence is hedged ("appears to"), and the cap could change velocity or confinement. Neither is measured, and screening is the mechanism the paper names; the direction of that mechanism is opposite.

**Alternatives.** A change of Fermi velocity or edge-state width under the cap could raise α despite screening; the paper offers no evidence for either.

**Strongest reading.** If α did increase, screening by graphene is not the expected cause.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-04
- **Basis:** C-008; C-004
- **Would settle it:** An electrostatic estimate of W with and without graphene, after the exponent is established.
- **Summary:** Added screening lowers the interaction energy; the cited work finds weaker correlations with more screening.

### E-06: Comparable large exponents elsewhere

**Claim (verbatim).** "Comparable large α values have been reported in other strongly correlated systems, such as 1T’- WTe2 /BLG [41] and folded graphene edges [50]." (Sec. II D)

**Internal evidence.** Imported comparison.

**Literature.** Jia et al. give α ≈ 0.98 for WTe2/BLG [C-008]. Cai et al. (abstract only) report K ≈ 0.16 to 0.18 using a nanotube degeneracy factor, which implies a large exponent but under a different relation [C-012].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-008; C-012
- **Summary:** Both cited systems report strong interaction.

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04, E-05
- Registry changes made in this phase: none
