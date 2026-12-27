# Phase 3: Group E: Electric multipoles

### E-01: four active multipoles

**Check.** For a d shell at a 3-bar-m site the invariant harmonics up to l = 4 are Y00, Y20, Y40 and one m = 3 term; this is the count the reviewer's rank test also finds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 6
- **Summary:** Correct symmetry count.

### E-02: only Q43 antiferroic

**Check.** The two Cr sites are related by a mirror normal to c; of the four, only yz(3x²−y²) is odd in z.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 6
- **Summary:** Follows from the mirror relation.

### E-03: Q43 comparable to Q40 and Q20

**Check.** Fig. 4g read: q43 ≈ 0.14, q40 ≈ −0.22, q20 ≈ −0.22 eV; expectation values ≈ 0.11, 0.165, −0.067. 'Comparable' holds. These are DFT/Wannier numbers, not data.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4g
- **Summary:** Holds for the calculated values in Fig. 4g.

### E-04: removing Q43 breaks agreement

**Claim (verbatim).** "removing Q43 makes the reconstruction inconsistent with experiment" (p. 7, Fig. 4h–k)

**Internal evidence.** Reviewer measurement of the line joining the two maxima (from saturated pixels, about ±5°): experiment 39° (Fig. 4b), full reconstruction 23° (4i), without Q43 −5° (4k). Removing Q43 therefore loses the tilt, while the full reconstruction is still 16° from experiment. Cuts b and i are at different radii and colour scales. Hole directions in 4j cannot be checked quantitatively from the rendering.

**Literature.** Not applicable.

**Alternatives.** The reconstruction is from DFT/Wannier expectation values, so this tests the calculation's Q43 against the picture, not a fit to data (P-11).

**Standard practice.** A residual map or a numerical agreement measure with and without the term would be normal.

**Strongest reading.** The calculated density needs Q43 to reproduce the tilt of the observed maxima, qualitatively.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b,i,k
- **Summary:** Without Q43 the tilt of the maxima is lost; agreement with Q43 is qualitative.

### E-05: antiferroic electric hexadecapole order

**Claim (verbatim).** "This evidences the antiferroic order of electric hexadecapoles predicted in g-wave altermagnets." (Abstract)

**Internal evidence.** Experimental: the m = 3, z-odd term is visible with mirrored orientation on the two sites (Fig. 3a,g). Supporting: calculation (Fig. 3b,d) and symmetry (E-02).

**Literature.** Calculations for hematite find the same ingredient, antiferroic charge hexadecapoles [C-003].

**Alternatives.** The alternation follows from the P63/mmc crystal structure; this electric arrangement is a crystal-field property that symmetry permits above and below TN, not a spontaneous order parameter. The paper states the multipoles are induced by the ligand potential (Fig. 1b) and active in the paramagnetic state (p. 6). Thermal alternatives: B-03, B-04.

**Standard practice.** A temperature comparison across TN would show the electric term is unchanged by magnetism (P-3); not needed for the claim as written.

**Strongest reading.** CrSb has a structural, antiferroically arranged charge hexadecapole, seen in the reconstructed density.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1b, 3a,g, 4f; C-003
- **Summary:** Observed and symmetry-consistent; it is a crystal-field property, not a spontaneous order.

### E-06: quantification of multipoles

**Claim (verbatim).** "Through direct observation and quantification of multipoles, this study" (Abstract)

**Internal evidence.** Magnetic: C43 = 0.21(6), C20 = −0.05(3), C40 = 0.13(8) come from neutron data (p. 25). Electric: the q_lm and <Q_lm> in Fig. 4g come from symmetry-adapted Wannier modelling of DFT bands (p. 6: 'based on band-structure calculations'), not from the X-ray density. No Q_lm amplitude with an uncertainty is extracted from the X-ray data; the angular fit gives only model fillings and c1 (D-04).

**Literature.** Not applicable.

**Alternatives.** A reader could take Fig. 4g as the measured decomposition; the section heading 'multipole decomposition of VED' reinforces that reading.

**Standard practice.** A multipole refinement or projection of the experimental density onto Y_l^m with uncertainties is the usual way to quantify (P-2, P-11).

**Strongest reading.** Electric multipoles are observed and compared with calculation; magnetic multipoles are quantified from data, weakly (C43 at 3.5σ).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp. 6–7, Fig. 4g, p. 25
- **Would settle it:** Project the experimental density at fixed radius (or refine a multipole model to the structure factors) and report Q00, Q20, Q40, Q43 with uncertainties.
- **Summary:** Electric multipole magnitudes shown are calculated, not extracted from the X-ray data; only magnetic coefficients are quantified from experiment.

## Group E summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-05, E-06
- Registry changes made in this phase: none
