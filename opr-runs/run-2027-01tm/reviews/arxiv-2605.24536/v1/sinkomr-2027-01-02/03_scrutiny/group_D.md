# Phase 3: Group D, Phonon-mediated calculations

### D-01: Phonons and coupling

**Check.** Fig. 7 shows a stable phonon spectrum. An independent calculation reports λ = 0.66 for SrPd2As2 [C-007, abstract only]. [30] estimated 0.44 from T_c and Θ_D with µ* = 0.13 [C-001]. Convergence grids are not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** No imaginary modes; λ agrees with an independent calculation (0.66).

### D-02: T_c overestimate

**Claim (verbatim).** "Standard anisotropic Migdal-Eliashberg calculations predict a nodal gap and overestimate Tc , indicating that a purely phonon-mediated pairing mechanism is insuﬀicient." (Abstract; Sec. IV; App. B, Eq. 7)

**Internal evidence.** The only T_c quoted is from the McMillan–Allen-Dynes formula (Eq. 7), not from the anisotropic Eliashberg solution. With λ = 0.65 and ω_log = 1.79 THz the reviewer reproduces 1.27 K at µ* = 0.16, and finds 2.47, 1.82, 1.27, 1.11, 0.95, 0.82, 0.69 K for µ* = 0.10, 0.13, 0.16, 0.17, 0.18, 0.19, 0.20. The appendix gives 0.10–0.20 as the typical range, so the measured 0.92–0.94 K is reproduced at µ* ≈ 0.18. The appendix itself calls 1.27 K 'slightly higher', while Sec. IV calls it a significant overestimate. **Literature.** [C-007] (abstract) finds 2.05 K and calls the agreement with experiment acceptable. **Alternatives.** µ* is empirical; λ has its own numerical uncertainty; broadening of T_c by disorder. **Strongest reading.** At the chosen µ* = 0.16 the formula gives a T_c above experiment, but an ordinary change of µ* removes the excess, so the difference does not show that phonons are insufficient.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eq. 7, App. B; C-007
- **Would settle it:** Show T_c against µ* and grid density, and T_c from the Eliashberg equations themselves.
- **Summary:** The paper's own formula gives 0.95 K at µ* = 0.18, inside its stated range.

### D-03: Nodal gap from Eliashberg

**Claim (verbatim).** "solving the fully anisotropic Migdal-Eliashberg equations [72] yields a strongly momentum-dependent superconducting gap ∆(k), varying from 0.0 to 0.6 meV, with multiple nodes" (Sec. IV, p. 7; Fig. 4; abstract)

**Internal evidence.** Fig. 4 shows values from 0 to 0.6 meV in a fine speckled pattern. No fine k and q grids, smearing, Matsubara cutoff, µ* or convergence test is given. **Size check.** 0.6 meV against k_BT_c = 0.11 meV (at 1.27 K) is 2Δ/k_BT_c ≈ 11, about three times the weak-coupling 3.53, for a calculation with λ = 0.65; at T = 0.5 K the gap should be near its full value, so this is not a temperature effect. **Literature.** The method paper [C-011] stresses dense Brillouin-zone sampling for convergence. **Alternatives.** Sampling noise, an unconverged or partly collapsed solution, or plotting of points away from the Fermi surface; none is excluded. **Strongest reading.** One numerical solution produced a strongly varying gap.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Sec. II C, App. B; C-011
- **Would settle it:** Convergence of Δ(k) with fine grids and smearing, histogram of Δ on the Fermi surface, and T_c from the same solution.
- **Summary:** No grids, cutoffs or convergence are given, and the gap scale is far above what T_c allows.

### D-04: Phonon mechanism ruled out

**Claim (verbatim).** "This contradiction effectively rules out a conventional phonon-mediated mechanism in SrPd2 As2 ." (Fig. 4 caption; Sec. IV; Sec. V)

The inference needs the calculated nodes to be real (D-03) or the calculated T_c to be incompatible (D-02); neither is shown. A mismatch between a particular calculation and data would more directly question the calculation. [30] concluded electron-phonon s-wave pairing from thermodynamics [C-001], and T_c of this powder (0.94 K) equals the crystal value despite a short mean free path there, as expected for s-wave. The TRS breaking (B-02) is a separate argument against a plain s-wave state and does not by itself identify the mechanism.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-02, D-03
- **Basis:** paper: Fig. 4, Eq. 7; C-001
- **Would settle it:** A converged phonon calculation that demonstrably fails to give T_c and the gap for any reasonable µ*.
- **Summary:** Rests on a gap map with no convergence information and a T_c difference that µ* removes.

## Group D summary

- Verdicts: 1 Supported, 0 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
