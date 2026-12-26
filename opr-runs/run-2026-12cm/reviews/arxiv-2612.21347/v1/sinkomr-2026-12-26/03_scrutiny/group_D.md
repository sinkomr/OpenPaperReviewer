# Phase 3, group D: Magnetic measurements

### D-01: No loops are shown

**Claim (verbatim).** "The Ms was measured by MPMS at 300 K, confirming in-plane magnetized YIG film for all the PAr." (Sec. III C, p.5)

**Internal evidence.** Only Ms values are plotted. Meff > 0 from FMR independently implies an easy-plane net anisotropy.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** Show in-plane and out-of-plane loops and the GGG background subtraction (P-4).

**Strongest reading.** FMR indicates easy-plane films; the magnetometry statement itself cannot be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III C
- **Would settle it:** M-H loops for both field directions.
- **Summary:** No loops are shown.

### D-02: Ms stays within 153 to 169 mT with no clear trend

**Check.** Scatter is about ±5%; thickness, which enters Ms, is not given per film (B-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e
- **Summary:** Ms stays within 153 to 169 mT with no clear trend.

### D-03: The values reproduce the quoted resonance fields

**Check.** f = 28 GHz/T × √(B(B+μ0Meff)) gives 11.47 GHz for both (B = 335.8 and 356.5 mT), matching 11.5 GHz. The ±0.2 mT is presumably fit error only; γ is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, 3c
- **Summary:** The values reproduce the quoted resonance fields.

### D-04: A refit of the plotted points gives 2.35±0.11 and 16.5±0.3 (1e-4)

**Claim (verbatim).** "The slope yields α = (2.12 ± 0.69) × 10-4 for 2.0 and (18.60 ± 1.20) × 10-4 for 0.4 Pa." (Sec. III C, p.6; Fig. 3d)

**Internal evidence.** Review calculation: marker centres were digitized from Fig. 3d (20 points per film, 4.0 to 13.5 GHz) and fitted by unweighted least squares; α = slope × γ/4π with γ/2π = 28 GHz/T. Result: slopes 0.0168±0.0008 and 0.1176±0.0021 mT/GHz, α = (2.35±0.11)e-4 and (16.5±0.3)e-4, rms residual 0.010 and 0.027 mT. The plotted fit lines have the same slopes. The 2.0 Pa value agrees within the stated error; the 0.4 Pa value is 13% lower, 1.7 stated errors.

**Literature.** Eq. (3) is the standard form [C-005, C-009].

**Alternatives.** A weighted fit, a different frequency range or unplotted data could give the printed values; a different γ cannot, since it would move both in the same direction.

**Standard practice.** State weighting, γ, linewidth convention and how the error bars were obtained (P-2, P-4).

**Strongest reading.** Damping is about 2 to 2.4e-4 for the 2.0 Pa film and 16 to 19e-4 for the 0.4 Pa film, a factor of 7 to 9.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d
- **Would settle it:** The linewidth tables and fit settings.
- **Summary:** A refit of the plotted points gives 2.35±0.11 and 16.5±0.3 (1e-4); the stated uncertainties are not explained.

### D-05: Meff falls from about 167 to 114 mT

**Check.** 114.2/164.1 = 0.70. Against Ms of the same film (about 153 mT) the difference is 25%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3e
- **Summary:** Meff falls from about 167 to 114 mT.

### D-06: The difference of about 40 mT at the lowest pressure exceeds the rough

**Check.** Ms − Meff ≈ 39, 37 and 16 mT at 0.4, 0.5 and 1.0 Pa. The sign convention Meff = Ms − Hk makes this an anisotropy favouring the normal; it rests on the accuracy of Ms.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e
- **Summary:** The difference of about 40 mT at the lowest pressure exceeds the roughly 10 mT scatter.

### D-07: The films stay easy-plane (Meff > 0), and the opened example of strain

**Check.** Meff stays above 110 mT, so no film is perpendicularly magnetized. Liu et al. obtain PMA on a larger-lattice SGGG substrate [C-009]. The 0.19% is reproduced by the review only by referring the in-plane constant to an unstrained film constant from d111 with ν = 0.29, an unstated method.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-009; paper: Fig. 3e
- **Summary:** The films stay easy-plane (Meff > 0), and the opened example of strain-induced PMA uses a much larger mismatch.

### D-08: Linearity over 4 to 13.5 GHz limits two-magnon scattering only under a

**Claim (verbatim).** "The nearly linear dependence of ΔB on f in Fig. 3(d) allows us to exclude a significant contribution from two-magnon scattering" (Sec. III C, p.6; repeated in Sec. III D)

**Internal evidence.** Only two films are shown, both linear by eye. The zero-frequency width also rises from 0.38 to 0.56 mT, so extrinsic broadening does change with pressure.

**Literature.** Both sources write a two-magnon part of the linewidth; in C-006 it is not linear in frequency [C-006, C-009]. Testing for it with that term, or by out-of-plane FMR, is the review's judgement of usual practice (unverified).

**Alternatives.** Review calculation with the Arias-Mills frequency factor asin√[(√(f²+(f0/2)²) − f0/2)/(√(f²+(f0/2)²) + f0/2)], f0 = 28 GHz/T × Meff, fitted by a line over 4 to 13.5 GHz: a term adding slope 0.03 mT/GHz at 0.4 Pa (about a quarter of the slope) would leave a residual of about 0.02 mT rms, below the 0.027 mT scatter, and add about 0.57 mT to the intercept, close to the whole observed 0.56 mT. A two-magnon share of up to about a quarter is therefore allowed; a much larger one would not fit the intercept. Other defect correlation lengths give other shapes.

**Standard practice.** Fit with the two-magnon term, or measure out of plane (P-9).

**Strongest reading.** Under this model two-magnon scattering does not dominate the increase; it is not excluded.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d; C-006; C-009
- **Would settle it:** Out-of-plane broadband FMR on the 0.4 and 0.5 Pa films.
- **Summary:** Linearity over 4 to 13.5 GHz limits two-magnon scattering only under a model the paper does not apply.

### D-09: The regime holds 2.0 to 2.9 (1e-4) for 2.0 to 3.0 Pa and 3.7±0.1 at 1

**Claim (verbatim).** "The almost constant value of α ~ 2.02 × 10-4 in the stoichiometric regime" (Sec. III C, p.6; Fig. 3f)

**Internal evidence.** Fig. 3f: 3.7±0.1, 2.1±0.7, 2.0±0.7, 2.9±0.55 (1e-4) at 1.5, 2.0, 2.5, 3.0 Pa. The text writes the regime as 1.5 < PAr ≤ 3.0 Pa, which excludes the 1.5 Pa film, but that film has x = 3.01 and is inside the shading. Without it the mean is about 2.3e-4 and the three agree within errors.

**Literature.** Not needed.

**Defence considered.** The text's '1.5 < PAr' leaves the 1.5 Pa film out, and the other three films agree within their errors, so 'about 2 to 3e-4' survives; the single value 2.02e-4 does not describe them, and Fig. 3f and Fig. 1e shade 1.5 Pa as part of the regime.

**Alternatives.** Film-to-film variation at fixed composition, or an effect of pressure other than Y/Fe.

**Standard practice.** Replicate films, or quote the regime's range (P-7).

**Strongest reading.** Films at 2.0 to 3.0 Pa have α of about 2 to 3e-4; the x = 3.01 film has 3.7e-4.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f
- **Would settle it:** Replicate films at x ≈ 3 and the refit values for all of them.
- **Summary:** The regime holds 2.0 to 2.9 (1e-4) for 2.0 to 3.0 Pa and 3.7±0.1 at 1.5 Pa; 2.02 is the lowest point.

### D-10: α rises by a factor of about 9 at most, Meff falls 30% and Ms hardly c

**Check.** 18.6/2.02 = 9.2 (about 7 with the refit values of D-04, still far larger than the change in Meff or Ms). 'Tenfold' is the maximum, reached by the 0.4 Pa film.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3e, 3f
- **Summary:** α rises by a factor of about 9 at most, Meff falls 30% and Ms hardly changes.

### D-11: The same order as the lowest cited value, but 2.4 times higher

**Claim (verbatim).** "The almost constant value of α ~ 2.02 × 10-4 in the stoichiometric regime is comparable to the lowest value ever reported using single sputtering target [8,9]." (Sec. III C, p.6)

**Internal evidence.** The comparison is made to Refs. 8 and 9 only.

**Literature.** Chang et al.: α = (8.58±0.21)e-5 for a 22 nm sputtered film, described as the lowest then reported [C-001]. Wang et al.: (9.1±0.6)e-4 for a bare 20 nm film [C-002].

**Alternatives.** Thickness and fit conventions differ between studies, but not in a way that makes 2.02e-4 equal to the lowest reported value.

**Standard practice.** Compare with numbers and thicknesses stated (P-5).

**Defence considered.** 'Comparable' can mean of the same order, and 2.02e-4 and 8.6e-5 are both of order 1e-4; that much holds. It does not match the record, and Ref. 9 (9.1e-4) is not a low-damping benchmark. The abstract (p.1) claims only comparability with single-target values, and Sec. IV (p.8) repeats no 'lowest ever' comparison, so no conclusion changes.

**Strongest reading.** The value is of order 1e-4, within the range reported for sputtered YIG films, and about 2.4 times the lowest value in Ref. 8.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-002
- **Would settle it:** A table of the literature values with thickness.
- **Summary:** Same order as the lowest cited value only: Ref. 8 reports 8.6e-5, 2.4 times lower; Ref. 9 reports 9.1e-4.

### D-12: Ref. 40 states 0.72% tensile strain on Y3Sc2Ga3O12 and shows no GGG fi

**Claim (verbatim).** "Previous study has shown that α is little affected by the substrate materials, which exhibit the tensile strain ~ +0.3% on the Y3Sc2Ga3O12 substrate and +0.04% on GGG substrates [40]." (Sec. III C, p.6)

**Internal evidence.** Asserted from Ref. 40.

**Literature.** Guo et al. (preprint v1): YSGG a = 12.466 Å, 0.72% tensile strain, room-temperature α = 3.3e-4; only YIG/YSGG damping is reported [C-005]. The published version was not opened.

**Alternatives.** The published version could differ from the preprint; the lattice constants alone give (12.466 − 12.376)/12.376 = 0.73%.

**Standard practice.** Quote the source's numbers.

**Strongest reading.** A YIG film under about 0.7% tensile strain can still have α near 3e-4.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005
- **Would settle it:** The published version of Ref. 40.
- **Summary:** Ref. 40 states 0.72% tensile strain on Y3Sc2Ga3O12 and shows no GGG film for comparison.

### D-13: The conclusion survives the wrong numbers: the source shows low α at l

**Check.** The premise 'comparable' is wrong (0.72% against about 0.2%). The expectation survives by another route: a larger strain with α = 3.3e-4 [C-005] makes it, if anything, less likely that 0.2% strain causes α near 2e-3. Different growth and substrate, so Low confidence.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Blocked by:** D-12
- **Basis:** C-005
- **Would settle it:** YIG films of fixed composition at two strain states.
- **Summary:** The stated premise (comparable strain) fails; the conclusion survives the wrong numbers: the source shows low α at larger strain than these films have.

## Group D summary

- Verdicts: 6 Supported, 5 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-02, D-08, D-09
- Registry changes made in this phase: none
