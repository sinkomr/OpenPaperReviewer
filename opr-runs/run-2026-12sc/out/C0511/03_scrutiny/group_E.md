# Group E: Band structure and topology

### E-01: multifold crossings

**Check.** Fig. 3b-e shows crossings at M, Γ and R between about -0.48 and +0.52 eV, with those at Γ (+0.09 eV) and R (-0.13 eV) closest to the Fermi level, as the symmetry of the space group requires.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The computed bands show the symmetry-enforced multifold crossings.

### E-02: quasiparticle types and charges

**Claim (verbatim).** "hosting Kramers-Weyl, double spin-1, and spin-3/2 quasiparticles with large topological charges." (Abstract)

**Internal evidence.** Degeneracies are visible in Fig. 3; charges (±1, ±2, ±4) are stated from symmetry, no Berry-flux or Chern-number calculation is shown. Their signs depend on the hand, which is inconsistent in the paper (A-01).

**Literature.** Cited to Bradlyn et al. [5], not opened in this review.

**Alternatives.** None for the degeneracies.

**Standard practice.** Compute the charges numerically for the material.

**Strongest reading.** The degeneracies exist and symmetry arguments assign the charge magnitudes.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, p. 5-6
- **Summary:** Node types and charge magnitudes follow from symmetry; no numerical Chern numbers are shown.

### E-03: Pd-4d character

**Check.** The Pd-4d curve dominates the projected density of states in Fig. 3a. The projection set omits Ag-4d and S-3p (E-04), but Pd-4d is large on any reading.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 3a shows dominant Pd-4d weight near EF.

### E-04: Wannier orbital set

**Claim (verbatim).** "Maximally localized Wannier functions were generated using WANNIER90 [65], starting from Ag-4p, Ag-3d, Pd-4s, Pd-4p, Pd-4d, and S-3s trial orbitals." (p. 10)

**Internal evidence.** Asserted; no comparison of Wannier and DFT bands is shown. Ag 3d is a deep core shell; the Ag valence 4d and S 3p, the main S valence states, are not listed, and Fig. 3a's legend matches this list.

**Literature.** Elementary electron configurations; no source needed.

**Alternatives.** Possibly mislabelled orbitals (Ag-4d, S-3p).

**Standard practice.** Show the interpolated against the ab initio bands.

**Strongest reading.** A Wannier model was built; its basis as written is not physical for this compound.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 10, Fig. 3a
- **Would settle it:** the input file and a band overlay.
- **Summary:** The listed basis includes core Ag 3d and omits Ag 4d and S 3p.

### E-05: topological surface states

**Claim (verbatim).** "The resulting surface spectrum reveals several topologically nontrivial surface states crossing the Fermi level." (p. 6)

**Internal evidence.** Fig. 3g,h show surface-weighted features. No termination or invariant is given; the text cites a Fig. 3(i) that does not exist, and calls the states "drumhead-like", a term for nodal-line systems.

**Literature.** Arcs follow from nonzero node charges.

**Alternatives.** Trivial surface resonances are not separated.

**Standard practice.** Trace an arc from one projected node to another.

**Strongest reading.** Surface states exist; bulk charges imply that some are arcs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3g,h; p. 6
- **Would settle it:** labelled node projections and the missing panel.
- **Summary:** Surface states are shown, but their topological origin is not traced and a cited panel is missing.

### E-06: Fermi pockets and topology

**Claim (verbatim).** "the pockets enclose all time-reversal invariant momenta (TRIMs), providing compelling evidence for the nontrivial topological character of this material." (p. 5)

**Internal evidence.** Fig. 3f shows the pockets. Enclosing TRIMs is not by itself a topological invariant; the argument that would make it one (pairing-state topology) is not made. The text calls this Fig. 3(c); it is 3(f).

**Literature.** None cited.

**Alternatives.** Ordinary metals also have Fermi surfaces around TRIMs.

**Standard practice.** State the invariant.

**Strongest reading.** The pockets surround the TRIMs.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5, Fig. 3f
- **Would settle it:** a computed invariant.
- **Summary:** Pockets around TRIMs alone do not show nontrivial topology.

## Group E summary
- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
