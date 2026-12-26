# Phase 3: Group D, Theory and simulation

### D-01: Condition for a chiral stripe window

**Check.** Setting f_VL = f_TC (S12, S14) gives t′ = (5+√10)E/2; requiring this to exceed 5(E+F)/2 gives F < 0.63E. The method follows [C-009]. "Universally" is within this Hamiltonian and hierarchy of anisotropies.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** I re-derived the VL/TC crossing at t′ = 4.08 E, which with CS onset at 5Λ′2/2 gives F < 0.63 to 0.64 E.

### D-02: Mean-field exchange parameters

**Claim (verbatim).** "JQ ≈ 3.59 K and J0 ≈ 2.44 K obtained from TN ≈ 20 K and the saturation field at low temperatures (µ0 HS ≈ 3 T)" (Supp. Note 4, p. 13)

**Internal evidence.** h_S = S(JQ − J0 + 2E + 2F) = 3.5 × 1.45 K = 5.08 K; µ0H = h_S/(2µB/kB = 1.343 K/T) = 3.78 T. Without anisotropy: 4.03 K → 3.00 T. TN = (JQ/2+E)/A = 20.2 K agrees. Fig. 1b has the VL boundary at 2.75 T at 10 K; my estimate from the stated formulas with b = B·TN is about 3.9 T, so the field conversion used for Fig. 1b is unclear to me.

**Literature.** None.

**Alternatives.** A different g factor or field convention; none is stated.

**Standard practice.** State the field conversion and fit values consistently (P-14).

**Strongest reading.** The parameters reproduce TN and are of the right size for the saturation field.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. S40, Supp. Note 4, Fig. 1b
- **Would settle it:** State how J0 and the Fig. 1b field axis were computed.
- **Summary:** J0 follows from 3 T only if E and F are dropped; with the stated anisotropies Eq. S40 gives about 3.8 T.

### D-03: Vortex-lattice instability at saturation

**Check.** M± has eigenvalue h − hS on the soft mode; E_VL − E_fan is negative when JQ > J2Q. Holds for E > 0 and weak anisotropy.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The quadratic form and the VL-versus-fan energy comparison follow.

### D-04: Four low-energy magnon branches

**Check.** I diagonalized the 8×8 matrix (S55) at δq = 0 with the simulation parameters at h = 1.10, 1.05 and 1.00: gaps 0.122/0.093, 0.168/0.138, 0.205/0.177, matching S67 and S70, plus two Goldstone pairs.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Numerical diagonalization of Eq. S55 gives four zero eigenvalues and two gaps equal to Eqs. S67 and S70.

### D-05: Phason softening field

**Check.** Zeroing 2SE + ρ²(JQ+J2Q−2J±)/2 with ρ² from S44 gives Eq. 2; the parameters give hS = 1.155, hC = 0.983, hTC = 0.925, as quoted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Eq. 2 follows from S65; I obtain hC = 0.983 for the simulation parameters.

### D-06: Numerical CF phase

**Check.** Figs. S5 and S6 report the lowest-energy random starts falling in TC, CF, VL and FP classes. One parameter set is shown; I did not rerun the simulation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Candidate-state and random-start relaxations find the same sequence for the chosen parameters.

### D-07: Weak harmonics in CF

**Claim (verbatim).** "higher harmonics of the CF phase are weak, so their structure factors are several orders of magnitude smaller than the principal ones (see Fig. 4)." (Sec. II D, p. 6)

**Internal evidence.** Fig. 4b at h = 0.91: |S(Q1+Q2)|² ≈ 1e-3, |S(Q1)|² ≈ 0.1, |S(Q2)|² ≈ 0.03 (read to a factor of about 1.5).

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** State the range.

**Strongest reading.** The harmonic is at least about 30 times weaker than the weaker principal peak, below the experimental limit.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Would settle it:** Quote the ratio at the onset field.
- **Summary:** At CF onset the harmonic is only about 1.5 to 2 orders below the principal peaks; "several orders" holds near the VL side.

### D-08: Model describes the observed sequences

**Claim (verbatim).** "Model (1) faithfully describes experimentally observed sequences of phase transitions at high and low temperatures." (Sec. II D, p. 6)

**Internal evidence.** Low T: model TC/CF/VL boundaries at h/hS = 0.91/1.155 = 0.79 and 1.00/1.155 = 0.87. Experiment at 2 K (Fig. 1a): about 1.1/2.85 = 0.39 and 1.65/2.85 = 0.58, ±0.03. High T: Fig. 1b gets VL, CS, TC in order; F < 0.64E was imposed to obtain CS. The simulation uses Q = π/3 (observed about π/5) and different parameters from the mean-field diagram.

**Literature.** None.

**Authors' strongest reply.** The sentence claims only the sequences of transitions (Sec. II D, p. 6), in a model called minimal (p. 5), not the boundary positions. The order does match, so a caveat on fields, parameters and independence is enough (Phase 7).

**Alternatives.** Other minimal models can give the same order of phases; the phase labels attached to experiment come from this model, so the agreement is not an independent test of them.

**Standard practice.** Fit one parameter set to measured scales and compare boundaries (P-14).

**Strongest reading.** A minimal model can produce the same order of phases as the experiment.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1a, Fig. 4, Supp. Note 7.A
- **Would settle it:** One parameter set constrained by inelastic data or magnetization, with boundaries compared quantitatively.
- **Summary:** The order of phases can be reproduced with chosen parameters, but the CF window sits at 0.79-0.87 of saturation against 0.39-0.58 for the A phase.

## Group D summary

- Verdicts: 5 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: see the registry Depends on lines.
- Registry changes made in this phase: none
