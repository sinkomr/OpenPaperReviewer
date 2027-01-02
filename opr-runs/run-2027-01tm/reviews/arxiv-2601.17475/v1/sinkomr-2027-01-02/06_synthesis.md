# Review of "Complex spin dynamics induced metamagnetic phase transitions in Dirac semimetal EuAuBi"

| | |
|---|---|
| Paper | arXiv:2601.17475v1 |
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

The paper reports magnetization, ac susceptibility, specific heat, transport, powder neutron diffraction and DFT on EuAuBi, and concludes that an in-plane field induces a non-trivial (topological) spin texture. The field-induced first-order transitions for B⊥c are well shown and agree with earlier work on the same compound. The topological reading is not established: nothing measured separates it from a spin-flop-type rearrangement, no topological Hall effect is seen, and the relaxation time offered as support is not determined by the data (lowering the assumed Tg by 1.4 % moves it by more than four orders of magnitude). The neutron data support k = (1/3,0,0) order, but the drawn "antiferromagnetic" structure has all moments pointing the same way, and no reflections are visible at 4 K. The statement that no superconducting transition was seen needs narrowing: at 1.8 K the paper's own resistivity drops sharply at zero field, past the bottom of the plot.

**In plain language.** The material clearly changes its magnetic state when a magnetic field is applied along its layers. The paper suggests the new state is an exotic, knot-like arrangement of tiny magnets. The measurements shown cannot tell that apart from a much more ordinary rearrangement. The drawing of the magnetic structure needs to be checked, and a sudden fall in resistance that looks like the superconductivity reported earlier is cut off in one plot.

## 2. What the paper establishes

- Crystals of EuAuBi with the reported hexagonal structure (A-01, A-03), metallic resistivity (B-05), Curie-Weiss behaviour with µeff ≈ 7.7 µB and antiferromagnetic θ (B-02), and a high-temperature Cp at the Dulong-Petit value (B-03).
- Long-range magnetic order below 4 K seen as new neutron reflections (C-01) that index on k = (1/3,0,0) (C-02), and a weak easy-plane anisotropy (D-01).
- A field-induced, hysteretic, first-order transition region for B⊥c and not for B∥c, seen consistently in M(B), M(T) and Cp (D-02, D-03, D-04, D-05, D-09). Covering both field directions and both thermal protocols is a sound part of the work.
- No ac frequency dependence at 0 and 1 T (E-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The non-trivial spin texture is not demonstrated (D-10, F-04, G-02)

The evidence is steps in M, features in χ′, Cp peaks and resistivity steps. These are what any first-order metamagnetic transition gives. Bauer and Pfleiderer, whose MnSi work the paper cites for the resemblance, state that magnetization and ac-susceptibility phenomenology by itself cannot be taken as evidence for phases of non-trivial spin topology (C-002). Takahashi et al. assign the same two in-plane transitions in EuAuBi to spin flops, while suggesting by analogy with EuCuSb that unique spin textures may be present (C-001), and the paper says its data support that reading (p. 6). No topological Hall effect is seen. The resistivity steps show that carriers feel the transitions, not that they interact with a texture (F-04). The lower phase boundary differs between probes by about 0.5 K (D-08). With no real-space Berry-curvature signal and only a calculated crossing above EF for momentum space, "coexistence" is untested (G-02). The text calls the ac evidence indirect; the abstract does not carry that limit. **Resolves it:** in-field single-crystal neutron diffraction or real-space imaging at about 2.5 T and 2 K.

#### I-2: The relaxation-time argument does not hold (E-05, E-04, E-02, E-03)

Five Tf values spanning 44 mK over 3-233 Hz are fitted with three parameters. Refitting the values read from Fig. 6e with Tg fixed gives τ0 = 1.7×10⁻⁷ s at Tg = 2.282 K (as in the paper), 1.8×10⁻⁹ s at 2.27 K and 4.6×10⁻¹² s at 2.25 K, the last with a sum of squared residuals ten times smaller. A canonical spin-glass value therefore fits better than the quoted one. Even a long τ0 would indicate slow domains or clusters (C-003), not a topological texture. The 2 T feature used lies at the lower first-order boundary, where phase coexistence can give frequency dependence by itself. **Resolves it:** Tf over four or more decades with uncertainties, χ″, and memory or aging tests.

### 3.2 Major

#### I-3: The neutron results need narrowing and a corrected structure figure (C-05, C-04)

The 1.5 K model in Fig. 3e has every drawn moment toward +c and -a, with identical rows along a. With k = (1/3,0,0) successive rows should differ; as drawn the arrangement is ferromagnetic-like (about 5 µB per Eu along c by estimate), against M of about 0.1 µB/f.u. at 0.1 T. Most likely the drawing omits the propagation-vector phase, but no moment table or agreement factors are given to check this. The moments are also drawn closer to the c axis than to the easy ab plane. The conclusion speaks of a commensurate antiferromagnetic phase "at 4 K": the 4 K pattern of Fig. 3d shows no magnetic reflections. Read as "the phase that sets in at TN1", it rests on the 3.5 K pattern, which has the same reflections as 1.5 K and no separately described structure. The propagation vector itself is supported (C-02). **Resolves it:** the magnetic CIF, refinement statistics, a corrected figure, and the 3.5 K model beside the 1.5 K one.

![Fig. 3e: refined 1.5 K model](figures/fig3e.png)

*All drawn moments have the same sense along c and along a. From Fig. 3e of Lipika et al., arXiv:2601.17475v1; cropped and rescaled.*

#### I-4: Resistivity at 1.8 K and the earlier superconductivity (B-06, B-07)

Takahashi et al. report superconductivity at 2.2 K, with zero resistance and a Meissner signal that vanishes above 5 Oe (C-001). The paper reports no superconducting transition and attributes a low-field resistivity drop to impurities. Its Fig. 10b shows at 1.8 K a sharp zero-field dip, closed by about 1 T, whose lines leave the plot below 28 µΩ cm from about 33 µΩ cm: the depth is not shown. ρ(T) stops at 2 K and the lowest M(T) field is 300 Oe, so neither test used can decide. **Resolves it:** the full zero-field value, ρ(T) below 1.8 K and susceptibility at a few oersted on the same crystals.

![Fig. 10b: resistivity against field](figures/fig10b.png)

*The 1.8 K curve (black) leaves the bottom of the axis at zero field. From Fig. 10b of Lipika et al., arXiv:2601.17475v1; cropped and rescaled.*

#### I-5: Dirac-semimetal characterization (A-04)

The crossing in Fig. 1e sits about 0.25 eV above EF. The 4f treatment, magnetic state and band representations are not given; the ordered state breaks the sixfold symmetry that would protect it. Related theory makes such a crossing plausible in the paramagnetic polar structure (C-010).

#### I-6: Third transition at 2.8 K (B-01)

Specific heat shows anomalies near 4.0 and 3.5 K; the point marked TN3 is on a smooth curve.

#### I-7: Phase diagram labels and high-field region (G-01)

The "coAFM" label covers the 3-9 T region where no neutron measurement was made. The saturation line rests on a few points with the field rising with temperature, opposite to the falling line in Takahashi et al. (C-001), and the feature at B5 ≈ 6 T is not drawn.

## 4. Minor and cosmetic points

- Laue spots are very faint as printed, and one photograph cannot exclude domains (A-02). Fig. 1 caption labels panels (c), (d) where (d), (e) are meant.
- No in-plane anisotropy data (B-04).
- Lower phase boundary differs between probes by about 0.5 K (D-08).
- Frequency shift of 44 mK is given without uncertainties (E-02).
- χ′(B) upper feature is a step, curves offset without saying so (D-06); mismatch with dM/dB is expected from irreversibility (D-07).
- B1 is 0.3-0.5 T below the magnetization step (F-01).
- Zero-field ρ at 2 K differs by 1.7 times between Figs. 2d and 10b; the quoted mobility uses the former (F-02).
- A topological Hall signal of order 0.1 µΩ cm is not excluded (F-03).
- Fig. 6c gives χ′ about 30 times smaller than Figs. 5a and 5b in the same units (Topic 3).
- The zero-field 3 K hump is called "field-induced"; Fig. 6 caption gives 93 Hz for multi-frequency data; the current direction of Fig. 2d is [2-1-10] in the text and [10-10] in the figure; Ref. 60 is printed with volume "91".

## 6. References

Reference 33 supports the transitions and easy plane and undercuts the superconductivity argument; its phase diagram has no counterpart to the paper's upper boundary above about 2 K. Reference 49 supports the resemblance to MnSi but not a topological identification. Reference 59 supports slow clusters, not a texture. Reference 60 was judged at abstract level only. References 40-43 report field-induced transitions in related compounds. Gao et al., not cited, is relevant to the Dirac-point claim.

## 7. Methods

Sound: structure refinement at 10 K, two field directions, FCC/FCW protocols, Hall density. Gaps: powder and crystals not cross-characterized; no neutron agreement factors; a resistivity dip cut off by the axis; no χ″; ac units and offsets; an unconstrained scaling fit; inconsistent absolute resistivity; no data statement.

## 8. What would settle the open questions

1. **(smallest set)** Magnetic CIF, agreement factors and a corrected Fig. 3e; state what is seen at 4 K and what distinguishes the 3.5 K phase.
2. **(smallest set)** In-field single-crystal neutron scattering or imaging in the intermediate phase.
3. **(smallest set)** Refit of Tf(f) with uncertainties over a wider range, or withdrawal of the τ0 argument.
4. **(smallest set)** The full zero-field ρ at 1.8 K, then susceptibility at a few oersted and ρ(T) below 1 K on the same crystals.
5. Band representations and 4f treatment for the DFT.
6. Finer Cp around 2.8 K; absolute χ′ and χ″; crystal dimensions.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: Dirac semimetal from DFT | established in part |
| B-01: three transitions | established in part |
| C-02: k = (1/3,0,0) order | established |
| C-04: commensurate AFM phase at 4 K from neutrons | established in part |
| C-05: canted antiferromagnetic refined structure | established in part |
| D-02: field-induced transition for B⊥c | established |
| D-10: non-trivial spin textures | not established |
| E-05: long τ0 means correlated texture | not established |
| F-04: carriers interact with the textures | established in part |
| G-01: comprehensive phase diagram | established in part |
| G-02: real and momentum Berry curvature may coexist | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Bi-flux growth | 1 | Supported | none | High |
| A-02 | Laue spots and crystal quality | 1 | Partially Supported | Minor | Medium |
| A-03 | Hexagonal structure | 1 | Supported | none | Medium |
| A-04 | Dirac semimetal from DFT | 2 | Partially Supported | Major | Medium |
| B-01 | Three transitions | 2 | Partially Supported | Major | Medium |
| B-02 | Curie-Weiss parameters | 1 | Supported | none | Medium |
| B-03 | Dulong-Petit value | 1 | Supported | none | High |
| B-04 | In-plane isotropy | 1 | Cannot Evaluate | Minor | High |
| B-05 | Metallic ρ(T) | 1 | Supported | none | High |
| B-06 | No superconducting transition seen | 2 | Partially Supported | Major | High |
| B-07 | Resistivity drop attributed to impurities | 2 | Unsupported | Major | High |
| C-01 | Magnetic reflections appear | 1 | Supported | none | High |
| C-02 | Propagation vector (1/3,0,0) | 2 | Supported | none | Medium |
| C-04 | Commensurate antiferromagnetic phase at 4 K | 2 | Partially Supported | Major | Medium |
| C-05 | Refined spin arrangement | 2 | Partially Supported | Major | Medium |
| C-03 | Refined moment sizes | 2 | Partially Supported | Minor | Medium |
| D-01 | Easy plane | 1 | Supported | none | High |
| D-02 | Field-induced transition for B⊥c | 2 | Supported | none | High |
| D-03 | No hysteresis for B∥c | 1 | Supported | none | High |
| D-04 | Another first-order transition | 2 | Supported | none | High |
| D-05 | Tilted plateau | 2 | Supported | none | High |
| D-06 | χ′(B) peaks and plateau | 1 | Partially Supported | Minor | High |
| D-07 | χ′ and dM/dB mismatch as slow relaxation | 2 | Partially Supported | Minor | High |
| D-08 | Consistent phase boundaries | 2 | Partially Supported | Minor | High |
| D-09 | Cp peaks as first-order evidence | 2 | Supported | none | Medium |
| D-10 | Non-trivial spin textures | 3 | Unsupported | Critical | High |
| E-01 | No frequency dependence at 0 and 1 T | 1 | Supported | none | High |
| E-02 | Peak shifts with frequency | 2 | Partially Supported | Minor | Medium |
| E-03 | Glassy cluster state | 2 | Unsupported | Major | Medium |
| E-04 | Relaxation time | 2 | Unsupported | Major | High |
| E-05 | Long τ0 as evidence of a correlated texture | 3 | Unsupported | Critical | High |
| F-01 | Resistivity anomalies match the phase | 2 | Partially Supported | Minor | High |
| F-02 | Carrier density and mobility | 1 | Partially Supported | Minor | High |
| F-03 | No topological Hall effect | 1 | Partially Supported | Minor | Medium |
| F-04 | Carriers interacting with spin textures | 3 | Partially Supported | Major | High |
| G-01 | Magnetic phase diagram | 2 | Partially Supported | Major | Medium |
| G-02 | Coexisting Berry curvatures | 3 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Takahashi et al. 2023 | full_text | confirmed |
| C-002 | Bauer and Pfleiderer 2012 | full_text | confirmed |
| C-003 | Yang et al. 2022 | full_text | confirmed |
| C-004 | Kindervater et al. 2019 | abstract | confirmed |
| C-005 | Levatić et al. 2014 | abstract | confirmed |
| C-006 | Wang et al. 2023 | full_text | confirmed |
| C-007 | Malick et al. 2022 | full_text | confirmed |
| C-008 | Takahashi et al. 2020 | full_text | confirmed |
| C-009 | Roychowdhury et al. 2023 | full_text | confirmed |
| C-010 | Gao et al. 2018 | full_text | confirmed |
| C-011 | Vir et al. 2019 | metadata | unverified |
| C-012 | Mydosh, Spin Glasses | none | unverified |

## Appendix C: Limits of this review

- Values were read from rendered figures; no raw data are available. The τ0 refit uses Fig. 6e values read to about ±0.001 K.
- The 4 K neutron null is judged from the plotted patterns; a weak signal within the noise, especially at long time of flight, cannot be excluded.
- References 1-32, 34-39, 44-48 and 50-58, 62, 63 were not read for content; 55-57 and several background items were not record-checked.
- Preprint versions were read for C-001, C-002, C-004-C-008 and C-010.
- The symmetry remark on skyrmions in polar C6v magnets (D-10) is the reviewer's background knowledge and was not checked; no verdict rests on it.
- Mydosh was not opened; the frequency-shift parameter is reported without a benchmark.
