# Phase 3: Group F, Exact diagonalization

### F-01: Three ground states and a gap

**Check.** Three states at 0 and the next near 4.8 meV. Dielectric constant, screening, model parameters and cluster shape are only said to be in the supplement. Reddy et al. obtain gaps of order 2 meV at their parameters [C-005].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b)
- **Summary:** Fig. 4(b) shows the spectrum; the inputs are not stated in the main text.

### F-02: Spectral flow over three flux quanta

**Claim (verbatim).** "the three ground states evolve into each other and return to themselves after three flux quanta are inserted without gap closing" (Results, p. 13; Fig. 4(c))

**Internal evidence.** Fig. 4(c) shows only the three low states (spread ≤ 11 μeV). The excited states are absent, so "without gap closing" is asserted, though a collapse from about 5 meV would be surprising.

**Strongest reading.** The three states exchange with period three flux quanta.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c); C-005
- **Would settle it:** Plot the first excited state on the same flux axis.
- **Summary:** The flow and period are shown; the gap under flux is not plotted.

### F-03: Uniform occupation rules out CDW

**Claim (verbatim).** "the orbital density of the ground state is uniform, as demonstrated in Fig. 4(d), ruling out the CDW formation" (Results, p. 13)

**Internal evidence.** Fig. 4(d) plots orbital occupation of one eigenstate, 0.26–0.37. The orbitals are momentum states (the same K1+N1·K2 axis as Fig. 4(b)). An eigenstate of total momentum has translation-invariant density whether or not the system orders, and a tightly localized Wigner crystal has a flat momentum distribution. Charge order appears in density correlations, which are not shown. N1, N2 and the cluster shape are not given, so it cannot be checked that the cluster admits the CDW momenta.

**Literature.** Reddy et al. diagnose CDW at ν = 1/3 from three near-degenerate states at γ, κ+, κ− on clusters chosen to hold a tripled cell, and find it at θ = 2° [C-005]. Wang et al. use uniform n(k) as an indicator favouring an FCI at −2/3 [C-007], so it is common supporting evidence, not an exclusion.

**Alternatives.** A CDW not accommodated by the cluster; a crystal favoured by band mixing, which the projection removes [C-006].

**Standard practice.** S(q), several cluster sizes, parameter scan (P-13).

**Strongest reading.** The occupation is consistent with an FCI.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(d); C-005; C-006
- **Would settle it:** The density structure factor S(q) at the √3×√3 wavevectors, on clusters shown to contain those momenta, versus interaction strength and band mixing.
- **Summary:** Orbital (momentum) occupation of a momentum eigenstate is not a measure of real-space charge order.

### F-04: Uniformity matches an FCI, citing [50]

**Claim (verbatim).** "matching the homogeneity of an FCI ground state[50]" (Results, p. 13)

**Internal evidence.** Fig. 4(d) itself varies by about ±15%.

**Literature.** Liu et al. report that the exact Laughlin-like states at 1/3 filling in ideal Chern bands have non-uniform density tracking the quantum geometry [C-008]; the density in question is the momentum-space occupation n(k), the quantity of Fig. 4(d). Their system is chiral twisted bilayer graphene, and homogeneity is not offered there as an FCI signature.

**Strongest reading.** An FCI need not be homogeneous; its density follows the band geometry.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-008
- **Would settle it:** Cite the source for what it shows, or drop the appeal to homogeneity.
- **Summary:** The cited paper stresses that even an ideal Laughlin-like FCI at 1/3 has non-uniform density.

### F-05: ED supports the interpretation

**Claim (verbatim).** "Theoretical calculations based on the exact diagonalization method further support the interpretation of this topologically non-trivial state." (Abstract)

**Internal evidence.** One parameter point, one cluster, single-band projection. The introduction itself says the two lowest bands are separated by an energy comparable to the interaction, allowing substantial mixing and CDW competition. The many-body gap of about 5 meV against a band gap of about 8–9 meV does not make mixing obviously small.

**Literature.** He et al. (DMRG, lattice model at about 3.7°) find the −1/3 FCI survives only where band mixing is negligible, and that mixing favours a Wigner-crystal CDW [C-006]. Reddy et al. find the −1/3 FCI–CDW balance depends on twist angle [C-005].

**Alternatives.** CDW ground state with realistic screening and mixing.

**Standard practice.** Parameter and band-number dependence (P-13, P-14).

**Strongest reading.** A single-band model at the chosen parameters has an FCI-like ground state at −1/3. This says what is possible, not what the device hosts.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b)–4(d); C-005; C-006
- **Would settle it:** ED including the second band, with a scan of dielectric constant and stated cluster, showing where the FCI survives against a CDW.
- **Summary:** The ED shows an FCI is possible in a single-band model at one unstated parameter point.

## Group F summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-05
- Registry changes made in this phase: none
