# Group F: Calculations and model

### F-01: The cell used differs from the cited experimental one

**Check.** Sec. 3.1 uses a = 4.33424947 Å and c = 17.367316 Å; ref. [18] reports a = 4.2466(2) Å and c = 17.483 Å [C-002], which the paper also quotes on p. 1 (a differs by 2.1 %). Fig. 1a prints a third value, 4.275 Å.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 1 and Sec. 3.1; C-002
- **Would settle it:** State whether the cell was relaxed, or rerun at the experimental values.
- **Summary:** The cell used differs from the cited experimental one.

### F-02: Consistent with the figure and prior work

**Check.** Fig. 5 shows bands crossing the Fermi level with a finite density of states; prior calculations also predict a semimetal [C-001]. The band plot is too small to check individual pockets.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; C-001
- **Summary:** Consistent with the figure and prior work.

### F-03: Matches the published strong Z2 result

**Check.** The Z2 indices are stated without Wannier-centre evolution plots, and the calculation is described as spin-polarised without saying that moments vanish. The result agrees with the strong Z2 topology reported by Bosnar et al. [C-001].

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.3; C-001
- **Summary:** Matches the published strong Z2 result.

### F-04: No mirror Chern number is calculated in the paper

**Claim (verbatim).** "First-principles calculations reveal a non-trivial strong Z2 invariant and a nonzero mirror Chern number." (Conclusions, p. 13; abstract)

**Internal evidence.** Sec. 3 computes Z2 indices and surface spectral functions. No mirror Chern number is computed, described or given anywhere in Sec. 3; the value 2 appears only as a citation of ref. [16] in the Introduction. Surface features on [100] are called double-Dirac-like without a mirror-eigenvalue analysis.

**Literature.** Bosnar et al. report both strong Z2 and mirror-symmetry crystalline topology for GeSb4Te4 [C-001].

**Alternatives.** Surface-state crossings along one line can occur without a nonzero mirror Chern number.

**Standard practice.** Compute the mirror Chern number on the mirror plane (P-12).

**Strongest reading.** This work computes a strong Z2 index and surface spectra consistent with the published dual-topology prediction; the mirror Chern number is taken from that literature.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 3.1-3.3; C-001
- **Would settle it:** The mirror Chern number from a calculation in this work.
- **Summary:** No mirror Chern number is calculated in the paper.

### F-05: Marked in the figure but hard to verify

**Check.** Fig. 6c,d mark such crossings, but the panels are small, the bulk projection is not separated from surface weight, and the Fig. 6d spectrum is diffuse, so the crossings are hard to verify by eye.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 6c,d
- **Would settle it:** Higher-resolution spectra with surface weight and bulk continuum distinguished.
- **Summary:** Marked in the figure but hard to verify.

### F-06: The symmetry statement is correct

**Check.** Under σx conjugation and kx → −kx both the linear term and the warping term (kx³ − 3kx ky²)σz are invariant, and both are odd in k times odd in spin under time reversal. The check holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 3
- **Summary:** The symmetry statement is correct.

### F-07: λ is the warping strength, not a field

**Check.** Two paragraphs earlier λ is the cubic-warping strength, and the Hamiltonian of Eq. 3 is time-reversal symmetric, so λ cannot be a magnetic field.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Eq. 3 and Sec. 3.4
- **Would settle it:** Correct the definition.
- **Summary:** λ is the warping strength, not a field.

### F-08: Qualitative only; nothing is computed or compared

**Check.** No transport quantity is calculated from the model and no parameter is compared with data; the paper itself says surface and bulk contributions are hard to distinguish (p. 11). The Landau-level discussion gives energies ∝ √n for a gapped Dirac Hamiltonian, omitting the gap term.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.4, Sec. 4
- **Would settle it:** Computed magnetoconductance with fitted parameters compared with data.
- **Summary:** Qualitative only; nothing is computed or compared.

## Group F summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
