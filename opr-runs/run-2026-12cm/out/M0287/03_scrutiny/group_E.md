# Group E: Mechanism and conclusions

### E-01: scaling argument for one third

**Claim (verbatim).** "A simple scaling argument can account for this exponent." (Sec. 4)

**Internal evidence.** The argument balances η U/R with α M/R^3, taking the velocity gradient as U/R. The layer is about 3 mm deep (p.2) and R is about 3-20 mm in the circular runs (Figs. 7b, 12a). A velocity gradient cannot extend over a length larger than the depth, so for R greater than about 3 mm the length is at most H. With gradient U/H: η U/H ~ α M/R^3, so R^3 dR ~ (α M H/η) dt and R ~ t^(1/4). Units: [η U/H] = Pa s × m/s / m = Pa; [α M/R^3] = (N/m)(m^2/kg)(kg)/m^3 = Pa, with α per unit surface concentration. If viscosity is low enough that the boundary layer sqrt(ν t) is thinner than H (water: 0.45 mm at 0.2 s, 2.2 mm at 5 s with ν = 1e-6 m^2/s), then η U/sqrt(ν t) ~ α M/R^3 gives R^4 ~ t^(3/2), R ~ t^(3/8).

**Literature.** The same two results are the established ones: t^(1/4) on a thin film [C-002], t^(3/8) on a deep layer before the bottom is felt [C-003]; the paper's Ref. 20 gives 1/3 only for a drop smaller than the film thickness and 1/4 after [C-001].

**Alternatives.** Other ways to an exponent near 1/3: a slow surfactant supply from the toothpick (which raises the fixed-mass exponent), adsorption loss of soluble Triton, film drag, or a crossover between 3/8 and 1/4. None is measured.

**Standard practice.** State the viscous length and check it against the depth (P-11).

**Strongest reading.** A Marangoni-viscous balance with a fixed surfactant mass gives sub-linear power-law growth; with this geometry it does not give 1/3. Sec. 4 says the assumptions, flow geometry among them, "have not been directly verified"; the finding goes further, since the assumed gradient length R is larger than the stated depth, and the paper still offers the argument as accounting for the exponent.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 2, Sec. 4; C-001; C-002; C-003
- **Would settle it:** R(t) at several liquid depths, with the flow field or the surfactant distribution measured.
- **Summary:** The viscous length used exceeds the liquid depth; the standard results for this geometry are 1/4 or 3/8.

### E-02: agreement with earlier theory

**Claim (verbatim).** "a previous theoretical study 20 reported a similar spreading law for surfactant-driven flows in the Stokes regime, although the predicted exponent depends on the liquid-layer geometry." (Sec. 4)

**Internal evidence.** Cited only.

**Literature.** Ref. 20 reports 1/3 as the initial regime and 1/4 once the drop is larger than the film thickness [C-001], which is the case here.

**Alternatives.** Not applicable.

**Standard practice.** Say which regime of the cited work applies.

**Strongest reading.** The sentence is accurate as far as it goes: a 1/3 law exists in that work for a drop smaller than the film thickness, and the paper adds that the exponent depends on the layer geometry and restricts the comparison to the scaling behaviour (Sec. 4). What is missing is that its own radii fall mostly in the other regime; the consequence for the scaling argument is counted under E-01.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** the full text of Ref. 20 against the depth and radii used here.
- **Summary:** The cited 1/3 belongs to a regime these experiments are mostly outside.

### E-03: similarity to sumi-nagashi implies Marangoni transport

**Claim (verbatim).** "This similarity suggests that the expansion of circular patterns in sumi-wari may also involve the transport of sumi colloidal particles by Marangoni flow driven by interfacial-tension gradients." (Sec. 4)

**Internal evidence.** Both are circular with sub-linear growth. But the exponents over 0.2-5 s are 0.39 (wari, 90 %) against 0.34 (nagashi, 80 %), spiked runs have the same exponents in places (D-04), and the nagashi subphase has no alum. No flow or particle tracking.

**Literature.** Surfactant spreading drives radial flow [C-002]; that some Marangoni flow occurs is not in doubt.

**Alternatives.** A soft, unformed film retracting or dewetting as a continuum would also give a circle.

**Standard practice.** Tracer particles inside and outside the hole (P-4).

**Strongest reading.** A surface-tension gradient drives both, as the setup implies; whether the sumi moves as dispersed colloids in the circular wari case is open. The paper words it as "may".

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 4, Figs. 7b, 16
- **Would settle it:** particle tracking in the film during circular expansion.
- **Summary:** Morphology is suggestive; the shared exponent is weak evidence.

### E-04: lattice model

**Claim (verbatim).** "We show a few numerical results of a simple lattice model in Appendix B in which similar deviation from the classical crack-tip profile appears owing to the viscoelastic effect." (Sec. 4)

**Internal evidence.** Fig. 18b (k2 = 1, t = 20000) deviates from a parabola, Fig. 18c (k2 = 0, t = 5500) is nearly straight: one run each, at different times, one fit window [10, 30]. The surface force is described in words but is absent from Eq. (1); code is available on request.

**Literature.** None.

**Alternatives.** The difference may come from the different times, crack lengths or total stiffness.

**Standard practice.** Matched runs varying only k2 (P-1).

**Strongest reading.** One viscoelastic run gives a curved y^2(x); the paper calls the model qualitative only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. B, Fig. 18
- **Would settle it:** runs at matched crack length with k2 varied, and the force term written out.
- **Summary:** The comparison runs differ in more than viscoelasticity.

### E-05: crossover from fracture to flow

**Claim (verbatim).** "These findings suggest that sumi-wari exhibits a crossover from elastic fracture to liquid film flow, governed by the glycerol concentration and setting time." (Abstract)

**Internal evidence.** The morphological crossover is established (B-01, B-02). The mechanical reading rests on crack-tip shape (C-01, C-02) and on the growth law (D-01, D-04), which are weaker than stated; no modulus, viscosity of the film or flow field was measured.

**Literature.** Ref. 16 measured stiffness only to 15 % glycerol on other films [C-004].

**Alternatives.** Glycerol changes subphase viscosity (1.0 to 3.1 mPa s by 35 % [C-004], far more at 90 %), and probably surface tension and the rate of alum-induced aggregation, together; short T limits film formation. These do not separate "elastic to viscous film" from "solid film to no film" or from a drag effect.

**Standard practice.** Interfacial rheology across (c, T) (P-4, P-7). The paper says the origin is unclear and proposes these measurements.

**Strongest reading.** Increasing c or shortening T takes the patterns from spiked to circular, consistent with a film that behaves less like a solid.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Secs. 3-5
- **Would settle it:** interfacial shear rheology of the film at the same c and T, set against the morphology.
- **Summary:** The morphological crossover is shown; "elastic fracture to film flow" is a hypothesis the data do not yet test.

## Group E summary

- Verdicts: 0 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
