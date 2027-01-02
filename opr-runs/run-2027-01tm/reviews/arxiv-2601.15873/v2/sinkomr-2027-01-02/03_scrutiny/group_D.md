# Group D: vortex-stripe registry

### D-01: constant wavelength, fourfold spread of spacing

**Check.** Fig. 4a's points lie in a narrow λ plane. Inverting the projection at λ = 1.30 nm (05_methods.md, Topic 4) gives δE from 0.16 to 1.69 meV, wider than 0.4-1.6 at the low end by an amount that depends on the assumed λ of each point. No per-vortex uncertainties are given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The plotted points show a near-constant wavelength and a several-fold spread in spacing.

### D-02: vortex type set by registry

**Claim (verbatim).** "The distinct vortex types are distinguished by the registry of their centers relative to the charge-stripe pattern" (abstract)

**Internal evidence.** The only evidence is Fig. 4a (27 orange and 33 gray markers). Reviewer inversion at λ = 1.30 nm: 21 of 27 zero-mode vortices lie within λ/8 of a node and 27 of 33 others within λ/8 of an antinode, 48 of 60 in all. That is a clear correlation, not a separation. The centre is located from the zero-bias maximum, which for the half-odd class has no zero-bias level to locate it by; positions are sampled every 1.25-2.5 Å while the class boundary is λ/8 = 1.6 Å from each centre. Neither blinding nor a stripe-phase fitting procedure is stated. One of the three vortices with line data in the main figures, #1, is labelled Majorana without a zero-bias peak (C-03). The Majorana fraction changes from 32% to 60% with thickness (Fig. S10), which registry alone does not explain.

**Alternatives.** Another local variable (disorder, local EF, film thickness) setting the type; analysis choices in locating centre and node.

**Standard practice.** P-9, P-14: per-vortex uncertainties, a stated blind procedure.

**Strongest reading.** Vortex type correlates statistically with registry.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-01, C-03
- **Basis:** paper: Figs. 4a, S10; p. 6; SM Sec. 2
- **Would settle it:** a table of λ, d, δE, class and uncertainties for the 60 vortices with d measured blind to class.
- **Summary:** Fig. 4a shows a correlation with many exceptions, not a sorting by registry.

### D-03: fewer than 5% deviate

**Claim (verbatim).** "A small fraction (<5%) of vortices deviates from this trend, which probably originates from finite measurement precision" (p. 6)

**Internal evidence.** No count, definition of "near" or list is given. Reviewer inversion of Fig. 4a with near meaning within λ/8: 12 of 60 deviate at λ = 1.30 nm (95% range 11-14 under a 3-pixel picking error); 19 and 20 at λ = 1.23 and 1.37. No single offset and class width, for period λ/2, does better than 10 wrong (λ = 1.30). If each point is given whichever λ in 1.23-1.37 favours the rule, 4 of 60 (6.7%) still deviate; only with λ free over 1.16-1.44 does the count reach zero. Drawing each point's λ from the stated 1.30 ± 0.07 nm independently of class (2000 draws) gives a median of 18 exceptions, 95% range 12-24, never fewer than 8.

**Alternatives.** Each point's λ differing from 1.30 nm; a wider definition of "near". The authors' per-vortex λ could give under 5%, but only if it is arranged with class and position in the rule's favour, which the figure does not let a reader check. The SM's resolution caveat (SM Sec. 2) explains exceptions; it does not give the count.

**Standard practice.** P-14.

**Strongest reading.** About four in five vortices follow the trend as plotted.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Would settle it:** the per-vortex d and λ values and the counting rule.
- **Summary:** The under-5% figure cannot be checked from the plot, which gives 12 of 60 exceptions at the mean wavelength.

### D-04: displacement switches the type

**Claim (verbatim).** "nanometer-scale displacement of vortex cores under repeated field applications can switch the vortex between Majorana and conventional character" (p. 6)

**Internal evidence.** Fig. S11 shows one field of view before and after cycling: a shift of about 1.0 nm and a change of spectrum. Stripe phase at the two positions is not shown; panel labels #10, #11 differ from caption numbers #7, #8; the "before" zero-bias feature is weak.

**Alternatives.** Different pinning environment near the impurity; tip change between the two runs.

**Standard practice.** P-9: repeated cycles with both directions.

**Strongest reading.** One vortex showed a different spectrum after moving.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S11
- **Would settle it:** several cycles on one site with d measured each time.
- **Summary:** A single uncontrolled event, without the stripe registry at either position.

### D-05: switching is reversible

**Check.** Only the change from integer to half-odd is shown; no return is reported (SM Sec. 3, Fig. S11).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S11; SM Sec. 3
- **Would settle it:** a third cycle that restores the zero-mode spectrum.
- **Summary:** Only one direction of the switch is shown.

### D-06: no correlation between type and level spacing

**Claim (verbatim).** "A local modulation of the chemical potential by the charge stripes … cannot, at least in its simple form, explain the vortex dichotomy … as no correlation is found between the vortex type and the EF-related CdGM level spacing" (p. 6)

**Internal evidence.** No test or group averages are given. From the inverted Fig. 4a points (Topic 4): mean δE is 0.81 ± 0.06 meV for zero-mode vortices and 1.03 ± 0.06 meV for others at λ = 1.30 nm (standard errors), permutation p ≈ 0.015, and the same difference at λ = 1.23 and 1.37 nm.

With λ drawn per point from 1.30 ± 0.07 nm, the difference keeps its sign in all 2000 draws (95% range 0.15-0.27 meV) and p < 0.05 in 87%.

**Reply from the paper.** p. 6 says δE does not distinguish the two classes, and SM Sec. 4 says no "strong" correlation is observed. The overlap bears this out: no threshold in δE separates the types, so the conclusion that chemical-potential modulation alone does not explain the dichotomy still stands once the wording "no correlation" is corrected.

**Alternatives.** Distributions overlap strongly, so spacing does not predict type for a single vortex. The sign of the difference (smaller δE, so larger EF, for zero-mode vortices) is opposite to the naive expectation that topological vortices have small EF, so it counts against the chemical-potential scenario rather than for it.

**Standard practice.** P-9: a stated test.

**Strongest reading.** Spacing alone does not separate the classes.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; SM Sec. 4
- **Would settle it:** the tabulated δE per vortex with a two-sample test.
- **Summary:** Mean spacing differs between classes in the plotted points; heavy overlap still leaves the paper's conclusion against a chemical-potential explanation standing.

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
