# Review of "Chemical Programming of Stacking Order and Superconductivity Dimensionality in NbSe2-xTex Polytypic Heterostructures"

| | |
|---|---|
| Paper | arXiv:2611.27220v1 (with its supplementary pages) |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review); the intake question was not asked because the run is automated |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that Te substitution in NbSe2 crystals selects a sequence of stacking polytypes (2H, 4H, 6R, 1T, 1T') and that the polytype sets the "dimensionality" of superconductivity: an enhanced, 2D-like anisotropy and in-plane critical field in 4H, and a more three-dimensional response with lower Tc in 6R. The 4H, 6R and distorted-1T structures are supported at the compositions studied, the three resistive samples superconduct, the 6R specimen shows a bulk specific-heat anomaly, and the low-temperature in-plane field of 4H exceeds the Pauli reference. The dimensionality conclusion is not established: the paper's own lengths give c-axis coherence lengths of about 3-6 nm, several times the 0.65 nm layer spacing, and the measured anisotropies of the main crystals differ by less than a factor of two. Several quantitative statements conflict with the paper's own figures or tables, most importantly the composition trend of Fig. 5g, which plots dimensionless 6R intercepts as fields in tesla.

**In plain language.** The authors changed how atomic layers are stacked by swapping some selenium for tellurium, and measured how the superconductivity responds. The different stackings are largely real where they were checked, and superconductivity changes between samples. The paper does not show that stacking turns the superconductor from three-dimensional into two-dimensional. Some of the trend plots and temperatures need to be corrected first.

## 2. What the paper establishes

- 4H (x = 0.4) and 6R (x = 0.9) structures from refinement and STEM, and a C2/m distorted 1T phase at x = 1.5 (A-02, A-03, A-06).
- Hexagonal H-type Fermi-surface features in 2H, 4H and 6R samples and a rising lattice parameter seen by ARPES (C-02, C-03).
- Inversion symmetry keeps 4H bands doubly degenerate while the 6R model shows a spin splitting near K of roughly 0.15-0.2 eV in DFT (C-05).
- Bulk superconductivity of 6R x = 0.8 from specific heat, with the anomaly at 2.1 K (D-06).
- At matched reduced temperature, the 6R samples have a lower in-plane Bc2 (about 1.3-2 times) and a smaller anisotropy (about 2) than the 4H x = 0.6 crystal, though far less abruptly than Fig. 5g shows (E-10).
- In-plane Bc2 of the 4H crystal exceeds 1.84 Tc (in tesla per kelvin) by 10-20 % at 0.1-0.2 K (E-06).
- A sharp near-plane feature in the angular critical field of 4H appears in two crystals (E-14).
- Imported comparisons on 1T-NbSeTe and TaSe2-xTex match their sources (F-04, F-06).

Methods done well: full R(T, B) curves are shown for the critical-field analysis, a second 4H crystal is measured, and normal-state anisotropy and specific heat are added as independent probes. The paper also states that its series does not isolate stacking from chemical change (p. 24).

## 3. Main problems

### 3.1 Critical

#### I-1: A change of superconducting dimensionality is not shown (E-01, E-08, E-12, F-02)

The headline rests on a Tinkham-shaped angular cusp, anisotropy differences and a linear Bc2(T) near Tc. With the paper's lengths, xi_c = L(B parallel ab)^2 / L(B parallel c) is about 3.1 nm (2H), 5.5 nm (6R) and about 3-4 nm (4H, from Fig. 2e), against a metal-layer spacing of about 0.65 nm (about 1.3 nm between H layers separated by a T layer). A layered superconductor with xi_c several times the layer spacing is anisotropic 3D. The same 2H crystal is called quasi-2D from its cusp and fitted with a 3D GL law in temperature. Linear Bc2(T) within about 20 % of Tc, the 6R evidence for "3D-like", appears in 2H and 4H (x = 0.4) as well. The design-rule and roadmap statements depend on this step.

What would resolve it: BKT analysis of I-V curves, or a 3D-2D crossover in Bc2(T), or xi_c below the layer spacing, for 4H against 6R and 2H measured identically.

### 3.2 Major

#### I-2: The composition trend of Fig. 5g mixes different quantities (E-10, E-11)

The x = 0.7 and 0.8 points (1.5 and 0.65; 1.15 and 0.63) equal the dimensionless B/BP intercepts of Figs. S14d and S15d (1.48 and 0.645; 1.15 and 0.64). The x <= 0.6 points are fields in tesla from 1.8 K angular data. In tesla, the 6R linear zero-temperature values are about 6.5 and 2.8 T (x = 0.7) and 4.9 and 2.7 T (x = 0.8). A lower Bc2 in 6R remains at matched reduced temperature, but it is much smaller than the plotted step of 4-5 times. The rise in anisotropy to 4H survives only as about 2.9 to 3.3 (plotted 3.6 to 5.35, using a fit parameter of 1.1 T where the measured out-of-plane field is 1.8 T).

What would resolve it: replot every composition with one definition, at a stated reduced temperature, in tesla.

#### I-3: The 6R Tc and the Tc trend are not as printed (D-03, D-04)

Methods define Tc at 50 % of the normal resistance, but the headline 2.8 K for 6R sits at the onset; the midpoint is about 2.3 K and specific heat gives 2.1 K. The suppression survives in that narrower form. No R(T) data are shown for x = 1.0, 1.3 and 2.0, where the reported steepest drop lies. The 2H and 4H values (4.5 and 3.3 K) are also near onsets (D-01, D-02; minor, the ordering is unchanged).

What would resolve it: midpoint and onset Tc per specimen with uncertainties, and the missing R(T) curves.

#### I-4: The 4H anisotropy and in-plane boost are smaller and less certain than stated (E-02, E-03)

Measured 1.8 K anisotropies are 3.3 (4H) against 2.9 (2H); no uncertainties are given. At equal reduced temperature the temperature sweeps show no in-plane excess over 2H (B/BP 0.85 for 2H, about 0.78 for 4H at T/Tc near 0.5), yet the angular run at 1.8 K gives 5.9 T where Fig. 2e gives about 3.8-4.4 T. Fig. S12c also disagrees with the out-of-plane point of Fig. 2e. The normal-state anisotropy puts 6R (5.65) above 2H (5.1), the reverse of the superconducting order (E-13, minor). A sharp near-plane feature does exist (E-14).

What would resolve it: temperature and angle sweeps on the same contacts and cooldown, at several criteria, on several crystals.

#### I-5: The curvature and WHH description do not match the data (E-04, E-05, E-07)

Fig. 2e curves downward (slope magnitude 1.65 near Tc, 0.9 at low T), not upward. No 2D GL law is compared with it. Solving Eq. 3 with alpha = 5.2 and lambda_so = 7.1 does not give the plotted curve: alpha = 5.2 implies a slope at Tc near 5.3 BP per unit T/Tc, against about 1.7 measured; alpha near 1.9 with large lambda_so would follow the points (calculation in this review).

What would resolve it: corrected wording and parameters, with the fit code.

#### I-6: The structural discontinuities of Fig. 5 conflict with the refinements (B-02, B-03)

At x = 0.9 Table S2 gives c/6 = 6.541 A (plotted 6.587) and a vdW gap of 3.00 A (plotted 3.48). The plotted 3.476 A equals a STEM profile spacing of an x = 0.7 crystal (Fig. S8). With the refined values neither the c/n jump nor the gap collapse at the 6R-1T boundary remains.

What would resolve it: all Fig. 5 points from one method, tabulated with uncertainties.

#### I-7: Phase sequence and cause are not isolated (A-01, F-01)

No diffraction or STEM is shown for 2H or ideal 1T. Published work on this series reports a 6R range of 0.64-0.89 and distorted 1T above 1.1, without 4H or undistorted 1T [C-001], and 6R at x = 1 [C-002]; the paper does not discuss these differences. EDS gives 3-16 % more Nb than the formula (A-05, minor), and the conclusions do not take it into account. Stacking disorder alone raises anisotropy in 4Ha-NbSe2 [C-005]. The link from stacking sequence to coherence is therefore compatible with the data but not isolated.

What would resolve it: two polytypes at one composition, calibrated composition of the measured crystals, and fault densities.

#### I-8: Orbital character is not analysed (C-01)

One photon energy and polarization, and no projected bands, do not show a change of orbital character. The change in spectral weight is shown.

## 4. Minor and cosmetic points

- A-05: Se/Te is tracked, but EDS shows 3-16 % excess Nb and a "2H" crystal at x of about 0.3.
- D-01, D-02: the 2H and 4H Tc labels are near onsets; midpoints are about 3.35-3.75 K and 2.9-3.1 K.
- D-07: the d-wave curve of Fig. S17d falls to about -7.8 mJ mol^-1 K^-2, below -gamma_n = -6.3 (negative heat capacity); the stated gaps do not reproduce the curves and the s+d weight is not given. D-06 is unaffected.
- E-13: the normal-state anisotropy puts 6R (5.65) above 2H (5.1), and the crystals differ from those used for Bc2.
- A-04: "phase purity" from one SXRD crystal, with faults and two-step transitions.
- B-01: the lattice parameter rise is shown to x = 1.3, not the full range; the x = 0.9 point disagrees with Table S2.
- B-04: DFT energy spread narrows to x near 1 and widens at 1.5-2.0.
- C-04: the 5-9 % ARPES lattice offset is attributed to intensity effects, which cannot change the zone size.
- C-06: the Γ-M split branches are not compared with calculation on one plot.
- D-05: no shielding fractions; 4H signal not saturated at 1.8 K.
- E-09: GL lengths use a different Tc from the normalization (about 5.4 and 8.9 nm instead of 4.85 and 7.69 nm).
- F-03: the contrast with "conventional approaches" is asserted; self-assembled 1T/1H superlattices in this system are published.
- F-05: the BaTa2S5 half of the citation could not be checked.

## 5. Concerns raised at intake

None: standard review.

## 6. References

Refs. 16 and 18 were read in full (published), 15, 17, 22 and 23 as arXiv versions, ref. 46 not at all. Ref. 15 and 22 support their use. Refs. 16 and 17 support the statements cited, while reporting phase ranges that differ from the paper's. Ref. 23 supports the existence of a narrow-angle feature, in a different regime and with a mechanism that excludes spin-orbit scattering. Ref. 18 supports a role for stacking but attributes much to disorder. Yadav et al. (arXiv:2612.21011), later than the paper, report an anisotropy of about 2.6 at x = 0.2 [C-007].

## 7. Methods

The structure refinements, qualitative ARPES, symmetry argument and specific-heat anomaly are sound. Gaps: inconsistent Tc and Bc2 definitions across panels; disagreement between temperature and angle sweeps; WHH parameters that do not reproduce the fit; uncalibrated composition and ARPES momentum; inadmissible heat-capacity model; no uncertainties, crystal counts or data-availability statement.

## 8. What would settle the open questions

The first three form the smallest set that would resolve the Critical findings.

1. A direct test of dimensionality (BKT I-V scaling or 3D-2D crossover, and xi_c per specimen) on 2H, 4H and 6R.
2. Temperature and angle sweeps on the same contacts, several criteria, several crystals.
3. One definition of Tc and Bc2 throughout, with Fig. 5g redrawn.
4. Two polytypes at one composition, with calibrated composition and fault density.
5. Fig. 5a-c values from refinements with uncertainties; diffraction for 2H and 1T.
6. Corrected WHH fit and heat-capacity fit with stated parameters.
7. ARPES momentum calibration and polarization dependence.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: sequential polytypic transition across the full range | established in part |
| C-01: spectral weight and orbital character | established in part |
| D-03: 6R suppressed Tc (~2.8 K) | established in part |
| E-01: phase-dependent superconducting dimensionality | not established |
| E-02: 4H enhanced anisotropy | established in part |
| E-03: anomalous in-plane field boost in 4H | established in part |
| E-12: 6R three-dimensional-like | established in part |
| F-01: stacking connects to coherence and spin-orbit environment | established in part |
| F-02: design principle and roadmap | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Polytype sequence across the series | 2 | Partially Supported | Major | Medium |
| A-02 | 4H structure at x = 0.4 | 2 | Supported | — | Medium |
| A-03 | 6R refinement | 1 | Supported | — | Medium |
| A-04 | Phase purity | 1 | Partially Supported | Minor | Medium |
| A-05 | Composition and stoichiometry | 1 | Partially Supported | Minor | Medium |
| A-06 | 1T' phase | 1 | Supported | — | Medium |
| B-01 | In-plane lattice parameter | 1 | Partially Supported | Minor | High |
| B-02 | Discontinuity of c/n at 6R-1T | 2 | Contradicted | Major | Medium |
| B-03 | vdW gap collapse | 2 | Contradicted | Major | High |
| B-04 | Energy separation in DFT | 1 | Partially Supported | Minor | Medium |
| C-01 | Spectral weight and orbital character | 2 | Partially Supported | Major | Medium |
| C-02 | Fermi-surface topology | 1 | Supported | — | Medium |
| C-03 | ARPES lattice trend | 1 | Supported | — | Medium |
| C-04 | Explanation of the ARPES offset | 2 | Unsupported | Minor | Medium |
| C-05 | SOC splitting in 6R versus 4H | 1 | Supported | — | Medium |
| C-06 | Γ-M branches | 2 | Unsupported | Minor | Low |
| D-01 | Tc of 2H x = 0.2 | 1 | Contradicted | Minor | High |
| D-02 | Tc of 4H x = 0.6 | 1 | Contradicted | Minor | Medium |
| D-03 | 6R Tc suppressed | 2 | Partially Supported | Major | High |
| D-04 | Tc trend and steepest drop | 2 | Partially Supported | Major | Medium |
| D-05 | Diamagnetic shielding | 1 | Partially Supported | Minor | Medium |
| D-06 | Bulk superconductivity from specific heat | 1 | Supported | — | High |
| D-07 | Two-component gap | 2 | Unsupported | Minor | High |
| E-01 | Phase-dependent dimensionality | 3 | Unsupported | Critical | Medium |
| E-02 | 4H enhanced anisotropy | 2 | Partially Supported | Major | Medium |
| E-03 | 4H in-plane field boost | 3 | Partially Supported | Major | Medium |
| E-04 | Upward curvature | 2 | Contradicted | Major | High |
| E-05 | Beyond 2D GL | 2 | Unsupported | Major | High |
| E-06 | Pauli limit exceeded | 2 | Supported | — | High |
| E-07 | WHH parameters | 2 | Contradicted | Major | High |
| E-08 | 2H quasi-2D from the cusp | 2 | Partially Supported | Major | Medium |
| E-09 | 2H GL lengths | 1 | Contradicted | Minor | Medium |
| E-10 | Abrupt reduction of Bc2 in 6R | 2 | Partially Supported | Major | High |
| E-11 | Anisotropy rises to a maximum in 4H | 2 | Partially Supported | Major | Medium |
| E-12 | 6R three-dimensional-like | 2 | Partially Supported | Major | Medium |
| E-13 | Normal-state anisotropy corroboration | 2 | Partially Supported | Minor | Medium |
| E-14 | Reproduction in a second crystal | 2 | Supported | — | Medium |
| F-01 | Stacking, coherence and SOC | 3 | Partially Supported | Major | Medium |
| F-02 | Design principle and roadmap | 3 | Unsupported | Critical | Medium |
| F-03 | Difference from conventional approaches | 2 | Unsupported | Minor | Medium |
| F-04 | 1T-NbSeTe comparison | 1 | Supported | — | High |
| F-05 | Narrow-angle enhancements elsewhere | 1 | Partially Supported | Minor | Medium |
| F-06 | TaSe2-xTex precedent | 1 | Supported | — | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Luo et al. 2024, doi:10.1038/s41467-024-54948-x | full text | confirmed |
| C-002 | Mahatha et al., arXiv:2402.07609v1 | full text (preprint) | confirmed |
| C-003 | Patra et al., arXiv:2304.12619v1 | full text (preprint) | confirmed |
| C-004 | Devarakonda et al., arXiv:1906.02065v2 | full text (preprint) | confirmed |
| C-005 | Martino et al. 2026, doi:10.1038/s41699-025-00659-w | full text | confirmed |
| C-006 | Zhao et al. 2026, doi:10.1038/s41567-026-03185-8 | metadata only | unverified |
| C-007 | Yadav et al., arXiv:2612.21011 | full text (preprint) | confirmed |
| C-008 | Luo et al. 2015, arXiv:1502.05384v1 | full text (preprint) | confirmed |

## Appendix C: Limits of this review

- Numbers read from figures carry reading errors of roughly 2-5 %; no raw data were available.
- WHH and heat-capacity model calculations were done in this review and were not independently checked by a person.
- Ref. 46 could not be read (publisher page without abstract, OpenAlex without open copy, arXiv title search without result). WHH and Tinkham original papers were not opened.
- Refs. 15, 17, 22 and 23 were read as preprints.
- Low-priority references were checked for their records only.
- No human has checked this review.
