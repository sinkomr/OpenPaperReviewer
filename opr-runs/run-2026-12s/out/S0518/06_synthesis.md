# Review of "Observation of g-wave altermagnetic multipole"

| | |
|---|---|
| Paper | arXiv:2609.01969v1 |
| Notices on the paper | none found (arXiv and publisher pages opened 2026-12-22). A later version appeared as doi:10.1038/s41586-026-11344-3 (9 December 2026) under a changed title; it is not what is reviewed here |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports an X-ray reconstruction of the valence electron density in CrSb and a polarized-neutron flipping-ratio refinement. Its central observations hold: a threefold, z-odd anisotropy that alternates between the two Cr sites (C-01, C-05, E-05), and an anisotropic ferroic spin component at 3.5σ (F-04). No Critical problem was found. Four points need narrowing: the electric multipole magnitudes shown are calculated, not measured (E-06); the fitted orbital fillings are not determined by the fit (D-04); a "general probe" of hidden order is not demonstrated (H-05); and the spin-splitting model could not be checked because its derivation is in supplementary material that was not obtained (H-02). The electric multipole is a crystal-field property of the structure, not a new spontaneous order.

**In plain language.** The authors mapped where the outer electrons sit around chromium atoms and saw a lopsided pattern that flips between neighbouring layers, as theory expects. A neutron experiment sees a matching, weaker pattern in the magnetism. Some numbers and some of the broader statements go further than the measurements shown.

## 2. What the paper establishes

- A density anisotropy of the expected symmetry at both Cr sites, matching a DFT calculation in angular pattern (C-01, C-02, C-05, E-05). The alternation itself follows from the space group; the measured content is that the term is clearly nonzero.
- Sub-percent structural refinement and a sound symmetry argument that harmonic motion cannot produce the term (B-01, B-02, B-03).
- The multipole symmetry analysis and interference algebra (D-01, E-01, E-02), and the calculated multipole values (E-03, E-04, H-01).
- Even-l flipping ratios that differ from 1 and are fitted much better with an anisotropic ferroic component (F-01, F-02, F-04). Extinction and displacement parameters were taken from independent unpolarized data.
- Together these give a real-space signature consistent with altermagnetism (H-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Electric multipole magnitudes are calculated, not extracted from the data (E-06)

The abstract speaks of "direct observation and quantification of multipoles". The electric coefficients in Fig. 4g and the reconstructions in Fig. 4h–k come from symmetry-adapted Wannier modelling of DFT bands (pp. 6–7). No electric Q_lm with an uncertainty is obtained from the X-ray density. The magnetic coefficients are measured: C43 = 0.21(6), C20 = −0.05(3), C40 = 0.13(8). Resolution: project or refine the experimental density and report the four coefficients with uncertainties.

#### I-2: Orbital fillings and the ionic reference in the angular fit (D-04)

In Eqs. (7)–(9) the scale factor s multiplies the three fillings, so it is exactly degenerate with them (rank 4 of 5 in a reviewer calculation). Only c1 and the ratios of fillings are determined; the absolute values (0.7, 1.5, 1.1) need an unstated constraint. The ionic comparison "2/3" is c1², so c1 = 0.816, and the fitted 0.84 is close to it. No uncertainties are given. Resolution: state the normalisation, correct the reference value and give the parameter correlations.

#### I-3: "General probe of hidden multipole order" goes beyond the demonstration (H-05)

The demonstration is one 3d metal and a multipole fixed by the crystal structure, with an anisotropy of about ±15 %. No ordering transition, sensitivity limit or f-electron case is shown. Resolution: a temperature series through a multipolar transition, or a stated detection limit; otherwise narrow the statement to crystal-field multipoles in compounds like this one.

#### I-4: The multipole-to-splitting model cannot be checked from what was available (H-02)

Eq. (5) has the required k-dependence, but the Hamiltonian and derivation are in the Supplementary Information, which was not obtained. This is a limit of the review as much as of the v1 posting; it is not evidence that the model is wrong. Methods also gets g-wave splitting from anisotropic hopping without Q43. Resolution: the SI, or a numerical band calculation showing splitting linear in q43.

## 4. Minor and cosmetic points

- D-02: without eg–e′g mixing the density still has l = 4 (Q40) content, not only l = 2.
- G-03: ρ = 2ρ0 − ρ1 and ρs = ρ1 give anisotropies of opposite sign, not the same.
- F-07: easy-plane hexagonal anisotropy is a six-fold clock term, for which the minimal 3D model has a continuous XY transition [C-006], not six-state Potts first order; the cited MnTe imaging [C-007] shows domain states.
- F-05: single-domain state. Flipping ratios fix domain contrast times moment. With C00 = 2.02 read as the moment in µB (an assumption) against 3.2(4) µB at 25 K [C-005], the contrast at 300 K could be 0.6–0.84. F-06: degenerate domains do not by themselves select one.
- G-01: a charge density cannot establish a high-spin state. G-02: SI only.
- C-03: near-nucleus anisotropy does not separate ionic from covalent bonding.
- C-04: experiment and theory are shown at different isovalues, radius and colour scale.
- F-03: agreement of C43 with theory is within 1σ, but the normalisations are not shown to match.
- H-03: no measured multipole is connected quantitatively to the splitting size.
- A-02: a polarized-neutron multipole study of MnF2 appeared four days earlier [C-004].
- B-04, B-05, D-05: supporting material not obtained.
- B-01: R = 0.97 % (Fig. 2d) against R1 = 0.98 % (p. 21). No data or code statement in v1.

## 6. References

[11] supports the multipole mechanism [C-003]. [19] and [21] support the splitting magnitude [C-001, C-002]. [44] supports collinear order and supplies a larger ordered moment [C-005]. [48] supports imaging of MnTe domain states; its abstract reports no first-order transition [C-007]. The CDFS basis papers [25], [26] were not opened [C-009, C-010].

## 7. Methods

X-ray: high resolution and careful refinement; no map noise estimate or reflection statistics in the main text. Fit: not identifiable as parameterised. Calculation versus measurement: stated in the body, blurred in the abstract. Neutrons: well designed, with independent extinction data; goodness of fit, reflection count and domain fraction are missing. Controls: none above TN or on a nonmagnetic analogue. Availability: none stated in v1.

## 8. What would settle the open questions

1. Experimental Q00, Q20, Q40, Q43 with uncertainties from the X-ray data (I-1).
2. Fit normalisation, correlation matrix and residual map (I-2).
3. The Hamiltonian and a numerical splitting against q43 (I-4).
4. Temperature series or isostructural control, with a detection limit (I-3).
5. D9 ordered moment and a joint domain-fraction refinement.

No Critical findings, so no minimal set is marked.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: anisotropy alternating between Cr sublattices | established |
| C-05: direct visualization of a g-wave multipole | established |
| E-05: antiferroic electric hexadecapole order | established |
| E-06: observation and quantification of multipoles | established in part |
| F-04: ferroic magnetic multipoles | established |
| H-02: model linking multipole and spin splitting | not established |
| H-04: real-space fingerprint of altermagnetism | established |
| H-05: general probe of hidden multipole order | established in part |

"Not established" for H-02 reflects missing material (verdict Cannot Evaluate).

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | altermagnetism and multipoles | 1 | Supported | none | Medium |
| A-02 | real-space hallmark unresolved | 2 | Partially Supported | Minor | Medium |
| A-03 | giant splitting reported | 1 | Supported | none | Medium |
| B-01 | refinement R factor | 1 | Supported | none | Medium |
| B-02 | CDFS needs no valence assumption | 1 | Supported | none | Medium |
| B-03 | harmonic motion cannot give Q43 | 1 | Supported | none | High |
| B-04 | anharmonic contribution negligible | 2 | Cannot Evaluate | Minor | High |
| B-05 | second crystal reproduces | 1 | Cannot Evaluate | Minor | High |
| C-01 | anisotropy alternating between sublattices | 2 | Supported | none | Medium |
| C-02 | holes point to Sb | 1 | Supported | none | Medium |
| C-03 | ionic rather than covalent | 2 | Unsupported | Minor | Medium |
| C-04 | calculation reproduces anisotropy | 1 | Partially Supported | Minor | High |
| C-05 | direct visualization of the multipole | 2 | Supported | none | Medium |
| D-01 | interference gives the g-wave term | 1 | Supported | none | High |
| D-02 | otherwise only l = 2 | 1 | Contradicted | Minor | High |
| D-03 | fit reproduces anisotropy | 1 | Supported | none | Medium |
| D-04 | fitted occupancies against ionic values | 2 | Partially Supported | Major | High |
| D-05 | hopping renormalises parameters | 2 | Cannot Evaluate | Minor | High |
| E-01 | four active multipoles | 1 | Supported | none | High |
| E-02 | only Q43 antiferroic | 1 | Supported | none | High |
| E-03 | Q43 comparable to Q40 and Q20 | 1 | Supported | none | Medium |
| E-04 | removing Q43 breaks agreement | 2 | Supported | none | Medium |
| E-05 | antiferroic electric hexadecapole order | 2 | Supported | none | Medium |
| E-06 | quantification of multipoles | 2 | Partially Supported | Major | High |
| F-01 | even-l FR tests ferroic multipoles | 1 | Supported | none | Medium |
| F-02 | FR deviates from 1 | 1 | Supported | none | Medium |
| F-03 | C43 agrees with theory | 2 | Partially Supported | Minor | Medium |
| F-04 | ferroic magnetic multipoles | 2 | Supported | none | Medium |
| F-05 | complete domain imbalance | 2 | Unsupported | Minor | Medium |
| F-06 | Ising model favours one domain | 2 | Unsupported | Minor | Medium |
| F-07 | easy-plane six-state Potts, first order | 2 | Contradicted | Minor | Medium |
| G-01 | high-spin without double occupancy | 2 | Unsupported | Minor | High |
| G-02 | VED and SD nearly equivalent | 2 | Cannot Evaluate | Minor | Medium |
| G-03 | same anisotropy above half filling | 1 | Contradicted | Minor | High |
| H-01 | q43 comparable to hopping | 1 | Supported | none | Medium |
| H-02 | microscopic model linking multipole and splitting | 2 | Cannot Evaluate | Major | Low |
| H-03 | multipole size clarifies splitting | 2 | Unsupported | Minor | Medium |
| H-04 | real-space fingerprint | 2 | Supported | none | Medium |
| H-05 | general probe of hidden multipole order | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Yang et al. (2025) | abstract | confirmed |
| C-002 | Ding et al. (2024) | abstract | confirmed |
| C-003 | Verbeek et al. (2024) | abstract | confirmed |
| C-004 | Kibalin et al. (2026) | abstract | confirmed |
| C-005 | Singh et al. (2025; v3 of 2026 read) | full_text | confirmed |
| C-006 | Lou (2007) | full_text | confirmed |
| C-007 | Amin et al. (2024) | abstract | confirmed |
| C-008 | Koritsanszky (2001) | metadata | unverified |
| C-009 | Kitou et al. (2020) | metadata | unverified |
| C-010 | Kitou et al. (2017) | metadata | unverified |
| C-011 | Roig (2024) | abstract | confirmed |

## Appendix C: Limits of this review

- The Supplementary Information and Zenodo deposit (of the published version) were refused by this session's network policy; no SI was supplied with v1. The publisher's Peer Review File was deliberately not opened.
- No structure factors, density maps or flipping ratios were reanalysed. Figure readings come from rendered images.
- C-008, C-009 and C-010 were confirmed as records only.
- The novelty search was brief and not systematic.
- The reviewer's rank test and model-anisotropy calculation assume the d-orbital conventions of Eqs. (1), (2) and (8), with a hydrogen-like angular basis.
