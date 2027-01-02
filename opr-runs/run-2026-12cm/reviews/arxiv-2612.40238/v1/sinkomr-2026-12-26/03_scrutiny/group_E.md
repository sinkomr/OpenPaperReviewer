# Phase 3: Group E, Plume transport model

### E-01: The opposite signs follow only with an assumed Sr narrowing

**Claim (verbatim).** "A collision-mediated plume transport simulation reproduces this inversion through the lateral lengths of the spot rather than its area" (Abstract; Sec. 2.5; Fig. 5)

**Internal evidence.** I re-implemented Eqs. S2-S10 (T = 803 K; radii 2.15, 1.28, 1.73 A assumed, not given by the paper). At alpha_Sr = 14 I get +1.60 % (focus) and -5.67 % (image), against +1.572 % and -5.620 % in Table S1: the paper's numbers reproduce. But: (i) at alpha_Sr = 1 the changes are about 0.001 %; alpha_Sr < 1 reverses both signs; alpha_Sr is chosen, not derived. (ii) With sigma0,ref = 1e3, 3e3, 1e4 m/s the focus-mode change at alpha = 14 is -1.8, -6.3, -0.9 % (same sign as image), so the inversion is lost (at 2e4 m/s a change of +0.3 % returns). (iii) The measured emission-ratio changes are about +18 % and -40 %, 7 to 11 times larger; the paper calls the model not quantitative. (iv) Removing the fluence dependence at 100 m/s changes nothing to two figures.

**Literature.** Packwood et al. model loss of the lighter cation from collisions [C-008].

**Strongest reading.** With alpha_Sr = 14 and sigma0 = 100 m/s the model yields opposite, small changes governed by Lx^2+Ly^2, as the paper's "within these model assumptions" says. It is not an independent reproduction.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table S1, Eqs. S7-S8; C-004; C-003
- **Would settle it:** Measured species-resolved angular distributions (deposits on a wide substrate array) to fix alpha and test the Lx, Ly dependence.
- **Summary:** The opposite signs follow only with an assumed Sr narrowing and a very low initial velocity, at about a tenth of the measured size.

### E-02: Mass and radius do give different widths, but the chosen

**Claim (verbatim).** "The simulation captures how Sr and Cu develop distinct substrate arrival distributions due to their different atomic masses and collision radii" (Sec. 2.5)

**Internal evidence.** In my re-implementation (radii assumed) with alpha_Sr = 1, mass and radius alone make Sr's spreading width about 0.76 of Cu's, so the two arrival distributions do differ. That difference hardly changes with spot size (Table S1, alpha_Sr = 1: +0.0019 % and -0.0077 %). In the configuration of Fig. 5 (alpha_Sr = 14) most of the width difference and essentially all of the spot-size dependence come from alpha_Sr. The paper says so in the next paragraph of Sec. 2.5 and in Section S4.

**Strongest reading.** Mass and radius give the two species different widths; the spot-geometry effect on their ratio comes from alpha_Sr.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S1, Sec. 2.5, Section S4
- **Would settle it:** Reword: mass and radius give different widths; the spot-size dependence comes from alpha_Sr.
- **Summary:** Mass and radius make the widths differ, but the spot-size dependence of the ratio comes almost wholly from the chosen alpha_Sr.

### E-03: Ablated-species energies are electron-volts, that is 1e3 to

**Claim (verbatim).** "set to a reference value of 10² m/s, representative of ablated atoms" (Section S4)

The exponent is lost in plain-text extraction, where it reads "102 m/s".

**Internal evidence.** For Sr (1.455e-25 kg), E = m v^2/2 = 7.3e-22 J = 4.5 meV at 100 m/s, below kT = 69 meV at the 530 C substrate temperature.

**Literature.** KrF PLD plumes show a low-energy peak near 5 eV close to the target with tails to 100 eV (FeSe) [C-003]; about 125 eV in LaAlO3 ablation [C-004]. 5 eV Sr is 3.3e3 m/s. Materials differ, but the gap is over an order of magnitude.

**Reply for the authors.** sigma0 is defined as a velocity dispersion, not a mean velocity. The model has no drift term, so it is the only velocity scale; the measured spread of several eV in [C-003] still corresponds to about 1e3 m/s or more (estimate). [C-004] also reports that the energy falls in background gas, which the model treats through collisions, not through sigma0.

**Consequence.** E-01: the focus-mode sign depends on this value.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Section S4; C-003; C-004
- **Would settle it:** Time-of-flight (ICCD or ion probe) velocities for this target, and the model re-run with them.
- **Summary:** Ablated-species energies are electron-volts, that is 1e3 to 1e4 m/s or more, not 100 m/s.

### E-04: The cited work reports spot-axis effects on angular

**Claim (verbatim).** "A longer spot is expected to promote greater lateral spreading of the heavier Sr species" (Sec. 2.2)

**Literature.** Droubay et al.: species distributions depend on the spot's long axis [C-010]. Wicklein et al.: preferential scattering of the lighter species [C-009]. Packwood et al.: loss of the lighter cation [C-008]. None of the opened abstracts states greater spreading of a heavier species. Full texts of [21], [29], [31], [34] were not reachable.

**Internal evidence.** The model builds the expectation in through a chosen parameter: alpha_Sr = 14 makes Sr's distribution narrow, so a longer spot widens it relatively more than Cu's (Sec. 2.5). Section S4 says alpha_Sr was not independently determined. The sentence is worded as an expectation that Sec. 2.5 goes on to test, and the conclusion does not rest on the literature form of it.

**Strongest reading.** Spot shape can change species-dependent angular distributions.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.2, Eq. S8; C-008; C-009; C-010
- **Would settle it:** A measured Sr angular distribution against spot length.
- **Summary:** The abstracts opened report spot-axis effects and stronger scattering of the lighter species, not greater spreading of the heavier.

### E-05: Follows from the uniform-source variance L^2/3 per axis,

**Claim (verbatim).** "the contours form nearly circular arcs around the origin (Figure 5b), showing that ρnorm depends on Lx2 + Ly2" (Sec. 2.5)

**Check.** A property of the model as built (S4 derivation; Fig. 5b). It says nothing about whether real plumes obey it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5b, Section S4
- **Summary:** Follows from the uniform-source variance L^2/3 per axis, and the plotted contours are circular.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03
- Registry changes made in this phase: none
