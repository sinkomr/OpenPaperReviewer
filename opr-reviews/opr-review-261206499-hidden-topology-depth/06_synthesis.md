# Review of "Hidden topology and depth-dependent helicity of magnetic bubbles in ferrimagnetic DyCo3 thin films"

| | |
|---|---|
| Paper | arXiv:2612.06499, v1 (submitted 3 Dec 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper simulates a 50 nm perpendicular film with DyCo3's net magnetization. It reports four main results. At D = 0 there are two bubble states with the same mz profile: a type 1 bubble with layer topological charge Q ≈ 1 throughout, and a type 2 bubble with Bloch-line-like defects and Q ≈ 0 in the interior. The type 1 wall twists in helicity by about 3π/4 through the thickness because of stray fields. Interfacial DMI pushes the wall towards Néel. Simulated ±30° differential XMCD and LTEM, unlike normal-incidence X-ray microscopy, tell the two states apart. The D = 0 physics is well supported and agrees with established hybrid-wall theory: the mz degeneracy, the Q values, the cylindrical core and the dipolar twist. 38 of 52 claims are Supported.

What does not hold as written is the reach of the conclusions. The imaging discriminator is shown for one orientation, at D = 0, at a bubble size and resolution unlike the experiment. The headline parameters do not reproduce the measured DyCo3 bubble (radius 64.5 nm against 35–42 nm, wall 6–10 nm against 50 nm). The type 2 state's surface Q ≈ 1 implies Bloch points whose mesh dependence is untested. No claim is Critical.

**In plain language.** The authors used computer simulations to show that two kinds of tiny magnetic bubbles in a thin film can look identical from above while being twisted differently inside, with different "knot" numbers. They show that viewing the film at an angle, or with an electron microscope, should reveal the difference. The physics of the simulations is sound. But the simulated bubbles are larger and differently shaped than those actually measured in the DyCo3 material named in the title, and the proposed imaging test has been tried only in one idealised case.

## 2. What the paper establishes

- **Two D = 0 bubble states with the same mz profile but different in-plane winding** (B-01, B-02, B-06, B-07, B-08, B-10). Figs. 1–3 show this consistently across three independent views: in-plane angle maps, layer Q and line scans. The energy ordering (type 1 below type 2) is recomputed correctly from Table II (B-04, B-05).
- **The type 1 bubble is an almost cylindrical tube** (R varies by under 1 nm about 64 nm; C-01, C-02) **whose helicity twists from near-Néel at one surface, through Bloch at the centre, to the opposite Néel at the other** (C-05, C-06). At D = 0 the twist can only be magnetostatic in origin, and it matches the established theory of Lemesh and Beach and of Legrand et al. (C-07; C-004, C-005). The single-cell model, which has no z structure, gives γ ≈ π/2 at D = 0, a useful null.
- **DMI shifts γ(z) towards π, enlarges the bubble and narrows the wall in the depth-resolved model, while the twist persists** (D-01, D-02, D-03), and **DMI is not required for the type 1 state** (D-07).
- **The single-cell sweep reproduces the expected regimes** (in-plane, maze, isolated skyrmions) and trends of R, w and γ with Keff and D (E-02 to E-06, E-08). The Bloch-to-Néel interpretation of the ML classes is backed by the independently fitted γ (E-04). The paper is appropriately cautious that the class boundaries are not phase boundaries.
- **Size alone cannot fix DMI** (F-05), **normal-incidence projected contrast cannot separate the two states** (F-06, G-01), and **LTEM distinguishes them under the simulated conditions** (G-04).
- The citations to the experimental DyCo3 papers for the field, the observed radius and the Néel walls are accurate (A-02, F-01, F-02, F-03).
- The paper states its main simplifications openly: single effective magnetization, no nucleation modelling, a single-cell sweep, one seed.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**(a) The tilted differential XMCD "separates them clearly" only in one idealised case** (G-03; H-01). The evidence is one pair of images (Fig. 8c,d): D = 0, R ≈ 64 nm, 50 nm blur, no noise, and one orientation of the type 2 Bloch lines relative to the tilt axis, with the wall moment along y (Fig. 3e). Rotated by 90°, the type 2 differential image would not be four-lobed. The experiments on this film report Néel walls [C-002], which would reshape the type 1 pattern. The measured radius (35–42 nm) is close to the 65 nm resolution of [26] [C-001]. The type 2 lobes are also weaker than the type 1 lobes. What would resolve it: differential images over a range of type 2 orientations, at a Néel-like D, at R ≈ 40 nm with 65 nm blur and noise.

**(b) The results are presented as those of DyCo3 films, but the headline parameter set does not reproduce DyCo3 bubbles** (H-02; F-04; A-01). Ku is unsourced and gives Keff ≈ 57 kJ/m³, more than twice the 25 kJ/m³ estimated for this film in [26] [C-001]. The headline states are at D = 0, while [26] and [27] infer finite DMI [C-001, C-002]. The headline bubble has R ≈ 64.5 nm and w ≈ 6–10 nm, against measured R = 35–42 nm and w = 50 ± 5 nm [C-001]. The comparison with experiment uses only R, and only from the single-cell map. At the headline parameters that map gives R ≈ 40–45 nm, against 64.5 nm from the depth-resolved model (Fig. 7a against Fig. 4d), a shift of roughly a third that the paper does not discuss. What would resolve it: a source for Ku; depth-resolved runs at parameters that reproduce the measured R, w and Néel character, with R and w defined as in [26].

**(c) Metastability of the type 2 state is shown only on the 5 nm z mesh** (B-03; A-05). In Fig. 2 the type 2 layer Q jumps from about 0 to about 1 between the first and second layers at each surface. In a continuous magnetization field this requires point singularities (Bloch points) [C-009]. The paper does not mention them. Bloch points are not resolved by a finite mesh and can be held by it, and no convergence criterion, perturbation test or mesh refinement is reported. What would resolve it: re-relaxing the type 2 state with finer z cells and after a random perturbation, and locating the Bloch points.

## 4. Minor and cosmetic points

- **C-03 (Contradicted, Minor).** The text says w "varies only slightly with depth". Fig. 4(e) shows about 6 to 10.2 nm, a factor of about 1.7. Legrand et al. call variations of this size significant [C-005].
- **D-06 (Contradicted, Minor).** The wall narrowing with D is said to agree with [20, 52]. Both sources, read in full, report w increasing with D [C-003] or independent of D for stray-field skyrmions [C-006]. The radius agreement (D-05) holds.
- **C-04.** The stated mechanism for w(z) (surface charges modifying the effective anisotropy) is asserted. Established theory ties w(z) to the wall's own Bloch/Néel character [C-004, C-005].
- **C-08.** Fit quality is shown for the central layer only, with no residuals or uncertainties.
- **D-04.** The DMI sweep is said to run to 1 mJ/m² in 20 steps, but results are shown only to about 0.6 mJ/m². What happens beyond is not stated. "20 equally spaced steps" from 0 to 1 is ambiguous (20 or 21 values).
- **E-01.** BIC "selects five clusters" from a range of two to five. The optimum sits at the edge of the range.
- **E-07.** γ(D) at Keff ≈ 24 kJ/m³ is continuous but kinks sharply at saturation (D ≈ 0.55 mJ/m²), so "smoothly" overstates it.
- **A-01.** Ms = 4.2×10^5 A/m is cited to [26], whose preprint gives only 2.5–3.5 µB per DyCo3 [C-001]. Ref. [27] used 600 kA/m at 26 K [C-002].
- **A-05.** No z-convergence test.
- "Central layer" is z = 27.5 nm in Fig. 1 but z = 22.5 nm in Fig. 4. Ten 5 nm layers have no single central layer.
- Fig. 6(a) shows isolated-skyrmion classes down to Keff ≈ −35 kJ/m³, but Sec. III E and Fig. 7 analyse only "the positive-Keff isolated-skyrmion region".
- The X-ray simulation is not element-specific [C-007]. For a ferrimagnet imaged at the Co L3 edge this assumes rigid sublattices, which is not discussed.
- At D = 0, normal-incidence LTEM works because the walls are Bloch-like in the interior. For Néel walls, as reported in [27], it would give no contrast, which bears on the "complementary fingerprint" (G-04).
- Data and code are promised "together with the final publication" and are not available now.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

- [26] Chen et al. (C-001, preprint full text): supports the field, the observed radius and the descriptive sentence. It supports the Ms value only in part (no A/m value in the version read). Its unquoted wall width (50 nm) and Keff estimate (25 kJ/m³) bear on F-04 and H-02. The published version could not be opened.
- [27] Luo et al. (C-002, full text): supports the Néel-wall statement. Its simulation parameters (Ms = 600 kA/m, Ku = 130 kJ/m³, D = 1.5 mJ/m²) differ from this paper's.
- [52] Wang et al. (C-003, full text): supports the R trend and contradicts the stated w agreement.
- [32] Lemesh and Beach (C-004, arXiv full text): supports the D = 0 twist and its magnetostatic cause.
- [20] Büttner et al. (C-006, full text): does not support the stated w agreement (Δ independent of D for stray-field skyrmions). It does support dipolar stabilisation without DMI.
- Also read: Legrand et al. [31] (C-005), mag2exp [43] (C-007), MuMax3 [47] (C-008), Birch et al. (C-009, not cited by the paper).
- Records of 52 references with DOIs match. Errata exist on background references [11] and [35]. Refs. [37], [54], [58] were cited in this review from their records only (C-010 to C-012, unverified). No verdict rests on them.

## 7. Methods

- Model and parameters (Topic 1): clearly stated, but A and Ku are unsourced, and Keff and D differ from the experimental estimates for the film.
- Discretisation (Topic 2): sound in-plane. Through the thickness, no convergence test, although the surface layers and Bloch points are where it matters.
- Minimisation (Topic 3): no convergence criterion or stability test. One seed for the sweep (disclosed).
- Fitting (Topic 4): sound design (γ well determined). Reporting is limited to one layer, with no uncertainties.
- ML classification (Topic 5): appropriately modest in purpose and cross-checked against the fitted γ. BIC range at its edge.
- Imaging (Topic 6): parameters fully stated. As a basis for an experimental route, one idealised case.
- Cross-model consistency (Topic 7): the single-cell and depth-resolved radii differ by about a third at the same parameters. The experimental wall width is not compared.
- Availability (Topic 8): data and code not yet available. The open-source toolchain makes the work reproducible in principle.

## 8. What would settle the open questions

There are no Critical findings, so there is no minimal set for them. Most decisive first:

1. Differential ±30° XMCD (and LTEM) images for the type 2 state at several in-plane orientations, and for both states at a Néel-like D, at R ≈ 40 nm with 65 nm blur and noise (G-03, G-04, H-01).
2. Depth-resolved simulations at parameters that reproduce the measured R, w and Néel character of DyCo3 at 90 K, with Ku sourced, comparing R and w as defined in [26] (H-02, F-04).
3. Type 2 re-relaxation with finer z cells (≤ 2.5 nm) and after a random perturbation, with the convergence criterion stated and Bloch points located (B-03, A-05).
4. A cross-check of R, w and γ from the single-cell and ten-layer models at common parameter points (F-04, E-08).
5. Reporting the DMI sweep above 0.6 mJ/m², surface-layer fits with uncertainties, the BIC curve beyond five components, and corrected wording for C-03 and D-06.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: the two states have very similar mz profiles | established |
| B-02: type 2 wall has Bloch-line-like defects | established |
| B-03: two distinct metastable states at D = 0 | established in part |
| B-06: type 1 Q ≈ 1 in every layer | established |
| B-07: type 2 Q ≈ 0 in the interior | established |
| B-08: Q suppression from the segmented wall | established |
| C-02: almost cylindrical core | established |
| C-05: helicity changes by about 3π/4 at D = 0 | established |
| C-07: twist driven by the depth-dependent demagnetising field | established |
| D-01: DMI biases the wall towards Néel | established |
| D-03: DMI enlarges R and narrows w | established |
| E-08: reduced sweep maps the Keff–DMI competition | established |
| G-01: normal-incidence X-ray cannot distinguish the states | established |
| G-03: ±30° differential contrast separates them clearly | established in part |
| G-04: LTEM gives a clear distinction under the simulated conditions | established |
| H-01: an experimentally testable route to hidden topology in ferrimagnetic films | established in part |
| H-02: results describe bubbles in ferrimagnetic DyCo3 films | established in part |
| H-03: similar projected mz can conceal different structures | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Ms = 4.2×10^5 A/m represents DyCo3 at 90 K [26] | 1 | Partially Supported | Minor | Low |
| A-02 | µ0Hz = −0.110 T from [26] | 1 | Supported | none | High |
| A-03 | Ku = 168 kJ/m³ gives Keff ≈ 57 kJ/m³ | 1 | Supported | none | High |
| A-04 | ℓex ≈ 7.3 nm; 1 nm in-plane cells | 1 | Supported | none | High |
| A-05 | ten layers resolve the depth variation | 2 | Partially Supported | Minor | Medium |
| B-01 | similar mz profiles | 1 | Supported | none | High |
| B-02 | type 2 Bloch-line-like interruptions | 2 | Supported | none | Medium |
| B-03 | two distinct locally stable configurations | 2 | Partially Supported | Major | Medium |
| B-04 | excess energies 2.54×10⁻¹⁹ and 3.74×10⁻¹⁸ J | 1 | Supported | none | Medium |
| B-05 | type 1 energetically favoured | 1 | Supported | none | Medium |
| B-06 | type 1 Q ≈ 1 throughout | 1 | Supported | none | High |
| B-07 | type 2 Q ≈ 0 in interior | 1 | Supported | none | High |
| B-08 | Q suppression from segmented wall | 2 | Supported | none | Medium |
| B-09 | type 2 Q → 1 in outermost layers | 1 | Supported | none | High |
| B-10 | my sign change (type 1) vs same sign (type 2) | 1 | Supported | none | High |
| C-01 | R 64–65 nm, < 1 nm variation | 1 | Supported | none | High |
| C-02 | almost cylindrical tube | 1 | Supported | none | High |
| C-03 | w varies only slightly with depth | 1 | Contradicted | Minor | Medium |
| C-04 | w modulation from surface charges via Keff | 2 | Partially Supported | Minor | Medium |
| C-05 | γ changes by ≈ 3π/4 at D = 0 | 2 | Supported | none | Medium |
| C-06 | Bloch-like interior, radial towards surfaces | 1 | Supported | none | High |
| C-07 | twist driven by demagnetising field | 2 | Supported | none | High |
| C-08 | ansatz adequate; supports γ extraction | 2 | Partially Supported | Minor | Medium |
| D-01 | γ(z) shifts towards π with D | 1 | Supported | none | High |
| D-02 | depth variation persists with D | 1 | Supported | none | High |
| D-03 | ⟨R⟩ 64.5 → >71 nm, ⟨w⟩ 7.8 → 7.2 nm | 1 | Supported | none | High |
| D-04 | D swept 0–1 mJ/m² in 20 steps | 1 | Partially Supported | Minor | High |
| D-05 | R expansion agrees with [20, 52] | 1 | Supported | none | Medium |
| D-06 | w narrowing agrees with [20, 52] | 1 | Contradicted | Minor | Medium |
| D-07 | DMI not required for type 1 | 1 | Supported | none | High |
| E-01 | BIC selects five clusters (2–5 tested) | 1 | Partially Supported | Minor | High |
| E-02 | Class 1 in-plane vortex at strongly negative Keff | 1 | Supported | none | High |
| E-03 | Class 2 maze at weakly negative Keff | 1 | Supported | none | High |
| E-04 | Classes 3→5 track Bloch→Néel | 1 | Supported | none | Medium |
| E-05 | R 35 to >90 nm; trends with D, Keff | 1 | Supported | none | High |
| E-06 | w 5.5–9 nm; widest at small D, Keff | 1 | Supported | none | High |
| E-07 | γ evolves smoothly, no abrupt change | 1 | Partially Supported | Minor | Medium |
| E-08 | reduced sweep maps Keff–DMI competition | 1 | Supported | none | Medium |
| F-01 | ~40 nm textures at 90 K in 50 nm film [26] | 1 | Supported | none | High |
| F-02 | Néel walls in projection at 26 K [27] | 1 | Supported | none | High |
| F-03 | experimental radius 35–42 nm ± 5 nm | 1 | Supported | none | High |
| F-04 | radius map constrains (D, Keff) compatible with experiment | 2 | Partially Supported | Major | Medium |
| F-05 | size is not a unique DMI signature | 1 | Supported | none | High |
| F-06 | normal incidence cannot resolve the ambiguity | 1 | Supported | none | High |
| G-01 | normal-incidence X-ray indistinguishable | 1 | Supported | none | High |
| G-02 | two-lobed vs four-lobed differential contrast | 1 | Supported | none | High |
| G-03 | differential tilt contrast separates clearly | 2 | Partially Supported | Major | Medium |
| G-04 | LTEM clear distinction (present conditions) | 2 | Supported | none | Medium |
| G-05 | MFM subtler, tip-dependent | 1 | Supported | none | High |
| H-01 | experimentally testable route to hidden topology | 2 | Partially Supported | Major | Medium |
| H-02 | results describe bubbles in DyCo3 films | 2 | Partially Supported | Major | Medium |
| H-03 | similar mz can conceal different structures | 1 | Supported | none | High |

Totals: 38 Supported, 12 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Chen et al., Nanoscale 12, 18137 (2020) [26] (read as arXiv:2008.00725v1) | full_text | confirmed |
| C-002 | Luo et al., Commun. Phys. 6, 218 (2023) [27] | full_text | confirmed |
| C-003 | Wang, Yuan, Wang, Commun. Phys. 1, 31 (2018) [52] | full_text | confirmed |
| C-004 | Lemesh and Beach, PRB 98, 104402 (2018) [32] (arXiv:1809.01247v1) | full_text | confirmed |
| C-005 | Legrand et al., Sci. Adv. 4, eaat0415 (2018) [31] (arXiv:1712.05978v2) | full_text | confirmed |
| C-006 | Büttner, Lemesh, Beach, Sci. Rep. 8, 4464 (2018) [20] | full_text | confirmed |
| C-007 | Holt et al., npj Comput. Mater. 11, 201 (2025) [43] | full_text | confirmed |
| C-008 | Vansteenkiste et al., AIP Adv. 4, 107133 (2014) [47] (arXiv:1406.7635v3) | full_text | confirmed |
| C-009 | Birch et al., Bloch point-mediated skyrmion annihilation in three dimensions, arXiv:2012.14813 | full_text | confirmed |
| C-010 | Heigl et al., Nat. Commun. 12, 2611 (2021) [37] | metadata | unverified |
| C-011 | Stein et al., Sci. Rep. 3, 1737 (2013) [54] | metadata | unverified |
| C-012 | Komineas, Melcher, Venakides, NJP 25, 023013 (2023) [58] | metadata | unverified |

## Appendix C: Limits of this review

- No supplementary material exists, and data and code are not yet available, so no simulated field, fit or image could be checked independently. Values from figures were read from rendered page images (e.g. w(z), the single-cell R at Keff ≈ 57 kJ/m³), not from data.
- The published version of [26] (pubs.rsc.org) could not be opened; the arXiv preprint was read instead. The published text may give an Ms value that the preprint does not (A-01).
- [32], [31] and [47] were read in their arXiv versions.
- The APS page of a Bloch-point mesh-pinning study could not be opened, so the mesh-pinning point in B-03 rests on reasoning, not a checked source.
- Refs. [37], [54], [58] were not opened (record only, C-010 to C-012); no verdict rests on them. The paper's textbooks ([34], [40], [41], [44]) and the OOMMF guide [46] were not checked.
- The whole review was run by one agent, without sub-agents (none were available in this session), and with no human check.
