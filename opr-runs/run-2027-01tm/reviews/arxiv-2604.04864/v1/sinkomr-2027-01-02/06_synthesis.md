# Review of "Effects of Spin Fluctuation and Disorder on Topological States of Quasi 2D Ferromagnet Fe1/5CrTe2"

| | |
|---|---|
| Paper | arXiv:2604.04864v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports magnetisation, resistivity, magnetoresistance and Hall measurements on Fe0.6Cr3Te6 (Fe1/5CrTe2) crystals. The basic measurements largely stand: a ferromagnetic transition near 182 K, well above the published value for Fe1/3CrTe2, negative and nearly linear magnetoresistance, and a clear anomalous Hall effect. The central interpretation does not: the "intrinsic" anomalous Hall conductivity, said to scale with magnetisation, is the remainder after subtracting an assumed term. Its linearity follows largely from that construction, and its value depends on the assumed form (about -20 against +1 to +4 (Ω cm)⁻¹ at 2 K in the two forms tested). The T² magnetisation law, the T^(3/2) resistivity term, the assignment to skew scattering and the topological Hall signal are each weaker than stated.

**In plain language.** The authors made a magnetic crystal and measured how it conducts electricity. The measurements show when it becomes magnetic and that a magnetic field lowers its resistance. The claim that part of the sideways voltage comes from the material's quantum band structure, and follows the magnetisation, is not shown by these data. A second signal taken as a sign of twisted magnetic patterns could come from comparing two differently shaped measurements.

## 2. What the paper establishes

- TC near 182 K, seen in magnetisation and resistivity (B-01), above the published 120 K of Fe1/3CrTe2 (B-02).
- Stronger c-axis than in-plane response, and positive Weiss temperatures (B-06, B-08).
- Negative, nearly linear, unsaturated MR from about 0.5 to 5 T at 20-150 K, compatible with suppression of spin-disorder scattering (C-05, C-06).
- The residual in Fig. 6b shrinks and moves to lower field on warming, as a property of that residual (E-02).
- No earlier report of the composition turned up in one search (A-04).

Sound practice in the paper: both field directions and both cooling protocols are shown; Hall and MR data are antisymmetrised and symmetrised; and the quantities plotted in Fig. 5d are consistent with Figs. 3, 5c and 5f, so the decomposition could be reproduced from the figures. The text itself says that neutron scattering or Lorentz microscopy would be needed to establish spin textures.

## 3. Main problems

### 3.1 Critical

#### I-1: The linear "intrinsic" Hall conductivity is not established (D-06, D-07, D-08)

The paper writes ρAHE = a·M·ρxx + bρxx², takes a from the intercept of ρAHE/(Mρxx) against ρxx (Fig. 5d), and calls the remainder intrinsic. Refitting the plotted points gives a ≈ 3.5×10⁻⁴ g/emu and reproduces Fig. 5f.

- Where Fig. 5d lies on its line, the remainder equals bM identically, so a straight line against MS restates the fit.
- A high R² does not pick out a decomposition: R² of the remainder against MS is 0.95 with a = 0, 0.97 with a = 3×10⁻⁴ and 0.999 with a = 4×10⁻⁴, while its value at 2 K ranges from +26 to -26 (Ω cm)⁻¹. (It is lower, 0.56, near a = 2×10⁻⁴, where the remainder is nearly zero.)
- a is an intercept at ρxx = 0, far outside data spanning 336-381 μΩ cm, and the line misses the 130-170 K points.
- The remainder is opposite in sign to the total conductivity.
- A form with a separate residual-resistivity term (Tian, Ye and Jin 2009) gives an intrinsic part of +2 to +4 (Ω cm)⁻¹ fitted to all ten temperatures, and +1 to +2 fitted up to 90 or 110 K. Over 2-90, 2-110 and 2-170 K it fits ρAHE/M at least as closely as the paper's two-term form.

The authors could reply that Fig. 5d is linear up to 110 K, which tests constant a and b, and that p. 12 already says a single sample cannot separate the terms uniquely. The competing form above fits the same points as well, and the abstract and conclusion state the result without that caveat.

The method follows Zeng et al. (Mn5Ge3), where the line held to 0.8 TC and first-principles calculations agreed; the same work states that the separation cannot be unique for one sample. Neither support is present here. The spin-fluctuation reading and the "well-defined intrinsic Berry-curvature contribution" rest on this quantity. What would resolve it: crystals or films with different residual resistivity, fit-window and scaling-form tests with uncertainties, and a Berry-curvature calculation.

### 3.2 Major

#### I-2: Skew scattering and Fe disorder are assigned, not shown (D-04, D-05)

σxx ≈ 3×10³ (Ω cm)⁻¹ is in the bad-metal regime of the review the paper cites, where skew scattering linear in σxx is not the expected leading term. Both forms tested here leave a large scattering-related part, but neither identifies it as skew scattering, and no measurement varies the Fe disorder.

#### I-3: The T² law does not single out spin fluctuations (B-09, B-10)

Fitting MS = M0 - cTⁿ to the plotted values gives a best n of 0.9 (2-90 K), 1.2 (2-110 K), 2.1 (2-150 K) and 2.7 (2-170 K) from the Fig. 5f values, or 1.3, 1.6, 2.05 and 2.35 from the Fig. 2b inset. T² beats T^(3/2) over 2-150 K but not below 110 K. The form is compatible with spin fluctuations over a range reaching 0.8 TC; it does not identify them.

#### I-4: The resistivity fit does not measure electron-spin coupling (C-02, C-03)

The exponent is below 2 (free fit 1.6-1.65, closer to 5/3 than 3/2). The comparison of the coefficients a and b mixes units, no phonon or free-exponent fit is made, and the cited theory for the model concerns an antiferromagnetic quantum critical point. Magnetic scattering is evident from the MR; its strength is not obtained.

#### I-5: Fe content is not isolated as the cause of the TC change (B-04)

One composition is compared with compounds from other laboratories. Cr stoichiometry, Fe/Cr site mixing and growth temperature also differ or are unknown.

#### I-6: The topological Hall signal can arise from the subtraction (E-04)

In Fig. 6a the magnetisation-based curve saturates at a higher field than ρxy. Evaluating that curve at 1.25 times the field removes almost all of the 0.52 μΩ cm peak at 20 K, leaving about 0.1. The calculated curve also saturates near 0.5 T, later than the paper's own 20 K M(H) (Figs. 2b and 4, knee near 0.3-0.4 T). The region is below saturation, where demagnetising fields affect the slope. The paper does not state that M and ρxy come from the same crystal or were corrected. Kimbell et al. (2022) show that this subtraction is not a reliable identification. Resolve by measuring M on the Hall crystal and correcting both to internal field.

## 4. Minor and cosmetic points

- A-01: space group and Fe site rest on a precursor fit without occupancies.
- A-02: EDX composition without uncertainty.
- A-03: c rises and a falls "with Fe intercalation" is opposite to the comparison with Fe1/3CrTe2.
- B-03: 124 K is the value the cited paper quotes for FeCr2Te4; for FeCr3Te6 it reports about 120 K.
- B-05: the 50 K step is in the ZFC curve only, at 100 Oe against a 1500 Oe coercive field.
- B-07: the effective moments (5.9 and 6.5 μB) differ by 11 % between directions and come from a window only 1.2-1.5 times θ.
- C-01: Fig. 3 gives RRR 1.49, not 1.55.
- C-04: "ρ = eT" cannot describe the 240-300 K line, which has a large offset.
- C-07: AMR is not excluded for the low-field positive MR.
- D-01: the rise of R0 is not necessarily a change of carrier density.
- D-02: RS/R0 is about 190 at 2 K and 37 at 170 K.
- Note to D-03 (sign and trend supported): RS computed in SI from the paper's values is about 2.6 times the plotted value.
- D-09: SH varies by 35 % in the paper's own inset; SI values are 0.009 to 0.006 V⁻¹.
- D-10: Fig. 5e signs contradict Figs. 5c and 5f.
- E-01: 0.611 μΩ cm is 21 % of 2.93, not 25.4 %.
- E-03: the Fe1/3CrTe2 residual is reported only below 25 K.
- Cosmetic: magnetisation panels of Fig. 2 are cited as Fig. 3; references 19 and 42 are identical; reference 66 concerns Mn2PtSn but is cited for CrTe-based systems.

## 6. References

Karullithodi et al. support the TC comparison but not 124 K for FeCr3Te6 or a matching topological-Hall temperature range. Zeng et al. support the method and framework for Mn5Ge3 only. Nagaosa et al. support the mechanism definitions; the quoted SH range was not located in the preprint. Rosch's theory does not cover this regime. Liu et al. (FeCr2Te4) and Sun et al. (CrTe2) support what they are cited for. Lonzarich and Taillefer and Ueda and Moriya could not be read.

## 7. Methods

Crystal growth and c-axis orientation are adequately shown; composition and Fe site are not quantified. Magnetometry shows both directions and protocols but gives no demagnetisation or MS procedure. Transport data are properly symmetrised; fits lack uncertainties and alternatives. The Hall decomposition uses one sample and one form. The topological Hall subtraction lacks sample-matching controls. No data or code statement is given.

## 8. What would settle the open questions

1. (Smallest set for the Critical issue) Vary residual resistivity across samples and separate the AHE with a scaling that treats it explicitly; report fit uncertainties and window tests.
2. (Same set) Compute the Berry-curvature AHC for this compound, with spin disorder.
3. Measure M on the Hall crystal and apply demagnetisation corrections before any topological Hall subtraction.
4. Neutron scattering for the spin fluctuations; Lorentz TEM for textures.
5. Free-exponent fits of M(T) and ρ(T) with denser low-temperature data.
6. Quantified composition and single-crystal refinement; a same-route Fe series.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: TC ≈ 182 K | established |
| B-02: higher than Fe1/3CrTe2 | established |
| B-04: due to Fe concentration | established in part |
| B-09: MS follows T² | established in part |
| B-10: long-wavelength spin fluctuations | established in part |
| C-02: dominant T^(3/2) term | established in part |
| C-03: electron-spin coupling | established in part |
| C-05: linear negative MR | established |
| C-06: compatible with suppressed fluctuations | established |
| D-04: skew scattering dominates | established in part |
| D-05: associated with Fe disorder | established in part |
| D-06: intrinsic AHC linear in MS | not established |
| D-07: spin-fluctuation framework | not established |
| D-08: well-defined intrinsic Berry contribution | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Single crystals, trigonal structure | 1 | Partially Supported | Minor | High |
| A-02 | Composition Fe0.6Cr3Te6 | 1 | Partially Supported | Minor | Medium |
| A-03 | Lattice parameter trend | 2 | Contradicted | Minor | Medium |
| A-04 | Newly investigated compound | 1 | Supported |  | Low |
| B-01 | Curie temperature 182 K | 1 | Supported |  | High |
| B-02 | TC higher than Fe1/3CrTe2 | 2 | Supported |  | High |
| B-03 | FeCr3Te6 value of 124 K | 1 | Contradicted | Minor | High |
| B-04 | TC change attributed to Fe concentration | 2 | Partially Supported | Major | Medium |
| B-05 | Second transition near 50 K | 2 | Unsupported | Minor | High |
| B-06 | Magnetic anisotropy | 1 | Supported |  | Medium |
| B-07 | Effective moments | 2 | Partially Supported | Minor | Medium |
| B-08 | Positive Weiss temperature | 1 | Supported |  | High |
| B-09 | MS follows T², not T^(3/2) | 2 | Partially Supported | Major | High |
| B-10 | T² indicates spin fluctuations | 2 | Partially Supported | Major | Medium |
| C-01 | Residual resistivity ratio | 1 | Contradicted | Minor | High |
| C-02 | T^(3/2) term dominates T² | 2 | Partially Supported | Major | High |
| C-03 | Electron-spin coupling | 2 | Partially Supported | Major | Medium |
| C-04 | Paramagnetic electron-phonon scattering | 1 | Unsupported | Minor | Medium |
| C-05 | Linear negative MR below TC | 1 | Supported |  | High |
| C-06 | MR from suppressed spin fluctuations | 1 | Supported |  | Medium |
| C-07 | Low-field positive MR and domains | 2 | Unsupported | Minor | Medium |
| D-01 | Hole carriers and changing carrier density | 2 | Partially Supported | Minor | Medium |
| D-02 | RS and R0 magnitudes | 1 | Partially Supported | Minor | Medium |
| D-03 | Sign and rise of RS | 1 | Supported |  | High |
| D-04 | Skew scattering dominates | 2 | Partially Supported | Major | Medium |
| D-05 | Fe disorder as the source | 2 | Partially Supported | Major | Medium |
| D-06 | Intrinsic AHC linear in MS | 2 | Unsupported | Critical | Medium |
| D-07 | Spin-fluctuation framework | 2 | Unsupported | Critical | Medium |
| D-08 | Well-defined intrinsic Berry contribution | 2 | Unsupported | Critical | Medium |
| D-09 | SH constant and in the usual range | 2 | Contradicted | Minor | High |
| D-10 | Decomposition plotted in Fig. 5e | 1 | Contradicted | Minor | High |
| E-01 | Size of the topological Hall peak | 1 | Contradicted | Minor | High |
| E-02 | Residual peak evolution up to 150 K | 2 | Supported |  | Medium |
| E-03 | Similar signal in Fe1/3CrTe2 | 1 | Partially Supported | Minor | High |
| E-04 | Finite topological Hall signal and non-coplanar textures | 3 | Unsupported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Karullithodi et al., PRMater 9, 044203 (2025) | full_text | confirmed |
| C-002 | Zeng et al., PRL 96, 037204 (2006) | full_text | confirmed |
| C-003 | Nagaosa et al., RMP 82, 1539 (2010) | full_text | confirmed |
| C-004 | Liu et al., PRB 103, 045106 (2021) | full_text | confirmed |
| C-005 | Rosch, PRL 82, 4280 (1999) | full_text | confirmed |
| C-006 | Sun et al., Nano Res. 13, 3358 (2020) | full_text | confirmed |
| C-007 | Lee et al., PRB 75, 172403 (2007) | full_text | confirmed |
| C-008 | Kuroda et al., Nat. Mater. 16, 1090 (2017) | full_text | confirmed |
| C-009 | Ueda and Moriya, JPSJ 39, 605 (1975) | metadata | unverified |
| C-010 | Lonzarich and Taillefer, J. Phys. C 18, 4339 (1985) | metadata | unverified |
| C-011 | Kimbell et al., Commun. Mater. 3, 19 (2022) | full_text | corrected |
| C-012 | Tian, Ye and Jin, PRL 103, 087206 (2009) | full_text | confirmed |
| C-013 | Nozières and Lewiner, J. Phys. 34, 901 (1973), ref [38] | metadata | unverified |
| C-014 | Liu et al., Scr. Mater. 143, 122 (2018), ref [66] | metadata | unverified |
| C-015 | Freitas et al., J. Phys.: Condens. Matter 27, 176002 (2015), ref [20] | metadata | unverified |
| C-016 | Routh et al., Phys. Lett. A 486, 129101 (2023), ref [51] | metadata | unverified |
| C-017 | Reifenberger, Science 245, 874 (1989), ref [57] | metadata | unverified |
| C-018 | Raquet et al., PRB 66, 024433 (2002), ref [61] | metadata | unverified |
| C-019 | Verma et al., Sci. Adv. 8, eabq2765 (2022), ref [65] | metadata | unverified |
| C-020 | Motzki and Seelecke, Encyclopedia of Smart Materials (2022), ref [54] | none | unverified |

## Appendix C: Limits of this review

- C-013 to C-020 are references of the paper of which only the record (or, for C-020, nothing) was checked; no verdict rests on them. The remark that reference 66 concerns Mn2PtSn rests on its title.
- Values were read from rasterised figures; no raw data are available. Refits carry that reading error.
- Sources read as arXiv preprints, published versions not opened: C-001 to C-008 and C-012. C-011 was read as the publisher's open PDF, in part.
- Not read: Lonzarich and Taillefer, Ueda and Moriya (metadata only), and references [51], [54]-[57], [59]-[63], [65], [66] and others not central to a verdict.
- The CrTe2 lattice parameters were not verified.
- The novelty search was a single query.
- The sample density used for SI conversion assumes the paper's composition and lattice parameters.
