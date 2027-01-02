# Group E: Stair-step origin, height dependence and simulation

### E-01: Stability from decoupled stair steps

**Claim (verbatim).** "This stability and scalability are enabled by a “stair-stepped” stacking configuration, a multilayer geometry in which QSH edge states from individual layers remain spatially decoupled." (Abstract)

**Internal evidence.** Calculation (assumes uniform single-layer steps): monolayer height h ≈ 0.96 nm [C-003]; terrace w = h / tan θ = 0.96/tan 25.0° = 2.1 nm and 0.96/tan 28.4° = 1.8 nm. A 70 nm facet then holds about 73 edges over 150 nm. No image resolves a step.

**Literature.** Decoupling was computed for a width of about 5 nm [C-001]. The measured edge-state decay length on the crystal side is about 2.1 nm, and stacked edges hybridize, more on one side [C-002]. The (102) plane is inclined 30.8° (from lattice constants in [C-006]), close to the measured angle on one side at most; coupling between edge states on (102) nanowire surfaces is reported to form surface states [C-011].

**Alternatives.** A crystallographic facet with coupled edge states (a surface band), or step bunching into aligned multilayer risers, which the paper says hybridize.

**Standard practice.** P-16, P-23. The MIM tip (about 50 nm [C-007]) cannot show decoupling.

**Strongest reading.** The side faces are inclined far from 73°, and conduct. Whether their edge states are decoupled is not addressed by any measurement.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Figs 2d, 5; C-001; C-002; C-003; C-006; C-011
- **Would settle it:** Cross-section TEM and STM/STS of a measured facet showing the terraces and the states on them.
- **Summary:** Facet angles imply step spacings of about 1.6-2.1 nm, not shown to be decoupled; no step or individual channel is resolved.

### E-02: Edge peaks fall with height

**Check.** Fig. 5c: peaks fall from about 0.43/0.40 V to 0.21/0.16 V as the height falls from 80 to about 28 nm, on one wire.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5c
- **Summary:** Both peak traces fall along the tapered end.

### E-03: Attenuation from fewer layers

**Claim (verbatim).** "this attenuation stems not from a direct drop in conductivity, but from the reduced number of Bi4Br4 layers, and hence of available monolayer-step QSH states" (p. 7)

**Internal evidence.** No simulation of signal against height is shown; the supplement gives the argument in words (Section 2) and one fit at 80 nm [C-007].

**Literature.** MIM signal scales with the conducting area within the tip's reach [C-010].

**Alternatives.** A uniform conducting side facet whose width is proportional to height; tip-sample capacitance changing with step height; tip-substrate contribution.

**Standard practice.** P-22, P-25.

**Strongest reading.** Peak signal decreases where the wire is lower.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; C-007
- **Would settle it:** FEA against height for stepped, uniform-skin and topography-only models, with their differences compared to the data.
- **Summary:** A lower, narrower sidewall gives less signal for any conducting skin and for geometric reasons; channel counting is not separated from these.

### E-04: Signals scale with height

**Claim (verbatim).** "the SS-QSH and bulk signals scale with nanowire height" (Abstract)

**Internal evidence.** Height ratio 28/80 = 0.35; peak ratios 0.21/0.43 = 0.49 and 0.16/0.40 = 0.40, so not proportional. The top-face signal rises from about 0.145 to 0.175 V as height falls.

**Literature.** Not needed.

**Alternatives.** Baseline offsets in d(MIM)/dz would change the ratios; no baseline is stated.

**Standard practice.** P-12, P-14: one wire; excluded "defect-affected data" are not quantified.

**Strongest reading.** In one wire, sidewall peaks decrease and the top-face signal increases as the height decreases.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5c
- **Would settle it:** Several wires, signal against height with baseline and error bars.
- **Summary:** Peaks fall with height in one wire, but the bulk signal moves the opposite way and no scaling law is shown.

### E-05: Height dependence verifies origin

**Claim (verbatim).** "verifying the stair-stepped origin" (Abstract)

**Internal evidence.** The test shows the signal is not a single height-independent pair of hinge modes, the alternative the paper sets out in Fig. 1b. It does not separate N decoupled channels from a conducting facet of width proportional to height. The Summary calls the origin "undoubtedly demonstrated".

**Literature.** Coupled step-edge states forming surface states would also scale with facet width [C-011].

**Alternatives.** Trivial facet conduction; coupled edge states; geometric contrast.

**Standard practice.** P-8, P-18.

**Strongest reading.** The data disfavour a lone pair of hinge modes as the whole signal; they do not verify decoupled stair-step channels.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; C-011
- **Would settle it:** A measurement whose outcome differs between decoupled channels and a facet surface band, such as STS on the facet.
- **Defence:** Fig. 1b-c and p. 7 frame the test as stair steps against hinge states; that narrower conclusion survives (E-09).
- **Summary:** Height dependence argues against a lone hinge pair, but does not single out decoupled stair steps from other side-facet conduction.

### E-06: Bulk rise from sparse step states

**Claim (verbatim).** "this zone shows enhanced bulk signals because it contains sparsely distributed conducting SS-QSH states superimposed on the bulk response" (p. 7)

**Internal evidence.** Calculation: 52 nm of height lost over 10.3 µm is a 0.29° slope, or one 0.96 nm step per about 190 nm on average, well above the tip size, yet Fig. 5b shows no lines. The text says one step is weaker than the bulk signal.

**Literature.** None.

**Alternatives.** A thinner wire lets the tip field reach the substrate differently; contaminant changes.

**Standard practice.** P-6, P-25.

**Strongest reading.** The top-face signal is about 20% higher at the thin end.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b-c
- **Would settle it:** FEA of a uniform wire against thickness, and AFM/STM of the tapered surface.
- **Defence:** p. 7 presents this as "Additional support"; the height argument rests on the peak traces of Fig. 5c without it.
- **Summary:** The states invoked are not seen, and thickness alone could change the top-face signal; the paper offers this as additional support only.

### E-07: FEA reproduces the results

**Claim (verbatim).** "Our results are also successfully reproduced by finite-element analysis simulations." (Abstract; p. 7, Fig. 5e)

**Internal evidence.** Fig. 5e matches peak height and central level; tails are narrower than measured and the simulation dips below zero. Two resistivities are fitted. The later supplement shows that the fit shown is of a DC MIM simulation, while experiment measures d(MIM)/dz, for which parameters differ [C-007].

**Literature.** Not needed.

**Alternatives.** No fit of a model without side conduction is shown.

**Standard practice.** P-4, P-25.

**Strongest reading.** A model with conducting side layers can reproduce the Im profile at one position.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5e; C-007
- **Would settle it:** Fits of competing models (no side layer; uniform skin) to the same profile with the measured signal type.
- **Summary:** One profile shape is fitted with free resistivities; temperature, field and height dependences are not simulated.

### E-08: Fitted resistivities

**Claim (verbatim).** "the best fitting results indicate that ρ(α-Bi4Br4) = 0.735 Ω·m and ρ(SS-QSH) = 10-3 Ω·m, which is consistent with the estimated resistivity of SS-QSH and bulk states in Figs 3f and 4f" (p. 7)

**Internal evidence.** No uncertainties. Fig. 4f puts bulk at 0.12-0.39 Ω·m, not 0.735.

**Literature.** The published supplement states, for the same figure and bulk value (DC), ρ(SS) = 1e-2 Ω·m, and for d(MIM)/dz ρ(SS) = 3.33e-2 Ω·m with ρ(bulk) = 1.282 Ω·m [C-007]: 10 and 33 times the v1 channel value. Bulk-crystal transport is about 4e-4 to 2e-3 Ω·m at 77-300 K [C-004], 370 times or more below 0.735 Ω·m.

**Alternatives.** Nanowires may be more resistive than crystals; the fit depends on an assumed 2 nm layer.

**Standard practice.** P-3, P-4, P-19.

**Strongest reading.** A channel resistivity well below the bulk value is required by the fit.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs 3f, 4f; C-004; C-007
- **Would settle it:** A stated fit with uncertainties, and transport on a wire.
- **Defence:** The corrected values still lie in the highly conductive band of Figs 3f and 4f (p. 7), so channel well below bulk survives.
- **Summary:** The later supplement gives 1e-2 or 3.3e-2 Ω·m for the channel instead of 1e-3; either stays far below the fitted bulk value.

### E-09: Hinge states excluded

**Claim (verbatim).** "we thoroughly discuss higher-order hinge states and exclude them as possible origin of our observations" (p. 7; Supplementary Section 10)

**Internal evidence.** v1 refers to a section not supplied. The published Section 11 argues: same-side hinges would light one facet only; opposite-side hinges would not depend on height [C-007].

**Literature.** Parity rule [C-006].

**Alternatives.** Hinge modes on the several terraces of a rough facet are, in effect, step-edge states; the argument excludes only an isolated pair.

**Standard practice.** P-8.

**Strongest reading.** An isolated hinge pair cannot be the whole signal.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-007; C-006
- **Summary:** Two-sided channels and height dependence argue against a lone hinge-mode pair.

## Group E summary

- Verdicts: 2 Supported, 3 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
