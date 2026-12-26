# Group C: Pair distribution function

### C-01: Long-range PDF agreement

**Claim (verbatim).** "In the 20 – 50 Å range, where local distortion can be neglected, the two models yield comparable agreement factors (Rw = 7.98% and 8.08% for the trigonal and monoclinic model, respectively)." (§3.2, p. 7)

**Internal evidence.** 8.08 % > 7.98 %. C2/c with anisotropic displacements contains R-3c, so at the global minimum Rw(C2/c) ≤ Rw(R-3c) on the same data.

**Literature.** PDFgui refines constrained local minima [C-012].

**Alternatives.** Different constraints or damping terms between the two runs, which the paper does not state.

**Standard practice.** Start the larger model from the smaller model's solution (P-26).

**Strongest reading.** Both models reach Rw near 8 %.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §3.2 p. 7
- **Would settle it:** The C2/c fit restarted from the R-3c-equivalent values.
- **Summary:** The values are comparable, but a model that contains the other and has 27 against 10 parameters should not fit worse, so the monoclinic fit is probably not at its best minimum.

### C-02: Over-parametrisation in PDF

**Claim (verbatim).** "ten parameters describing atomic positions and anisotropic displacements in the monoclinic model exhibit strong correlations (correlation coefficient > 0.8), indicating that the model is over-parametrised (Table S1)." (§3.2, p. 7)

**Internal evidence.** Table S2 (20–50 Å) has ten rows involving 13 distinct parameters; Table S1 is the 1.75–5.2 Å fit. The text's references to S1 and S2 are swapped. One S2 pair is listed twice (u33 O(2)–u13 O(2), −95.9 and −95.6) and one S1 row lacks its second parameter.

**Literature.** Not needed.

**Alternatives.** β = 162.4° setting (B-14); PDF has limited sensitivity to very small distortions.

**Standard practice.** Check conditioning in another setting (P-10).

**Strongest reading.** The PDF data do not determine all monoclinic parameters independently in this setting.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Tables S1, S2
- **Would settle it:** Correlation matrix in the β near 90° setting.
- **Summary:** Strong correlations are listed, but the 20–50 Å table is S2, not S1, and counts ten pairs rather than ten parameters; the oblique cell contributes.

### C-03: Lattice-only monoclinic fit

**Claim (verbatim).** "The strong parameter correlations in the monoclinic model can be suppressed by refining only the lattice parameters; however, the agreement factor nearly doubles (Rw = 14.61%) under these conditions. This result is consistent with the fact that the trigonal model provides the more appropriate description of the crystal structure" (§3.2, p. 7; Fig. 4)

**Internal evidence.** Fig. 4 right shows the poorer fit. The fixed coordinates and displacement parameters are not stated. The trigonal fit gives Rw = 7.98 % and its structure is expressible in C2/c, with monoclinic coordinates fixed at those equivalents and only the cell free.

**Literature.** Not needed.

**Alternatives.** Coordinates or displacement parameters left at unrefined starting values, or isotropic defaults.

**Standard practice.** Fix the non-refined parameters at the trigonal-equivalent values and say so (P-26).

**Strongest reading.** With whatever values were fixed, the fit is poor.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: §3.2 p. 7, Fig. 4
- **Would settle it:** The fixed values used, or a rerun with trigonal-equivalent ones.
- **Summary:** A monoclinic model held at trigonal-equivalent positions would reproduce Rw near 8 %, so 14.61 % reflects the values that were fixed, not monoclinic symmetry.

### C-04: Local-scale trigonal description

**Claim (verbatim).** "This finding indicates that the trigonal model provides a physically meaningful description of the structure even at the local scale (Figure 5; on the left)." (§3.2, p. 8)

**Internal evidence.** Fig. 5 left, Rw = 13.29 %, visible residual structure. No monoclinic local-range Rw is reported; only its correlations (Table S1).

**Literature.** Not needed.

**Alternatives.** Correlations among 27 parameters over a 3.5 Å window are expected for any model that large.

**Standard practice.** Quote both Rw values.

**Strongest reading.** The trigonal model is an adequate, stable local description.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Would settle it:** Rw of the monoclinic local fit.
- **Summary:** R-3c reproduces the peaks from 1.75 to 5.2 Å at Rw = 13.29 %, but the monoclinic Rw for that range is not given.

### C-05: Extent of local distortions

**Claim (verbatim).** "The analysis of the Rw factor across distance ranges provides a quantitative measure of the spatial extent of local distortions, that are primarily confined to distances below approximately 20 Å." (§5; §3.2, p. 8)

**Internal evidence.** Fig. 5 right: Rw 0.133 (5.2 Å) to 0.099 (22.5 Å), flat to 35 Å (read ±0.001). The range construction (lower bound, what x means) is not stated, and the 20–50 Å fit gives 0.080.

**Literature.** PDFgui includes correlated-motion and experimental damping terms [C-012]; the Methods list of refined parameters contains none.

**Alternatives.** Uncorrected correlated motion sharpening near-neighbour peaks; termination ripples at Qmax = 26.5 Å⁻¹; data-reduction errors that weigh most at low r. No displaced-atom or short-range-order model is tested.

**Standard practice.** Refine correlated-motion terms and show which distortion removes the excess residual (P-26).

**Strongest reading.** The trigonal average model fits long ranges better than short ones.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, §2; C-012
- **Would settle it:** Refits with correlated-motion terms, and a LaB6 or other standard processed the same way.
- **Summary:** A falling Rw with fit range is not tied to any distortion; correlated-motion and instrument terms that change low-r fits are not reported.

### C-06: PDF supports the trigonal model

**Claim (verbatim).** "The PDF analysis further supports the trigonal structural model at both intermediate and local length scales. In contrast, the monoclinic model exhibits strong parameter correlations and overparameterization, particularly at short distances." (§5)

**Internal evidence.** Rw 7.98 % vs 8.08 % at 20–50 Å; correlations in C2/c. Table 2 agrees with Table 1.

**Literature.** Not needed.

**Alternatives.** A distortion of order 1e-4 in the metric and about 0.01 Å in oxygen positions is below what a PDF fit of this kind is likely to resolve (judgement).

**Standard practice.** A sensitivity test: fit a simulated G(r) with the Table 1 monoclinic structure by both models (P-6, P-12).

**Strongest reading.** The PDF data are compatible with R-3c and do not require C2/c. That is absence of evidence at unstated sensitivity, not independent confirmation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §3.2, Tables 2, S1, S2
- **Would settle it:** Simulation-based sensitivity of the PDF to the Table 1 distortion.
- **Summary:** The trigonal model describes G(r) well, but the PDF does not discriminate between the models: full monoclinic and trigonal fits are comparable.

## Group C summary

- Verdicts: 0 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-06
- Registry changes made in this phase: none
