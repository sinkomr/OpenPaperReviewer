# Phase 3, group B: Spectroscopy and comparison with theory

### B-01: Flux periodicity

**Check.** 86/3 = 28.7 µT matches the crossing in Figs. 3c and 5a. The 7% difference from 80 µT corresponds to an effective loop area of 24 µm² instead of 26 µm²; no uncertainty is given (P-11), which does not affect the conclusion.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a, Fig. 2b
- **Summary:** Features are consistent with an 86 µT period and put flux 1/3 at 28.7 µT; the 7% offset from geometry is left unexplained.

### B-02: Featureless zero-flux spectrum

**Check.** Fig. 3a has its lowest B = 0 features at 10.9 and 11.55 GHz; the review's diagonalization gives 10.87–10.94 and 11.30 GHz (Topic 3).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Summary:** Fig. 3a shows the lowest zero-field lines near 10.9 GHz, as theory predicts.

### B-03: NN-VMC reproduces the major features

**Claim (verbatim).** "The neural-network-determined spectra reproduce all major features observed in the experiment, including the initial lowering of spectral features as B is increased from zero, subsequent splitting and non-monotonic field evolution, and flat spectral features" (Results, p. 3)

**Internal evidence.** Figs. 3a and 3b show the initial lowering, the dome, the steep branches and the flat bands near 5.5 and 8.5 GHz. The panels use different horizontal axes and are not overlaid (P-4).

**Literature.** The NN-VMC construction follows ref [16] [C-003].

**Alternatives.** A different circuit model could share these gross features; this is judged under C-04.

**Standard practice.** P-14: no independent check of the solver in the paper. This review's diagonalization of the same Hamiltonian (Topic 3) reproduces the features.

**Strongest reading.** The ideal-circuit Hamiltonian with one adjusted EJ reproduces the main spectral structure.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a,b
- **Summary:** The listed features appear in both panels, and an independent exact diagonalization by this review gives the same ones.

### B-04: Excellent agreement and predictive power

**Claim (verbatim).** "The observed excitation spectrum shows excellent agreement with predictions from a neural network trained to generate variational quantum states [16], demonstrating that we have predictive power over our high-dimensional quantum system." (Abstract, p. 1)

**Internal evidence.** Sec. SIII E: EJ = 68 GHz was chosen by matching NN-VMC to the data at B = 0; EJ is not measured independently. The capacitances come from simulation. The main text calls the agreement "qualitative" once and notes quantitative discrepancies. No panel overlays theory on data (P-4). Near B = −23 µT the dome edges read 7.08 and 5.07 GHz against about 6.9–7.0 and 5.05–5.15 in theory. At B = −33.9 µT the data give 4.83 GHz (Fig. 4b) and the theory about 4.4 GHz at Φ/Φ0 = −0.394 (review's diagonalization, 4.38 GHz), a 0.45 GHz or 9% difference; near half flux the lowest data points are 3.9–4.2 GHz against 3.55–3.7 in theory.

**Literature.** Nothing external is needed.

**Authors' reply.** Results p. 3 attributes quantitative discrepancies to parameter values and p. 4 calls the agreement "qualitative". The abstract, a headline, drops that qualifier, so the narrowing stands.

**Alternatives.** With one scale parameter fitted at zero field, the flux dependence is still a prediction, and it succeeds in shape.

**Standard practice.** P-11: a measured EJ (junction resistance) and a plot of data minus theory would quantify the claim.

**Strongest reading.** After fitting EJ at zero flux, the ideal-circuit calculation predicts the flux dependence of the main lines to a few percent near the dome and about 10% near half flux.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. SIII E, Figs. 3, 4b
- **Would settle it:** Overlay theory on the data with residuals, using EJ from room-temperature junction resistance.
- **Summary:** Agreement is good in structure, but EJ is fitted to the data, no overlay or residuals are shown, and the lower branch differs by about 0.5 GHz near half flux.

### B-05: Origin of discrepancies

**Check.** The review's diagonalization of the same model agrees with NN-VMC to within about 0.1 GHz at most points and differs from the data by up to about 0.5 GHz, so the model parameters or circuit model are the likelier source. The paper does not test which.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. SIII E
- **Summary:** A hedged and reasonable attribution; solver error, checked by this review, is mostly smaller than the discrepancies.

### B-06: Neural networks uniquely suited

**Claim (verbatim).** "Neural networks are uniquely suited to this problem: their expressive variational Ansätze can capture the complexity of high-dimensional quantum states in ways that traditional methods cannot." (Results, p. 3)

**Internal evidence.** Eq. S48 is a five-variable periodic Hamiltonian with nine cosine terms.

**Literature.** Charge-basis diagonalization is a standard method.

**Alternatives.** The statement might be meant for larger lattices, but it is made about this problem.

**Standard practice.** P-14: an exact-diagonalization benchmark is the natural check. The review did it (Topic 3, with code): truncated charge basis of 1.2–3 million states, minutes per flux point, converged to about 0.04 GHz or better.

**Strongest reading.** Neural-network states are one workable method here and may scale further; they are not the only one.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. SIII D, Eq. S48
- **Would settle it:** Benchmark NN-VMC against sparse diagonalization at a few fluxes.
- **Summary:** The five-dimensional periodic Hamiltonian is solved by ordinary sparse diagonalization on a four-core machine, as this review did.

### B-07: NN-VMC uncertainty of 0.01 GHz

**Claim (verbatim).** "Statistical uncertainties in the single-state energies are on the order of 0.01 GHz, and are estimated using a block jackknife over the final Monte Carlo energy-matrix estimates." (Sec. SIII D, p. S7)

**Internal evidence.** Fig. 3d points at Φ/Φ0 = −1/3 read about 5.55, 5.59, 5.67 and 5.76 GHz.

**Literature.** Method of ref [16] [C-003].

**Alternatives.** Reading error from the figure is about 0.03 GHz and does not cover the difference.

**Standard practice.** P-14: variational optimization error is separate from Monte Carlo noise and is not estimated; the number of states and optimizer settings are not given. The review's converged levels at this flux run from 5.43 to 5.56 GHz (12 states), with nothing near 5.7. Elsewhere agreement is within about 0.1 GHz.

**Strongest reading.** The NN-VMC spectrum is accurate to about 0.1–0.2 GHz, which is coarser than the fine structure.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d
- **Would settle it:** Quote convergence against exact diagonalization at the CGS flux.
- **Summary:** Statistical errors may be that small, but points at the CGS flux lie up to about 0.2 GHz above the converged spectrum.

### B-08: 68 GHz estimates the experimental EJ

**Check.** The value is fitted at B = 0 under an assumed simulated capacitance matrix, so it is degenerate with the charging energies and carries no uncertainty (P-11). It is an effective model parameter.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. SIII E
- **Would settle it:** Room-temperature resistance of co-fabricated junctions.
- **Summary:** 68 GHz is an effective fit value with no independent measurement or uncertainty; the harmonic fit gives 63 GHz.

## Group B summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03
- Registry changes made in this phase: none
