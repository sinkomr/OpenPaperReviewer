# Review of "Type-II superconductivity in the Dirac semimetal PdTe2"

| | |
|---|---|
| Paper | arXiv:2604.11047v1 |
| Notices on the paper | none found on arXiv or in Crossref for the listed journal version (Phys. Rev. B 109, 134507, 2024; not opened) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. It reviews arXiv v1; the published version was not compared.

## 1. Summary

The paper reports µSR, susceptibility and resistivity on mosaic PdTe2 crystals and says they are type-II superconductors, unlike clean type-I crystals, with a full s-wave gap, probably because of disorder. These headline conclusions stand, read with the literature: the transverse-field µSR line shape and field dependence show a mixed state, and earlier work supports both the full gap and disorder-induced type-II behaviour. The paper's own quantitative support is weaker than written. Its mean-free-path comparison misreads the cited source, whose model gives a type-I sample at 267 nm. The stated gap ratio does not follow from the stated gap and Tc, and the cited tunnelling data do not agree with it. Several derived numbers (ξ, κ, ns, the Uemura ratio and its comparison range) are wrong. None of this overturns a headline conclusion.

**In plain language.** A superconductor can let a magnetic field in either in large patches (type-I) or as thin threads (type-II). The measurements show threads in these crystals, although very clean crystals of the same compound show patches. Messy crystals are a believable reason, mainly because of other work. Several numbers and comparisons in the text do not add up and should be corrected.

## 2. What the paper establishes

- The material has the CdI2 structure with no detected second phase (A-01), in multi-grain pieces (A-02) with a much lower RRR than the best crystals (A-03).
- ac susceptibility at 0.12 GPa shows two steps, near 1.8 and 1.6 K (B-01), and resistance begins to drop near 1.8 K (A-06).
- Transverse-field µSR shows a diamagnetic shift and broadening (C-02), with no zero-field peak of the kind a type-I intermediate state gives (C-03). A large part of the sample is in a mixed state: type-II behaviour (C-01). λ ≈ 130 nm and Hc2 ≈ 21–22 mT survive a numerical re-solution of the vortex-lattice model (C-06).
- λ(T) is well described by an isotropic s-wave curve (D-02). With independent tunnelling and irradiation work [C-004, C-015] the gap is full (D-01), and a conventional pairing reading is reasonable, though not settled (D-06).
- Disorder is a sound explanation of the type-II behaviour (E-02, E-03), chiefly through ref. 18 [C-002].

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

None.

## 4. Minor and cosmetic points

The three that most need correction:

- E-01 (Contradicted): 341 nm is not "the lower bound" for type-I in ref. 15; it is that paper's estimate of a bulk crystal's mean free path, with κ ≈ 0.34. Type-II regions there need l ≤ 200 nm, and its expression gives κ ≈ 0.47 at 267 nm [C-003]. The threshold of ref. 18 (ρ0 > 1.4 µΩcm) is met only marginally by ρ0 ≈ 1.5 µΩcm [C-002], and low RRR alone does not decide: ref. 18 lists type-I crystals with RRR 30 and 40.
- D-04 (Contradicted): Δ0 = 0.18(3) meV with Tc = 1.6 K gives Δ0/kBTc = 1.31, and with the fitted curve's Tc of 1.5 K gives 1.39, not 1.6; 1.6 would need Tc = 1.31 K.
- D-05 (Contradicted): Ref. 14 reports Δ = 326 µeV at Tc ≈ 1.78 K, so Δ/kBTc ≈ 2.1 [C-004]. Its text prints "2Δ/kBTc ∼ 2", which does not follow from these numbers.

![Fitted gap curve and field dependence](figures/fig3ab.png)

*Left: the curve reaches zero near 1.5 K. Right: the field fit passes below the end points and above the middle ones. From Fig. 3(a, b) of Gupta et al., arXiv:2604.11047v1; cropped.*

Others:

- A-04 (Unsupported): No measurement detects the stoichiometry variation invoked.
- A-05 (Partially Supported): Domains are seen, but 100 µm boundaries cannot set a 267 nm mean free path.
- B-02 (Partially Supported): Only a resistive double structure at low pressure matches; the cited ac data show bulk Tc with a lower surface Tc.
- B-03 (Unsupported): The TF fields used suppress bulk superconductivity before 1.6–1.8 K, so the null cannot discriminate.
- B-04 (Partially Supported): µSR does not fix 1.6 K: the gap-fit curve ends at 1.5 K and the Uemura point sits at 1.2 K.
- C-04 (Partially Supported): No change is visible, but no fit values or upper bound are given.
- C-05 (Contradicted): Hc2 = 22 mT gives ξ = 122 nm and κ = 1.06, not 115 nm and 1.13.
- C-06 (Partially Supported): Values are reproduced to a few percent, but the fit misses the points systematically and the errors understate that.
- C-07 (Unsupported): The curve misses the data, and a Ginzburg-Landau formula carries no information on gap symmetry.
- C-08 (Partially Supported): Near 1.0–1.1 K the two-parameter fit rests on one or two points clearly above zero.
- D-03 (Contradicted): The plotted curve matches tanh(Δ/2kBT), not the printed tanh(Δ/kBT).
- E-04 (Contradicted): 34.9 mT is ref. 7's surface critical field; the bulk thermodynamic field is 13.6 mT.
- E-05 (Unsupported): No band evidence is given; the Dirac point lies about 0.6 eV below the Fermi level.
- F-01 (Contradicted): The stated inputs give 2.6×10²⁷ m⁻³, and the relation is printed inverted.
- F-02 (Contradicted): The value is 7–16 times those quoted for MoTe2 and WS2, even at 2×10²⁷.
- F-03 (Contradicted): With Tc = 1.6 K and λ⁻² = 62 µm⁻² the ratio is 0.026; 0.0195 uses Tc ≈ 1.2 K.
- F-04 (Contradicted): 0.0195 (or 0.026) is above the stated upper limit of 0.015.
- F-05 (Partially Supported): Type-II bulk behaviour is shown; surface superconductivity and any topological link are not probed.
- Cosmetic: "Pm–31" in Fig. 1a; axis unit µm⁻¹ in Fig. 3a; a repeated tick label in Fig. 3d; a non-existent "upper inset" of Fig. 3a; H2 for Hc2; "Tian et al." for ref. 15 (Le et al.); sums over four indices for three components (methods topics 4 and 8).

## 5. Concerns raised at intake

Standard review; none.

## 6. References

Supporting their use: refs. 11, 18, 20, 25, 34 (value; abstract only), 35 (numbers). Supporting in part: ref. 7 (the 34.9 mT value is its surface field), ref. 21 (a resistive double structure only), ref. 26 (formula stated for κ ≥ 5; not a gap-symmetry test). Not supporting: ref. 14 for the gap agreement, ref. 15 for the 341 nm bound. Refs. 8 and 13 were checked for the statements on vortex cores and surface coexistence and agree with them [C-013, C-014]. Ref. 12 was not resolved or opened [C-016]. Not cited by the paper: an electron-irradiation study of PdTe2 that finds a full gap [C-015].

## 7. Methods

Sound: phase identification, true-zero-field design, standard TF multi-Gaussian analysis, a dirty-limit gap model that suits l much shorter than ξ0. Gaps: no composition, sample identifiers or volume fractions; ac susceptibility and its 0.12 GPa pressure not described; resistivity geometry and the Drude inputs unstated; no fit statistics; Eq. 6 used below its stated κ range (a few percent effect by this review's calculation); no data availability statement.

## 8. What would settle the open questions

1. State Tc and all gap-fit parameters, and compare openly with the tunnelling value (D-04, D-05).
2. State kF, ρ0, ξ0 and λL, and compare the mean free path with a correctly described threshold (E-01).
3. A disorder series including a type-I piece, with composition, ρ0 and TF-µSR.
4. Higher-precision λ⁻²(T) to lower temperature, with nodal alternatives fitted.
5. Specific heat from 1.4 to 2 K to assign the 1.8 and 1.6 K steps.
6. Component asymmetries and volume fraction; ZF rates with errors.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Two transitions in ac susceptibility | established |
| C-01: Type-II with a flux-line lattice | established |
| D-01: Fully gapped state | established, with support from independent work |
| D-02: s-wave fit | established |
| E-02: Disorder as the likely cause | established, chiefly through ref. 18 |
| E-03: Easy tuning from type-I to type-II | established, chiefly through ref. 18 |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Structure and phase purity | 1 | Supported | none | High |
| A-02 | Mosaic grain size | 1 | Supported | none | High |
| A-03 | Shorter mean free path than high-RRR crystals | 1 | Supported | none | Medium |
| A-04 | Off-stoichiometry and hidden defects | 2 | Unsupported | Minor | High |
| A-05 | 100 µm domains as the disorder | 2 | Partially Supported | Minor | High |
| A-06 | Resistive onset | 1 | Supported | none | High |
| B-01 | Two transitions in ac susceptibility | 1 | Supported | none | High |
| B-02 | Agreement with earlier two-step reports | 1 | Partially Supported | Minor | Medium |
| B-03 | Upper transition assigned to surface superconductivity | 2 | Unsupported | Minor | High |
| B-04 | Bulk Tc of 1.6 K | 1 | Partially Supported | Minor | Medium |
| C-01 | Type-II with a flux-line lattice | 2 | Supported | none | Medium |
| C-02 | Diamagnetic shift and broadening | 1 | Supported | none | High |
| C-03 | Type-I intermediate-state signature | 1 | Supported | none | High |
| C-04 | Time-reversal symmetry preserved | 1 | Partially Supported | Minor | High |
| C-05 | ξ and κ | 1 | Contradicted | Minor | High |
| C-06 | Hc2 and λ at 0.27 K | 2 | Partially Supported | Minor | High |
| C-07 | σsc(H) as a single-gap, ideal-lattice signature | 2 | Unsupported | Minor | High |
| C-08 | Hc2(T) | 1 | Partially Supported | Minor | Medium |
| D-01 | Fully gapped state | 2 | Supported | none | Medium |
| D-02 | s-wave fit | 1 | Supported | none | High |
| D-03 | The dirty-limit expression used | 1 | Contradicted | Minor | High |
| D-04 | Gap ratio | 2 | Contradicted | Minor | High |
| D-05 | Agreement with tunnelling | 1 | Contradicted | Minor | Medium |
| D-06 | Conventional pairing | 1 | Supported | none | Medium |
| E-01 | Mean free path against the type-I bound | 2 | Contradicted | Minor | High |
| E-02 | Disorder as the cause | 2 | Supported | none | Medium |
| E-03 | Easy tuning from type-I to type-II | 2 | Supported | none | Medium |
| E-04 | Critical field quoted in the introduction | 1 | Contradicted | Minor | High |
| E-05 | Flat bands near the Fermi level | 2 | Unsupported | Minor | Medium |
| F-01 | Superfluid density | 1 | Contradicted | Minor | High |
| F-02 | Comparison of ns with other materials | 1 | Contradicted | Minor | High |
| F-03 | Uemura ratio value | 1 | Contradicted | Minor | High |
| F-04 | Ratio inside the BCS range | 1 | Contradicted | Minor | High |
| F-05 | Model system | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | E. H. Brandt, Properties of the ideal Ginzburg-Landau vortex lattice, Phys. Rev. B 68, 054506 (2003) | full_text | confirmed |
| C-002 | M. V. Salis, J. P. Lorenz, Y. K. Huang and A. de Visser, Disorder-induced transition from type-I to type-II superconductivity in the Dirac semimetal PdTe2, Phys. Rev. B 105, 054508 (2022) | full_text | confirmed |
| C-003 | T. Le et al., Single full gap with mixed type-I and type-II superconductivity on surface of the type-II Dirac semimetal PdTe2 by point-contact spectroscopy, Phys. Rev. B 99, 180504 (2019) | full_text | confirmed |
| C-004 | S. Das et al., Conventional superconductivity in the type-II Dirac semimetal PdTe2, Phys. Rev. B 97, 014523 (2018) | full_text | confirmed |
| C-005 | H. Leng, C. Paulsen, Y. K. Huang and A. de Visser, Type-I superconductivity in the Dirac semimetal PdTe2, Phys. Rev. B 96, 220506 (2017) | full_text | confirmed |
| C-006 | H. Leng et al., Superconductivity under pressure in the Dirac semimetal PdTe2, J. Phys.: Condens. Matter 32, 025603 (2020) | full_text | confirmed |
| C-007 | H. Leng, J.-C. Orain, A. Amato, Y. K. Huang and A. de Visser, Type-I superconductivity in the Dirac semimetal PdTe2, Phys. Rev. B 100, 224501 (2019) | full_text | confirmed |
| C-008 | D. Singh et al., Coexistence of type-I and type-II superconductivity in topological superconductor PdTe2, arXiv:1910.13773 (2019) | full_text | confirmed |
| C-009 | Amit et al., Type-II Dirac semimetal candidates ATe2 (A = Pt, Pd): a de Haas-van Alphen study, Phys. Rev. Materials 2, 114202 (2018) | full_text | confirmed |
| C-010 | D. Das et al., Unconventional pressure dependence of the superfluid density in the nodeless topological superconductor α-PdBi2, Phys. Rev. Lett. 127, 217002 (2021) | full_text | confirmed |
| C-011 | G. Anemone et al., Electron-phonon coupling in superconducting 1T-PdTe2, npj 2D Mater. Appl. 5, 25 (2021) | abstract | confirmed |
| C-012 | P. J. Hirschfeld and N. Goldenfeld, Effect of strong scattering on the low-temperature penetration depth of a d-wave superconductor, Phys. Rev. B 48, 4219 (1993) | abstract | confirmed |
| C-013 | O. J. Clark et al., Fermiology and superconductivity of topological surface states in PdTe2, Phys. Rev. Lett. 120, 156401 (2018) | full_text | confirmed |
| C-014 | A. Sirohi et al., Mixed type I and type II superconductivity due to intrinsic electronic inhomogeneities in the type II Dirac semimetal PdTe2, J. Phys.: Condens. Matter 31, 085701 (2019) | full_text | confirmed |
| C-015 | E. I. Timmons et al., Electron irradiation effects on superconductivity in PdTe2, Phys. Rev. Research 2, 023140 (2020) | full_text | confirmed |
| C-016 | M. Salis et al., J. Phys.: Condens. Matter 30, 505602 (2018) (ref. 12) | none | unverified |

## Appendix C: Limits of this review

- Outside sources were read as arXiv preprints, not the published versions, including those behind the main findings (refs. 14, 15, 18).
- Ref. 34 and Hirschfeld and Goldenfeld were read as abstracts only. Ref. 12 was not opened.
- The argument that a nodal gap would not survive this much scattering (D-01) is textbook theory recalled here, not a source checked in this run.
- The published version of the paper (Phys. Rev. B) was not opened; it may differ from v1.
- Values read from figures carry the reading uncertainty; the χ² comparisons use read points and error bars.
- No raw data are available. No supplementary material is referred to.
