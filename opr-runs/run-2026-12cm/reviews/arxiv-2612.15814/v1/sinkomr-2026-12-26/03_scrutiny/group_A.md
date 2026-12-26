# Scrutiny, group A: Samples and structure

### A-01: Single-phase Pnma for all compositions

**Check.** The x = 1.0 refinement is shown (Fig. 1a); Table I gives Rwp 7.5-8.4 % for all three. Patterns for x = 0 and 0.5 are only shown near two reflections. Ref. [16] found a 6.5 % LaCa2RuO6 impurity in its own x = 1.0 sample [C-001], so the unshown region matters somewhat, but nothing in the paper indicates a second phase.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Refinement shown for one composition and R factors given for all.

### A-02: Mn and Ru fully disordered

**Claim (verbatim).** "For this space group, Mn and Ru share the same crystallographic site, meaning that the TM ions are disordered throughout the lattice." (Sec. III, p.3; Sec. V)

**Internal evidence.** Sharing one site is an assumption of the refinement model. The evidence against order is that Pnma fits, with no superstructure reflections mentioned. Sec. V says this 'implies complete anti-site disorder'.

**Literature.** Neutron work on related compositions finds no long-range Mn/Ru order (Ref. [16], read as preprint) [C-001].

**Alternatives.** Short-range or partial order, which lab XRD does not exclude.

**Standard practice.** A log-scale view at the positions of rock-salt superstructure reflections, or neutron/electron diffraction (P-16). (P-5, P-16)

**Strongest reading.** No detectable long-range Mn/Ru order in lab XRD.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, p.3; C-001
- **Would settle it:** Neutron diffraction with refined site occupancies and diffuse-scattering analysis.
- **Summary:** XRD with a shared site shows no long-range order, not complete short-range disorder.

### A-03: Cell volume grows with La

**Check.** Peaks move monotonically to lower angle (Fig. 1b) and the refined volumes are 217.43, 226.42 and 235.29 Å3.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Peak shift and refined volumes agree.

### A-04: Lattice parameter a for x = 1.0

**Claim (verbatim).** "a (Å) 5.3952(2) 5.4527(1) 5.55256(1)" (Table I, p.4)

**Internal evidence.** a·b·c = 5.55256 × 7.7602 × 5.4872 = 236.44 Å3, but the table gives V = 235.29(1) Å3. With a = 5.52556 the product is 235.29 Å3 exactly, so two digits appear exchanged. The quoted uncertainty (1 in the fifth decimal) is also ten times smaller than for the other samples.

**Literature.** Not needed.

**Alternatives.** V rather than a could be wrong, but 5.52556 reproduces V to the last digit.

**Standard practice.** Table values should recompute (P-10). (P-9, P-10)

**Strongest reading.** The volume is self-consistent with a = 5.52556 Å.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I
- **Would settle it:** The GSAS output for x = 1.0.
- **Summary:** Printed a gives V = 236.44 Å3, not the tabulated 235.29 Å3.

### A-05: Mn/Ru–O bond length increases

**Check.** Table I: 1.948, 1.972, 1.983 Å. The paper cautions that oxygen positions are weakly constrained; a longer average bond also follows from the volume increase and from larger Mn3+, so the direction is robust even if the printed ±0.0001 Å is not.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Direction follows from the refinement and the volume increase.

### A-06: Mn–O–Ru angle increases monotonically

**Claim (verbatim).** "⟨Mn-O-Ru⟩ (◦ ) 152.58(1) 154.11(1) 157.02(1)" (Table I, p.4; Fig. 1(c); Secs. IV, V)

**Internal evidence.** The angle depends on oxygen coordinates, which the paper says are uncertain ('should be interpreted with caution'). The table nevertheless gives ±0.01°, and despite that caveat Secs. IV and V build the hybridization and bandwidth argument on the trend.

**Literature.** The same group's earlier refinement of x = 0.5 (Ref. [15], preprint) reports Mn–O–Ru angles of 152.27(1)° and 153.23(1)° and calls them slightly smaller than in Ca2MnRuO6; here the average is 154.11° and larger than x = 0. The same preprint elsewhere quotes 154.11° as the experimental average for x = 0.5 when comparing with its DFT angle, so it is not consistent with itself and does not by itself settle the direction of the trend [C-002]. The lattice parameters also differ (b = 7.680 vs 7.666 Å, c = 5.426 vs 5.417 Å).

**Alternatives.** The apparent trend can come from refinement correlations in oxygen positions, or sample-to-sample differences.

**Standard practice.** Neutron or synchrotron refinement; realistic uncertainties (P-16). (P-2, P-9, P-16)

**Strongest reading.** A tendency to larger angle with La is plausible from the larger tolerance of the lattice, but its size and, between x = 0 and 0.5, its sign are not fixed by these data.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III, p.4; Table I; C-002
- **Would settle it:** Neutron powder refinement of all three samples.
- **Summary:** Oxygen positions from Cu Kα cannot carry ±0.01°, yet the hopping argument relies on the trend.

### A-07: Volume expansion explained by A-site radius

**Claim (verbatim).** "and was expected since the La3+ ionic radius (1.36 Å) is slightly larger than that of Ca2+ (1.34 Å) in XII coordination" (Sec. III, pp.3-4)

**Internal evidence.** The A-site difference is 0.02 Å, averaged over half the A sites at x = 1.0 (≈0.01 Å). The volume rises 8.2 % (217.43 to 235.29 Å3), about 2.7 % linearly (≈0.05 Å per 1.95 Å bond). The radius change on reducing Mn4+ to Mn3+ (0.53 to 0.645 Å, recalled Shannon values, not opened here) averaged over the two B cations is ≈0.06 Å, the right size.

**Literature.** Shannon radii [45] were not opened; the values for Mn are recalled.

**Alternatives.** B-site reduction (Mn4+ to Mn3+, or Ru reduction) is the main cause.

**Standard practice.** Attribute the expansion to the dominant radius change. (P-10)

**Strongest reading.** The expansion has the expected sign for La substitution.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I, Sec. III
- **Would settle it:** A bond-valence or radius estimate of each contribution.
- **Summary:** The A-site radius difference is too small; B-site reduction is the likely main cause.

### A-08: Grain size changes across the series

**Check.** Images and histograms show clearly finer grains for x = 1.0. The number of grains counted is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Images show the finer grains.

### A-09: Mn/Ru off-stoichiometry not the driver

**Claim (verbatim).** "it is reasonable to assume that the evolution of the physical properties described below is not primarily associated with variations in the Mn/Ru ratio across the series" (Sec. III, p.3)

**Internal evidence.** The paper reports preliminary neutron/synchrotron evidence of a Mn/Ru deviation at x = 0.5, not shown, and says XRD cannot fix the ratio. No composition analysis (EDS, ICP) is given.

**Literature.** Ref. [16] allows Mn/Ru off-stoichiometry in its samples [C-001].

**Alternatives.** Ru volatility could differ between compositions, since the La/Ca mix changes reactivity.

**Standard practice.** Measure the Mn/Ru ratio in each sample. (P-4, P-5)

**Strongest reading.** It is an assumption, stated as one.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III, p.3
- **Would settle it:** EDS or ICP cation analysis of the three samples.
- **Summary:** The ratio is not measured; a shared synthesis route does not fix it.

## Group A summary

- Verdicts: 4 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-06
- Registry changes made in this phase: none
