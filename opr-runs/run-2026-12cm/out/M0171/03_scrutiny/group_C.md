# Group C: pressure

### C-01: pressures for 10:1 and 12:1

**Claim (verbatim).** "The mean values for 10:1 and 12:1 PDMS are −0.98 and −0.29 MPa, respectively" (Results, p. 6; Table 1)

**Internal evidence.** SI Eq. 37 with Table 2's G and Table 1's λc, neglecting surface tension: at mean λc the tension is 1.25 MPa for 10:1 and 0.18 MPa for 12:1. Averaging over a spread of λc can only raise these (the expression is convex). A search over three-value sets matching Table 1's statistics gives 1.3 and 0.2 MPa, against 0.98 and 0.29 reported.

**Literature.** None needed.

**Alternatives.** Per-event G or radii differing from the tabulated means would explain the difference; neither is given.

**Standard practice.** P-13.

**Strongest reading.** Tensions of order 1 MPa or less for the stiffer formulations.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. S37; Tables 1, 2
- **Would settle it:** Table of per-event G, Req, Rc and Pcav.
- **Summary:** The order of magnitude follows, but the tabulated G and stretch give about 1.3 MPa for 10:1, not 0.98.

### C-02: mean pressures of compliant formulations

**Claim (verbatim).** "Considerably larger negative pressures are obtained for 17.5:1 and 25:1 PDMS, with mean values of −120.3 and −114.9 MPa" (Results, p. 6)

**Internal evidence.** At mean λc Eq. S37 gives 3.6 MPa (17.5:1) and 15 MPa (25:1), not 120 and 115. The reported means, with their SD of log10, are reproduced by one event near λc = 0.11 and 300 to 360 MPa and two events of 0.6 to 40 MPa. The inferred three-event sets are: 17.5:1 λc ≈ {0.11, 0.39, 0.54}, tensions ≈ {356, 2.3, 0.6} MPa; 25:1 λc ≈ {0.11, 0.18, 0.40}, tensions ≈ {306, 39, 1.8} MPa. Geometric means are about 8 and 28 MPa. The Fig. 2 specimen (λc = 72/632 = 0.114) gives about 290 MPa.

**Literature.** The largest tension reported for water in the sources read is 140 MPa, in microscopic inclusions [C-005]; acoustic cavitation at 80 °C gives 17 MPa [C-006]. The paper's own Fig. 3B puts the theoretical spinodal at 80 °C near -170 MPa, well below 300 MPa in magnitude.

**Alternatives.** A tension of 300 MPa is an artefact of applying a neo-Hookean spherical solution (λ^-4 divergence) to a creased cavity.

**Standard practice.** P-11, P-16, P-22. The paper asks that these values be treated with particular caution and gives the SD of log10; it does not say that one event sets each mean, and it plots the means beside water data, with a caption saying the measurements span to deeply metastable states.

**Strongest reading.** The arithmetic means are what the formula returns; the typical event is one to two orders lower and the largest is not credible as a liquid tension.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 1, Eq. S37, Fig. 2C; C-005
- **Would settle it:** Publish the three per-event values; restrict the formula to uncreased cavities (λc above about 0.7).
- **Summary:** Each mean of about 120 MPa is set by one event at about 300 MPa, beyond any measured tension of water.

### C-03: comparison with deeply metastable water

**Claim (verbatim).** "those reconstructed for 17.5:1 and 25:1 PDMS fall within the range of much larger hydrostatic tension (negative pressure) as considered in studies of deeply metastable water" (Results, p. 7)

**Internal evidence.** Rests on the means of C-02, computed with spherical neo-Hookean elasticity far below the stated creasing stretch of 0.76.

**Literature.** Zheng et al. reached 140 MPa at 42 °C [C-005]. Magaletti et al. give about 120 MPa for ultrapure water at ambient conditions [C-009]. Herbert et al. measured 17 MPa at 80 °C [C-006]. An interface with PDMS would be expected to nucleate more easily than bulk water.

**Alternatives.** Creasing relieves stress, so the spherical formula overestimates tension, as Bruning et al. note for the same geometry, calling even 8 MPa an upper estimate [C-001].

**Standard practice.** P-11. The paper calls the comparison less quantitative; the Fig. 3 caption still says the measurements span to deeply metastable tensile states.

**Strongest reading.** These data do not show that water in the compliant specimens reached tensions of order 100 MPa.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-02
- **Basis:** paper: Eq. S37, Fig. 3; C-001, C-006
- **Would settle it:** An independent stress measurement, or a finite-element reconstruction of the creased cavity.
- **Summary:** The values come from a spherical formula applied far past creasing and are not evidence of such tension.

### C-04: two orders of magnitude

**Check.** Arithmetic means span 0.29 to 120 MPa. Geometric means implied by Table 1 are about 0.2 to 28 MPa (C-02), still about two orders, but from a formula that exaggerates tension in creased cavities.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: Table 1, Eq. S37
- **Would settle it:** Per-event values and a shape-corrected reconstruction.
- **Summary:** The spread survives geometric averaging but its size depends on a spherical formula used past creasing.

## Group C summary

- Verdicts: 0 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
