# Phase 3: Group D, Gas-phase molecular calculations

### D-01: NICS changes with pressure

**Claim (verbatim).** "were suggested to be independent of pressure between 1.0 to 19.5 GPa, while only at the time when the pressure varies from 0.0 to 1.0 GPa, aromaticities of rings B, C, and D were weakened" (Sec. 2.3, p. 10; Fig. 5c)

**Internal evidence.** In ideal D6h coronene the six outer rings are equivalent. In Fig. 5c B, C and D are about -21, -18 and -13 ppm at ambient, on a molecule the paper finds essentially planar. From 1.0 to 19.5 GPa each ring's value is nearly flat (apart from 1.7 and 15.4 GPa), as the paper says. The single ambient-to-1.0 GPa step is comparable with the 8 ppm spread, and the ambient structure was measured on a different instrument (p. 4).

**Literature.** None needed beyond the paper.

**Alternatives.** Errors in refined C-C and especially C-H positions from X-ray data fed unrelaxed into the calculation.

**Standard practice.** Relax hydrogen positions, propagate the structural uncertainty, or optimise under constraints (P-14).

**Strongest reading.** NICS values are roughly pressure independent from 1.0 to 19.5 GPa; a weakening below 1.0 GPa is not shown beyond geometry uncertainty.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c
- **Would settle it:** NICS after normalising or optimising C-H positions, with a Monte Carlo over the carbon esds.
- **Summary:** Flat values above 1 GPa are shown; the step from ambient is within the scatter between equivalent rings.

### D-02: Relative Gibbs energies

**Claim (verbatim).** "A large energy leap from +4.5 to +18.6 kcal/mol was found again at 6.5--10.4 GPa and the energy plot approaches the least stable point (+19.5 kcal/mol) at 14.8 GPa." (Sec. 2.3, p. 10; Fig. 5d)

**Internal evidence.** Fig. 5d gives 19.5 kcal/mol at 14.8 GPa and 8.1 at 15.4 GPa, 11 kcal/mol apart for nearly the same pressure and bend angle. The text also has 10.8 at 1.0 GPa for a planar molecule. The geometries are unoptimised crystal geometries, where a harmonic Gibbs free energy is not defined; the procedure is not described.

**Literature.** None needed beyond the paper.

**Alternatives.** Bond-length errors: an error of 0.02 Å on each of 30 C-C bonds, with a stretching constant of order 700 kcal mol-1 Å-2, costs about 30 × 0.5 × 700 × 0.02² ≈ 4 kcal/mol, and errors of 0.03 Å about 9 kcal/mol.

**Standard practice.** Report electronic energies on geometries with relaxed hydrogens and state the sensitivity to esds (P-14).

**Strongest reading.** The refined molecular geometries differ in computed single-point energy by up to about 20 kcal/mol.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5d
- **Would settle it:** Energies with propagated structural uncertainty, or periodic DFT optimisation at the measured cells.
- **Summary:** Scatter between neighbouring structures is as large as the reported leap.

### D-03: Deformation lifts orbital degeneracy

**Claim (verbatim).** "Pressure-induced molecular deformation lowers the symmetry, lifting this orbital degeneracy and splitting the energy levels." (Sec. 2.3, p. 10; Fig. 5e)

**Internal evidence.** Any distortion from D6h lifts the degeneracy. In Fig. 5e the occupied splitting is largest at 1.0 GPa (about 0.3 eV), where the molecule is planar, and does not grow with θbent.

**Literature.** None needed beyond the paper.

**Alternatives.** Refinement scatter in in-plane bond lengths.

**Standard practice.** No gap beyond what is noted above (P-14).

**Strongest reading.** Distorted input geometries give split frontier levels.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5e
- **Would settle it:** Splitting against θbent with geometry uncertainty.
- **Summary:** The splitting follows the input geometries, not the measured bending.

### D-04: Transition dipole and emission at 1 GPa

**Claim (verbatim).** "The largest calculated |µ|, 39.3 × 10-20 esu cm, occurs at 1.0 GPa, coinciding with the strong emission observed experimentally (Figure 4e)." (Sec. 2.3, p. 11; Fig. 5f)

**Internal evidence.** Fig. 5f gives |μ| ≈ 1.6 × 10-20 at ambient and 39.3 × 10-20 at 1.0 GPa, a factor of about 600 in |μ|², which the paper takes as the transition probability. Integrated PL in Fig. 4f is about 1.3 at ambient and 1.25 at 1.0 GPa. From 1.0 to 1.7 GPa |μ|² falls about 70-fold, and 4.1 to 5.2 GPa about 130-fold, with PL nearly unchanged.

**Literature.** C-009 finds no oscillator strength for the lowest singlet of planar coronene in vertical TD-DFT, so a computed S1 moment measures the distortion of the input geometry.

**Alternatives.** Read literally the sentence holds, since emission at 1.0 GPa is strong; it is equally strong at pressures where |μ|² is hundreds of times smaller, so no correspondence is shown.

**Standard practice.** Compare over the whole series, with uncertainties (P-14, P-15).

**Strongest reading.** The 1.0 GPa geometry gives the largest computed S1 moment.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5f; Fig. 4f
- **Would settle it:** |μ| with propagated geometry uncertainty, against measured radiative rates (PL lifetime and yield).
- **Summary:** Emission at 1 GPa is strong but no stronger than at ambient, where the computed |μ|² is about 600 times smaller.

### D-05: Dipole rise and second PIEE

**Claim (verbatim).** "A similar increase, from 7.72 × 10-20 to 19.2 × 10-20 esu cm between 6.5 and 10.4 GPa, coincides with the second PIEE regime." (Sec. 2.3, p. 11)

**Internal evidence.** The interval 6.5-10.4 GPa overlaps the paper's second enhancement (8.0-10.4 GPa, p. 13). In Fig. 4f integrated PL is about 0.9 at 6.5 and 0.5 at 10.4 GPa, while |μ|² rises about sixfold; Fig. 4e instead shows the 10.0 GPa spectrum slightly larger than the 7.2 GPa one (C-09). No structure or calculation exists between 6.5 and 10.4 GPa.

**Literature.** None needed beyond the paper.

**Alternatives.** Coincidence from two sparse, noisy series.

**Standard practice.** No gap beyond what is noted above (P-15).

**Strongest reading.** |μ| is larger at 10.4 than at 6.5 GPa, over a range where one panel shows a modest recovery of emission.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5f; Fig. 4f; Fig. 4e
- **Would settle it:** Structures and calculations between 7 and 10 GPa.
- **Summary:** Two computed points cannot establish a correspondence with a second enhancement on which the two PL panels disagree.

### D-06: Dipole decreases above 5 GPa

**Claim (verbatim).** "Above 5 GPa, a decrease in the calculated transition dipole moments is observed." (Sec. 2.3, p. 13)

**Internal evidence.** Fig. 5f shows about 30.9 at 4.1 GPa and 2.7 at 5.2 GPa, then 7.7 (6.5) and 19.2 (10.4), falling after that. All values above 5 GPa lie below those at 1.0 and 4.1 GPa, but there is no monotonic decrease.

**Literature.** None needed beyond the paper.

**Alternatives.** The sentence can be read as a drop in level above 5 GPa, which the values support; as a trend through the 5-8 GPa range it is used for (p. 13), they rise.

**Standard practice.** No gap beyond what is noted above (P-5).

**Strongest reading.** Computed moments at 5.2 and 6.5 GPa are lower than at 4.1 GPa.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5f
- **Would settle it:** A corrected statement.
- **Summary:** Values above 5 GPa are lower than at 4.1 GPa, but they rise from 5.2 to 10.4 GPa.

### D-07: Calculations rationalise emission

**Claim (verbatim).** "Calculations identify changes in aromaticity-related descriptors, molecular energetics, and transition dipole moments that help rationalize the observed emission behavior" (Sec. 3, p. 14)

**Internal evidence.** The descriptors do not track the PL consistently (D-01, D-02, D-04, D-05, D-06). They are gas-phase single points on one molecule, which cannot describe self-trapping or excimers.

**Literature.** None needed beyond the paper.

**Alternatives.** None material.

**Standard practice.** No gap beyond what is noted above (P-15).

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-04, D-05
- **Basis:** paper: Fig. 5; Fig. 4f
- **Would settle it:** Excited-state calculations on optimised dimers or clusters at each cell, compared with lifetimes.
- **Summary:** No computed quantity tracks the measured emission.

## Group D summary

- Verdicts: 0 Supported, 3 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
