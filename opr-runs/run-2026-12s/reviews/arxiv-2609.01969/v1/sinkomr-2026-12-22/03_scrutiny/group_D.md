# Phase 3: Group D: Orbital model and fit

### D-01: interference gives the g-wave term

**Check.** Recomputed: (x²−y²)/2·yz + zx·xy = yz(3x²−y²)/2, matching Eq. (3); the sublattice sign follows from α in Eqs. (1) and (2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (1)–(3)
- **Summary:** Algebra reproduces Eq. (3).

### D-02: otherwise only l = 2

**Claim (verbatim).** "otherwise, the VED would exhibit the trivial anisotropy associated with d orbitals (l = 2)." (p. 6)

**Internal evidence.** The paper's own analysis lists Q40 (l = 4) as an active multipole (p. 6, Fig. 4e), and Fig. 4g gives it the largest hexadecapole coefficient. Squares of d orbitals contain l = 0, 2 and 4: the a1g density 3z²−1 squared has a z⁴ term.

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** Not applicable.

**Strongest reading.** Without eg–e′g mixing there is no m = 3 term, but l = 4, m = 0 remains.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6, Fig. 4e,g
- **Would settle it:** Rewording to 'no Q43 term'.
- **Summary:** Without mixing the density still has l = 4 (Q40) content, which the paper itself lists.

### D-03: fit reproduces anisotropy

**Check.** Fig. 3g and 3h look alike; R_fit = 0.3 %. Reviewer calculation with the stated parameters gives −17 % to +13 % anisotropy, consistent with the ±15 % colour scale, against −100 % for the ionic filling. No residual map is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3g,h
- **Summary:** Stated parameters reproduce the plotted amplitude.

### D-04: fitted occupancies against ionic values

**Claim (verbatim).** "(c1 , na , ne,1 , ne,2 ) = (0.84, 0.7, 1.5, 1.1) instead of (2/3, 1, 2, 0)." (p. 6)

**Internal evidence.** Eq. (7) with s as a free parameter contains the fillings only as s·na, s·ne1, s·ne2, so s and the absolute fillings are exactly degenerate. A reviewer calculation gives rank 4 for the Jacobian of ρ with respect to (s, c1, na, ne1, ne2) on a sphere (smallest relative singular value 5×10⁻¹¹). This matches four observable harmonics (Y00, Y20, Y40, Y43). Also, octahedral e′g has c1² = 2/3, that is c1 = 0.816: with c1 = √(2/3) and fillings (1, 2, 0) the model density vanishes along the ligand axes exactly, as an ideal t2g³ shell must, while c1 = 2/3 does not. No uncertainties are given.

**Literature.** Not applicable.

**Alternatives.** Any (s, n) pair with the same products fits identically. Normalising to a fixed electron count would remove the degeneracy, but none is stated (the three fitted fillings add to 3.3; no constraint on that sum is given).

**Standard practice.** Parameter identifiability, constraints and uncertainties are stated (P-2, P-9).

**Strongest reading.** c1 (on one branch) and the ratios na : ne1 : ne2 = 0.7 : 1.5 : 1.1 are what an angular fit at one radius can fix. The mixing is then close to the octahedral value (0.84 against 0.82), not far from it as '2/3' suggests.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. (7)–(9), pp. 5–6, 23
- **Would settle it:** State the normalisation constraint, give uncertainties and the parameter correlation matrix, and correct the ionic c1.
- **Summary:** Absolute fillings are degenerate with the free scale factor; only ratios and c1 are determined, and the ionic c1 should be 0.82, not 2/3.

### D-05: hopping renormalises parameters

**Check.** The support is in the SI. The degeneracy in D-04 also limits what the numerical difference from the ionic values can show.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5
- **Would settle it:** The SI comparison of hopping-renormalised and fitted values.
- **Summary:** Evidence only in SI that was not available.

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
