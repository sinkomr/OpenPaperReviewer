# Review of "Unveiling Three-Dimensional Skyrmion Transitions Through Vortices and Monopoles"

| | |
|---|---|
| Paper | arXiv:2609.36261, version v1 (28 Sep 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-22) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: high |
| Tool | Claude Code 2.1.356 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification is partial: one source the review mentions ([39], C-014, cited only for the correction notice on its record) was reached only as a bibliographic record, and several others were read only as abstracts (Appendix B).

## 1. Summary

The paper applies SANS tomography to four skyrmion states of Co8Zn8Mn4 at 310 K. It reports Q = 0 skyrmioniums and bound merons in a disordered state, a skyrmion-to-skyrmionium pathway through bimerons and coupled monopole–antimonopole pairs, and vortex–antivortex lattices that it says mediate changes in topology. What holds: the operating point, the reconstruction arithmetic, and the description of what the reconstructions contain. The reconstructions do contain skyrmionium-like textures (Q ≈ 0.006), Bloch-point defects at tube junctions, and vortex–antivortex arrays in every state. What does not hold as written is the step from "a reconstruction contains" to "the sample contains", and from static snapshots to "mediate". The method's own source [21] says that many reconstructions fit the data equally well and that "there is no portion of the sample which looks exactly like" one. The paper reports no repeat reconstructions, phantom tests or goodness of fit. The depth structure the data constrain (≈ 0.35 µm at ±10°) is far coarser than the 72 nm skyrmionium shown. The vortex–antivortex arrays are required by geometry in any skyrmion lattice. The single most important reason the headline claims are not established is that the reconstructions are not shown to determine individual objects.

**In plain language.** The authors used neutrons to build 3D computer models of the tiny magnetic whirls inside a magnet. Some models contain rare doughnut-shaped whirls and special points where whirls merge. The method is known to produce many different models that fit the same data, and the paper does not show that these doughnuts appear every time or are really in the material. The claim that small "vortex" patterns drive the changes is not tested; such patterns must appear in any lattice of whirls.

## 2. What the paper establishes

- **Operating point (A-01).** 310 K and 0.015–0.035 T lie inside the skyrmion window of [55] (C-002).
- **Reconstruction geometry (A-03, A-04).** The angular ranges, voxel size 14.87 nm and volume 1.90 × 1.90 × 7.62 µm follow from the stated inputs.
- **Description of the reconstructed skyrmionium (C-03 to C-06).** The disordered 0.025 T reconstruction contains a double-walled, ≈ 285–300 nm wide closed domain wall with Q = 0.006 in one slice, about twice the 140 nm skyrmion scale, which matches 4π/(√3 q0). Its energy profile shows roughly symmetric double peaks.
- **Defects at junctions (C-08).** Bloch-point defects sit at the antivortex/bimeron points where tubes merge in the reconstruction.
- **Vortex–antivortex structures everywhere (D-01).** They appear in all reconstructions. This is expected: the index theorem requires them in any skyrmion lattice.
- **Method choices done well.** Co-rotation of field and sample keeps the field fixed in the sample frame; the ordering protocol is established [54] (C-010, abstract); the paper extends the earlier technique [21] to four states across the skyrmion window and computes topological and emergent charge densities in 3D.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Reconstructions are not shown to image specific objects in the sample (B-01, C-01, C-02, C-07, G-01)

The claims of "experimental visualization" of skyrmioniums, bound merons and a four-skyrmion merging pathway rest on single reconstructions of a regularized inverse problem. The method source [21] (C-001, full text) states that "there are a large number of possible MSFRs which would converge on a minimum of the objective function" and that the reconstructions contain "the types of structures, and their densities, which are common within the sample". The paper does not report how many skyrmioniums a reconstruction contains, whether they recur across seeds or values of h, the χ² of the fit, or any phantom test (Supp. pp. 11–13). Calculation from the paper's own numbers: at q0 = 0.0052 Å⁻¹ and ±10°, the Bragg data sample qz ≤ 9 µm⁻¹, so depth structure is constrained on ≈ 0.35 µm scales. The skyrmionium in Fig. 2a is shown over 72 nm (≈ 5 voxels), and the slices of Fig. 3 carry no depth coordinates. One object among ≈ 210 skyrmions per slice carries a negligible share of an intensity averaged over ≈ 7 × 10⁸ skyrmions per layer. The priority claim (G-01) is also narrower: Q = 0 textures in cubic chiral magnets have been imaged in thin plates by TEM (C-007, C-004). What stands: the first bulk SANS-tomography reconstructions that contain such textures. What would resolve it: several independent reconstructions per state with structure frequencies, phantoms with and without skyrmioniums at the experimental angles, and χ² for each.

#### I-2: The case that vortex–antivortex lattices mediate topology rests on geometry and hand-picked regions (D-03, F-02, F-04)

On a periodic slice the indices of the in-plane zeros sum to zero. Each skyrmion core is a +1 zero, so antivortices (and interstitial vortices) with Q ≈ 0 must exist in any triangular skyrmion lattice: for the triple-q lattice, two vortices and three antivortices per cell (derivation in D-01). Their "universal" presence is therefore not evidence of a role. The order–charge trend (D-02) rests on 4–8 hand-selected regions in one slice per state, with no rule, boundary definition or uncertainty (Table I; Supp. Table I). Mean |Q|: 0.195 (0.015 T D), 0.136 (0.025 T D), 0.033 (0.025 T O), and 0.140 for the ordered 0.035 T state, which the supplement explains by a second factor, closeness to the phase boundary (Supp. p. 15). With two factors and four states, one slice each, the rule is hard to falsify. The narrow observation that the ordered 0.025 T regions have vanishing Q (D-02, Minor) is what lattice geometry predicts. The "inverse relationship" with total topological charge (D-03) cannot be checked, because no state's total charge is reported. "Mediate" and "exchanging their topology" (F-02, F-04) are dynamical claims made from one static reconstruction per state. Meron–skyrmion transformations were already reported in a chiral magnet ([57], C-006, abstract). What would resolve it: automated detection and fixed-region Q of all in-plane zeros over many slices, an ideal-lattice baseline, total Q per state, and reconstructions along one field sweep.

#### I-3: The transition through coupled monopole–antimonopole pairs is not reconciled with the change in Q (F-01)

Going from four Q = 1 skyrmions to a Q = 0 skyrmionium requires |ΔQ| = 4 between bottom and top slices. By the Gauss law for the emergent field, that change must be carried by net monopole charge. A coupled MP–AMP pair carries none. Fig. 3a shows five defects. No per-slice Q or defect sign is given, so the pathway described in the Discussion (p. 5) is not shown to be topologically consistent. This rests on the assumption that the windows are laterally closed. What would resolve it: Q(z) for slices b–g and the charge of each defect.

#### I-4: Disorder as a tunable control parameter rests on one ordered/disordered pair and no measured dynamics (G-04)

The concluding statement that "disorder has been shown to act as a tunable control parameter which stabilizes diverse topological structures and drives meron and monopole dynamics in three dimensions" (p. 7) most plausibly refers to skyrmion-lattice disorder: the paragraph it closes speaks of the transition from disordered to ordered states at 0.025 T (p. 6). Lattice order was varied, but at two levels at one field, with one reconstruction per state (p. 3), so "tunable" rests on a single pair whose difference is subject to I-1; the states also differ in field history. No dynamics were measured. Site disorder of the material, which the paper also invokes (p. 5), was never varied: one sample was measured and the Monte Carlo disorder amplitude is neither stated nor varied (Supp. Fig. 1). What stands: at 0.025 T the disordered-state reconstruction contains more distorted textures and Q = 0 structures than the ordered one. What would resolve it: several controlled levels of lattice order (or of site disorder, in samples or simulations), several reconstructions per level, and reconstructions along one field sweep.

## 4. Minor and cosmetic points

- Vanishing vortex charge in ordered states (D-02) rests on four hand-picked regions in one 0.025 T slice without uncertainty or a selection rule; it is consistent with lattice geometry (D-01). Lowered from Major in verification: the claim is scoped to near-ideal ordered lattices (p. 5), and the 0.035 T state is placed outside it by the supplement (p. 15).
- Wavelength is 8 Å on p. 3 and 10 Å on Supp. p. 11 (A-02, Contradicted). If the reduction used the wrong one, all real-space scales would be off by 25 %.
- Per-state values of h and ⟨mz⟩ are not reported (A-05). The slices show background mz ≈ +1 while ⟨mz⟩ is stated as negative; the sign convention is not stated.
- That the magnetic state stayed static during each scan is asserted, not checked (B-02).
- Bound merons in Supp. Fig. 2 are assigned "opposite Q" without any computed charge (C-09).
- Eq. (1) is defined over a closed surface (an integer), yet Q is then said to "vary arbitrarily and continuously". Fractional values hold only for finite regions, which should be defined (D-04).
- Monte Carlo: the cubic anisotropy of the main text is absent from the supplement's model; no disorder amplitude, size, temperature or run count is given (E-03). The parameters (LD = 32 nm, μ0Ms = 1.26 T) are generic, not those of Co8Zn8Mn4 (121 nm, 0.19 T), and no fractional Q is computed (E-01). The field-perturbation simulations are not shown (E-02).
- Metastability is inferred from presence in one reconstruction and absence in another (F-03). The energy-barrier mechanism (F-05), the disorder origin of vortices (F-06) and the horizontal-tube nucleation route (F-07) are hypotheses without supporting calculations or data. [67] concerns a layered Fe3GaTe2 magnet, not a bulk-DMI system as the text implies.
- "Nor simulated for bulk systems" (p. 3) conflicts with the paper's own citations of [43] and [65] (G-02, Contradicted).
- The spintronics outlook (G-03) has no supporting result.
- Cosmetic: Fig. 4 caption cites panels "b-g" (only b–e exist); no scale bars on Figs. 2–5; Fig. 2c energy density has no units; [21] is printed without volume and pages (19, 1617 (2023)); [20] "Nature Review Materials". The reconstruction shown in Supp. Fig. 1 appears ≈ 3.8 µm tall against a stated 7.6 µm height, which may be a sub-volume.

## 5. Concerns raised at intake

None: standard review.

## 6. References

All 70 reference records match (Phase 1); one background reference, [39], carries a correction notice. Deep-dives: [21] supports the method only in part, describing representative, non-unique reconstructions (C-001, full text). [51] supports the approach at ≈ 300 nm resolution in a different system (C-009, abstract). [55] supports the operating point (C-002, full text of the preprint). [65] supports bulk-DMI skyrmionium solutions (C-003, full text). [66] supports skyrmionium decay in tilted fields for a thin plate and a 2D model (C-004, full text of the preprint). [67] supports disorder-generated skyrmioniums in a layered magnet, not a bulk-DMI one (C-005, abstract). [57] supports the bimeron definition and skyrmion–bimeron transformations (C-006, abstract). [5] supports earlier hopfion observations in FeGe plates (C-007, abstract). [43] supports a bulk cubic-helimagnet calculation of 3D solitons; its abstract does not mention skyrmioniums (C-008, abstract). Read in verification: abstracts of [54] (C-010), [33] (C-011), [17] (C-012) and [27] (C-013), each consistent with the use made of it; [39] (C-014) only as its record.

## 7. Methods

- Acquisition (Topic 1): sound geometry; inconsistent wavelength; sample size and crystallinity unstated.
- Reconstruction (Topic 2): no phantoms, repeats, χ² or residuals reported, although the method's source stresses non-uniqueness.
- Resolution (Topic 3): no statement. The data constrain depth on ≈ 0.35–0.7 µm scales, against features shown at 72 nm.
- Topological analysis (Topic 4): hand-picked regions, no uncertainties, no ideal-lattice baseline, no per-slice bookkeeping.
- Monte Carlo (Topic 5): generic parameters, incomplete specification.
- States and replication (Topic 6): ordering protocol sound; one reconstruction per state; lattice order varied at one field only; site disorder not varied.
- Availability (Topic 7): no data or code statement.

## 8. What would settle the open questions

1. **(Resolves I-1.)** Ten or more independent reconstructions of the disordered 0.025 T data from different seeds and values of h, reporting the frequency of skyrmioniums and bound merons and the χ² of each.
2. **(Resolves I-1.)** Reconstructions of digital phantoms with and without skyrmioniums at the experimental ±10°/±5° angles, showing that the algorithm recovers and does not create them; plus a stated depth resolution.
3. **(Resolves I-3.)** Q(z) for every slice of Fig. 3 and the sign of each defect, shown to satisfy ΔQ = net emergent charge.
4. **(Resolves I-2.)** Automated detection of all in-plane zeros with fixed-region Q, over many slices per state, against an ideal-lattice reference; total Q per state.
5. **(Resolves I-2 and I-4.)** Reconstructions along one field sweep, and simulations or samples with controlled disorder amplitude.
6. The wavelength used, per-state h and ⟨mz⟩, sample dimensions and crystallinity, full Monte Carlo parameters, and deposited data and code.

None of the findings is Critical. Items 1–3 are the smallest set that would decide whether the Major issue I-1, and with it the headline observations, can be upgraded.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: experimental visualization of 3D Q = 0 skyrmion structures | established in part |
| C-02: disordered states reveal metastable skyrmioniums and composites novel to bulk | established in part |
| C-07: skyrmionium forms by merging of four skyrmions | established in part |
| D-01: vortex–antivortex structures present throughout the skyrmion phase | established |
| F-02: vortex–antivortex lattices mediate changes in topology | established in part |
| G-01: first 3D visualizations of Q = 0 bound skyrmion structures | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Operating point 310 K inside the equilibrium skyrmion phase | 1 | Supported | none | High |
| A-02 | Neutron wavelength 8 Å | 1 | Contradicted | Minor | High |
| A-03 | Angular range ±10° and ±5° | 1 | Supported | none | High |
| A-04 | Voxel size 14.8 nm and volume 1.9 × 1.9 × 7.6 µm | 1 | Supported | none | High |
| A-05 | Zeeman weight h tuned so that ⟨mz⟩ matches susceptibility | 1 | Unsupported | Minor | High |
| B-01 | SANS tomography gives "true uninhibited three-dimensional access" | 2 | Partially Supported | Major | High |
| B-02 | Co-rotation ensures a static magnetic configuration | 1 | Partially Supported | Minor | Medium |
| C-01 | Experimental visualization of 3D Q = 0 skyrmion structures | 3 | Partially Supported | Major | Medium |
| C-02 | Disordered states reveal metastable skyrmioniums and composites novel to bulk | 3 | Partially Supported | Major | Medium |
| C-03 | Double-core cylinder with walls ≈ 140 nm apart | 2 | Supported | none | Medium |
| C-04 | Q = 0.006 for the skyrmionium slice | 2 | Supported | none | Medium |
| C-05 | Symmetric double-peak energy structure | 2 | Supported | none | Medium |
| C-06 | Skyrmionium about twice a skyrmion's width | 1 | Supported | none | High |
| C-07 | Skyrmionium formed by merging of four skyrmions with depth | 2 | Partially Supported | Major | Medium |
| C-08 | Antivortices at merging points coincide with MP–AMP pairs | 2 | Supported | none | Medium |
| C-09 | Bound merons with opposite Q in Supp. Fig. 2 | 2 | Partially Supported | Minor | Medium |
| D-01 | Vortex–antivortex structures present in all reconstructions | 2 | Supported | none | High |
| D-02 | Ordered states have vortices with vanishing Q | 2 | Partially Supported | Minor | Medium |
| D-03 | Inverse relation between total Q and vortex Q | 2 | Unsupported | Major | High |
| D-04 | Q can vary arbitrarily and continuously | 1 | Partially Supported | Minor | High |
| E-01 | Simulations show skyrmioniums with similar transitions | 2 | Partially Supported | Minor | High |
| E-02 | Field perturbations eliminate the structures in simulation | 2 | Unsupported | Minor | High |
| E-03 | Model includes random exchange, bulk DMI, cubic anisotropy and Zeeman terms | 1 | Unsupported | Minor | High |
| F-01 | Transitions occur via bimerons bounded by coupled MP/AMP pairs | 2 | Unsupported | Major | Medium |
| F-02 | Vortex–antivortex lattices mediate changes in topology | 3 | Partially Supported | Major | Medium |
| F-03 | Q = 0 bundles are metastable and annihilate under field perturbation | 2 | Partially Supported | Minor | Medium |
| F-04 | Vortices actively exchange topology with skyrmions | 3 | Unsupported | Major | Medium |
| F-05 | Vortex cores lower nucleation barriers of Bloch points | 2 | Unsupported | Minor | High |
| F-06 | Pervasive vortices and Q = 0 structures rooted in nucleation and disorder | 2 | Unsupported | Minor | Medium |
| F-07 | Composite structures as evidence of nucleation via horizontal tubes | 2 | Unsupported | Minor | Medium |
| G-01 | First 3D visualizations of Q = 0 bound skyrmion structures | 3 | Partially Supported | Major | Medium |
| G-02 | Not observed in 3D nor simulated for bulk systems | 2 | Contradicted | Minor | Medium |
| G-03 | Paves the way for spintronic frameworks | 2 | Unsupported | Minor | High |
| G-04 | Disorder shown to be a tunable control parameter | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Henderson et al., Nat. Phys. 19, 1617 (2023) [21]; arXiv:2208.00023v1 | full_text | confirmed |
| C-002 | Henderson et al., Materials 14, 4689 (2021) [55]; arXiv:2010.11174v1 | full_text | confirmed |
| C-003 | Rybakov & Kiselev, PRB 99, 064437 (2019) [65]; arXiv:1806.00782v2 | full_text | confirmed |
| C-004 | Zheng et al., Nat. Phys. 18, 863 (2022) [66]; arXiv:2112.04942v1 | full_text | confirmed |
| C-005 | Zhang et al., Nat. Commun. 15, 3828 (2024) [67] | abstract | confirmed |
| C-006 | Yu et al., Adv. Mater. 36, 2306441 (2024) [57] | abstract | confirmed |
| C-007 | Zheng et al., Nature 623, 718 (2023) [5] | abstract | confirmed |
| C-008 | Leonov, Magnetism 3, 297 (2023) [43] | abstract | confirmed |
| C-010 | Gilbert et al., Phys. Rev. Materials 3, 014408 (2019) [54]; arXiv:1810.07631v1 | abstract | confirmed |
| C-011 | Rybakov, Eriksson & Kiselev, PRB 111, 134417 (2025) [33] | abstract | confirmed |
| C-012 | Schütte & Rosch, PRB 90, 174432 (2014) [17]; arXiv:1402.1721v1 | abstract | confirmed |
| C-013 | Nagaosa, Yu & Tokura, Phil. Trans. R. Soc. A 370, 5806 (2012) [27] | abstract | confirmed |
| C-014 | Tang et al., Nat. Nanotechnol. 16, 1086 (2021) [39] | metadata | unverified |
| C-009 | Heacock et al., IUCrJ 7, 893 (2020) [51] | abstract | confirmed |

## Appendix C: Limits of this review

- Publisher pages for MDPI, IUCr, Nature and Wiley were refused by this session's network. [21], [55], [65] and [66] were read as arXiv preprints, whose text may differ from the published versions. [51], [57], [67], [5], [43], [33] and [27] were read as Crossref abstracts only, [54] and [17] as arXiv abstracts only, and [39] as its record only.
- No raw SANS data, reconstructions or code were available; every statement about the reconstructions is taken from the figures.
- The resolution estimate and the index-theorem and Gauss-law arguments are the reviewer's own calculations with stated assumptions (kinematic scattering dominated by the first-order ring; laterally closed slices); the multislice forward model of [21] might carry more depth information than estimated, which the paper does not show.
- The search for prior 3D skyrmionium observations was limited (one web search plus the paper's own references).
- Values read from plots (Fig. 2c, Supp. Fig. 1) carry the reading uncertainties stated in 00_extraction.md.
