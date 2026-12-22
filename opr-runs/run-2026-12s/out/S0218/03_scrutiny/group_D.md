# Scrutiny: group D, Model and fits

### D-01: Spin-wave magnon energies

**Check.** Recomputed (A+B)^2 - (C+D)^2 = 4K(J1+4J2+3J3+K), matching Eq. S8. Index typos (Eq. S1 sum from i=4; S1·S2 in Eq. 1) do not affect it. The exchange values are never used numerically.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Supplemental Note 1
- **Summary:** The algebra for E_M0 checks out and degeneracy with Zeeman splitting is standard.

### D-02: Fit reproduces all temperatures

**Claim (verbatim).** "The calculated eigenvalues reproduce the measured field evolution of the Raman modes over the investigated temperature range." (Sec. IV)

**Checks.** Fig. 4a shows a good two-level fit at 70 K, and my refit of the 2 K points from Fig. 2b has rms 0.08 cm-1. Fits at 80-90 K, where data scatter most, are not shown. The model omits coupling of M- to P, included in [C-003, C-002]; adding it lowers the rms (2 K 0.077 to 0.059; 70 K 0.24 to 0.16 cm-1) without changing g materially (P-20).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Would settle it:** Fits and residuals at all ten temperatures.
- **Summary:** Only the 70 K fit is shown; the other nine temperatures and their residuals are not.

### D-03: Uncoupled modes in Fig. 4a

**Claim (verbatim).** "As illustrated for 70 K in Fig. 4a, the uncoupled magnon and phonon modes would cross at the resonance field (Hc)." (Sec. IV, Fig. 4a)

**Checks.** At H = 0 the solid fits and dashed lines coincide (118.3 and 107.4 cm-1). Eq. 3 with g = 2.78 cannot do that: the hybrid splitting must exceed the bare one by about 1.5 cm-1. Fig. 4b gives 117.4 and 108.2, whose Eq. 3 eigenvalues (118.2, 107.4) match the solid curves. So the fit is right and the dashed lines are misdrawn (P-15).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a, 4b, 3c; Eq. 3
- **Would settle it:** Replot the dashed lines from the Fig. 4b values.
- **Summary:** The dashed "bare" lines start at the fitted hybrid energies, not at the Fig. 4b bare energies, and cross near 10.2 T instead of about 9.3 T (Hc = 8.5 T).

### D-04: Resonance approached through bare energies

**Claim (verbatim).** "Thus, the two excitations move closer to resonance primarily because their bare energies shift, not because of a thermally enhanced interaction matrix element." (Sec. IV, Fig. 4b,c; Abstract)

**Checks.** Internal: E_M falls 8.4 cm-1 and E_P 1 cm-1 between 2 and 90 K. My refits reproduce the 2 and 70 K bare energies within 0.6 cm-1. Literature: [C-002] finds the same softening and a flat phonon; it differs only in finding g falling, which does not oppose this claim.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b,c; C-002
- **Summary:** Bare difference falls from 12.6 to 5.2 cm-1, mostly by magnon softening, while fitted g does not rise; independent fits agree on the softening.

### D-05: Mixing fraction rises

**Claim (verbatim).** "Figure 4d shows that the minority quasiparticle component of the relevant zero-field hybrid mode increases with temperature" (Sec. IV, Fig. 4d)

**Checks.** theta = atan2(2g, delta)/2 gives 4.1, 4.5, 7.2 % at 2, 40, 70 K. The rise follows from C-05. It neglects M- (P-20), a small effect.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 4b-d
- **Summary:** Recomputed sin^2(theta) = 4.1 % (2 K) and 7.2 % (70 K) from Figs. 4b,c, as plotted.

## Group D summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04, D-05
- Registry changes made in this phase: none
