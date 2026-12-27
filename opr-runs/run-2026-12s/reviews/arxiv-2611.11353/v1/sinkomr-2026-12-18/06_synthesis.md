# Review of "Crystal and magnetic structures of MnSi in zero magnetic field: Neutron diffraction and symmetry analysis"

| | |
|---|---|
| Paper | arXiv:2611.11353, version v1 (8 Nov 2026) |
| Notices on the paper | none found (arXiv abstract page fetched 2026-12-18; no correction, withdrawal or ancillary files listed) |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review; the intake question was not asked because the run was automated) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high (Phases 0–6). Phase 7: a separate sub-agent started with model alias sonnet; effort: none exposed (not set by this run) |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper combines HRPT and DMC neutron powder diffraction of one arc-melted MnSi sample with magnetic-superspace symmetry analysis. It reports a standard B20 crystal structure, a non-monotonic lattice parameter a(T), satellites that fit a single-amplitude circular helix of constant moment 0.535(3) μB per Mn, and an explicit cubic four-arm 3+4D description with identical powder profiles. Of 50 claims, 36 are Supported, 11 Partially Supported and 3 Cannot Evaluate; none is Unsupported or Contradicted and no finding is Critical. The symmetry construction is the strongest part: closure of the 12 operations, covariance of the eight-parameter modulation, the ideal-helix common field, the extinction algebra at (100)±k and the topological charges were all reproduced numerically in this review. Three issues (four Major claims) narrow headline claims: the absolute moment of 0.535(3) μB carries a statistical error only and is 34–39 % above the 0.4 μB (the paper's own p. 1) and 0.385(1) μB ([11], read) that the paper does not reconcile (I-1); the "support" for the ideal limit from free-intensity fits rests on reduced χ² values that hide a formally significant difference (ΔS of 41–82 for 17 parameters; I-2); and the cubic lattice metric is offered as an argument for the cubic model although the paper itself says that no detection limit is compared with the expected distortion (I-3). I-2 and I-3 are the weakest of the four: the paper states the caveats in its text and the abstract wording ("support", "motivation") is milder than the conclusion's ("very well described", "argument in favour").

**In plain language.** The authors measured how neutrons scatter from a powder of the magnet MnSi and used symmetry theory to work out how the atomic magnetic moments are arranged. They show that the data fit a simple spiral of magnetic moments, and they build a second, more elaborate description with four spirals superposed that gives exactly the same powder pattern, so the experiment cannot tell the two apart. The mathematics holds up when checked independently. The numbers quoted for the size of the moment are given with much tighter error bars than the data justify, and are larger than other measurements give. The claim that a lack of a measurable crystal distortion favours the four-spiral picture is not backed by a comparison with the size of distortion that would be expected.

## 2. What the paper establishes

- The nuclear structure is the standard B20 P2₁3 structure with the stated coordinates (A-01, A-02, A-04), and no splitting or extra width is resolved at the HR resolution (E-01, E-02).
- The first satellites around {100} are not resolved: the sum of the two areas is 1.7σ above zero at the DMC sensitivity, I100/I110 = 0.0064(39), with a 95 % limit of about 0.013 from the paper's own numbers (B-03, B-04).
- The pure mLD1 model is excluded by symmetry (C-01); the single-arm mLD2 group and the cubic four-arm 3+4D construction are internally consistent, and the construction is explicit and reproducible (C-02 to C-05, G-03). Exact extinction of the two {100} groups implies the equal-amplitude fixed-phase circular helix within that eight-parameter family (C-06, C-07), and the single-arm and four-arm models give identical powder profiles with the same rms moment (C-08, D-10, G-02). The topological analysis of the continuous four-arm field is correct for the model (G-01).
- The three HRPT datasets give amplitudes that agree within statistical errors (B-05, D-05); the paper's description of its general-model tests as non-robust is accurate (D-07, D-08), and it states its own limits clearly in many places (A-04, C-07, G-02).
- a(T) is non-monotonic below T_N in Fig. 2, with a maximum near 10 K and a steep fall at 25–29 K (E-05), and the formal precision of the HR lattice parameter is 5.5×10⁻⁶ as quoted (E-04). The satellite areas fall on warming towards T_N in the DMC scans (F-06). The extra scattering near 51.5° is real in DMC and H0 and is excluded from the magnetic analysis (F-01).
- Methods done well: three independent campaigns analysed on native grids; a 54 K reference chosen from the measured a(T); an explicit statement of which uncertainties are conditional; a null test in a clean 2θ window; a detailed supplement; honest reporting of the DMC subtraction problems and of the unresolved extra feature.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The absolute moment, 0.535(3) μB, and the four-arm maximum 0.874(5) μB (D-03, D-04)

The abstract gives 0.535(3) μB per Mn and a four-arm range from zero to 0.874(5) μB, all from m1k = 0.4371(27) μB. The paper says in S6B (p. 14) that the errors are "conditional statistical errors, excluding nuclear-scale, profile-calibration and subtraction uncertainties", and does not name the magnetic form factor (p. 3). The DMC amplitude (0.4729(56) μB) is 5.8σ above the HRPT mean. The paper reports in Sec. I that "the quoted moment of approximately 0.4 µB per Mn" came from magnetization, and the muon-spin-rotation analysis [11], whose full text was opened in this review, gives 0.385(1) μB for a constant-magnitude helix (C-002); the present value is 34–39 % higher and the paper never compares them. A recomputation in this review of the magnetic-to-nuclear area ratios for an ideal helix, with standard scattering lengths, the paper's coordinates and an Mn²⁺-like form factor, reproduces Table S6 to about 10 % at 0.535 μB (a 0.385 μB helix would give about half; an independent rebuild in Phase 7 gave 1.42, 1.10, 1.87 and 8.55 % against Table S6's 1.5–1.6, 1.1–1.4, 1.9–2.1 and 7.5–8.5 %), so the value is not a conversion slip; the unexplained 34–39 % difference and the unquantified systematic uncertainty are what must be added. The relation 0.874 = 2 × 0.4371 and the equality of the rms moments are exact in the model. Resolution: an error budget, a named and tested form factor, and a discussion of the difference from the magnetization and muSR moments.

#### I-2: "Support" for the ideal limit rests on reduced χ² that hide a significant difference (D-01)

For each of H1–H4 the free decomposition lowers the residual sum by 41–82 for 17 added parameters (F test p between 2×10⁻³ and 8×10⁻¹⁰, recomputed from Table S5); the free fits have reduced χ² of 1.03–1.12, so the counting errors are about right. In Fig. 3b the ideal curve lies 12–15 % below the free fit at the three {110} humps, and the weighted average in Fig. 5a has bins at 46.3–46.8° that are 0.05–0.11 below zero where both curves are zero. The paper describes the χ² values as "approach[ing]" each other (D-02, which is correct as written) and, in the abstract, as supporting the ideal limit. The extinction half of the support is sound (B-03, C-06). The narrower statement that stands: the ideal helix reproduces the leading intensity pattern to a few per cent of the residual sum, with formally significant departures that the paper attributes to subtraction limits but demonstrates only for DMC. Resolution: ΔS and group-by-group residuals with errors for H1–H4, and the general mLD2 family fitted on every dataset with its own k.

#### I-3: The cubic metric as "structural motivation" or "argument in favour" of the cubic model (E-03)

Sec. III says that distinguishing the models "requires comparing the theoretically predicted magnetostrictive distortion with a quantitative experimental detection limit"; S3A says that ε_sens ≈ 6.9×10⁻⁵ "is not a confidence bound on rhombohedral strain" and that no symmetry-lowered profile was fitted; Sec. VII notes that equal-population single-arm domains give the same isotropic average. The expected strain is not estimated. The volume anomaly at the transition is about 10⁻⁶ ([28], C-004); that is a volume change, not a rhombohedral strain, so it only indicates that magnetoelastic effects are small, while the whole nonmonotonic excursion of a(T) is 7.5×10⁻⁵. The paper states the limitation in Secs. III, VII and S3A and the abstract's "structural motivation" is acceptable as a hypothesis, but the conclusion's "structural argument in favour of the cubic 3+4D description" is stronger than that: "no distortion is resolved at an unquantified level" is what is shown. Resolution: a predicted strain (magnetoelastic coefficients, elastic constants) against a profile fit with a symmetry-lowered metric on the 1.8 K HR pattern.

## 4. Minor and cosmetic points

- The k values of H1 and H2 differ by 3.2σ (χ² = 10.1 for 2 dof); the formal errors are too small (B-07).
- Table S6 family ratios scatter by 5–20 % across H1–H3 without errors, so "consistent relative intensities" is unquantified (B-06).
- "20 independent satellite groups" counts two groups that are fixed to zero and several that overlap (B-08, Cosmetic).
- The seven-parameter general-fit solution (Table S8) predicts about 3 % of I110 in {100}, six times the measured value, by an approximate estimate in this review that the Phase 7 check could not reproduce (the paper itself says the general fit "predicts nonzero intensities for both {100} groups"), and its test uses a k that is not the dataset's best (D-06).
- Weak negative bins on the {110} flank in the H1–H3 average are not covered by "No ... negative-flank features are resolved" (F-02); the comparison of the 51.5° band with {210}/{211} mixes percentages of different totals (F-04); the minority-phase assignment is a hypothesis without indexing (F-05).
- The HI and HR lattice parameters differ by 3.6×10⁻⁴ (relative) and the paper does not mention it; the formal precision is a statistical figure (E-04, Topic 6).
- No data or code availability statement; datasets are not deposited (Topic 9).
- The priority claim, the description of [7] and the comparison with [27] could not be checked because those sources were not reachable (G-04, G-06, E-06; Cannot Evaluate, Minor).

## 5. Concerns raised at intake

Not applicable: standard review, no concerns were given.

## 6. References

Full text opened and the sections relevant to the claims read: [11] (muSR; the paper's description of the −2° phase shift and the 3×10⁻⁴ effect on neutron intensities is accurate, and its moment 0.385(1) μB is the basis of I-1), [13] (MnGe; supports its use, including the 1.6×10⁻³ spread), [28] (thermal expansion; supports "small discontinuity", and gives the 10⁻⁶ volume scale used in I-3). Records confirmed but full text not reached: [7], [27], [36] (high or medium priority, so the statements about them are marked unverified), [12], [9], [2], [8]. 27 of the 39 reference records were checked, by identifier or, for [7], [22] and [36], by bibliographic search, and match; the rest (software, instruments, web pages, a private communication) have no identifier and were not checked; none carries a notice. [29] is a private communication cited for a step that the paper derives explicitly.

## 7. Methods

Nine topics were assessed (Phase 5). Sound: the symmetry analysis and construction (reproduced), the {100} null test as a measurement, the use of a measured a(T) to choose the reference temperature, and the disclosure of conditional errors. Gaps: the nuclear difference (a and B changes between 2 and 54 K) is not modelled; model comparison by reduced χ² (Topic 2); the absolute-moment error budget and form factor (Topic 3); wavelength calibration and stability for a(T) (Topic 6); k scatter between campaigns (Topic 7); impurity assignment (Topic 8); data availability (Topic 9).

## 8. What would settle the open questions

Most decisive first. The smallest set that resolves the Major findings is items 1–3.

1. A systematic error budget for the moment (scale, form factor, subtraction, occupancy) with the form factor named and compared with the 0.385–0.4 μB values (I-1).
2. ΔS and an F test for the ideal against the free decomposition for H1–H4, and residuals per group showing whether they repeat in sign (I-2).
3. A predicted magnetostrictive rhombohedral strain compared with a symmetry-lowered fit of the 1.8 K HR pattern (I-3).
4. The predicted {100} intensity of the Table S8 solutions and the H2 test repeated with each dataset's own k and nuclear parameters (D-06).
5. A wavelength-stability test and a second scan for a(T) (E-05).
6. Indexing of the 2.83 Å line and a laboratory X-ray pattern of the powder (F-05).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: refined crystal structure (x, B, a) | established |
| B-03: no resolved satellites around {100} | established |
| C-03: explicit cubic four-arm 3+4D construction | established |
| C-06: extinction dictates a transverse circular helix | established (within the eight-parameter mLD2 family; the data bound departures at about 10–15 %) |
| D-01: free-intensity fits support the ideal limit | established in part |
| D-03: constant moment 0.535(3) μB per Mn | established in part |
| D-04: four-arm moments from zero to 0.874(5) μB, same rms | established in part |
| D-10: identical powder profiles, models not distinguishable | established |
| E-02: average structure cubic within resolution | established |
| E-03: cubic metric as structural motivation | established in part |
| E-05: nonmonotonic a(T) below T_N | established |
| G-04: first systematic refinement | not established (cannot be evaluated in this review) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | space group and site occupation | 1 | Supported | none | High |
| A-02 | refined structural parameters | 1 | Supported | none | Medium |
| A-03 | peak widths at the resolution limit | 1 | Supported | none | Medium |
| A-04 | near-stoichiometric sample | 1 | Supported | none | High |
| B-01 | magnetic-to-nuclear area ratios | 1 | Supported | none | High |
| B-02 | three datasets as independent tests | 1 | Supported | none | Medium |
| B-03 | no resolved satellites around {100} | 2 | Supported | none | High |
| B-04 | I100/I110 = 0.0064(39) | 2 | Supported | none | High |
| B-05 | the three HRPT amplitudes agree | 1 | Supported | none | High |
| B-06 | consistent relative intensities across datasets | 1 | Partially Supported | Minor | Medium |
| B-07 | propagation-vector components | 1 | Partially Supported | Minor | Medium |
| B-08 | "20 independent satellite groups" | 1 | Partially Supported | Cosmetic | High |
| C-01 | the pure mLD1 model is excluded | 2 | Supported | none | Medium |
| C-02 | MSSG of the single-arm mLD2 model | 1 | Supported | none | Medium |
| C-03 | the cubic 3+4D construction | 2 | Supported | none | High |
| C-04 | Eq. 3 is the most general first-harmonic modulation | 2 | Supported | none | Medium |
| C-05 | eight parameters in both descriptions | 1 | Supported | none | Medium |
| C-06 | extinction dictates a transverse circular helix | 2 | Supported | none | High |
| C-07 | consistent with exact extinction, small departures not excluded | 1 | Supported | none | High |
| C-08 | coherent four-arm superposition versus the single-arm model | 1 | Supported | none | High |
| D-01 | the free-intensity fits support the ideal limit | 2 | Partially Supported | Major | Medium |
| D-02 | the χ² values approach each other | 1 | Supported | none | High |
| D-03 | constant moment magnitude 0.535(3) μB per Mn | 2 | Partially Supported | Major | Medium |
| D-04 | moments from zero to 0.874(5) μB with the same rms | 2 | Partially Supported | Major | Medium |
| D-05 | average amplitude | 1 | Supported | none | High |
| D-06 | the general fit suggests departures | 2 | Partially Supported | Minor | Medium |
| D-07 | no robust departure | 1 | Supported | none | High |
| D-08 | small phase shifts are not excluded | 1 | Supported | none | High |
| D-09 | muSR analyses proposed a small phase shift | 1 | Supported | none | Medium |
| D-10 | identical powder profiles | 1 | Supported | none | High |
| E-01 | no resolved peak splitting | 1 | Supported | none | Medium |
| E-02 | the average structure remains cubic within experimental resolution | 1 | Supported | none | Medium |
| E-03 | structural motivation for the cubic magnetic model | 2 | Partially Supported | Major | Medium |
| E-04 | formal precision of the mean lattice parameter | 1 | Supported | none | Medium |
| E-05 | nonmonotonic a(T) below T_N | 2 | Supported | none | Medium |
| E-06 | consistent with Matsunaga et al. [27] | 1 | Cannot Evaluate | Minor | Low |
| E-07 | dilatometry resolves a small discontinuity near 29 K | 1 | Supported | none | Medium |
| E-08 | MnGe lattice spread | 1 | Supported | none | High |
| F-01 | an additional positive contribution near 51.5° | 1 | Supported | none | High |
| F-02 | nothing resolved in H1–H3 | 1 | Partially Supported | Minor | Medium |
| F-03 | the 25–30 K changes | 1 | Supported | none | High |
| F-04 | the extra scattering does not follow the MnSi intensity | 2 | Partially Supported | Minor | Medium |
| F-05 | a magnetic minority phase in a few coarse grains | 2 | Partially Supported | Minor | Medium |
| F-06 | the satellite decrease with temperature | 1 | Supported | none | Medium |
| G-01 | zeros and charges of the four-arm field | 1 | Supported | none | High |
| G-02 | the data fix neither the common phase nor coherence | 1 | Supported | none | High |
| G-03 | methodological contribution | 1 | Supported | none | Medium |
| G-04 | first systematic refinement | 2 | Cannot Evaluate | Minor | Low |
| G-05 | candidates for further tests | 1 | Supported | none | Medium |
| G-06 | the SANS map of Ishikawa et al. | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | P. Dalmas de Réotier, A. Maisuradze, A. Yaouanc, B. Roessli, A. Amato, D. Andreica, G. Lapertot, Determination of the... | full_text | confirmed |
| C-002 | P. Dalmas de Réotier et al., Phys. Rev. B 93, 144419 (2016) (moment amplitude) | full_text | confirmed |
| C-003 | P. Dalmas de Réotier et al., Phys. Rev. B 93, 144419 (2016) (crystal coordinates) | full_text | confirmed |
| C-004 | A. E. Petrova and S. M. Stishov, Thermal expansion and magnetovolume studies of the itinerant helical magnet MnSi, Ph... | full_text | confirmed |
| C-005 | V. Pomjakushin, I. Plokhikh, J. S. White, Y. Fujishiro, N. Kanazawa, Y. Tokura, E. Pomjakushina, Topological magnetic... | full_text | confirmed |
| C-006 | Y. Ishikawa, K. Tajima, D. Bloch, M. Roth, Helical spin structure in manganese silicide MnSi, Solid State Communicati... | metadata | unverified |
| C-007 | M. Matsunaga, Y. Ishikawa, T. Nakajima, Magneto-Volume Effect in the Weak Itinerant Ferromagnet MnSi, J. Phys. Soc. J... | metadata | unverified |
| C-008 | M. L. Plumer and M. B. Walker, Magnetoelastic effects in the spin-density wave phase of MnSi, J. Phys. C: Solid State... | metadata | unverified |
| C-009 | P. Dalmas de Réotier et al., On the Robustness of the MnSi Magnetic Structure Determined by Muon Spin Rotation, Quant... | metadata | unverified |
| C-010 | S. V. Grigoriev et al., Magnetic structure of MnSi under an applied field probed by polarized small-angle neutron sca... | metadata | unverified |
| C-011 | W. C. Hamilton, Significance tests on the crystallographic R factor, Acta Crystallographica 18, 502 (1965) | metadata | unverified |
| C-012 | J.-F. Bérar and P. Lelann, E.s.d.'s and estimated probable error obtained in Rietveld refinements with local correlat... | metadata | unverified |
| C-013 | L. B. McCusker, R. B. Von Dreele, D. E. Cox, D. Louër, P. Scardi, Rietveld refinement guidelines, J. Appl. Cryst. 32,... | metadata | unverified |
| C-014 | J. M. Pérez-Mato, J. L. Ribeiro, V. Petříček, M. I. Aroyo, Magnetic superspace groups and symmetry constraints in inc... | metadata | unverified |
| C-015 | H. M. Rietveld, A profile refinement method for nuclear and magnetic structures, J. Appl. Cryst. 2, 65 (1969) | metadata | unverified |
| C-016 | S. M. Stishov, A. E. Petrova, S. Khasanov, G. K. Panova, A. A. Shikov, J. C. Lashley, D. Wu, T. A. Lograsso, Magnetic... | metadata | unverified |
| C-017 | M. Ishida, Y. Endoh, S. Mitsuda, Y. Ishikawa, M. Tanaka, Crystal Chirality and Helicity of the Helical Spin Density W... | metadata | unverified |

## Appendix C: Limits of this review

- Sources not opened: [7] Ishikawa 1976, [27] Matsunaga 1982, [36] Plumer and Walker 1982 (record only; the publisher hosts were not reachable), [12], [9], [2], [8], and the five benchmark sources of the ad hoc checklist items (record only). Statements that rest on them (G-04, G-06, E-06, part of C-01, E-03, E-07, D-09 and the ad hoc standards) are unverified. Citation verification is therefore partial.
- No raw or subtracted patterns were available: all checks were made from the printed figures, tables and equations. Values read off figures were read from crops at 200–300 dpi with the uncertainties stated in the claim blocks (about ±0.00002 Å for Fig. 2, ±0.02–0.03 in nuclear-scale units for Figs. 3 and 5).
- The independent calculations in this review (symmetry closure, covariance, null space, topological charges, F tests, the {100} intensity of the general solution, magnetic-to-nuclear ratios) use the paper's published values. The {100} estimate omits the magnetic form factor and the instrumental resolution, and the magnetic-to-nuclear estimate uses a form factor of Mn²⁺ type that the paper does not give; both are approximate (about 10 %) and are stated as such.
- The FullProf conventions (amplitude definition, scale convention, error scaling) could not be checked.
- Phase 7 reproduced the F tests, the weighted means, the moment relations, the magnetic-to-nuclear ratios and the Fig. 3b, 5a and 2 readings. It did not redo the symmetry closure, covariance, null-space and topological-charge calculations, and it could not reproduce the {100} intensity of the Table S8 solution (Eq. S12 as extracted from the PDF text did not satisfy its own null space under the verifier's reading), so those results rest on the review alone.
- The literature search for earlier wide-angle refinements was limited to three arXiv queries and the paper's own references; the older neutron literature on MnSi was not searched.
- The supplementary material is part of the PDF and was complete for every item the main text cites. FullProf input files and the scripts of Sec. S7 were not available.
