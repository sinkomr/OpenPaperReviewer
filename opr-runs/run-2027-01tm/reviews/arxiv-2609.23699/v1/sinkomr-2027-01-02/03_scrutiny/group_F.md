# Phase 3: Group F, DFT and ARPES

### F-01: crossing at K

**Check.** Fig. 1(c) shows an X-shaped crossing at K near −0.07 eV. 'Dirac-like' is descriptive; no gap, irrep or orbital analysis is given. DFT settings are stated, moments along y.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c)
- **Summary:** Fig. 1(c) shows linear bands crossing at K just below EF.

### F-02: VHS at M

**Claim (verbatim).** "and a van Hove singularity (VHS) at the M point, as expected for kagome materials." (Abstract; Sec. III)

**Internal evidence.** Fig. 1(c) has several bands with extrema near M; none is marked, and neighbouring directions or a DOS are not given.

**Literature.** A VHS at M is expected for a kagome band; Lee et al. discuss the RMn6Sn6 kagome bands [C-007].

**Alternatives.** Band maximum or minimum instead of a saddle.

**Standard practice.** Mark the band, show curvature along two directions, or the DOS. (P-2, P-9)

**Strongest reading.** Bands have extrema near EF at M.

Headline set to no: the abstract mentions it as an expected kagome feature, and no conclusion rests on it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b,c)
- **Would settle it:** A saddle-point analysis or DOS.
- **Summary:** No band is identified as a saddle point; a Γ–M–K line plot with several extrema at M and no density of states does not show it.

### F-03: sixfold Fermi surface

**Claim (verbatim).** "ARPES measurements resolve a sixfold symmetric Fermi surface" (Abstract; Fig. 5(a); Conclusion)

**Internal evidence.** Fig. 5(a–c): broad six-lobed intensity, strong on the right and bottom, weak top-left; (d,e) crescent-shaped. No contour, MDC or symmetrization analysis.

**Literature.** No other ARPES on this compound was found in the searches made.

**Alternatives.** Matrix-element effects (p polarization) account for the imbalance; broad background or surface states.

**Standard practice.** MDC peak positions or a symmetry analysis. (P-14, P-15, P-19)

**Strongest reading.** The ARPES intensity at and just below EF has a roughly hexagonal envelope consistent with a hexagonal lattice.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a–e), Sec. VIII
- **Would settle it:** Higher-resolution maps with extracted Fermi momenta.
- **Summary:** Maps at 0 to −0.2 eV show a six-lobed outline with very uneven intensity; individual Fermi-surface sheets are not resolved and symmetry is not quantified.

### F-04: agreement of contours

**Claim (verbatim).** "and its systematic evolution with binding energy, in overall agreement with first-principles calculations." (Abstract; Sec. VII, Fig. 5)

**Internal evidence.** Fig. 5(f) has its strongest contour, a dense hexagon, at Γ; Fig. 5(a–c) have low intensity at Γ. Calculated panels hold many sheets; data show one broad feature. Text says the calculations reproduce the central features. kz of both is unstated.

**Literature.** k⊥ is not conserved in photoemission, so a bulk comparison needs its value [C-023].

**Alternatives.** Any hexagonal band structure of similar zone size would match as well.

**Standard practice.** Overlay with broadened, kz-resolved calculations. (P-27, P-28)

**Strongest reading.** Symmetry and momentum extent are consistent with the calculation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; C-023
- **Would settle it:** Simulated ARPES intensity (or overlay) at a determined kz.
- **Summary:** The maps evolve with energy and share the calculation's hexagonal symmetry, but no feature-by-feature agreement is shown and the Γ region differs at EF.

### F-05: agreement of dispersions

**Claim (verbatim).** "The measured band dispersions are also broadly consistent with the calculated multiband electronic structure." (Abstract; Fig. 6)

**Internal evidence.** Fig. 6(a,b): diffuse intensity from about −0.1 to −0.9 eV. Fig. 6(c,d): many bands over 0 to −1.4 eV, which would be compatible with most intensity patterns. No renormalization or shift is discussed. Conclusion states the limitation.

**Literature.** k⊥ consideration as in F-04 [C-023].

**Alternatives.** Agreement by band density alone.

**Standard practice.** EDC/MDC dispersions or second derivative. (P-27, P-28)

**Strongest reading.** Measured spectral weight lies in an energy–momentum window where the calculation has bands.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6, Sec. VIII, Conclusion
- **Would settle it:** Extracted dispersions with overlay.
- **Summary:** Only a broad V-shaped envelope is measured, against dozens of calculated bands; the paper states that band-by-band assignment is not possible.

### F-06: band bottom

**Claim (verbatim).** "The ARPES spectra exhibit a broad V-shaped band with its bottom at about 0.9 eV below EF at the Γ point." (Sec. VIII, Fig. 6(a,b))

**Internal evidence.** Intensity maximum reaches about −0.65 eV at Γ and fades by about −0.9 to −1.0 eV. A short dark horizontal line near −0.85 eV appears in both panels and is not explained.

**Literature.** Not needed.

**Alternatives.** Inelastic background tail.

**Standard practice.** EDC at Γ. (P-19, P-28)

**Strongest reading.** A broad V-shaped intensity ending at roughly 0.7–1.0 eV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a,b)
- **Would settle it:** EDCs at Γ with background.
- **Summary:** A broad V shape is visible; the bottom energy is not located by any line-shape analysis.

### F-07: bulk origin

**Claim (verbatim).** "The agreement between experiment and calculation confirms that the observed ARPES features predominantly originate from the intrinsic bulk electronic structure of MgMn6 Sn6" (Sec. VII)

**Internal evidence.** 150 eV used for the main figures; 120 eV data are in the unavailable SM. kz is not determined.

**Literature.** k⊥ is not conserved [C-023].

**Alternatives.** Surface states and surface terminations; kz-integration.

**Standard practice.** Photon-energy dependence and slab calculation. (P-27, P-8)

**Strongest reading.** The features are compatible with bulk bands.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. VII; C-023
- **Would settle it:** hν dependence with kz assignment and a slab calculation.
- **Summary:** No photon-energy, kz or slab analysis separates bulk from surface states, and the agreement offered is only coarse.

## Group F summary

- Verdicts: 1 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01, F-05
- Registry changes made in this phase: none
