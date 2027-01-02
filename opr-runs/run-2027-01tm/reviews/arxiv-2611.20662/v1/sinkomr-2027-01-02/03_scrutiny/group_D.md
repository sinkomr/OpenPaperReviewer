# Group D: First-principles magnetism

### D-01: Easy axis

**Claim (verbatim).** "Among the considered orientations, magnetization along the [001] direction yields the lowest total energy, identifying [001] as the preferred magnetization direction" (Sec. IV.E.1, p. 8; Table S-I)

**Internal evidence.** Table S-I: [001] 0.0, [010] 3.3, [100] 4.9 meV/f.u. In I-43d, which the paper states, three-fold axes map the three cube axes into one another, so ferromagnetic states along them are degenerate.

**Literature.** This follows from the stated space group; no source needed.

**Alternatives.** The differences would arise from different self-consistent 4f orbital occupations in DFT+U, or an unconverged or symmetry-reduced setup. The paper reports neither check.

**Standard practice.** Symmetry-equivalent states reproduced to within the quoted energy resolution, with occupation-matrix control (P-27).

**Strongest reading.** The calculations have a spread of at least about 5 meV/f.u. between states that should be identical.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table S-I; space group stated in Sec. IV
- **Would settle it:** Recompute the three axes with occupation-matrix control and show they agree.
- **Summary:** Cubic symmetry makes [100], [010] and [001] equivalent, so the listed differences are numerical.

### D-02: High spin polarization

**Claim (verbatim).** "Here, Nd4Sb3 is established as a highly spin-polarized" (Abstract; Sec. IV.E.1)

**Internal evidence.** Fig. 7 (collinear FM, no spin-orbit coupling, DFT Fermi level) shows a strongly suppressed spin-down DOS. No polarization value is given, and none for Configuration-2 or with spin-orbit coupling. The AHC comparison later moves EF by 0.12-0.2 eV. The experimental support offered is the T^3 law (B-02), which does not carry it.

**Literature.** No independent study of Nd4Sb3 polarization was opened.

**Alternatives.** The choice U = 6 eV and the 4f treatment set the exchange splitting; no sensitivity test is shown.

**Standard practice.** Report P at EF and at the shifted filling, with SOC; measure it (P-13).

**Strongest reading.** DFT+U predicts a strongly spin-polarized collinear ferromagnetic state.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7, Fig. 2d
- **Would settle it:** Andreev reflection measurement; computed P with SOC for Configuration-2.
- **Summary:** Shown only by collinear DFT+U without SOC; no measurement of polarization.

### D-03: Moment validation

**Check.** µeff (paramagnetic) is not the ordered moment that DFT gives. The measured saturation is 2.14-2.3 µB/Nd, well below 3.69. [58] is a 1980 handbook volume, not opened [C-014].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, Fig. 2a
- **Would settle it:** Compare DFT with the ordered moment and state the crystal-field or orbital treatment.
- **Summary:** 3.58 µB is the paramagnetic effective moment; the ordered moment measured is about 2.1-2.3.

### D-04: Preferred state

**Claim (verbatim).** "First-principles calculations identify an energetically preferred non-coplanar state" (Abstract; Sec. IV.E.2; Table I)

**Internal evidence.** Table I: Configuration-2 lies 13 meV/f.u. below Configuration-5 and 19 below FM. Only five hand-chosen canted states were tried. States equivalent by symmetry differ by up to 4.9 meV/f.u. (D-01). Whether directions were relaxed self-consistently is not said. The paper does note that the energies are close and the states competing.

**Literature.** No independent calculation was opened.

**Alternatives.** 4f local minima in DFT+U can reorder states separated by tens of meV; the choice of U is untested.

**Standard practice.** Occupation control, several U values, constrained-moment scan (P-27).

**Strongest reading.** Among the states tried, a canted one has the lowest computed energy.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I, Table S-I, Fig. S6
- **Would settle it:** Repeat with occupation-matrix control and self-consistently relaxed moment directions.
- **Summary:** Lowest of six trial states, by margins close to the calculation's own inconsistency.

### D-05: Scalar spin chirality

**Claim (verbatim).** "For example, among the Nd spin triplets considered within the unit cell, values as large as |χijk | ∼ 0.35 µ3B are obtained." (Sec. IV.E.2, p. 9; Abstract)

**Internal evidence.** |χ̃| ≈ 9.5×10^-3 against a maximum of 1: the third moment of a triplet is of order half a degree out of the plane of the other two. Fig. S6c, and the inset of Fig. 11b, draw Configuration-2 with only two distinct directions, for which every triple product vanishes. The reason given for three-dimensionality, that mx, my and mz are all finite, does not imply non-coplanarity. Moment vectors are not tabulated. σzx ≈ 0 in Fig. 11b is what a net moment in the xz plane would give.

**Literature.** Not needed.

**Alternatives.** The small value could be self-consistency noise or a small real SOC-induced tilt; no convergence test distinguishes them.

**Standard practice.** Tabulated moment vectors and the sum of chirality over the cell (P-18).

**Strongest reading.** A canted two-direction state, at most very weakly non-coplanar.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S6c, Fig. 11b, Eq. 11
- **Would settle it:** Publish the converged moment vectors and the net chirality per cell.
- **Summary:** The quoted chirality is about 1 % of maximum and the drawn state has only two moment directions.

### D-06: Route to the topological Hall effect

**Claim (verbatim).** "providing a microscopic route to the real-space Berry phase underlying the topological Hall effect." (Abstract; Sec. V)

**Internal evidence.** No emergent field or Hall contribution is computed; the paper says the calculation is not a direct evaluation (p. 10). A 3.9 µΩ cm term would need P·b ≈ ρT/R0 ≈ 26 T (R0 ≈ 1.5×10^-9 m^3/C at 50 K). The computed cell is at zero temperature while the residual peaks at 50 K, above the reorientation (G-10). No sum of chirality over the cell is given.

**Literature.** MnSi, cited, has a few-nΩ cm term from a skyrmion lattice [C-002].

**Authors' reply.** Sec. IV.E.2 (p. 10) says the chirality is local, not a simulation of the texture or a direct evaluation of the Hall resistivity. This caveat is not carried into the abstract or Sec. V, and it does not bear on whether the residual is a topological Hall effect.

**Alternatives.** See G-09: demagnetization mismatch.

**Standard practice.** Net chirality and emergent field estimate tied to a measured texture (P-12).

**Strongest reading.** The DFT state may carry a small local chirality.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** G-09
- **Basis:** paper: Sec. IV.E.2, Fig. 6b, Fig. S6c
- **Would settle it:** First settle G-09; if a term survives, determine the spin texture and estimate its emergent field.
- **Summary:** The effect it explains is not established, and the computed chirality is tiny with no emergent-field estimate.

### D-07: Exchange parameters

**Check.** Fig. 8a shows the stated values. They are outputs of the chosen DFT+U state and inherit its uncertainties (D-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8
- **Summary:** The figure shows these computed couplings.

### D-08: Interactions and canting

**Check.** No minimization of Eq. 1 is shown to yield Configuration-2, and parameters were extracted from that state itself, which is circular as support for it. Anisotropic and DM terms exist; that they produce this state is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8, Fig. 8d
- **Would settle it:** Ground state of Eq. 1 using parameters from the collinear reference.
- **Summary:** The spin Hamiltonian's ground state is never computed or compared.

### D-09: Monte Carlo transition

**Check.** Fig. 8d shows the transition near 78 K; the FM reference gives 95 K. Lattice size (the text says '3 × 3 × 1 unit vector'), finite-size analysis and uncertainty are not given. M(0) ≈ 3.3 in Fig. 8d is labelled µB/f.u., although the local moment is 3.27 µB per Nd.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8d, Fig. S10
- **Would settle it:** State the supercell, show size convergence and correct the units.
- **Summary:** 78 K depends on the reference state chosen and no size or convergence test is given.

### D-10: Orbital character

**Check.** At EF Fig. S7 reads about 2.7 states/eV Nd-d and 0.2 Sb-p out of about 7 in total. The Configuration-2 projection is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Fig. S7
- **Summary:** Nd-d dominates the projections; Sb-p is very small.

## Group D summary

- Verdicts: 1 Supported, 6 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04, D-05, D-06
- Registry changes made in this phase: none
