# Phase 3: Group C, spin Hamiltonian

### C-01: two magnon modes

**Check.** Fig. 4 shows sharp peaks at these energies with opposite field slopes, ±0.43-0.44 meV/T.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** Both peaks are plain in Fig. 4 and match Fig. 4(c).

### C-02: circular-polarization selection

**Claim (verbatim).** "these excitations were selectively visible using circularly polarized lights, which are ascribed to transverse precessions of the up and down spins, respectively, resulting in mutually opposite magnon chirality" (Sec. II C, p. 11; Fig. 4)

**Internal evidence.** The caption reads left-circular for (a) and right-circular for (b); the panels are labelled RCP and LCP. The inset spin assignments follow the labels, so the handedness cannot be fixed from the figure. The text also cites Fig. 4(b) for the energy-field plot that is Fig. 4(c).

**Literature.** Not needed.

**Alternatives.** Caption typo.

**Standard practice.** State the helicity convention.

**Strongest reading.** The two modes couple to opposite circular polarizations.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Would settle it:** Correct caption or labels and state the convention.
- **Summary:** Selectivity is shown, but the panel labels (RCP in a, LCP in b) are the reverse of the caption.

### C-03: exchange constants from fit

**Claim (verbatim).** "we obtain Jxy = 0.217 meV, Jz = 2.90 meV and gz = 7.63 with α ≈0.075 in close quantitative agreement with earlier reports [29, 30]." (Sec. II C, p. 11; Fig. 4(c))

**Internal evidence.** Recomputed from three-sublattice linear spin-wave theory with pairs counted once, h = gz µB B: ω1 = h + 0.302 meV and ω2 = 8.677 meV - h. At 2 T: 1.185 and 7.793 meV (data 1.18, 7.80); at 7 T: 3.39 and 5.59 meV (Fig. 4(c): 3.39, 5.6).

**Literature.** [30]: Jz = 2.96(2), J⊥ = 0.21(3) meV [C-002]; [29] uses Jzz = 3.1, Jxy = 0.217 meV [C-001].

**Alternatives.** Quantum corrections to linear spin-wave energies; small at α = 0.075.

**Standard practice.** No uncertainties are given; Jxy rests on the small zero-field intercept of the lower mode (about 0.3 meV, roughly 1.4 Jxy), so 0.05 meV in that intercept moves Jxy by about 0.035 meV.

**Strongest reading.** The parameters describe the THz data.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(c); C-001; C-002
- **Summary:** Recomputed linear spin-wave energies reproduce the data, and the values lie within a few per cent of Refs. [29, 30].

### C-04: interlayer exchange ruled out

**Claim (verbatim).** "We also tested and ruled out the possible presence of sizable interlayer exchange couplings, as discussed in the SI [31]." (Sec. II C, p. 11)

**Internal evidence.** Nothing in the main text.

**Literature.** [30] finds negligible c-axis dispersion [C-002].

**Standard practice.** Show the test.

**Strongest reading.** Quasi-two-dimensionality is supported by earlier work.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 11; C-002
- **Would settle it:** The supplement.
- **Summary:** The test is in a supplement that was not available; earlier neutron work supports weak interlayer coupling.

### C-05: Hamiltonian as written

**Claim (verbatim).** "The magnetic Hamiltonian of K2Co(SeO3)2 can be expressed in the following form" (Sec. II C, p. 9; Eq. (1))

**Internal evidence.** With Eq. (1) read literally over distinct pairs, the saturation field would be about half the observed 20 T. The quoted J values are correct if the sum is over ordered pairs, which the text does not say. The sign of the Zeeman term is also opposite to the usual convention for up-polarization.

**Literature.** [30] writes the sum over nearest neighbours without the 1/2 [C-002].

**Standard practice.** State the pair convention.

**Strongest reading.** The XXZ model with the usual convention.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Eq. (1); paper: p. 11
- **Would settle it:** Remove the 1/2 or define the sum.
- **Summary:** The factor 1/2 with a sum over pairs would halve the couplings; the quoted J values correspond to pairs counted once.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
