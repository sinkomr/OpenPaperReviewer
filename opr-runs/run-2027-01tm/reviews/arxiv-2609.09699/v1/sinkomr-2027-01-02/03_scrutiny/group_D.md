# Group D: Local structure and local magnetism

### D-01: Local orthorhombic distortion from RMC

**Claim (verbatim).** "The folded RMC configuration in Fig. 4(a) reveals locally tilted Mn triangular motifs, producing inequivalent Mn–Mn–Mn bond angles and Mn–Mn distances of 4.83 Å and 5.03 Å" (p. 4, Fig. 4a)

**Internal evidence.** The 500 K RMC configuration fits GK(r) and FK(Q) (Figs. 4b, S4). Folding a supercell onto one cell gives a cell-averaged position distribution; a distortion surviving that average would be long-ranged and uniform, which Bragg diffraction excludes, and local domains of different orientation would average out. How an Ama2 motif follows from the folded box is not explained. Distances differ between methods: 4.83/5.03 Å (RMC) against 4.99/4.92 Å (small-box x-ray fit at 500 K, Fig. S5a).

**Literature.** No cited source reports this distortion.

**Alternatives.** A single RMC run can break symmetry from noise; a hexagonal model with anisotropic displacements or thermal disorder may fit equally well. The paper shows neither.

**Standard practice.** Several independent runs and a comparison with the average-symmetry model (P-6, P-21).

**Strongest reading.** An orthorhombic local model is compatible with the total-scattering data; correlated orthorhombic distortions of a stated size and range are not demonstrated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4a–c, S4, S5
- **Would settle it:** Fit the same G(r) over short ranges with hexagonal and orthorhombic models, give Rw for both, and repeat RMC from independent starts.
- **Summary:** The data admit the model; no comparison shows they require it.

### D-02: Distortion persists across TN2

**Claim (verbatim).** "local symmetry breaking is already present in the paramagnetic lattice and persists down to temperatures below TN2" (p. 4)

**Internal evidence.** Fig. S5 shows Ama2 fits at 200–500 K with no hexagonal comparison; inset distances differ by 0.06–0.12 Å with no uncertainties.

**Literature.** None.

**Alternatives.** A lower-symmetry model has more parameters and always fits at least as well.

**Standard practice.** Rw for both models against temperature (P-21).

**Strongest reading.** The Ama2 model can be fitted at all four temperatures.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S5
- **Would settle it:** The two-model comparison with uncertainties.
- **Summary:** Fitting a low-symmetry model does not show the symmetry is broken.

### D-03: Partial PDFs rule out overlap artifacts

**Claim (verbatim).** "showing that the local distortions are physically constrained rather than artifacts arising from overlap between neighboring pair correlations" (p. 4)

**Internal evidence.** Fig. 4c shows Mn–Mn and Mn–Sn partials peaking almost on top of each other near 2.7–2.9 Å.

**Literature.** None.

**Alternatives.** Partials from RMC are model outputs constrained by imposed pair windows; they cannot test whether the model is unique.

**Standard practice.** Independent runs or isotopic or x-ray contrast (P-21).

**Strongest reading.** The RMC box assigns distinct Mn–Mn and Mn–Sn distributions.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Fig. 4c, p. 10
- **Would settle it:** Joint neutron and x-ray RMC with repeated runs.
- **Summary:** Separating partials inside a model does not show the distortion is real.

### D-04: Out-of-plane canting needed to fit mPDF

**Claim (verbatim).** "A coplanar model, including local in-plane canting, does not adequately reproduce the mPDF data, whereas allowing layer-dependent out-of-plane canting substantially improves the fit" (p. 4)

**Internal evidence.** Only the final fit is shown (Fig. 4d). The coplanar fit, its residual and any goodness-of-fit numbers are absent from the main text and supplement.

**Literature.** None.

**Alternatives.** Imperfect subtraction of the atomic PDF (the residual carries any structural misfit), and low-r termination effects near 0.5 Å.

**Standard practice.** Both fits with Rw and parameter counts (P-22).

**Strongest reading.** A canted model reproduces the smooth part of the residual.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4, Fig. 4d
- **Would settle it:** Plot coplanar and canted fits with residuals and Rw.
- **Summary:** The comparison that the claim rests on is not shown.

### D-05: Correlation length 8.8 Å with long-range order

**Claim (verbatim).** "a locally ordered Mn moment of 2.19 ± 0.08 µB and a magnetic correlation length of ξ = 8.8 ± 1.7 Å, indicating that the local noncoplanar correlations extend over only several Mn–Mn spacings while the underlying inverse-triangular order remains long-ranged" (p. 4)

**Internal evidence.** The Bragg refinement gives a long-range ordered moment of 2.32(2) μB at 300 K, and the mPDF 2.19(8) μB with ξ = 8.8 Å. A long-range coplanar component of that size should give an mPDF that does not decay on 9 Å; Eq. S1 damps the whole moment, in-plane and canted, with one ξ. The two statements are not reconciled.

**Literature.** None.

**Alternatives.** The damping may absorb background or atomic-model errors over a fit range of only 0.5–10 Å.

**Standard practice.** A two-component model (long-range coplanar plus short-range canted) fitted over a wider range (P-22).

**Strongest reading.** A damped canted model fits the residual out to 10 Å.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4, p. 7, Eq. S1
- **Would settle it:** Fit a long-range coplanar term plus a short-range canted term to data extending to 20–30 Å.
- **Summary:** One correlation length for the whole moment cannot express short-range canting on long-range order.

### D-06: Canting excluded from zero at 95%

**Claim (verbatim).** "A Bayesian Markov-chain Monte Carlo analysis further supports the finite out-of-plane canting, yielding posterior distributions consistent with the least-squares solution and excluding a coplanar configuration at the 95% credible level" (p. 5, Fig. 7)

**Internal evidence.** Fig. 7 excludes (0,0). The least-squares angle 11.2 ± 6.7° is 1.7 standard errors from zero, while the posterior gives 2.6–14.7°. The paper states the posteriors are conditional on ξ, moment, lattice and in-plane directions being fixed. One temperature (300 K).

**Literature.** None.

**Alternatives.** Fixing nuisance parameters narrows the intervals; residual atomic misfit can mimic canting.

**Standard practice.** Joint sampling of nuisance parameters and a noise check of χ² (P-17, P-22).

**Strongest reading.** Within the assumed model, non-zero canting is preferred.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7, p. 14
- **Would settle it:** Sample all parameters jointly, include a long-range coplanar term, and repeat above TN1 as a null.
- **Summary:** The exclusion of a coplanar state holds only inside a conditional model.

## Group D summary

- Verdicts: 0 Supported, 2 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-06
- Registry changes made in this phase: none
