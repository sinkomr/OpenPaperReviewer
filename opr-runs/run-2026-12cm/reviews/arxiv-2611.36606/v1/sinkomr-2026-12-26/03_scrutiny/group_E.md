# Group E: Interpretation, scope and significance

### E-01: Rigid cluster size controls arrest

**Claim (verbatim).** "the probability of flow arrest is fundamentally controlled by the number of particles required to form rigid spanning structures during discharge" (Abstract)

**Internal evidence.** The evidence is that ncluster(n) and -ln pn(n) have similar powers at mu_r = 0 and 1 (2D circular grains). pn is not plotted against ncluster, intermediate friction is not analysed (stated in Methods), and no experiment or non-circular case measures a rigid cluster. The text itself says the match "strongly suggests".

**Literature.** The idea of a clogging region whose size sets the probability is in [26] [C-001]; the rigidity route to it is what is new here.

**Alternatives.** Arch size, region geometry (C-05, D-03) or transient discharge (B-02) can produce matching trends without ncluster being causal.

**Authors' best reply.** The theory (p. 4) predicts both pairs of exponents and two independent measurements return them. That is agreement in two limits; the text itself (p. 6) says it only strongly suggests control, so the abstract's wording stays stronger than the evidence.

**Standard practice.** P-6, P-9, P-10: a test across intermediate friction or shapes where ncluster predicts pn.

**Strongest reading.** In simulations of discs at the two friction limits, the scaling of minimal rigid cluster size resembles that of the arch-size probability.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3c, 4b; p. 6
- **Would settle it:** Plot -ln pn against ncluster for several mu_r, mu and shapes and test for a single relation.
- **Summary:** The support is matching scalings at two friction limits in simulation, not a test of control.

### E-02: Quadratic also when sliding is free

**Claim (verbatim).** "the minimum number of particles required for clogging scales quadratically with the arch size when grains are free to slide or roll" (Abstract)

**Internal evidence.** The pebble-game runs use mu = 1 only, with mu_r = 0 or 1. Free sliding with blocked rolling enters only through the exponent alpha of Fig. 5 and an equivalence argument, not through any cluster count. The pebble game gives two constraints per contact when either motion is blocked (Methods, p. 9), so on the same network the two cases count alike; no network from a free-sliding run was analysed. This part alone would call for a caveat; the Major rating rests on the quadratic law itself (D-05), which this headline sentence repeats. The quadratic for free rolling is itself qualified (D-05).

**Literature.** Not applicable.

**Alternatives.** Sliding-free contacts remove tangential constraints and alter force balance; the mapping is assumed.

**Standard practice.** P-9, P-11.

**Strongest reading.** Shown (with D-05's caveat) for free rolling with blocked sliding.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Methods, p. 9-10; p. 5-6
- **Would settle it:** Pebble-game cluster sizes for mu near 0 with mu_r = 1.
- **Summary:** Inherits the D-05 caveat; no free-sliding network was analysed.

### E-03: Shape and friction set the minimal cluster

**Claim (verbatim).** "particle shape and friction determine the minimum number of particles required to form a rigid spanning structure through the balance between degrees of freedom and interparticle constraints." (Conclusion, p. 6)

**Internal evidence.** Cluster counts exist only for circular grains. For gears and crosses the frictionless NSCD runs and experiments give avalanche and arch sizes, and the link to constraints is by analogy with rolling friction. Shape in frictionless interlocking grains acts through contact geometry and multiple contacts, which are not counted.

**Literature.** Earlier work cited in the paper treats rolling resistance as a proxy for shape [35-37]; not opened.

**Alternatives.** Shape may act through packing density, dilation or arch geometry.

**Authors' best reply.** The paper argues (p. 2) that reduced mobility of non-circular grains is commonly captured by discs with sliding and rolling resistance. That is a proxy taken from other work, not a test on these shapes.

**Standard practice.** P-9, P-20.

**Strongest reading.** Friction limits change the minimal cluster count for circular grains.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 4, S4, S5; Methods p. 9-10
- **Would settle it:** Constraint counting or pebble-game analysis on the gear and cross contact networks.
- **Summary:** Friction is tested at two limits; shape is never put through the rigidity analysis.

### E-04: Foundation for the empirical law

**Claim (verbatim).** "our results provide a physical foundation for the long-standing empirical scaling of the clogging probability with the outlet-to-particle size ratio and explain its breakdown for non-circular particles." (Conclusion, p. 6)

**Internal evidence.** It rests on E-01 and E-03, on a heuristic exponent argument (D-03) with an unmeasured single-particle probability q, and on low-exponent data that are partly transient (B-02).

**Literature.** [26] already offered a region-scaling argument for the exponent [C-001]; [27] reports the same dimensional scaling from simulations and compiled data [C-007].

**Alternatives.** Geometric self-similarity of the clogging region.

**Standard practice.** P-9, P-11.

**Strongest reading.** A rigidity-counting account consistent with alpha = 2 for freely rolling 2D discs, and a proposed reason for lower exponents.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: conclusion; Figs. 2c, 3c, 4b
- **Would settle it:** A quantitative prediction (alpha or prefactor) for a shape or friction case not used to motivate the model.
- **Summary:** A consistent scaling picture for discs; the explanation of the shape breakdown remains a hypothesis.

### E-05: No prior framework

**Claim (verbatim).** "To date, no such framework exists, leaving the underlying mechanism governing clog formation an open question." (Introduction, p. 1)

**Internal evidence.** Asserted from the literature summary.

**Literature.** [26] models the exponent for spheres and [27] a dimensional scaling; neither covers shape [C-001, C-007].

**Alternatives.** Two searches are not a literature survey.

**Standard practice.** None.

**Strongest reading.** No rigidity-based account covering shape was found.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** C-001; C-007
- **Summary:** Limited searches found no earlier framework covering shape and grain properties.

### E-06: Extension to 3D

**Claim (verbatim).** "The total number of particles involved in clog stability therefore scales as n3 , consistent with the scaling laws reported in 3D [26, 27]." (Outlook, p. 6)

**Internal evidence.** An analogy argument; the paper states that the minimal cluster cannot yet be measured in 3D.

**Literature.** [26] fits an exponent 3.0 ± 0.2 [C-001]; [27] reports exponent equal to dimensionality [C-007].

**Alternatives.** The same exponent follows from a region of size width^3 without rigidity.

**Standard practice.** None.

**Strongest reading.** Consistent with 3D data, not shown to follow from rigidity.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6; C-001; C-007
- **Would settle it:** 3D rigidity analysis of simulated domes.
- **Summary:** Exponent 3 is reported; the 3D rigidity argument for it is untested.

### E-07: Pebble game restricted to 2D

**Claim (verbatim).** "current combinatorial algorithms such as the pebble game are restricted to 2D systems [49]." (Outlook, p. 6)

**Internal evidence.** Asserted with one citation.

**Literature.** [49] states that the pebble game has been used for 3D bond-bending networks and constructs an approximate one for general 3D networks [C-002].

**Alternatives.** The intended meaning may be that no exact algorithm exists for general 3D central-force networks, or for frictional contacts; the sentence says more.

**Standard practice.** P-20.

**Strongest reading.** Exact general 3D rigidity analysis remains hard.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002
- **Would settle it:** Rewording, or a statement of which 3D constraint class lacks an algorithm.
- **Summary:** The cited paper itself presents pebble games for 3D networks.

### E-08: Broader implications

**Claim (verbatim).** "any property that modifies the balance between degrees of freedom and constraints is expected to significantly alter the clogging probability." (Outlook, p. 6)

**Internal evidence.** No data vary deformability, dilution or inertia.

**Literature.** Not checked.

**Alternatives.** Each can act through other routes than constraint counting.

**Standard practice.** P-11.

**Strongest reading.** A hypothesis suggested by the friction results.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6
- **Would settle it:** Simulations varying one of those properties with the predicted change stated in advance.
- **Summary:** Deformability, dilution and inertia are not examined.

## Group E summary

- Verdicts: 1 Supported, 5 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
