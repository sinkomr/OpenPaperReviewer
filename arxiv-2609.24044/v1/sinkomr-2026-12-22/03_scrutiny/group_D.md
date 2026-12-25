# Scrutiny: group D, Quantum oscillations and masses

### D-01: Cyclotron masses

**Check.** With 1/B_eff the mean of 1/16 and 1/29 T (B_eff = 20.6 T), X = 14.69·m*·T/B and R = X/sinh X. For m* = 9.8: R(0.35 K) = 0.43 (data ratio 0.44), R(0.62 K) = 0.11 (data 0.19, above the floor of the fit). For m* = 2.5: R(1.08 K) = 0.57 (data 0.61). No mass uncertainties are given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. II.C, p. 7; Fig. 4
- **Summary:** Lifshitz–Kosevich recomputation matches the amplitudes.

### D-02: Comparable to f-electron masses

**Claim (verbatim).** "This value is comparable to those found in typical f-electron heavy-fermion systems [31], providing direct evidence for heavy-electron quasiparticles" (Sec. II.C, p. 7)

**Internal evidence.** m* up to 9.8 m0 is heavy for a d-electron metal.

**Literature.** Ref. [31] was not opened; the statement that f-electron systems commonly reach tens to hundreds of m0 is recall, so confidence is low.

**Alternatives.** Band-structure mass without correlation can reach several m0 near a flat band.

**Standard practice.** Compare with a named compound and its mass. (P-6)

**Strongest reading.** Some orbits are heavy.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 4c
- **Would settle it:** A quantitative comparison with cited compounds.
- **Summary:** Heavy orbits are shown; 10 m0 is at the low end for f-electron systems.

### D-03: HOVHS dominates thermodynamics

**Claim (verbatim).** "the convergence of these independent probes confirms that the HOVHSs dominate the thermodynamic response and serve as flat bands that give rise to the heavy-electron behavior." (Sec. II.C, p. 7; Fig. 4d)

**Internal evidence.** No frequency is assigned to a Fermi-surface sheet in the main text. α1 (2.5 m0) is left out of the '6–10 m0' agreement. The ARPES value follows from the quartic fit: m* = ħ²/(4√(bE)) = 7620/(4·√(5594·10)) = 8.1 m0 for E = 10 meV, so it depends on E_VHS as E^(−1/2) and describes one branch of a saddle, not a measured closed orbit. A closed isotropic quartic pocket of that depth would have F ≈ 1.4 kT, against observed heavy frequencies of 4.6 and 5.0 kT (rough estimate; the real sheet is not isotropic). No sum of band contributions is compared with γ.

**Literature.** McGuire et al. give a DFT DOS near 5 states/eV per cell [C-003].

**Alternatives.** Other large Co-d sheets, with their own band mass, carry the heavy orbits and γ.

**Standard practice.** Assign frequencies using DFT extremal areas and angle dependence; compute γ from the sheets. (P-4, P-7, P-16)

**Strongest reading.** Heavy quasiparticles exist, and a HOVHS-derived mass of similar size is plausible.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d, p. 7; C-003
- **Would settle it:** DFT dHvA frequencies and masses per sheet with angle-dependent torque.
- **Summary:** Heavy carriers are shown; their assignment to the HOVHS is not.

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03
- Registry changes made in this phase: none
