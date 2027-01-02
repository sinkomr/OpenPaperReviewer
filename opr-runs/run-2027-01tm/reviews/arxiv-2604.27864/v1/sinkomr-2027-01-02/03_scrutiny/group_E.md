# Phase 3: Group E, Heterostructure materials and transport

### E-01: R(T)

**Check.** SI Fig. S7 shows field sweeps only.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Fig. S7
- **Would settle it:** Show R(T).
- **Summary:** No resistance-temperature data are shown.

### E-02: Hall non-linearity

**Check.** Both Hall traces look straight. From the 8 T values (about 1330 and 610 Ω/sq) the single-band densities would be about 3.8e12 and 8.2e12 cm⁻².

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Fig. S7b
- **Would settle it:** Plot R_xy/B against B or give a two-band fit.
- **Summary:** No non-linearity is visible at the plotted scale and no residual or multi-carrier fit is given.

### E-03: SdH density

**Check.** n = g e F / h: g = 2 gives 2.22e12 cm⁻²; g = 1 gives 1.11e12 cm⁻². The paper's own EF calculation (SI S1) treats the Dirac surface state as nondegenerate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI S9
- **Would settle it:** State g for each sample.
- **Summary:** The density follows only for a two-fold degenerate band; for the spin-nondegenerate surface state assigned to H2 it is half, 1.1e12 cm⁻².

### E-04: Topological assignment

**Claim (verbatim).** "indicating that the oscillations in the former probably arise from topologically trivial transport, possibly due to band bending at the TI-vacuum interface, while the carriers in sample H2 are topologically protected." (SI S9)

**Internal evidence.** The fan extrapolates from indices about 6.5-10 to zero field. The second-derivative traces have many extrema of similar size; those used are not marked. The two intercepts differ by 0.6 ± 0.36 (quadrature), about 1.7 standard deviations. H2 alone is 3 standard deviations from 0 but only 2 from 1, which the SI also counts as trivial. The H1 statement is hedged ("probably"); the H2 one is not.

**Literature.** Not checked against outside work.

**Alternatives.** Smoothing-window choice, index offsets and conductance fluctuations, which the paper itself invokes above 0.3 T⁻¹, can shift extrema.

**Standard practice.** Marked extrema, filter-parameter test, and amplitude or temperature analysis; usually higher fields.

**Strongest reading.** Oscillations with a common frequency near 46 T may be present above 5 T.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI Figs. S7c, S7d
- **Would settle it:** Higher-field or gated SdH data with temperature dependence.
- **Summary:** Intercepts 0 ± 0.3 and 0.6 ± 0.2, extrapolated from a few points at indices 6 to 10 taken from noisy second derivatives, do not securely assign H1 trivial and H2 topological.

### E-05: Buffer layer improves surface state

**Claim (verbatim).** "This increases the proportion of carriers in the topological surface state, and improves its overall quality, leading to SHG" (Introduction, p. 3)

**Internal evidence.** AFM and transport are given for H1 and H2 only. No Bi2Se3-without-buffer film was grown on sapphire and measured alike.

**Literature.** Reference 64 on growth was not opened.

**Alternatives.** The appearance of harmonics in H1/H2 DSRRs only could come from the DSRR, reflection geometry or noise; H1/H2 SSRRs show none.

**Standard practice.** A like-for-like control film with the same resonator.

**Strongest reading.** Buffer layers were used; their effect on the optics is untested here.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI S9, S12, Figs. 2, 5
- **Would settle it:** Bi2Se3 with and without buffer, same substrate and DSRR, measured identically.
- **Summary:** No measurement compares surface-carrier fraction or quality between the transferred film and H1 or H2, and the samples also differ in substrate, resonator and collection geometry.

## Group E summary

- Verdicts: 0 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: E-04, E-05
- Registry changes made in this phase: splits or merges, or none: none
