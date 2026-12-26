# Review of "Unconventional superconductivity in ScIr2 chiral crystal with a kagome lattice"

| | |
|---|---|
| Paper | arXiv:2607.16689v1 |
| Notices on the paper | none found on arXiv; publisher page not accessible |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports µSR, x-ray, transport and DFT work on ScIr2 and a Si-substituted sample, and claims nodal (s+d) unconventional superconductivity driven by flat bands, plus a noncentrosymmetric, chiral, topological low-temperature phase. The measurements show bulk superconductivity, flat low-temperature superfluid density, a distortion from cubic symmetry below about 190 K in ScIr2 and no time-reversal breaking at the stated sensitivity. They do not establish gap nodes: the µSR data do not prefer s+d, and a refit of the paper's own specific-heat points finds a nodeless two-gap (s+s) model fits as well or better. The flat-band explanation conflicts with the paper's own bands for the doped compound, and the loss of inversion symmetry is not tested against the obvious centrosymmetric alternative (R-3m). The single most important reason is that nothing measured requires a node.

**In plain language.** The authors argue that this metal superconducts in an unusual way. Their magnetic measurements look like those of an ordinary, fully gapped superconductor, and the heat-capacity analysis that favours the unusual picture can be matched just as well without it. The crystal does distort on cooling, but whether it becomes "left- or right-handed" has not been shown.

## 2. What the paper establishes

- A-03: ScIr2 is not cubic at 80 K; a rhombohedral model refines far better (RF 2.2% vs 10.5%).
- B-01, B-02, B-04: Tc of about 1.6 and 3.3 K, bulk superconductivity, Hc2 of 0.65 and 4.8 T.
- C-01, C-03, C-04, C-12: good-quality field-cooled µSR data; a single clean d-wave gap is excluded; two-gap forms describe the data (without being required).
- D-02, D-03, D-08: calculated flat band at EF in cubic ScIr2, moving up by about 0.3 eV with Si.
- Method done well: raw µSR spectra and Fourier transforms are shown, zero-field runs use field compensation, and all six gap models are tabulated, which made this re-analysis possible.

## 3. Main problems

### 3.1 Critical

#### I-1: Nodes and unconventional pairing are not shown (C-06, C-07, C-08)

Table 1 µSR: ScIr2 s+s χ² 4.4 against s+d 5.4; doped s+d, s+p and s within 0.1. λ⁻²(T) is flat below T/Tc≈0.35 (Fig. 3e,f). The case for a node is the specific heat, where Table 1 gives s+s χ²>20 against s+d about 3. Table 1's own two-gap Cp values are suspect: s+p is >20 although the p model it contains gives 6.9 (ScIr2) and 16.0 (doped). I could not reproduce the ranking: fitting the Fig. 4 markers, s+s with a small gap gives a residual sum of squares of 0.0488 vs 0.0549 (ScIr2) and 0.0090 vs 0.0131 (doped) for T/Tc<0.9. With the small gap forced to at least 0.6 kBTc, s+s still wins for ScIr2 and ties for the doped sample. Weighting by relative error keeps s+s ahead. With the rounded transition included, all two-gap models agree to about 2%. The ScIr2 points also break entropy balance by about 6%. The doped sample's almost flat ρ(T) points to disorder-dominated scattering, which would weaken a d-wave component [C-006]. My fits use markers read from the figure, without the measured error bars, so they show that the ranking is not robust, not that s+s is correct.

The best reply is that such a small gap should show in the flat λ⁻²(T). Held at its Cp values it does fit λ⁻² worse, but these are different samples, and the Cp-fitted s+d parameters fail on λ⁻² just as badly. In joint fits with shared parameters, s+s stays ahead only if the small gap may fall below 0.6 kBTc (it then becomes nearly gapless); otherwise s+d is slightly ahead. Neither way is a node required.

![Refit of the Fig. 4 data](figures/refit_cp.png)

*What to look at: at low T/Tc the dashed s+s curve lies as close to the data as the solid s+d curve, or closer. Data points re-plotted from Fig. 4 of Xia et al., arXiv:2607.16689v1; fits and residuals are this review's.*

Would resolve: Cp and µSR on the same pellets to below 0.1 Tc, two TF fields, or κ/T in the zero-temperature limit.

#### I-2: Flat bands do not account for pairing across the family (E-01)

The paper's calculation moves the flat band about 0.3 eV above EF in the doped compound (Fig. 6e), which has the higher Tc and the same claimed pairing (p. 7 repeats an earlier work that says it moves closer). The verdict's confidence is Medium, since it turns on 0.3 eV not being "near". The pairing it is meant to explain is not established (I-1). Would resolve: a doping-resolved calculation or ARPES showing the band at EF, plus an established nodal gap.

#### I-3: Noncentrosymmetric and chiral phase not established (A-04, A-06)

Only Fd-3m and R32 are compared (Fig. 1c,d). R-3m, the centrosymmetric rhombohedral group containing R32 as a subgroup, is not reported; a fit improvement over cubic cannot choose between them. The supplement, not available here, may hold further tests, which is why confidence is Medium. Would resolve: R-3m refinement, Flack parameter, or second-harmonic generation.

### 3.2 Major

#### I-4: Penetration depths use a relation outside its range (C-02)
At 30 mT with µ0Hc2=0.65 T the field-independent σ-λ relation is not valid [C-002]. λ0 would be about 351 rather than 425 nm (634 rather than 680 nm doped), and the ScIr2 λ⁻²(T) shape shifts by about 25% at T/Tc=0.7, and by more nearer Tc, which changes the ScIr2 gaps and d weight in Table 1. The earlier work of this kind cited by the paper applies the correction [C-003].

#### I-5: The two techniques are not measuring the same thing (C-09, C-11)
Cp comes from another group's annealed samples with pristine Tc 2.4 K against 1.5-1.8 K here [C-001], although the caption says the preparation was the same. The text says gaps and weights are shared between the fits; Table 1 shows different values (d weight 20% vs 37-40%).

#### I-6: Time-reversal result over-applied (C-14)
ZF-µSR disfavours chiral states. It does not exclude non-chiral p or mixed s+p states [C-004], which the paper itself invokes later.

#### I-7: Spin-orbit and topology arguments (D-04, D-09, D-10, E-04)
The quoted 260 meV "antisymmetric" splitting is also present (275 meV) in the centrosymmetric cubic phase, and antisymmetric SOC must vanish at L itself. The Weyl charges rest on the untested space group. Fig. 7b covers only ±0.4 1/Å, short of the surface zone boundary (about 0.7-0.8 1/Å), so arcs spanning the zone are not shown. The mixed-parity outlook rests on these.

#### I-8: Density of states and correlations (D-06, D-07)
DOS is 2.65 (rhombohedral ScIr2, Tc 1.6 K) and 2.66 (doped, Tc 3.3 K), so it does not explain the dome. Strong flat-band correlations are asserted without a calculation or measurement of them.

## 4. Minor and cosmetic points

- A-01, A-05, A-07, A-08, E-05, E-03, B-03: depend on the missing supplement or unnormalised data.
- A-02: the 190 K anomaly is weak.
- B-05: orbital dominance not shown for the doped sample (Hc2/HP=0.79). B-06: Hc1 is model-derived.
- C-05: the doped s+s χ² (3.1) exceeds what nesting with s (2.5) allows. C-10: Ref. 51 is tentative. C-13: a bound, not an exclusion.
- D-01: Sc-3d and Si-3p are mislabelled. D-05: band count does not show distinct gaps. E-02: the family is not newly discovered.
- Text swaps Fig. 1c and 1d (p. 3); doped Tc given as 3.2 and 3.3 K; ScIr2 ZF normal state given as 4 K and 2 K; Fig. 1a plots one sample at x=0.18 and 0.25.

## 6. References

[51] supports the data but not sample equivalence or s+d. [54] does not support the field-independent conversion here. [58], [20] support their use. [83], [62] support the general statements but not their application before inversion breaking is shown. Others were not deep-read.

## 7. Methods

Sound: the µSR measurement and ZF bound; rejection of the cubic model at 80 K. Gaps: sample equivalence, inversion test, field-dependent µSR conversion, Cp fitting and subtraction, unstated doping model, data on request only (05_methods.md).

## 8. What would settle the open questions

1. Smallest set for the Critical findings: (a) same-pellet Cp below 0.1 Tc with data and fit code, plus TF-µSR at a second field or κ/T; (b) R-3m versus R32 refinement with Flack parameter; (c) a doping-resolved band calculation with the disorder model stated.
2. Refit µSR with the field-dependent relation.
3. Full-zone surface-state map with computed charges.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: Cubic-to-rhombohedral transition | established |
| A-04: Low-temperature phase lacks inversion (R32) | not established |
| A-06: Chiral chain and topological chiral crystal | not established |
| C-06: Solid evidence for unconventional s+d pairing | not established |
| C-07: At least one gap is nodal | not established |
| C-12: Two-gap description in both compounds | established |
| E-01: Flat bands explain unconventional SC | contradicted (Medium confidence) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Cubic C15 phase at room temperature | 1 | Cannot Evaluate | Minor | Medium |
| A-02 | Resistivity anomaly near 190 K | 1 | Partially Supported | Minor | Medium |
| A-03 | Cubic-to-rhombohedral transition | 2 | Supported | none | Medium |
| A-04 | Low-temperature phase lacks inversion (R32) | 2 | Unsupported | Critical | Medium |
| A-05 | Kagome net persists | 1 | Cannot Evaluate | Minor | Medium |
| A-06 | Chiral chain and topological chiral crystal | 3 | Unsupported | Critical | Medium |
| A-07 | Si doping suppresses the transition | 2 | Cannot Evaluate | Minor | Medium |
| A-08 | Actual Si content 0.18 | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | Transition temperatures | 1 | Supported | none | High |
| B-02 | Bulk superconductivity | 1 | Supported | none | High |
| B-03 | Shielding fractions | 1 | Cannot Evaluate | Minor | High |
| B-04 | Upper critical fields | 1 | Supported | none | Medium |
| B-05 | Orbital pair breaking dominates | 1 | Partially Supported | Minor | High |
| B-06 | Lower critical fields | 1 | Partially Supported | Minor | Medium |
| C-01 | Single Gaussian component | 1 | Supported | none | Medium |
| C-02 | Penetration depths | 2 | Partially Supported | Major | High |
| C-03 | Single d-wave excluded | 2 | Supported | none | High |
| C-04 | Two-gap fits of λ⁻² | 1 | Supported | none | High |
| C-05 | One-gap versus two-gap statistics | 1 | Partially Supported | Minor | Medium |
| C-06 | Solid evidence for unconventional s+d pairing | 3 | Unsupported | Critical | High |
| C-07 | At least one gap is nodal | 3 | Unsupported | Critical | High |
| C-08 | s+d fits Ce/T much better than other models | 2 | Contradicted | Critical | High |
| C-09 | Same parameters in µSR and Cp fits | 1 | Contradicted | Major | High |
| C-10 | Field dependence of γ supports s+d | 2 | Partially Supported | Minor | Medium |
| C-11 | Borrowed Cp samples are equivalent | 2 | Contradicted | Major | High |
| C-12 | Two-gap description in both compounds | 2 | Supported | none | Medium |
| C-13 | No time-reversal symmetry breaking | 2 | Partially Supported | Minor | High |
| C-14 | TRS excludes p and s+p | 2 | Partially Supported | Major | High |
| D-01 | Orbital character | 1 | Partially Supported | Cosmetic | High |
| D-02 | Flat band at EF in the cubic parent | 2 | Supported | none | Medium |
| D-03 | Si raises the flat band by 300 meV | 2 | Supported | none | Low |
| D-04 | Antisymmetric SOC of 260 meV | 2 | Contradicted | Major | High |
| D-05 | Multiple bands corroborate multigap SC | 2 | Partially Supported | Minor | Medium |
| D-06 | Reduced DOS explains lower Tc | 2 | Contradicted | Major | High |
| D-07 | Strong correlations on flat bands | 3 | Unsupported | Major | Medium |
| D-08 | X-point Dirac crossing approaches EF | 2 | Supported | none | Low |
| D-09 | Weyl points from the Dirac point | 2 | Unsupported | Major | Medium |
| D-10 | Arcs span the whole surface zone | 2 | Unsupported | Major | High |
| E-01 | Flat bands explain unconventional SC | 3 | Contradicted | Critical | Medium |
| E-02 | Newly discovered family | 1 | Contradicted | Minor | High |
| E-03 | Uemura-type placement | 2 | Cannot Evaluate | Minor | Medium |
| E-04 | Candidate for mixed-parity pairing | 2 | Unsupported | Major | High |
| E-05 | Rhombohedral first dome | 2 | Cannot Evaluate | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Z. Zhu, Y. Wu, S. Fan, Y. Fan, Y. Li, Y. Ye, X. Zhu, H. Zhang, H.-H. Wen, Communications Materials 5, 85 (2024) | full_text | confirmed |
| C-002 | E. H. Brandt, Properties of the ideal Ginzburg-Landau vortex lattice, Phys. Rev. B 68, 054506 (2003) | full_text | confirmed |
| C-003 | T. Shang et al., Unconventional superconductivity in topological Kramers nodal-line CuIr2Te4 and related compounds, Phys. Rev. B 106, 144505 (2022) | full_text | confirmed |
| C-004 | M. Smidman, M. B. Salamon, H. Q. Yuan, D. F. Agterberg, Superconductivity and spin-orbit coupling in non-centrosymmetric materials: a review, Rep. Prog. Phys. 80, 036501 (2017) | full_text | confirmed |
| C-005 | Z.-M. Yu et al., Encyclopedia of emergent particles in three-dimensional crystals, Sci. Bull. 67, 375 (2022) | full_text | confirmed |
| C-006 | A. V. Balatsky, I. Vekhter, J.-X. Zhu, Impurity-induced states in conventional and unconventional superconductors, Rev. Mod. Phys. 78, 373 (2006) | full_text | confirmed |
| C-007 | Z. Guguchia et al., Tunable unconventional kagome superconductivity in charge ordered RbV3Sb5 and KV3Sb5, Nat. Commun. 14, 153 (2023) | full_text | confirmed |

## Appendix C: Limits of this review

- Supporting Information (Figs. S1-S9, Tables S1-S2) not available: publisher page answered 403 and arXiv has no ancillary files. The published version (Adv. Mater. 38, e74399) was not opened.
- All outside sources were read as arXiv versions.
- Data were read from vector marker positions in Figs. 3 and 4; no error bars or raw data; fits are unweighted and the paper's χ² normalisation was not reproduced.
- The field correction assumes a GL Hc2(T) and ignores polycrystalline anisotropy.
- Crystallographic points about R32 and R-3m, Kramers degeneracy at L and the planar triplet state are textbook knowledge not checked against a source in this run.
