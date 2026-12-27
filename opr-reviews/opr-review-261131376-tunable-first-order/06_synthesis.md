# Review of "Tunable first-order transitions and magnetic hysteresis in Bernal pentalayer graphene"

| | |
|---|---|
| Paper | arXiv:2611.31376, v1 (23 Nov 2026) |
| Notices on the paper | none found (arXiv landing page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports scanning-SET compressibility measurements on Bernal pentalayer graphene that resolve a symmetry-broken Landau-level spectrum and a staircase of negative-compressibility phase transitions near 5.5 T where LLs of different subbands cross. In a separate dual-gated device, it reports field-sweep hysteresis in Rxy whose pattern changes at one non-zero displacement field. The compressibility results are well supported (B-01, C-02, C-12): they are reproduced in a second device and over 10 µm. The hysteresis is real in the data shown, with abrupt switching over ~1 T (D-02, D-05), and D clearly changes it (E-02). What is not established is the chain that ties the two together. The hysteresis is linked to the compressibility transitions only qualitatively and across devices at different D (D-04). "Confirming first-order character" lacks sweep-rate and temperature tests (D-05). The finite-D LL ordering was not "determined in compressibility measurements" but inferred from transport (E-03). And the sign analysis rests on an unstated rule linking ΔRxy to orbital magnetization (D-07). The paper also presents the subband route to hysteresis as new, although its own ref. [2] demonstrated electric-field-tuned hysteresis at subband LL crossings in GaAs (F-01). The single most important gap is that compressibility and hysteresis are never compared in the same device or at matched displacement field.

**In plain language.** Five-layer graphene holds electrons in several "families" of energy levels. The authors show, very convincingly, that when levels from two families meet in a magnetic field, electrons jump abruptly from one family to the other. In another sample, the electrical response depends on whether the magnetic field is ramped up or down, and changing an electric field alters this memory effect. Whether that memory effect comes from the same electron jumps, and whether it is a true property of the material rather than of how the field was swept, still needs checks that the paper does not report.

## 2. What the paper establishes

- **High-quality LL spectroscopy (B-01, B-02, B-03).** Incompressible states appear at every integer filling from −2 to 10 at a few tesla, and LL crossings are resolved, in device D1 and in an hBN-aligned device D2 (Fig. 1d, 2a, S2).
- **Interaction-driven phase transitions at subband crossings (C-01, C-02, C-12, C-13).** Four extended negative-compressibility features form a staircase between νLL = −2 and +6 near 5.5 T. They are locked to filling factor, move with the local QH states over 10 µm (C-08, C-09), and recur in D2 (C-11). This is the accepted thermodynamic signature of abrupt flavour redistribution ([C-004], [C-006]).
- **A three-level mean-field model reproduces the staircase (C-05, C-06)** for the chosen level scheme. The model output is described correctly.
- **Field-sweep Hall hysteresis exists in the subband-crossing region (D-01, D-02, D-03).** It reaches kilo-ohms, and the switching is abrupt and spans about 1 T, which rules out a simple magnet offset.
- **A displacement field changes the magnitude and sign pattern of the hysteresis (E-01, E-02, E-06)**, shown with dual-gate control at fixed n.
- **Methods done well:** filling-locked features, spatial mapping and a second device for compressibility (Topic 1); dual gating that separates n from D in transport; disclosure that code generation used an LLM tool.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**M-1. Hysteresis and compressibility transitions are not shown to be the same transitions (D-04, F-04).** Compressibility comes from single-gated D1 at ~300 mK, where D grows with n. Hysteresis comes from dual-gated D3 at ~10 mK and D = 0 (Methods). No overlay in common νLL-B coordinates is given. The strongest hysteresis (1 < ν < 2, 6-8.5 T) lies above the field range of the negative-compressibility staircase, and the paper attributes it to a non-subband process (D-06). Resolve by overlaying the Fig. 2a trajectories on ΔRxy(νLL, B) at a D matched to D1, or by measuring both quantities in one device.

**M-2. First-order character is asserted from hysteresis without the standard intrinsic-origin tests (D-05, D-08).** No sweep rate, rate dependence, repeated cycles, minor loops or temperature dependence is reported (Topic 4; P-19, P-23, P-34). The GaAs benchmark showed hysteresis vanishing above ~1 K [C-001], and the trilayer benchmark checked slow sweeps [C-003]. The loop shape argues against a field offset, but rate-dependent non-equilibrium effects remain open. Resolve with loops at several sweep rates and temperatures.

**M-3. "As expected from the subband LL ordering determined in compressibility measurements" overstates the basis (E-03, E-05).** No compressibility exists at finite independent D. The −105 mV/nm diagram is built by shifting D = 0 levels according to Gxx maps taken at 61, −50 and −78 mV/nm (Fig. S3), which by the paper's own account "cannot distinguish" transitions from ordinary crossings. No prediction is made before comparison with the data. Resolve with a Hartree LL fan computed at −105 mV/nm and a stated sign rule.

**M-4. The sign of ΔRxy is linked to orbital magnetization without a stated rule (D-07, E-04).** At a first-order field-driven transition, ΔRxy is set by the Hall resistances of the two competing phases. No model connects its sign to the sign of the magnetization change, so the "consistent with" statements cannot be tested. Resolve with a free-energy model predicting each sign.

**M-5. The identity of the crossing levels rests on model labelling that is not tested against a computed LL fan (B-05, C-04, C-07).** The labels in Fig. 1f come from a zero-field Hartree model that does not reproduce all three zero-field peaks (A-04). The energy axis of Fig. 1f is altered by an unstated shift in the region of interest (B-04). The mean-field level scheme, including which levels are valley-split and by how much, was chosen to fit the data. "Establishes that the subband degree of freedom … plays a key role" is stronger than "consistent with". Resolve with a computed fan overlaid on Fig. 1d.

**M-6. Significance and novelty (F-03, with F-01, F-02).** The headline generalizes from one transport device and two D values to "multiband systems". The framing that earlier hysteresis (including GaAs [1-4]) came from "a single band" is contradicted by ref. [2] itself [C-001]: there, hysteresis arose where "Landau levels with opposite spins and different subband indices are brought close to degeneracy by applying an external electric field". In Bernal multilayers, hysteresis in the QH regime [C-003] and D-switched AHE hysteresis [C-002] were already reported, though not tied to subband crossings. The narrower novelty, field-sweep Hall hysteresis at subband LL crossings in Bernal graphene, stands.

## 4. Minor and cosmetic points

- A-02: IR/Raman stacking data are not shown, though the spectra are consistent with Bernal stacking.
- A-04, A-05: the Hartree trace captures the dominant peak but barely the CNP and 0.42 ×10^12 cm^-2 peaks; "excellent agreement" overstates the match.
- A-06: band parameters said to be "adopted" from [19] differ from it (γ4 = 0.08 vs 0.041 eV [C-007]); fitted vs fixed parameters and uncertainties are not stated.
- B-04: the shift constant and the dc-µ comparison are not given.
- C-05: the mean-field formula dµ/dn = (h²/e²B²)∂²G/∂ν² is dimensionally consistent only if G is an energy per area, which the definitions do not make explicit; U/W = 3 differs from U ≈ 20W in the analogous MATTG model [C-004] without comment.
- D-02, E-01: "representative" traces and maps; the selection is not described.
- D-06: the hedged assignment of the strongest feature to a polarized (b,−1) level.
- E-06: the D = 0 map is truncated at ~4.6 T, where features reach the edge.
- Topic 6: ΔRxx maps and contact geometry are not shown; hysteretic Rxx admixture could affect ΔRxy signs.
- Terminology alternates between "light Bernal-like" and "light bilayer-like" subband (cosmetic).
- [24] is printed without a page number (cosmetic).
- Data and code are available only on request.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

- [2] Piazza et al. [C-001], full text: it supports the "echoing" use in D-06 but contradicts its use on p. 1 as a single-band example (F-01). It is also the benchmark showing temperature dependence of first-order hysteresis.
- [14] Chen et al. [C-002], full text: supports its use as single-band (valley) hysteresis; it also shows D-switched hysteresis in Bernal tetralayer graphene, which bears on novelty.
- [19] Koshino & McCann [C-007], full text: supports the LL-crossing background; the final band parameters differ from it.
- [20] Stepanov et al. [C-005], full text: supports in part; it shows D-tunable crossings in trilayer graphene, quantitatively fitted, which the paper applies qualitatively to the pentalayer.
- [21] Datta et al. [C-003], full text: supports its use for QHF features at crossings; it also reports QH-regime hysteresis in Bernal trilayer, not mentioned by the paper.
- [25] Pierce et al. [C-004], full text: supports C-03 and C-10.
- [26] Zondiner et al. [C-006], full text: supports the mean-field model basis.
- Not read: [1], [3], [4] (GaAs, used only in F-01, judged on [2] alone); [22], [27], [28] and the other background references (records checked only).

## 7. Methods

SET compressibility practice is sound (Topic 1). Gaps are in the LL-reconstruction processing (Topic 2), in model uniqueness and parameter reporting (Topic 3), in the hysteresis protocol, which lacks rate, temperature and remanence information (Topic 4), in cross-device and cross-D consistency (Topic 5), in Hall-geometry details (Topic 6), and in availability (Topic 7).

## 8. What would settle the open questions

1. Overlay of the negative-compressibility trajectories on ΔRxy(νLL, B) at matched D, or both measurements in one device (M-1). *Part of the smallest set for the Major findings.*
2. Hysteresis loops at several sweep rates and temperatures, with repeated cycles (M-2). *Part of the smallest set.*
3. A Hartree LL fan computed at D/ε0 = 0 and −105 mV/nm with the stated parameters, overlaid on Fig. 1d and used to predict Fig. 3e, together with an explicit sign rule for ΔRxy (M-3, M-4, M-5). *Part of the smallest set.*
4. Hysteresis maps at more D values of both signs, with a return to D = 0 (E-02, F-03).
5. ΔRxx maps, contact geometry, the shift constant used in the LL reconstruction, and a dc-µ comparison (Topics 2, 6).
6. Placing the result relative to [2], [14] and [21] in the introduction (F-01, F-02).

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: compressibility resolves a fully symmetry-broken LL spectrum | established |
| C-12: phase transitions at subband LL crossings with interaction-driven redistribution | established |
| C-04: redistribution between (b,−1)/(b,0) and (B,1) | established in part |
| D-04: these transitions exhibit hysteretic Hall response | established in part |
| D-05: hysteresis confirms first-order character | established in part |
| E-02: magnitude and sign of hysteresis tuned by D | established |
| E-03: tuning as expected from compressibility-determined LL ordering | established in part |
| F-03: subbands established as a resource for engineering hysteretic switching | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Device set | 1 | Supported | none | High |
| A-02 | Stacking by IR and Raman | 1 | Supported | none | Medium |
| A-03 | Three peaks, three bumps at B = 0 | 1 | Supported | none | High |
| A-04 | Only Hartree reproduces data | 2 | Partially Supported | Minor | Medium |
| A-05 | Peak assignment (gap, Lifshitz) | 2 | Partially Supported | Minor | Medium |
| A-06 | Hopping parameters, Dirac-point energies | 2 | Partially Supported | Minor | Medium |
| B-01 | Fully symmetry-broken LL spectrum | 2 | Supported | none | Medium |
| B-02 | Sample quality, strong interactions | 1 | Supported | none | Medium |
| B-03 | Interruptions are LL crossings | 1 | Supported | none | High |
| B-04 | LL spectrum reconstruction | 2 | Partially Supported | Minor | Medium |
| B-05 | Assignment of crossing levels | 2 | Partially Supported | Major | Medium |
| C-01 | Extended negative dµ/dn near 5.5 T | 1 | Supported | none | Medium |
| C-02 | Four-step staircase −2 to +6 | 1 | Supported | none | High |
| C-03 | Similar features in MATTG [25] | 1 | Supported | none | High |
| C-04 | Redistribution (b,−1)/(b,0) ↔ (B,1) | 2 | Partially Supported | Major | Medium |
| C-05 | Mean-field model reproduces staircase | 2 | Supported | none | Medium |
| C-06 | Model occupations | 1 | Supported | none | High |
| C-07 | Subband "plays a key role" established | 2 | Partially Supported | Major | Medium |
| C-08 | Spatial reproducibility 10 µm | 1 | Supported | none | Medium |
| C-09 | Correlated shifts = density offset | 1 | Supported | none | Medium |
| C-10 | MATTG contrast [25] | 1 | Supported | none | Medium |
| C-11 | Second device D2 | 1 | Supported | none | Medium |
| C-12 | Phase transitions at subband crossings | 2 | Supported | none | Medium |
| C-13 | Negative dµ/dn only on electron side | 1 | Supported | none | High |
| D-01 | Transport method | 1 | Supported | none | High |
| D-02 | Up/down Rxy differences | 1 | Supported | none | High |
| D-03 | ΔRxy sign pattern | 1 | Supported | none | High |
| D-04 | ΔRxy tracks negative compressibility | 2 | Partially Supported | Major | Medium |
| D-05 | Hysteresis confirms first order | 2 | Partially Supported | Major | Medium |
| D-06 | Strongest feature = polarized (b,−1) | 2 | Partially Supported | Minor | Medium |
| D-07 | Orbital magnetization sets ΔRxy sign | 2 | Unsupported | Major | Medium |
| D-08 | Valley-specific transitions; engineering | 2 | Partially Supported | Major | Medium |
| E-01 | D = −105 map differs | 1 | Supported | none | High |
| E-02 | Magnitude and sign tuned by D | 2 | Supported | none | Medium |
| E-03 | As expected from compressibility ordering | 2 | Partially Supported | Major | Medium |
| E-04 | Valley-splitting change, K/K′ exchange | 2 | Partially Supported | Minor | Medium |
| E-05 | Finite-D LL diagram from Gxx | 2 | Partially Supported | Major | Medium |
| E-06 | Lower boundary shifts down | 1 | Supported | none | Medium |
| F-01 | Prior hysteresis from single band | 1 | Contradicted | Minor | High |
| F-02 | No such hysteresis reported | 2 | Partially Supported | Minor | Medium |
| F-03 | Subbands as resource | 2 | Partially Supported | Major | Medium |
| F-04 | Local thermodynamics links to transport | 1 | Partially Supported | Minor | Medium |
| F-05 | Prior LL-crossing features [20-22] | 1 | Supported | none | Medium |

Counts: 24 Supported, 17 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Piazza et al., Nature 402, 638 (1999) [ref 2] | full_text | confirmed |
| C-002 | Chen et al., Nat. Commun. 14, 7925 (2023) [ref 14] | full_text | confirmed |
| C-003 | Datta et al., Nat. Commun. 8, 14518 (2017) [ref 21] | full_text | confirmed |
| C-004 | Pierce et al., Nat. Phys. 21, 1237 (2025) [ref 25] | full_text | confirmed |
| C-005 | Stepanov et al., PRL 117, 076807 (2016) [ref 20] | full_text | confirmed |
| C-006 | Zondiner et al., Nature 582, 203 (2020) [ref 26] | full_text | confirmed |
| C-007 | Koshino & McCann, PRB 83, 165443 (2011) [ref 19] | full_text | confirmed |

## Appendix C: Limits of this review

- Refs. [1], [3], [4], [22], [27], [28] and the background references were checked only at record level, so F-01 is judged on [2] alone. Four of the seven full texts were arXiv versions, which may differ from the published versions.
- Raw data and code were not available ("upon reasonable request"); all values were read from figures at 100-300 dpi.
- The paper's references that were not read in full are not used as a basis for any verdict.
- No sub-agents were available; one agent ran all phases, so Phase 7 was not done in a fresh context.
- The run was interrupted by a usage limit after Phase 1 and resumed from Phase 2.
