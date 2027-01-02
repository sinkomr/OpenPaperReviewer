# Phase 3: Group D, electronic structure

### D-01: Strained ground state

**Check.** Fig. 5(c) shows a0a0c+ lowest (about -175 meV/f.u.), a0a0c- about 30 meV higher. This is a DFT+U result with Ueff = 2 eV, not checked against other U values or against experiment. The inset's smaller energies belong to the slab calculation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Within the stated DFT, a0a0c+ is lowest under strain.

### D-02: Symmetry-enforced nodal line

**Claim (verbatim).** "the non-symmorphic symmetry ensures the presence of topological nodal lines" (Abstract; Sec. III.4)

**Internal evidence.** Fig. 5(d) shows degenerate bands along X-M in the DFT+U+SOC calculation for the a0a0c+ cell, and S4 shows the same for a0a0c-. The loop follows from the four equivalent zone-boundary segments.

**Literature.** The citation for protection by P4/mbm, ref. [47], computes SrNbO3 without mentioning spin-orbit coupling or nodal lines and reports a gap opening at X for a0a0c+ [C-005]; it does not support the sentence. Mohanta et al. derive protected semi-Dirac points for I4/mcm (a0a0c-) [C-006].

**Alternatives.** None: the degeneracy is a property of the computed bands.

**Standard practice.** Irreducible representations or a symmetry proof for space group 127.

**Strongest reading.** The computed P4/mbm bands are degenerate along X-M.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(d, e); C-005
- **Summary:** The calculation shows the line degeneracy; the reference given for its protection does not state it.

### D-03: Finite Berry curvature

**Claim (verbatim).** "yielding finite Berry curvature in the vicinity of the Fermi level." (Abstract; Sec. III.4, Fig. 6)

**Internal evidence.** P4/mbm contains inversion (point group 4/mmm), and the metal is treated as non-magnetic, so time reversal holds. Time reversal gives Omega(-k) = -Omega(k); inversion gives Omega(-k) = Omega(k); hence Omega(k) = 0 wherever it is defined, and for the Kramers pairs the trace over the pair vanishes. In addition the mirror z -> -z requires Omega_x = Omega_y = 0 for an isolated band on the kz = 0 plane, where X-M lies, yet Omega_y is the largest component, up to about 6e9 A^2. Peaks of this size, opposite in the two bands and located where bands are degenerate, are what Eq. (7) produces when the denominator (e_m - e_n)^2 tends to zero between degenerate states, where the single-band formula does not apply. The paper reads the opposite signs as proof of the nodal line.

**Literature.** Xiao, Chang and Niu: with time-reversal and inversion symmetry the Berry curvature vanishes identically throughout the Brillouin zone [C-004] (the paper's own ref. [82]).

**Alternatives.** Numerical: Wannierisation or a structure that slightly breaks symmetry, and division by near-zero gaps. A deliberately inversion-broken state would have to be stated; none is.

**Standard practice.** Report symmetry-allowed quantities: Berry phase on a loop linking the line, or Z2/symmetry indicators (P-25).

**Strongest reading.** The calculation shows degeneracies along X-M; it shows no physical Berry curvature.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. III.4, Fig. 5(d), Fig. 6; C-004
- **Would settle it:** Recompute with symmetrised Wannier functions and show the degenerate-subspace trace, or a Berry phase around the line.
- **Summary:** Symmetry forbids the reported Berry curvature; the peaks are consistent with a degeneracy artefact.

### D-04: Where the nodal lines lie

**Claim (verbatim).** "These two nodal loops are located approximately 0.25 eV above and 0.1 eV below the Fermi level, respectively." (Sec. III.5, p. 8)

**Internal evidence.** In Fig. 5(d) the occupied line-degenerate band runs from about -0.1 eV at X to about -1.0 eV at M, and the empty one from about +0.25 eV at X to +1.2 eV at M (reading +/-0.05 eV). The quoted energies are the values at X only. Fig. 5(f), with a colour scale reaching -0.9 eV, shows the same dispersion. Neither line crosses E_F.

**Literature.** Not needed.

**Alternatives.** "Approximately located" may mean the closest approach to E_F. Sec. III.5 concedes that the lines need not lie at E_F and Fig. 5(f) shows their dispersion, so the quoted values hold in that narrower sense, not as the position of each loop.

**Standard practice.** Quote the energy range along the line.

**Strongest reading.** The lines approach E_F to about 0.1 and 0.25 eV at X and lie far from it elsewhere.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5(d, f)
- **Would settle it:** State the energy range of each line and the DFT Fermi-surface contribution of states near it.
- **Summary:** The quoted energies are only the closest points to E_F, at X; the loops disperse over about 1 eV.

### D-05: Trivial pockets

**Check.** Fig. 5(d, g, h) shows an electron surface at Gamma and an open hole surface at R. Bands 3,4 also cross E_F. The calculated carrier densities are not given, so they cannot be compared with the transport fit.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The calculated bands give electron and hole surfaces.

## Group D summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-03, D-04
- Registry changes made in this phase: none
