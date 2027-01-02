# Group B: Trajectory simulations

### B-01: Lens action and focal points

**Check.** Figs. 2 and 3 show recurring zeros of θf. An independent Runge-Kutta calculation (coil as current loops, uniform bias field, 35 mm path) finds the same behaviour, and the data of Fig. 5(g) show contraction and re-expansion across 7 mT.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2, 3
- **Summary:** An independent trajectory calculation from Table I reproduces recurring contraction zeros.

### B-02: Zero-bias scaling

**Claim (verbatim).** "All curves collapse onto the scaling functions F(χ) and T(χ), which only depend on the geometry of the coil." (Sec. III, Eq. (2), Fig. 2(b))

**Internal evidence.** Fig. 2(b) shows the collapse for 0.7 to 1.7 eV and 5° to 20°, with small spread at large χ.

**Literature.** B/√E scaling is exact for a static field by momentum (rigidity) scaling; the cos θ factor is approximate.

**Alternatives.** None needed: this is a calculation.

**Standard practice.** Independent reimplementation (P-15).

**Strongest reading.** The claim holds as written: the calculated first zero of θf falls at χ = 3.92 for (0.7, 1.7 eV) × (5°, 10°, 20°), with the sample 2.3 mm above the coil centre.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(b), Eq. (2)
- **Summary:** Independent calculation gives the same collapse in B/(E cos θ)^0.5 for six energy-angle pairs.

### B-03: Scaling fails with bias

**Check.** With a bias field the momentum varies along the path, so no single energy can rescale the field integral. Fig. 2(e) shows focal-field ratios of 8.6 : 6.3 : 4.8 for 80, 20 and 0 V, far from √(E + eUB).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(c-e)
- **Summary:** Expected, since the electron energy changes along the path.

### B-04: First focal field at 20 V

**Claim (verbatim).** "B = 6.2 mT, i.e. at the first angular focusing point (cf. Fig. 2(d))." (Fig. 3 caption; Fig. 2(c-e); Fig. 4(b))

**Internal evidence.** Fig. 2(e) (θi = 10°, 1.7 eV) has first zeros at 4.8, 6.3 and 8.6 mT for 0, 20, 80 V. Fig. 5(g) and (a) (θi = 11°, 1.7 eV) have them at 6.6 and 10.1 mT. Sec. IV says 'approximately 7 mT'. The 1° difference in θi cannot explain this (Fig. 2(d)).

**Literature.** No source.

**Alternatives.** Different sample height, field normalisation or energy convention between the two sets of simulations; the text states none. An independent calculation reproduces all three Fig. 2(e) values with the sample about 2.0 mm above the coil centre (4.87, 6.29, 8.69 mT), whereas the height matching Fig. 1 (3.0 mm) gives 5.5, 7.0, 9.7 mT, closer to Fig. 5.

**Standard practice.** One model with stated parameters should underlie all figures (P-14).

**Strongest reading.** The focal fields are fixed to about 5 to 17% only; the qualitative picture stands.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(e), Fig. 5(a,g)
- **Would settle it:** The sample height, energy reference and field scale used for each figure.
- **Summary:** 6.2 mT matches Fig. 2, but Fig. 5 uses curves with focal fields of 6.6 mT (20 V) and 10.1 mT (80 V) instead of 6.3 and 8.6 mT.

### B-05: Higher photon energy

**Check.** From Eq. (2), 4.8 × √(20/1.7) = 16.5 mT, consistent with 'from 5 mT to 17 mT' at zero bias.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III
- **Summary:** Matches √E scaling: 4.8 mT × √(20/1.7) = 16.5 mT.

### B-06: Large spots lose momentum

**Claim (verbatim).** "∆k reaches values on the order of the momentum itself for a few hundred micrometer spot sizes, even with bias voltage or higher photon energies." (Sec. III, Fig. 4(a))

**Internal evidence.** Fig. 4(a), 5 mT, k = 0.12 Å−1: at 200 µm, Δk is about 0.05 (80 V) and above 0.1 Å−1 (20 V, 0 V); for 20 eV and 80 eV it is about 0.025 and 0.018 Å−1, and about 0.065 and 0.047 at 450 µm.

**Literature.** No source.

**Alternatives.** None.

**Standard practice.** Read against the plotted curves (P-16).

**Strongest reading.** At 1.7 eV a few-hundred-µm spot gives broadening comparable to k; at 20 to 80 eV it is 15 to 50% of k at 5 mT. Still large, but not 'of the order of the momentum' throughout.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(a)
- **Would settle it:** Restrict the sentence to the low-energy cases, or state the field for which it holds at higher energies.
- **Summary:** True at 1.7 eV with or without bias; for 20 and 80 eV, Fig. 4(a) gives about 0.02 to 0.03 Å−1 at 200 to 300 µm, well below 0.12 Å−1.

### B-07: Micro-spot needed

**Claim (verbatim).** "High-resolution magneto-ARPES can therefore only be accomplished with micro-ARPES setups." (Sec. III)

**Internal evidence.** Fig. 4(a) shows Δk proportional to spot size.

**Literature.** Huang et al. report strong field broadening with a He-lamp source at 21.2 eV [C-001].

**Alternatives.** Other field geometries (confined or multipole fields [C-008, C-009]) are outside the sentence's context of a dipole coil.

**Standard practice.** The scaling is elementary; no measured spot-size series is given.

**Strongest reading.** For coil dipole fields of this kind, a small spot is needed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a); C-001
- **Summary:** For a dipole coil the broadening scales with spot size, and earlier millimetre-spot work reports strong broadening.

### B-08: Minimum between focal points

**Check.** Fig. 4(b) shows minima near 15 mT (80 V). As a statement about the simulation it holds; the measurements stop at 8.6 mT (see F-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b)
- **Summary:** Shown by the simulation; it is a prediction that no measurement here tests beyond 8.6 mT.

## Group B summary

- Verdicts: 6 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-06, B-08
- Registry changes made in this phase: none
