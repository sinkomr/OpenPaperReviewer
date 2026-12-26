# Phase 3: Group C: Calculated lattice dynamics

### C-01: Imaginary mode at Γ

**Claim (verbatim).** "The strong low-energy instability at Γ reaches approximately -70 cm-1, and the symmetry analysis identifies an unstable mode as a Raman-active 𝐵𝑔 phonon" (Sec. 2.3, Fig. 3a, Table S1)

**Internal evidence.** Fig. 3a shows a branch at about −70 cm⁻¹ at Γ and Table S1 lists −70.51 (Bg). This is what the calculation returns; whether it is physical is judged in C-03.

**Literature.** None needed for the calculated value.

**Alternatives.** Numerical origin of the imaginary value (see C-03).

**Standard practice.** Convergence tests would be expected (P-28).

**Strongest reading.** The reported calculation has an imaginary Bg mode at Γ.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; Table S1
- **Summary:** The figure and table show the calculation returns a Bg mode near −70 cm⁻¹ at Γ.

### C-02: Finite-q instability near the CDW vector

**Claim (verbatim).** "Notably, this finite-𝑞 instability occurs close to the experimentally reported CDW modulation vector, qCDW ≈(0, 0.483, 0), suggesting a direct connection between the calculated lattice instability and the observed incommensurate CDW modulation." (Sec. 2.3, Fig. 3a)

**Internal evidence.** Fig. 3a: the lowest branch is about −70 cm⁻¹ at Γ and at the Y2 and M2 ends, and positive (roughly +15 to +40 cm⁻¹) through the middle of Γ–Y2. The text reads the path end as q_b ≈ 0.5. For a C-centred cell, (0, 0.5, 0) is not a high-symmetry point. The standard label Y2 is the point equivalent to (0, 1, 0) in conventional reciprocal units (reviewer calculation with seekpath/spglib on this cell: primitive (−½, ½, 0) → conventional (−1, 0, 0) ≡ (0, 1, 0), since (1, 1, 0) is a reciprocal lattice vector).

**Literature.** The path convention is that of Hinuma et al. [C-016]. Watson et al. state that along the chain direction one reaches Y at (0, 2π/b, 0), beyond the zone boundary [C-001].

**Alternatives.** Two readings of the plot. (i) Γ→Y2 runs along b*: q_CDW is at 48% of the segment, where every branch is positive. This reading fits the dispersion, which rises to high frequency mid-segment and returns low. (ii) Γ→Y2 runs along a* (the seekpath default basis): the whole path has q_b = 0 and never samples q_CDW. A third reading, Y2 = (0, ½, 0), would rescue the location but is not a standard label and fits the dispersion poorly.

**Standard practice.** Path coordinates and the q points computed exactly should be stated. A 1×2×1 supercell resolves only multiples of b*/2 along the chain (P-28).

**Strongest reading.** The calculation has imaginary modes at Γ and at zone points equivalent to long wavelength along the chain. It does not show an instability at or near q_CDW.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; C-001; C-016
- **Would settle it:** Publish the coordinates of Y2 and M2 and compute ω along Γ→(0, 0.483, 0) b*, with a supercell that resolves it.
- **Summary:** On the plotted path the imaginary modes are at the two ends, not at the CDW wavevector, which either lies mid-path where all modes are stable or is not on the path.

### C-03: Dynamical instability of the monoclinic phase

**Claim (verbatim).** "Such imaginary frequencies indicate that the high-symmetry monoclinic phase is dynamically unstable against specific collective lattice distortions within the harmonic approximation." (Sec. 2.3, p. 6)

**Internal evidence.** A −70 cm⁻¹ Bg mode at Γ predicts that C2/m distorts without enlarging the cell. The observed distortion has q = (0, 0.483, 0), and the paper's Raman data at 300 K and below show no soft Bg mode near zero. No convergence test, smearing, spin–orbit or van der Waals treatment is reported.

**Literature.** The low-temperature structure is an incommensurate modulation [C-005].

**Alternatives.** Numerical artefact of the supercell or relaxation; a real harmonic instability removed by zero-point and thermal anharmonicity (speculative, not tested).

**Standard practice.** Convergence checks before interpreting imaginary modes.

**Strongest reading.** Within this calculation the structure is unstable; that the real structure has a corresponding instability is not shown. The sentence itself says 'within the harmonic approximation', and neither the abstract nor the Conclusion uses the Γ mode, so the finding calls for a caveat (the link to the CDW is judged in C-02).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; C-005
- **Would settle it:** Phonons recomputed with larger supercells, denser k-mesh, a van der Waals correction and re-relaxed symmetry, showing whether the Γ mode survives.
- **Summary:** The calculation returns imaginary modes, but a large instability at zero wavevector is not what experiment shows, and no convergence test is given.

### C-04: Ta(2)–Se character of the unstable region

**Claim (verbatim).** "The atom-projected phonon density of states (Figure 3b-d) shows the unstable low-frequency vibrational region, which is dominated primarily by contributions from the Ta (2)-Se sublattice" (Sec. 2.3, Fig. 3b–d)

**Internal evidence.** In Fig. 3b Ta2 lies slightly above Ta1 below zero, both near the axis. The Se panel (axis to 0.6) cannot be read there, and Se1 and Se2 are not labelled by the Ta they bond to. No integrated weights are given.

**Literature.** None cited.

**Alternatives.** Comparable Se or Ni participation; weight set by mass rather than by the driving displacement.

**Standard practice.** Report mode eigenvectors.

**Strongest reading.** Ta2 carries somewhat more weight than Ta1 in the imaginary region.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b-d
- **Would settle it:** Eigenvector of the unstable mode with the weight on each of the ten sites.
- **Summary:** At the plotted scale the projected densities in the imaginary region are close to zero and cannot show which sublattice dominates.

## Group C summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-04
- Registry changes made in this phase: none
