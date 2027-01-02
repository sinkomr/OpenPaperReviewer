# Review of "Magnetism and Electrical Conduction in Lightly-Doped Single-Layer High-Tc Cuprate La2CuO4+δ"

| | |
|---|---|
| Paper | arXiv:2608.18563v1 |
| Notices on the paper | none found on the arXiv listing, 2026-12-26 |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports magnetization and resistivity of La2CuO4+δ crystals at nominal hole doping p ≅ 0, 0.015 and 0.03, the last superconducting at 32.5 K inside an antiferromagnetic (AF) state. The measurements themselves hold: a weak-ferromagnetic moment and spin-flop field only about 15 % smaller at p ≅ 0.03, a sharp rise of the susceptibility below about 280 K, and a large, hysteretic fall of the out-of-plane resistivity over the same region. The interpretations are weaker. The most important reason is that the composition (δ ≈ 0.015) lies at the edge of a range where published work reports oxygen phase separation on cooling, and the paper's exclusion of it rests on a cited low-temperature NQR study that states no detection limit. The 15 % reduction of the in-plane exchange is the fall in TN passed through a model, not a measurement.

**In plain language.** The authors study a copper-oxide material that is both magnetic and superconducting. Their data show that the magnetism stays strong when it becomes superconducting. They have not shown that the two live in exactly the same regions of the crystal throughout, or what causes the unusual changes near 280 K. Some numbers quoted as properties of the material come from assumptions in the calculation.

## 2. What the paper establishes

- A superconducting transition at 32.5 K with strong shielding in the air-annealed crystal, absent in the same piece before that anneal (A-01).
- Nominal doping levels from lattice constant and TN (A-03, A-04), and narrow NQR lines from the cited study (A-05).
- A steep rise of χ below about 280 K in the p ≅ 0.03 crystal, and M–H curvature confined much closer to TN than in the parent (B-01, B-04).
- A spin-flop moment and field that fall only modestly with doping and follow a common temperature dependence (B-07, B-08); the ordered moment is reduced by roughly 12–15 % (C-06).
- In the p ≅ 0.03 crystal, a fall of ρ⊥ by about 4.3 with 4 K hysteresis, a rise of ρ∥, and a fall of the anisotropy from about 580 to 60 (D-05, D-06, D-07).
- A large magnetoresistance jump at p ≅ 0.015 and a jump of only about 2 % at p ≅ 0.03 (D-02, D-03, D-15), and no 2D variable-range-hopping law below 100 K at p ≅ 0.03 (D-11).

The spin-flop analysis of Fig. 4 is clearly described, field values from magnetization and resistivity agree, and resistivity is shown on both heating and cooling.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Phase separation is not excluded where the conclusions need it (A-06, B-03, C-11, C-12, D-17)

The paper treats its p ≅ 0.03 crystals as a single phase (§3.1 p. 7, §4 p. 17). The cited NQR study shows sharp split lines below TN and a relaxation-rate drop at Tc on them [C-001], which is real evidence that AF-ordered material responds to superconductivity. It quotes no upper limit on a second phase. A miscibility gap of 0.01 ≲ δ ≲ 0.06 below about 300 K is reported for ceramics, though with its antiferromagnetic end at δ = 0.01–0.02 [C-002]; staged oxygen-rich regions appearing at 250 K in a δ ≈ 0.015 crystal [C-003], and separation up to 415 K at δ = 0.032 [C-004]. Preparation differs, so this does not show that these crystals separate. It does mean the point needs a test: an oxygen-rich minority of anywhere from none to about 10 % (lever rule) is not excluded by anything quantitative, ref. 25 reports no line-shape study between TN and 300 K, and the transport crystal was not examined by NQR. Robust local moments are established for the ordered material; that the superconducting holes live in that material throughout follows only as far as this is excluded. Resolution: NQR spectral-weight budget, a search for staging reflections, and quench against slow-cool data on the same crystals.

#### I-2: The origin of the anomalies near 280 K is not identified (B-02, D-08)

The χ rise and the resistivity changes are real. Reading the χ rise as accelerating 2D correlations is not tested against phase separation, known to sharpen this peak in lightly oxygenated La2CuO4 [C-005], or a structural change. χ and ρ were measured on different crystals, T* is judged by eye, and the hysteresis in ρ suggests a first-order element. The abstract's hedged suggestion that the accelerated growth explains the high TN largely restates the approach to ordering (D-09, minor). Resolution: neutron measurement of ξ2D(T) and diffraction across T* on one crystal that is also used for χ and ρ.

#### I-3: The in-plane exchange is not measured (C-07)

Eq. (9) assumes the undoped form of ξ2D(T) at every doping, which forces J∥ ∝ TN. The review's recomputation gives 0.119, 0.109 and 0.098 eV, an 18 % reduction equal to that of TN. The discussion says doped holes disturb the correlations and lower TN; at fixed J∥, a hole-induced shortening of ξ2D would account for the whole drop. The paper supports its form with high-temperature neutron data on other lightly doped crystals, which does not measure J∥ on these. Spin-wave work gives J of order 0.14 eV in La2CuO4 [C-009] and a persistent magnon energy scale with Sr doping [C-010], so a large J∥ is very plausible; the percentage is not established. Resolution: two-magnon Raman or neutron measurement on these crystals.

#### I-4: The absolute sub-lattice moments are too large for the checks offered (C-04)

Ms = MWF/θ uses a canting angle computed from literature inputs. The result for p ≅ 0, 0.81 μB, is about twice the neutron value of 0.42(1) μB on a La2CuO4 crystal [C-007] (about 0.5 μB in the paper's own ref. 46 [C-013]), and 74 % of 1.1 μB where the 2D Heisenberg model gives 61 % (0.68 μB, before covalency) [C-006]. The statement of good agreement does not hold (C-05, minor). The ratios between dopings are much less affected. Resolution: quote MWF, treat Ms as conditional on θ, or measure the moment.

#### I-5: Delocalization of holes at p ≅ 0.03 is not shown (D-12, D-13)

The argument uses a failed 2D hopping fit and an absent correlation with Tc for which no data are given. ρ∥ is about 0.042 Ω cm at 300 K with negative slope and reaches about 2 Ω cm at 47 K, or about 25 and over 1000 times h/e² per CuO2 plane. That is ten times the value for La2−xSrxCuO4 at x = 0.03 [C-008]. Either the holes are still strongly scattered or localized, or the measured ρ∥ is not intrinsic. What is shown is that conduction differs from p ≅ 0.015 in its magnetoresistance and temperature law. Resolution: show all crystals, add Hall data, fit alternative laws.

## 4. Minor and cosmetic points

- A-02: the ~100 % shielding implies a demagnetizing factor of about 0.33 that is not stated.
- B-05, B-06: M–H curvature repeats the χ evidence; a sharp spin flop shows uniformity of the ordered part only.
- C-01: three points without errors do not fix the form 1 − 4p.
- C-02: the 12 % field reduction is not in the preprint or published main text of ref. 25.
- C-03: θ is computed; φ(0.03) from the paper's expression is 0.089, not 0.090.
- C-05: 74 % of the full moment is not the 61 % renormalization the paper invokes.
- C-08, C-09, C-10: J⊥, JDM and ξ2D inherit model inputs; constant ξ2D follows by construction.
- C-13, C-15, D-04, D-14, D-16: speculative statements without a test.
- C-14: θ ≅ 0.02° in the introduction against 0.24° in the analysis.
- D-09: the hedged explanation of the high TN is not tested.
- D-01: the p ≅ 0.015 ρ(T) said to confirm earlier behaviour is not shown.
- D-10: the comparison with LSCO ignores a possibly very different mobile-hole density.
- References: 45 and 46 carry each other's volume and page (Vaknin et al. is Phys. Rev. Lett. 58, 2802 (1987); Lavrov et al. is 87, 017007 (2001)); ref. 57 is 1982 in its record; ref. 38's article number is 247003; ref. 1 should read Z. Phys. B.
- Fig. 3 caption places the dash-dotted line in (c); it is in (b).

## 6. References

Ref. 25 supports coexistence on the observed sites in part; it does not quantify the absence of phase separation (preprint and published main text read). Ref. 36 reports a gap with this composition at its low edge. Ref. 46, read as an abstract, gives about 0.5 μB. Ref. 45 supports its use once the citation is corrected. Ref. 38 supports its use (preprint). Ref. 34, the theoretical basis of Eqs. (1)–(7), could not be accessed. Refs 27, 30, 37, 47, 55, 59 and 61 were not opened.

## 7. Methods

Comparing one crystal piece before and after annealing, two-probe determination of Hc and heating/cooling transport are sound. Gaps: no test sensitive to a second oxygen phase; absolute moments and exchange taken from models; no uncertainties, crystal dimensions or data statement; only one crystal shown for transport and none for p ≅ 0.015 ρ(T).

## 8. What would settle the open questions

The smallest set for I-1 and I-2 is items 1 and 2.

1. Diffraction (staging and structure) from 300 to 10 K, with quench and slow cooling, on C1 and C2.
2. χ and ρ on the same crystal, plus an NQR spectral-weight limit and a heat-capacity jump at Tc.
3. Magnon or two-magnon energy at p ≅ 0 and 0.03.
4. Neutron ordered moment and ξ2D(T).
5. All transport crystals, with geometry, Hall data and the p ≅ 0.015 curves.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-06: SC coexists with homogeneous AF order, no phase separation | established in part |
| B-02: 2D correlations develop rapidly from T* | established in part |
| C-06: Cu moments only ~15 % smaller | established |
| C-07: AF couplings only ~15 % smaller | established in part |
| C-11: Cu 3d localization remains very strong | established in part |
| C-12: SC from dilute holes in a robust AF state | established in part |
| D-05: ρ⊥ decreases largely below T* | established |
| D-08: magnetic and transport anomalies share an origin | established in part |
| D-13: holes no longer strongly Anderson-localized | established in part |
| D-17: anomalies are bulk properties of the AF-SC plane | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | SC transition of LCO-C1 | 1 | Supported | none | High |
| A-02 | Nearly 100 % shielding | 2 | Partially Supported | Minor | Medium |
| A-03 | p of LCO-C1 | 1 | Supported | none | Medium |
| A-04 | p of LCO-B1 | 1 | Supported | none | Medium |
| A-05 | Uniform microscopic properties | 2 | Supported | none | Medium |
| A-06 | Coexistence without phase separation | 3 | Partially Supported | Major | Medium |
| B-01 | χ(T) shape at p ≅ 0.03 | 1 | Supported | none | High |
| B-02 | Rapid growth of 2D AF correlations from T* | 2 | Partially Supported | Major | Medium |
| B-03 | The χ rise is not from phase separation | 2 | Unsupported | Major | Medium |
| B-04 | M-H nonlinearity compared | 1 | Supported | none | High |
| B-05 | M-H curvature as corroboration | 2 | Partially Supported | Minor | High |
| B-06 | Sharp spin-flop as homogeneity | 2 | Partially Supported | Minor | High |
| B-07 | Low-T weak-ferromagnetic moment | 1 | Supported | none | Medium |
| B-08 | Common temperature dependence | 1 | Supported | none | High |
| C-01 | MWF follows (1 − 4p) | 2 | Partially Supported | Minor | High |
| C-02 | 12 % smaller internal field | 2 | Cannot Evaluate | Minor | Medium |
| C-03 | Canting angle nearly independent of p | 2 | Partially Supported | Minor | High |
| C-04 | Absolute sub-lattice moments | 2 | Contradicted | Major | Medium |
| C-05 | Agreement with quantum renormalization | 2 | Contradicted | Minor | Medium |
| C-06 | Moments only about 15 % smaller | 2 | Supported | none | Medium |
| C-07 | In-plane coupling only about 15 % smaller | 2 | Partially Supported | Major | High |
| C-08 | Inter-plane coupling | 1 | Partially Supported | Minor | Medium |
| C-09 | DM coupling values | 1 | Partially Supported | Minor | High |
| C-10 | Constant correlation length at TN | 2 | Unsupported | Minor | High |
| C-11 | Cu 3d localization remains very strong | 2 | Partially Supported | Major | Medium |
| C-12 | SC carried by dilute holes in the AF state | 3 | Partially Supported | Major | Medium |
| C-13 | Couplings responsible for pairing | 3 | Unsupported | Minor | High |
| C-14 | θ ≅ 0.02° in the introduction | 1 | Contradicted | Cosmetic | High |
| C-15 | Mechanism might be novel | 3 | Unsupported | Minor | High |
| D-01 | Three features at p ≅ 0.015 | 1 | Cannot Evaluate | Minor | High |
| D-02 | Large magnetoresistance drop at p ≅ 0.015 | 1 | Supported | none | High |
| D-03 | Breadth and hysteresis of the transition | 2 | Supported | none | High |
| D-04 | Interplay with current and domain boundaries | 2 | Unsupported | Minor | High |
| D-05 | Large drop of ρ⊥ below T* | 2 | Supported | none | High |
| D-06 | ρ∥ rises below T* | 1 | Supported | none | High |
| D-07 | Anisotropy falls by about ten | 1 | Supported | none | High |
| D-08 | Magnetic and transport anomalies share an origin | 2 | Partially Supported | Major | Medium |
| D-09 | Accelerated correlations explain the high TN | 2 | Unsupported | Minor | Medium |
| D-10 | Cleaner planes help keep TN high | 2 | Partially Supported | Minor | Medium |
| D-11 | No 2D VRH law below 100 K | 1 | Supported | none | High |
| D-12 | Sample dependence uncorrelated with Tc | 2 | Cannot Evaluate | Major | High |
| D-13 | Holes no longer strongly Anderson-localized | 2 | Partially Supported | Major | High |
| D-14 | Twins as origin of the low-T rise | 2 | Unsupported | Minor | High |
| D-15 | Weaker magnetoresistance at p ≅ 0.03 | 1 | Supported | none | High |
| D-16 | Orbital-occupation proposal | 2 | Unsupported | Minor | High |
| D-17 | Anomalies are bulk properties of the AF-SC plane | 3 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ihara et al., arXiv:2507.20138 / Sci. Rep. 15, 27640 | full_text (preprint and published) | confirmed |
| C-002 | Chou and Johnston, PRB 54, 572 | abstract | confirmed |
| C-003 | Xiong et al., PRL 76, 2997 | abstract | confirmed |
| C-004 | Radaelli et al., PRB 49, 6239 | abstract | confirmed |
| C-005 | Lavrov et al., PRL 87, 017007 | full_text (preprint) | confirmed |
| C-006 | Sandvik, PRB 56, 11678 | full_text (preprint) | confirmed |
| C-007 | Reehuis et al., PRB 73, 144513 | full_text (preprint) | confirmed |
| C-008 | Ando et al., PRL 87, 017001 | full_text (preprint) | confirmed |
| C-009 | Coldea et al., PRL 86, 5377 | full_text (preprint) | confirmed |
| C-010 | Dean et al., Nature Materials 12, 1019 | full_text (preprint) | confirmed |
| C-011 | Ando et al., PRL 90, 247003 | full_text (preprint) | confirmed |
| C-012 | Thio and Aharony, PRL 73, 894 | metadata | unverified |
| C-013 | Vaknin et al., PRL 58, 2802 | abstract | confirmed |
| C-014 | Maekawa and Fukuyama, JPSJ 51, 1380 (1982) | abstract | confirmed |

## Appendix C: Limits of this review

- The supplement of the published version of ref. 25 was not opened (the preprint, with its supplement, and the published main text were read).
- The phase-separation sources C-002 to C-004 were read as abstracts only.
- Other sources were read as arXiv preprints, not the published versions.
- Ref. 34 and most other works the paper cites were not opened. Statements about ref. 34 rest on what the paper says of it.
- No data files are available; values were read from the figures.
- The Phase 0–6 work and these findings have not been checked by a person.
