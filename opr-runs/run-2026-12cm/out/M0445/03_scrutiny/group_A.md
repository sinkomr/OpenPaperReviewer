# Group A: Framing and heavy/oxygen imaging

### A-01: Hydrogen resolving by TEM "not yet validated"

**Claim (verbatim).** "Nevertheless, its capability of resolving hydrogen has not yet been validated." (p. 3)

**Internal evidence.** Asserted.

**Literature.** Meyer et al. [C-005] reported detection and time-resolved tracking of individual H adatoms on graphene by conventional TEM in 2008. They state that they did not resolve a hydrogen-carbon distance. The paper does not cite it.

**Alternatives.** "Resolving" may be meant as separating neighbouring H columns, which [C-005] did not do.

**Standard practice.** A priority statement should cite the closest prior work (P-6).

**Strongest reading.** Separation of closely spaced H columns by TEM had not been demonstrated, as far as this review checked; detection of single H by TEM had been reported.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005
- **Would settle it:** Citing and distinguishing earlier TEM work on hydrogen.
- **Summary:** Detection of individual H by conventional TEM was reported in 2008; only the narrower "resolving neighbouring columns" may be new.

### A-02: Young's fringe resolution is poorer than the information limit

**Claim (verbatim).** "the Young’s fringe resolution (dYF) is persistently poorer than the information limit (dinfo)19, e.g., 70 pm vs ~50 pm at 300 kV20" (p. 4)

**Internal evidence.** None; imported from refs. 19 and 20.

**Literature.** The abstract of ref. 19 [C-001] says that the Young's fringe method shows "severe discrepancies" from an accurate information-limit measurement and "does not reveal the information limit". It does not say that dYF is persistently the poorer number. Full text not reached. My recollection, unverified, is that Young's fringes can extend beyond the true limit through non-linear terms, which would reverse the sentence.

**Reply for the paper.** Its own microscope gives dYF = 70 pm against a diffractogram limit near 55 pm (Fig. 1c, p. 5), so the two numbers do differ here; the general direction rests on refs. 19 and 20, which were not read in full (ref. 20 not opened).

**Alternatives.** A difference between two numbers from different instruments or methods need not be a physical dilemma.

**Standard practice.** P-8.

**Strongest reading.** Young's fringes are not a reliable measure of the information limit.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** The passage in ref. 19 or 20 that states the direction of the discrepancy, or a focal-series information-limit measurement on this microscope.
- **Summary:** The cited abstract says Young's fringes do not reveal the information limit but gives no direction; refs. 19 and 20 were not read in full.

### A-03: O-O separations below dinfo clearly resolved

**Claim (verbatim).** "numerous O-O separations with dO-O ≤ dinfo are clearly resolved in the FE phase" (p. 4)

**Internal evidence.** Fig. 1f labels 26-52 pm; S1 gives four double-peaked profiles (30-44 pm) and a histogram centred at 50 pm. Column FWHM is given as 56 pm (p. 4) and as 42.6 ± 12.3 pm (S1 caption). Calculation: two equal Gaussian peaks of FWHM w show two maxima only if their separation exceeds 2σ = 0.849 w, that is 47.5 pm for w = 56 pm and 36 pm for w = 42.6 pm. Separations of 26-31 pm with dips, as drawn, are not possible for two such columns.

**Literature.** Elongated O columns from octahedral tilt are expected in this structure; no outside source was needed.

**Alternatives.** Noise on an elongated single blob produces two maxima; fitted two-Gaussian positions can be quoted below the resolution limit but are estimates, not resolved peaks. Neither is excluded.

**Standard practice.** A test of how often the same analysis returns a split for a single noisy column (P-3) and a stated fit uncertainty (P-2) are missing.

**Strongest reading.** Many O columns are elongated, consistent with tilt-induced splitting, and two-peak fits return separations of tens of pm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4; Fig. 1f; Fig. S1
- **Would settle it:** Fit-model comparison (one versus two peaks) on simulated images with the measured noise and on each labelled column.
- **Summary:** Elongation is shown, but two maxima 26-31 pm apart cannot arise from columns of the stated 43-56 pm width.

### A-04: Super-resolution of oxygen sets dinfo

**Claim (verbatim).** "These results indicate that the Cs-TEM can achieve super-resolution imaging (SRI) of oxygen, and the dinfo can be attributed to the split O-O columns." (p. 5)

**Internal evidence.** The argument is that dinfo ≈ 55 pm while Dy pairs (70 pm) appear single. Fig. 1d,e shows that the paper's own simulations explain the unresolved Dy pairs by dynamical scattering with thickness.

**Alternatives.** dinfo is a property of the highest spatial frequencies transferred (envelope, noise, detector); strong Bragg beams from any sublattice can define it. A coincidence of one distance with dinfo does not show attribution.

**Standard practice.** P-8: no transfer measurement independent of the specimen.

**Strongest reading.** Reflections corresponding to about 55 pm are present in this image.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-03
- **Basis:** paper: pp. 4-5; Fig. 1
- **Would settle it:** Simulated diffractograms with and without O splitting, at matched noise.
- **Summary:** No test links the information limit to O-O splitting; unresolved Dy pairs are explained in the paper by scattering with thickness.

### A-05: Scherzer resolution of 55 pm

**Claim (verbatim).** "a Scherzer point resolution of d0 ≈ 0.66 λ3/4Cs1/4 = 55 pm" (p. 5)

**Internal evidence.** Calculation with the stated λ = 1.97 pm and |Cs| = 10 µm: 0.66 × (1.97×10^-12 m)^0.75 × (1.0×10^-5 m)^0.25 = 61.7 pm. 55 pm would need |Cs| ≈ 6.3 µm (close to the -5.5 µm used for H-LaAlO3).

**Alternatives.** A different Cs was used for the number.

**Standard practice.** P-6.

**Strongest reading.** About 62 pm for the stated parameters.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5 formula and Cs; p. 9 wavelength
- **Would settle it:** The Cs value actually used.
- **Summary:** The stated formula and Cs give 62 pm, not 55 pm.

### A-06: V-shaped extinction prevails

**Claim (verbatim).** "Irrelevant to B-O splitting along the viewing direction, our systematic study on a series of ABO3 compounds ... reveals that the V-shape extinction prevails not only in B/O columns (Fig. 1h), but also in heavy A-site atom columns, e.g., Z ≥ 38 (Sr)" (p. 5)

**Internal evidence.** S3 shows V-like patterns for Sr and several B/O columns; Ba in BaTiO3 and BaBiO3 behaves differently (the paper says so), and La in H-LaAlO3 is not clearly V-shaped.

**Alternatives.** Depth oscillation of channelling states varies with column composition and spacing.

**Standard practice.** A stated criterion for "V-shape" would be needed (P-6).

**Strongest reading.** Several heavy columns show this pattern in simulation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S3
- **Would settle it:** Extinction depths tabulated for every column with a stated definition.
- **Summary:** The pattern appears for some heavy columns, with exceptions visible in the paper's own simulations.

## Group A summary

- Verdicts: 0 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-03
- Registry changes made in this phase: none
