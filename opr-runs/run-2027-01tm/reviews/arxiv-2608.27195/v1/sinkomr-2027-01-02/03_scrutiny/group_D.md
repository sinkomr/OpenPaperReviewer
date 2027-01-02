# Group D: Hall conductivity

### D-01: dc Hall conductivity of the model

**Claim (verbatim).** "In the limit ω → 0, the real part saturates to ≈ 1000 Ω−1 cm−1 , which is close to the value reported in the literature." (Sec. III B, Fig. 4, p. 4)

**Internal evidence.** Integrating Eq. 1 at µ = 43 meV and 5 K gives 502 Ω−1cm−1 for three pairs and g = 1. Even at µ = 0 the ceiling is 3e²Q/(2πh) = 740 for Q = 0.4 Å−1 and 555 for 0.3 Å−1.

**Literature.** The topological value follows Ref. 3 [C-001]; the nodes are spin-polarized [C-003]. Measured values are about 1100 for a thin film and 1300 for bulk [C-002].

**Alternatives.** Nodal-ring bands add Hall response that a two-band node pair omits; Ref. 22's calculation assigns much of σxy to them [C-002].

**Standard practice.** P-10.

**Strongest reading.** Node separation in this model accounts for roughly 500 Ω−1cm−1, about half the measured value.
- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. 1, 5; C-001; C-002; C-003
- **Would settle it:** Redo with g = 1; report the remainder that the two-band model does not explain.
- **Summary:** The stated model with non-degenerate nodes gives about 500 Ω−1cm−1; 1000 needs an unjustified g = 2.

### D-02: Resonance near 2µ in the model

**Check.** Reproduced: Re σxy peaks at 20.5 THz (85 meV) at 5 K. The amplitude carries the factor of two of D-01.
- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** Reproduced: peak at 20.5 THz = 85 meV.

### D-03: Imaginary part above 2µ

**Check.** Reproduced: Im σxy peaks at 24 THz and stays positive up to 70 THz.
- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** Reproduced: Im σxy peaks near 24 THz and stays positive to 70 THz.

### D-04: Agreement with measured optical Hall spectra

**Claim (verbatim).** "We emphasize that all these features shown in Fig. 4 agree well with recent experiments.22" (Sec. III B, p. 4)

**Internal evidence.** Model at 5 K (g = 2): Re σxy = 1920, 830, −310 at 86, 100 and 150 meV; Im σxy = 1260, 2180, 810. Re changes sign at 27.5 THz (114 meV).

**Literature.** Ref. 22 reports that Re σxy has "the sign change at ~0.2 eV" and rises toward zero energy [C-002]. From its Fig. 3c (±100): Re about 450, 370 and 100 at 86, 100 and 150 meV; Im about 750 at 100 meV. No data exist between 8 and 80 meV; its dashed guide has no peak in Re.

**Alternatives.** A peak hidden entirely inside the 8–80 meV gap cannot be excluded, but the measured values just above the gap are a quarter of the model's.

**Standard practice.** P-5, P-6.

**Strongest reading.** Both have Re σxy positive at low energy and negative at high energy, and Im σxy positive above the terahertz range.
- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-002; paper: Fig. 4
- **Would settle it:** Overlay Fig. 4 on the Ref. 22 data with the same axes.
- **Summary:** Ref. 22's measured spectrum has no resonance of this size, and its real part changes sign near 0.2 eV, not 0.11 eV.

### D-05: Best-fit node separation

**Claim (verbatim).** "We find that the best fit to the experimental plots in Fig. 3 is obtained when the nodal separation in our effective two-band model is ∼ 0.4 Å−1 ." (Sec. III B, p. 4)

**Internal evidence.** Fig. 3 is σxx only. With µ re-tuned by a few meV, separations of 0.35, 0.37 and 0.43 Å−1 (b = 0.09, 0.10, 0.14 eV; µ = 40.2, 41.3, 44.4 meV) give σxx within 2% of the 0.40 Å−1 curve at 0.25, 1 and 2 THz.

**Literature.** Earlier work quotes 0.3 Å−1 (B-09).

**Alternatives.** b, µ, t1, t2 and γ0 trade off against each other.

**Standard practice.** P-2, P-11: no cost function, no uncertainty, no correlations.

**Strongest reading.** 0.4 Å−1 is one value compatible with Fig. 3. θF would separate these values (99 to 150 mrad at 0.25 THz for b = 0.09 to 0.14 eV at g = 2), but only once g and ns are fixed, and the sentence rests on Fig. 3.
- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3; paper: Eq. 1
- **Would settle it:** A joint fit of σxx and σxy with g = 1, reporting the confidence region of b and µ.
- **Summary:** No fit procedure is given, and σxx in Fig. 3 barely depends on the separation once µ is adjusted.

## Group D summary

- Verdicts: 2 Supported, 0 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
