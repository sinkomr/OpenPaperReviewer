# Phase 3: Group E, Susceptibility and nesting

### E-01: Quasi-1D susceptibility features

**Check.** Fig. 3d shows streaks along Qy for |Qx| below 0.04 (2π/a).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3d
- **Summary:** Visible in the map.

### E-02: Q* nests two VHSs

**Claim (verbatim).** "The most prominent feature at Q∗ARPES = 0.031 (2π/a) corresponds to nesting between two VHSs" (p. 9, Fig. 3a,d)

**Internal evidence.** 0.031 × 2π/a = 0.052 Å⁻¹, the separation of the marked points in Fig. 3a and the peak of the black curve in Fig. S4, so the nesting assignment holds. "Most prominent" does not: in Fig. 3d the darkest, saturated regions are at Qx ≈ 0 with Qy near ±0.25 and ±0.5 (2π/b), and the ridge at Qx = ±0.031 is visibly weaker. Along the single line Qy = 0 (Fig. S4, black) it is the largest peak.

**Literature.** None needed.

**Alternatives.** If the Qx ≈ 0 weight is disregarded as intraband small-Q response, Q* is the leading finite-Qx ridge; the text does not say so.

**Standard practice.** Numbered colour scale (P-17).

**Defence.** Fig. S4 (SI p. 18) shows Q* as the largest peak along Qy = 0, and p. 9 discusses it as the vector of a 1D superlattice along the chains. The nesting assignment and the density argument therefore survive; only "most prominent" needs that qualifier.

**Strongest reading.** Q* is the leading chain-direction nesting vector along Qy = 0.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, S4
- **Would settle it:** Plot χ0 with a numbered, unclipped colour scale and state the values at Q* and at the Qx ≈ 0 maxima.
- **Summary:** Q* links the two VHSs and peaks along Qy = 0, but the 2D map's strongest intensity is at Qx ≈ 0, not at Q*.

### E-03: Resembles DFT structure

**Claim (verbatim).** "closely resembles the structure in the bare DFT susceptibility at Q∗DFT = 0.052 (2π/a) identified by Tang et al." (p. 9)

**Internal evidence.** On the paper's numbers, 0.031 and 0.052 (2π/a) differ by a factor 1.7. The arXiv preprint of Tang et al. gives Q* = 0.068 (2π/a), a supercell of about 15 cells, and a calculated VHS separation to match [C-001]; Li et al. give 0.067 [C-003]. The published Nature version was not opened and may differ. No DFT susceptibility from this work is shown.

**Literature.** C-001 (preprint), C-003.

**Alternatives.** 0.052 may be a value in Å⁻¹ or from the published figure; this could not be checked.

**Standard practice.** —

**Strongest reading.** Both the measured and calculated bands have a chain-direction nesting vector between VHSs, with the measured one substantially shorter.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9; C-001
- **Would settle it:** Check the value against the published ref. 22 and show both susceptibilities on one axis.
- **Summary:** The two vectors differ by 40 % on the paper's own numbers; the preprint of ref. 22 gives 0.068, not 0.052.

### E-04: Negligible response at STM period

**Claim (verbatim).** "at the periodicity ∼ 9.3a × 14.2b of the bistable superlattice state identified by STM … we find a negligible electronic susceptibility only" (p. 9)

**Internal evidence.** Q = (1/9.3, 1/14.2) ≈ (0.108, 0.070) in reciprocal units (the paper rounds to 0.11, 0.07), so Qx = 0.11 × 2π/3.77 Å = 0.18 Å⁻¹. The fitted band of Fig. 3a spans only about kx = ±0.08 to ±0.09 Å⁻¹, although the raw data reach ±0.15 Å⁻¹ (Fig. 4b inset), so almost no pair k, k+Q lies inside the fitted surface. Fig. 3d stops near |Qx| = 0.06 (2π/a) and Fig. S4 at 0.10 Å⁻¹. No value at this vector is shown. The supercell area (9.3·3.77 Å × 14.2·12.42 Å = 62 nm²) matches the cited work [C-002].

**Literature.** Tang et al. (2026) report the area from transport and preliminary STM and treat the lattice instability as separate from the electronic one [C-002].

**Alternatives.** States outside the window lie far below EF, so a full-band χ0 may well be small; that has not been shown.

**Standard practice.** The momentum range must exceed Q (P-25).

**Defence.** States outside the window are deep below EF, so a full-band value is plausibly small. Neither the abstract nor the summary (p. 12) uses this sentence: the stated mismatch concerns Q* and the many-body density, and the CDW discussion (p. 10) argues that CDW vectors need not follow nesting. The conclusions stand without it.

**Strongest reading.** No nesting feature at that vector is shown either way.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9; Fig. 3a,d, S4
- **Would settle it:** Compute χ0 at that vector with a band model covering the full zone (for example the DFT+U bands) and show it.
- **Summary:** The wave vector is outside both susceptibility plots and about as large as the whole fitted momentum window; no value is shown.

### E-05: Nesting density twice the VHS filling

**Claim (verbatim).** "filling the first band in a 1D superlattice with Q∗ARPES = 0.031 (2π/a), requires a density n = Q∗ARPES a/π = 0.062/u.c. (1.3 · 1013 cm−2 ), roughly a factor of 2 higher than the VHS filling and beyond the range investigated by Tang et al." (p. 9)

**Internal evidence.** 2 × 0.031 = 0.062 per cell = 1.32·10¹³ cm⁻²: correct. Transport in the preprints of Tang et al. spans about ±9–10·10¹² cm⁻² [C-001, C-002], so the density is beyond it. The "factor of 2" compares with 6.2·10¹², but the histogram allows up to about 1.3·10¹³ (D-03), which reaches the nesting density.

**Literature.** C-001, C-002.

**Alternatives.** The mismatch could be within the filling error.

**Standard practice.** —

**Defence.** The mismatch the summary draws (p. 12) compares Q* with the transport density of the many-body state, 6.5·10¹², not with the VHS filling, so it survives the filling uncertainty. Only the factor of 2 against the VHS filling needs an error bar.

**Strongest reading.** A 1D superlattice at this Q needs 1.3·10¹³ cm⁻², above the reported many-body density of 6.5·10¹².

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9; Fig. 3b; C-001
- **Would settle it:** Propagate the uncertainties of the VHS filling and of Q*.
- **Summary:** The density and range check out; the factor of 2 depends on a VHS filling whose uncertainty reaches 1.3·10¹³.

### E-06: Small-Q features can be larger

**Check.** In Fig. S4 one curve near van Hove filling has a peak at 0.023 Å⁻¹ higher than the VHS-filling nesting peak; at the VHS energy itself the small-Q peak is lower.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S4
- **Summary:** One filling in Fig. S4 shows this; the wording is hedged.

### E-07: CDW vectors and nesting

**Check.** Johannes and Mazin argue exactly this [C-008].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-008
- **Summary:** The cited work argues this.

## Group E summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02, E-05
- Registry changes made in this phase: none
