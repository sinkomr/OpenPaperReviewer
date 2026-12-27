# Group A: Samples, sol state and USANS range

### A-01: USANS length-scale window

**Claim (verbatim).** "A direct probe of gel structure is ultra-small-angle neutron scattering (USANS) examining length-scales from approximately 60 nm up to 15 µm." (Abstract)

**Check.** 2π/q for q = 0.01 and 4e-5 Å^-1 gives 63 nm and 15.7 µm. The introduction (10 nm-10 µm) and conclusion (up to 3 µm) use other conventions; noted as cosmetic.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 2.2
- **Summary:** 2π/q over the stated q range gives 63 nm to 16 µm.

### A-02: No aggregation in the reconstituted milk

**Claim (verbatim).** "The clear plateau suggests the absence of significant aggregation of the CM in the milk powder reconstituted by the method discussed in Section 2." (Sec. 3.1, Fig. 2)

**Check.** Fig. 2 is flat from about 3e-4 down to 4e-5 Å^-1, as expected without aggregates in that size range.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** Low-q plateau is flat to the lowest q measured.

### A-03: Hard-sphere structure factor is the appropriate one

**Claim (verbatim).** "The volume-fraction–normalized USANS profiles for our reconstituted skim milk reveal that hard sphere structure factor is the most appropriate for our work" (Sec. 3.1)

**Check.** The main text states that hard-sphere and sticky-hard-sphere fits were about equivalent; the discriminating comparison is only in the SI.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.1
- **Would settle it:** Supply Fig. S1 with both fits and residuals.
- **Summary:** The evidence is in supplementary material that was not supplied.

### A-04: Sol-state size parameters carried into gel fits

**Claim (verbatim).** "using the inputs and outputs of modelling Islit(q) from the reconstituted skim milk" (Sec. 3.1, before Eq. 4; second Table 3)

**Check.** R = 494.86 Å is given; the width PD, a fit parameter, is not. I recomputed the model (polydisperse spheres each with its own Teixeira S(q), slit height 0.0586 Å^-1, published D_F and ξ) against the plotted curves of Fig. 4. With shared R, width, volume fraction and contrast, the two gel curves should coincide to within 1 % at q ≥ 1e-3 Å^-1; the plotted fits differ there by factors of 1.65 (1e-3), 1.15 (4e-3) and 1.24 (1e-2). Reproducing them needs different widths (σ of ln r, R as median: acid ≈ 0.42, enzyme ≈ 0.34; rms in ln I 0.02) and scale factors in a ratio of about 1.5. A background difference cannot explain the gap at 1e-3. The Fig. 2 inset corresponds to σ ≈ 0.53. These rest on my reconstruction of the model; the paper does not give its implementation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2 inset; paper: Fig. 4; paper: second Table 3
- **Would settle it:** Report the width and every fixed and fitted parameter for all three fits, and the SasView model file.
- **Summary:** The width is not reported, and the two plotted gel fits cannot both follow from the shared sol parameters as stated.

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-01, A-04
- Registry changes made in this phase: none
