# Phase 3, group G: EXAFS and stress concentrators

### G-01: Ge-I bond shortening

**Claim (verbatim).** "The nearest neighbor bond distance first reduces from 2.465 to 2.32 at ∼ 7.7 GPa in the Ge-I phase (Fig. 13)." (Sec. III.3)

**Internal evidence.** Fig. 13 gives 2.45 A at ambient (text 2.465) and 2.33(4) A at 7.7 GPa. With V/V0 of about 0.917 at 7.7 GPa (Fig. 3) the diffraction bond length is 2.450 x 0.917^(1/3) = 2.38 A. The difference, 0.05 A, is just over one error bar.

**Literature.** Nothing further.

**Alternatives.** Correlation between shells in the two-phase fit; fixed Delta E0.

**Standard practice.** Comparison with diffraction distances (P-13).

**Strongest reading.** Ge-I bonds shorten under load.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 13, Fig. 3
- **Would settle it:** Constrain the two-phase fit with the XRD lattice parameters.
- **Summary:** Shortening is seen, but the value is below what the paper's own volume data imply.

### G-02: Rise of the disorder parameter

**Claim (verbatim).** "Above this pressure it steeply increases to ∼ 0.013 at ∼ 7.8 GPa." (Sec. III.3; Abstract)

**Internal evidence.** Fig. 13: 0.0036 (0), 0.0034 (1.1), 0.009(2) (4.8), 0.013(4) A^2 (7.7). The 7.7 GPa value comes from a fit with Ge-I and Ge-II shells that overlap within the k = 3-11 range (data plotted to 10), with free distances and sigma^2 for each, and the bond length of G-01. Phase fractions used in the fit are not given.

**Literature.** Thermal values are quoted from Ref. [72] [C-003]. Its abstract gives potential coefficients of 9.06 (ambient) and 9.71 eV/A^2 (9 GPa); sigma^2 = kT/alpha at 300 K gives 0.00285 and 0.00266 A^2, as quoted.

**Alternatives.** Parameter correlation, glitch removal, pressure gradient in the beam.

**Standard practice.** Fit statistics and correlations (P-13).

**Strongest reading.** Disorder of the Ge-I shell is clearly raised at 4.8 GPa and probably higher at 7.7 GPa.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 13
- **Would settle it:** Report phase fractions, correlations and R-factors; repeat with constrained distances.
- **Summary:** A rise is seen at 4.8 GPa; the 0.013 value comes from a mixed-phase fit with a suspect bond length.

### G-03: Disorder attributed to defects

**Claim (verbatim).** "Hence the major contribution to the fitted overall σ2 is coming from the defects." (Sec. III.3)

**Internal evidence.** sigma^2 minus thermal (about 0.0028) minus macroscopic-stress (0.00025) leaves about 0.005. Doubling t as C-01 suggests would raise the stress term to about 0.001, still small. The subtraction assumes no other static disorder.

**Literature.** Nothing further.

**Alternatives.** Pressure spread cannot supply the excess: at about 0.009 A per GPa (B near 90 GPa), a variance of 0.005 needs a spread of about 8 GPa. Two-phase interfaces are defects; fit correlations remain possible.

**Standard practice.** Fit statistics (P-13).

**Strongest reading.** As written, with 'defects' as in Eq. 23: all static disorder beyond uniform elastic strain. The excess is already clear at 4.8 GPa (0.009(2)), so it does not rest on the 7.7 GPa fit. Assignment to particular defects is not made by this claim.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 13, Fig. 14, Eq. 23
- **Would settle it:** Report fit correlations and R-factors.
- **Summary:** The non-thermal excess at 4.8 GPa far exceeds the macroscopic-stress term and what a pressure spread could give.

### G-04: Stress concentrators at limiting stresses

**Claim (verbatim).** "Both Raman and EXAFS measurements confirm presence of stress concentrators with limiting deviatoric stress values which might be continuously populating with accumulated plastic strain." (Conclusions; Sec. III.3)

**Internal evidence.** sigma_def = 0.071 A is divided by the modelled 0.0159 A at XRD stress 2.7 GPa and the stress scaled by 4.5 to 12-13 GPa. Disorder from dislocation cores, interfaces or gradients is not a uniform elastic stress, so the scaling has no basis; it would also assign the whole volume-averaged variance to a stress that the text then calls highly localized. A rare concentrator fraction f at strain e changes the mean variance by f e^2, so f and e cannot be separated. No measurement is spatially resolved at the scale of a pile-up. EXAFS and Raman are not independent confirmations when both magnitudes are model-dependent.

**Literature.** Ideal strengths 4.5 GPa (shear), 14 GPa (tension) [C-002].

**Alternatives.** Ordinary static disorder of a deformed nanocrystalline solid.

**Standard practice.** A measurement sensitive to the local stress of concentrators (P-5).

**Strongest reading.** The EXAFS disorder is consistent with, but does not show, localized high strains.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** F-03
- **Basis:** paper: Sec. III.3, Fig. 14; C-002
- **Would settle it:** Nanobeam or grain-resolved diffraction mapping local elastic strain near transformed regions.
- **Summary:** The limiting stress comes from scaling a macroscopic-stress model to an unexplained variance, plus the unvalidated Raman inversion.

### G-05: Pile-up sufficient for instability

**Claim (verbatim).** "Even if we consider stress at 4b distance from core, 4-5 dislocation pileup should be sufficient to bring in instability of Ge-I phase." (Sec. III.3)

**Internal evidence.** Eq. 24 with b = a/sqrt(2) = 0.40 nm gives of order 10 GPa at r = b and a quarter of that at 4b, as stated. The stress at the head of a pile-up of n dislocations is about n times the applied shear stress, not n times the self-stress at 4b; no instability criterion for Ge-I is given.

**Literature.** Nothing further.

**Alternatives.** The same estimate with the applied shear (about 1.5 GPa) gives 6-8 GPa for n = 4-5.

**Standard practice.** Nothing further.

**Strongest reading.** A short pile-up could give several GPa locally.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 24
- **Would settle it:** A pile-up estimate from the applied shear and a stated transformation criterion.
- **Summary:** Multiplying a single dislocation's core-region stress by the number of dislocations is not a pile-up calculation.

### G-06: Disorder returns to thermal values

**Check.** Fig. 13 at 13.6 GPa: about 0.003 and 0.006 A^2, with large bars, well below the 7.7 GPa values.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 13 shows 0.003 and 0.006 A^2 for the two Ge-II shells.

## Group G summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: G-04
- Registry changes made in this phase: none
