# Group B: In-plane magnetometry

### B-01: Compensation points

**Check.** Fig. 3a,b show minima of M(T) near 165, 245 and 253 K (Cr/Gd/Co, 3-5 nm) and 105, 155 and 167 K (Co/Gd/Cr), shifting upward with Gd thickness, as expected for a Gd-Co ferrimagnet.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Minima near zero moment are plainly shown in both series.

### B-02: Two-layer fit at 5 K

**Check.** (1100×3 − 1650×5)/8 = −619 kA/m matches the t = 5 nm points in Fig. 3c, and the sign change falls at t = 2 nm. Signs of the points are assigned by assumption, as the caption says. The literature comparison uses 2080 kA/m for Gd (preprint abstract of [27] [C-006]; the published paper carries an erratum whose content was not read) and 1415 kA/m for Co, which in [26] is a Pt/Co/Pt trilayer value [C-005].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fit parameters reproduce the plotted line and points.

### B-03: Raised Curie temperature of the Gd region

**Claim (verbatim).** "it points to a strongly coupled and intermixed Co–Gd magnetic region in which the Curie temperature of the Gd layer is substantially enhanced due to Co–Gd exchange interactions." (p. 4)

**Internal evidence.** Compensation behaviour and a reduced net moment persist to 300 K (Fig. 3), above the 293 K of bulk Gd; TEM shows mixing (A-01).

**Literature.** Amorphous Gd-Co alloys order above room temperature (general knowledge, not checked here); [17] supports alloy formation [C-008].

**Alternatives.** Gd moment induced only next to Co would give the same trend and is a form of the same statement.

**Standard practice.** Element-specific magnetometry would confirm it; optional.

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 7; C-008
- **Summary:** A Gd-related moment survives at 300 K.

### B-04: Effective Gd magnetization at 300 K

**Claim (verbatim).** "we obtain Meff,Gd ≈ 500 kA/m for Cr/Gd/Co and Meff,Gd ≈ 360 kA/m for Co/Gd/Cr at 300 K." (p. 4)

**Internal evidence.** The Fig. 3d fit lines fall by about 170 and 120 kA/m per nm, giving 510 and 360 kA/m with t_Co = 3 nm: the arithmetic agrees. The Co/Gd/Cr points are not monotonic (905, 1180, 947 kA/m at 1-3 nm), and no uncertainty is given.

**Literature.** None needed.

**Alternatives.** A Co dead layer or composition that changes with thickness would change the slope.

**Standard practice.** Fit uncertainty, and repeat samples (P-2, P-11).

**Strongest reading.** A linear fit gives these slopes, with large unquoted uncertainty for Co/Gd/Cr.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3d
- **Would settle it:** fit uncertainties from replicate films.
- **Summary:** Values follow from the fit but the data scatter widely about it.

### B-05: Interface coupling of 10 mJ/m²

**Claim (verbatim).** "we can estimate the interface coupling energy as Jint = Bsat(T) min(MGd(T)tGd, MCo(T)tCo) ≈ 10 mJ/m2. Numerical solutions of the free-energy model confirm this value" (p. 5)

**Internal evidence.** The B_sat, temperature and moments used are not stated. For two macrospins the parallel-saturation field is J(m1+m2)/(m1 m2), so J = B m1 m2/(m1+m2), not B·min(m1, m2); with m1 = 3.3 mA and m2 = 10.3 mA the formula quoted is about 1.3 times larger. In Fig. 9 (J = 10, MGd = 2050) the 5 nm curve saturates near 4 T at about twice its low-field plateau. Measured Co/Gd/Cr(5) at 5 K (Fig. 4b) rises from about 700 to about 1000 kA/m, well short of the parallel value (about 1700 kA/m) for the moments used in the model. No overlay or fit is shown. The Appendix compares 5 K model curves with Fig. 4, but Fig. 4a has no 5 K loop.

**Literature.** No value is cited for comparison.

**Alternatives.** Distributed composition with canting, anisotropy, or incomplete alignment would give the same partial second step.

**Standard practice.** Fit the model to M(B) with J as a parameter and show the overlay (P-10).

**Strongest reading.** A coupling of order 10 mJ/m² gives a two-step loop of qualitatively the observed shape.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, 9; p. 5
- **Would settle it:** a least-squares fit of the macrospin model to measured M(B), with uncertainty on J.
- **Summary:** Value is not tied quantitatively to any shown data.

### B-06: Remanence vanishes at compensation

**Claim (verbatim).** "Near the magnetic compensation temperatures of approximately 250 K and 170 K for (a) and (b), respectively, the remanent magnetization vanishes." (Fig. 4 caption)

**Internal evidence.** The 250 K loop of Fig. 4a passes close to zero. The 167 K loop of Fig. 4b, the one at the compensation temperature of that sample, keeps a zero-field jump of roughly ±100-150 kA/m (±50, from the plotted points), while Fig. 3b shows under 20 kA/m at 50 mT near that temperature. The 187 K loop is near linear.

**Literature.** None needed.

**Alternatives.** A spread of compensation temperatures, or small temperature offsets between runs.

**Standard practice.** Loops bracketing each compensation temperature.

**Strongest reading.** Remanence is strongly reduced near compensation and nearly vanishes in (a).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 3b, 4b
- **Would settle it:** remanence against temperature for this sample.
- **Summary:** The 167 K loop still has a clear remanence.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
