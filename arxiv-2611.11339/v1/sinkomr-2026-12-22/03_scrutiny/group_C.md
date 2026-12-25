# Group C: Site dependence

### C-01: Signal above O sites

**Claim (verbatim).** "A distinct Josephson tunneling signal is detected above O sites in the underlying CuO2 plane" (Abstract; Fig. 3, ED 3, 4)

All 12 marked O points in Fig. 3, ED 3 and ED 4 show peaks (about 8-19 nS singly; 11-16 nS in the site averages) with the phase-diffusive I-V, far above the ≲1 nS noise. The maps agree. Site assignment: the marked points of Fig. 3a and ED 3a fit an ideal 0.381 nm CuO2 lattice with rms misfit 0.05 and 0.03 nm, against ~0.095 nm for shuffled site labels, so the labelling is self-consistent (distance between site types 0.19 nm).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3b-e, ED Figs. 3, 4
- **Summary:** A clear zero-bias peak appears at every marked O point.

### C-02: Point spectra on Cu and hollow

**Claim (verbatim).** "above the Cu sites and hollow sites of the CuO2 plane, the Josephson tunneling signal almost vanishes. This contrast is evident in both the individual spectra (Fig. 3b-c) and their site-resolved averages" (p.6, Fig. 3)

For the 4 Cu and 3 hollow points of Fig. 3, peaks are ≲1 nS against ≈13 nS on O, and |I| ≲0.05 pA against 0.75 pA: a contrast of more than 10. The claim is about these points. How they were chosen is not stated (P-9); the maps (C-07) show a smaller contrast over the whole field.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b-e
- **Summary:** At the sampled points the signal is at the noise level.

### C-03: Other regions

**Claim (verbatim).** "The same site dependence can be reproduced in different sample regions (Extended Data Figs. 3-4)" (p.6)

ED 3 (12 points) and ED 4 (one point of each type) show the same ordering with different traces. ED 4 alone is thin. Whether crystals or tips differ is not stated, so this is reproduction across regions only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: ED Figs. 3, 4
- **Summary:** Two further regions show the same ordering.

### C-04: Maps: maxima at O sites

**Claim (verbatim).** "The Josephson tunneling current maps show clear Josephson tunneling current above midpoints between nearest-neighbor Cu sites, corresponding to the O sites of the CuO2 plane." (p.7, Fig. 4)

I inverted the colour scales of Fig. 4 back to the 40×31 pixel grid (b and c agree with d, correlation 0.996). The dominant Fourier components have the O-sublattice period a/√2, placed within 0.04 nm of the O positions implied by the overlaid Cu lattice, which itself matches the topograph maxima within about 0.04 nm. The two O sublattices have equal means (0.19 and 0.20 pA at +90 µV), as C4 symmetry of |Ic| requires. One departure: the peak current per O site varies about four-fold (≈0.1-0.47 pA), where an ideal lattice with 2 % gap variation would give equal values. The paper does not comment on it.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** The maps have the periodicity and registry of the O sublattice.

### C-05: Cu registry

**Check.** The topograph has a periodic component with maxima at the marked positions, and Cu lies below Bi in this structure. The balls hide the current data at the Cu positions themselves; values near Cu must be read from the surrounding ring.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Balls sit on the topographic maxima within ~0.04 nm.

### C-06: Intra-unit-cell modulation

**Claim (verbatim).** "Measurements at ultra-low temperatures reveal a pronounced modulation of the Josephson tunneling signal at different locations inside the crystallographic unit cell." (Abstract)

Both the spectra and the maps show it. The topograph is uncorrelated with the current (r = −0.04), so it is not a simple copy of the surface corrugation. A constant-current setpoint ties tip height to the Bi-period topograph and does not by itself make a pattern of period a/√2.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3, 4
- **Summary:** Point spectra and maps both show strong sub-unit-cell modulation.

### C-07: Vanishing on diagonals

**Claim (verbatim).** "whereas the signal nearly vanishes above the Cu-plaquette diagonals, including Cu sites and plaquette centers." (Abstract; p.7 Fig. 4; p.10)

**Internal evidence.** The point spectra give a contrast above 10 (C-02). The maps do not. From the colour-scale inversion (Fig. 4b, c), mean |I| at ±90 µV is ≈0.19 pA within 0.06 nm of O positions, ≈0.07 pA at plaquette centres and ≈0.06 pA around Cu (ring outside the overlaid ball), a ratio near 3. The O value averaged here includes weak O sites. Since the signal is taken ∝ Ic², this is |Ic| on the diagonals of roughly half the O value. The map residual is odd in bias, and is at or above the ≈0.02-0.05 pA that the Cu and hollow point spectra show near ±90 µV. **Alternatives** for the residual: finite spatial resolution (O sites are only 0.19 nm away), drift or registry error, a smooth background current, an s-like admixture. The paper separates none of these. The maps also carry 3-4 times less current than the point spectra at the same |Vset| (the map is at +7 mV, the spectra at −7 mV) and Iset: O-site peaks are mostly 0.2 pA against 0.7-1.2 pA, unexplained. **Authors' reply.** The point spectra of three regions do nearly vanish, and pages 2 and 8 say only "strongly suppressed". Finite resolution might explain the map residual, but the paper does not argue or show this, and the abstract and the Fig. 4 caption say "nearly" and "almost" vanishes. **Strongest reading:** the signal is strongly suppressed at selected diagonal points and reduced to about a third on average in the mapped area; it has minima there, not demonstrated zeros.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b-d, Fig. 3
- **Would settle it:** Line cuts and site averages of the maps with a noise floor and offset measurement, showing whether the diagonal signal is consistent with zero after accounting for resolution.
- **Summary:** In the maps the diagonal sites keep about one third of the O-site current, not nearly zero.

## Group C summary

- Verdicts: 6 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-07
- Registry changes made in this phase: none
