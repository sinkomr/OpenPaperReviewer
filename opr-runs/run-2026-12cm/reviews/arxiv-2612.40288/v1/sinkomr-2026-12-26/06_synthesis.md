# Review of "Symmetry lowering controls the Kerr response in altermagnetic V$_{1/3}$NbS$_2$"

| | |
|---|---|
| Paper | arXiv:2612.40288v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports spatially resolved, temperature-modulated Kerr measurements on a V1/3NbS2 crystal, finds regions of different and opposite signal under the same training field, and compares three of them by FIB lamellae, 4D-STEM and electron diffraction. The Kerr observations stand, as does the presence of mixed two-layer and three-layer intercalant stacking, with more two-layer material in the lamellae from stronger-signal spots. The structural mechanism does not. The most important reason: the superlattice peaks for k = 1 and k = 2 move in opposite directions, which a shear strain cannot do and which mixed stacking does, so the shear strain, the strain gradients and the mechanism built on them are not shown. Nothing measured sets the sign of the Kerr signal, and no electronic structure is measured or calculated.

**In plain language.** Different places on one crystal respond differently, and even oppositely, to polarized light in a magnetic state. The authors looked at the atomic layering under three such places and found that it differs. That links layering to the strength of the signal in those three places, but it does not yet explain why the sign flips. The claimed internal stretching of the lattice has a simpler explanation in the way the layers are stacked.

## 2. What the paper establishes

- The T-modulated Kerr signal varies strongly across the crystal, reverses with the training field, and has opposite field-odd signs at Spots II and III (B-02, B-03, B-05, B-07). Rotating the probe polarization over 180° and training in both directions are sound controls. Field training of domains explains the reversal (B-06), and Kerr rotation shares the symmetry of σxy (B-01).
- Fig. 1a shows the anomalous Hall step setting in well below TN (A-06).
- Intercalants occupy A, B and C sites in an ordered NbS2 host (C-01). The three lamellae order in two-layer content as they order in signal size (C-05), seen in two fields of view. Simulated patterns support the identification of the two periodicities.
- The superlattice peaks are displaced from the two-layer positions, referenced to the host lattice (D-01). The ideal P6322 structure gives no Friedel asymmetry in the simulation (D-05).
- The imported statements on MnTe strain and on AB and ABC Hall channels are supported (A-01, A-02, A-03, C-07).

## 3. Main problems

### 3.1 Critical

#### I-1: The peak shifts do not show shear strain or strain gradients (D-02, D-03, D-04)

A homogeneous shear εyz (u_y = γz) shifts a (0kl) reflection in l by an amount proportional to k: k = 1 and k = 2 move the same way, k = 2 twice as far. Fig. 3b shows equal and opposite shifts. Stacking faults give exactly that. For intercalants on A, B and C sites, the k = 1 and k = 2 profiles are mirror images about l = 1 for any layer sequence, and they shift when one three-layer sense predominates in the probed area (ideal ABC: l = 1 ∓ 1/3). In the reviewer's kinematic calculation (60 intercalant gaps, 150 random sequences, one sense favoured, position of the peak maximum) the shifts are ±0.048, ±0.108 and ±0.18 for three-layer fractions 0.19, 0.36 and 0.57. The measured tilt angles correspond to about 0.09 (I), 0.07 (II) and 0.03 (III), taking the paper's 15° for three-layer stacking as 1/3. This also explains why Spot I, with most three-layer stacking, has the largest θ. The authors might reply that "shear" means the average registry shift of a faulted stack, as their "incomplete transformation" wording suggests; but they go on to assign a strain εyz, a strained intermediate state and strain gradients, which undistorted faults do not provide.

![Fig. 3b line profiles](figures/fig3b.png)

*The k = 1 (blue) and k = 2 (magenta) peaks lie on opposite sides of the expected position. From Fig. 3b of Fender et al., arXiv:2612.40288v1; cropped, nothing else changed.*

The shear strain is the only basis for "accommodated by shear strains" (D-03). The gradient claim (D-04) compares one θ per lamella across spots tens of micrometres apart (about 7×10² m⁻¹ from I to III), measures nothing inside a high-response region, and sits beside the statement that those regions have reduced strain.

**What would resolve it:** fit the 0kl streak profiles with a stacking-fault model, and map strain in real space from the existing 4D-STEM data, showing a component that survives after faults are accounted for.

#### I-2: Nothing shown determines the sign (E-08, E-04)

II and III respond with opposite sign, but no measured structural quantity differs in sign or separates them that way: both are two-layer majority, their θ values and fractions follow the same trend as I, and their diffraction asymmetry is described alike. No coupling term is written for strain, gradient or polarization, and none of the three is established. **What would resolve it:** a structural or chemical quantity, measured at many positive and negative regions, that changes with the sign, together with the symmetry-allowed term that uses it.

### 3.2 Major

#### I-3: Reshaping of the electronic structure is not measured (E-01)

The abstract says the paper demonstrates that local symmetry breaking reshapes the altermagnetic electronic structure. The Kerr response, an optical Hall conductivity, does differ between places with different stacking, and cited work gives AB and ABC material different Hall behaviour. There is no spectroscopy of the bands and no band or conductivity calculation. **What would resolve it:** a σxy(ω) calculation for the proposed structures, or spatially resolved photoemission.

#### I-4: Inversion breaking and vanadium displacement are not isolated (D-06, D-07, D-09)

The asymmetry is real and the ideal structure does not give it in simulation. But mis-tilt, which the SI names as a possible source, is not quantified; the host-dominated 00l row is strongly asymmetric in all three patterns, with a smooth sign change in II; and the stacking faults the paper images are not simulated. Deb et al. [C-007] note that mis-tilt can mimic polar contrast in thin samples and can be told apart with pixelated-detector data. The displaced-V models are imposed and compared by eye, each matching only part of the data. The III-over-I comparison has no thickness or tilt matching. The alternating 02l contrast in III remains a candidate signature. (The drawn "P31 2" cell also cannot have that symmetry, D-08.)

#### I-5: The amplitude–stacking link rests on three points and an untested threshold (C-06, E-03; see also C-03)

Signals are about 1:5:22 while two-layer fractions are 37:55:71 % (Fig. 2f) or 49:58:62 % (Fig. S5d). This is a rank order, not a scaling. Fractions come from separate Otsu thresholds with no error estimate. The compared quantity is a temperature-modulated signal at 8 K, proportional to dθK/dT times an unmeasured temperature swing. **What would resolve it:** ten or more spots, static Kerr angle, threshold test, composition by EDS.

#### I-6: Causal and general statements outrun the comparison (E-02, E-05, E-07, D-10)

"Controls", "produces" and "generalized to any altermagnet" rest on three naturally occurring regions of one crystal, with nothing varied deliberately. "Reduced strain" in AB-rich regions is the same peak shift that follows stacking content. The supported form: Kerr amplitude correlates with stacking order among three regions, and sign varies for a reason not yet identified.

## 4. Minor and cosmetic points

- A-04: "both structures are altermagnetic" conflicts with the cited ref. 20 (preprint version), which proposes a 120° spiral for the ABC phase; ref. 21 reports A-type order.
- A-05: the neutron data are consistent with k = 0 order but do not "directly confirm" collinear A-type order; refs. 19 and 21 support it.
- A-07: the Raman legend and caption assign opposite colours to Spots I and III.
- B-04: Spot I has a field-odd feature near 50 K and Spot III is nonzero to about 50 K, against "emerge well below TN". The 50 K feature deserves discussion.
- C-02: three near-surface lamellae do not show "throughout the crystal". C-04: domain lengths are not measured.
- D-08: a cell with NbS2 layers every c′/4 cannot have a 3₁ axis along c; please check the label and publish the structure file.
- E-06: the stabilization of AB regions by strain is speculation.
- Reference 16 should be removed from the Berry-curvature sentence (p. 2); it is a valley-splitting study. Reference 19 alone does not support the exclusive two-layer contribution; cite refs. 20 and 21.
- The probed depth is given as about 20 nm (p. 4) and about 50 nm (SI 3.2).
- No data or code statement; the transport crystal is not identified.

## 6. References

Ref. 21 [C-003] supports its uses. Ref. 19 [C-001] and ref. 20 [C-002] support theirs in part. Ref. 13 [C-004] and the EWPC and Friedel-contrast method papers [C-008, C-007] support theirs. Ref. 16 [C-005] does not support its use. Ref. 32 [C-006] supports in part.

## 7. Methods

Sound: polarization-rotated, field-reversed Kerr mapping; host-referenced peak positions with reported distortion residual; two fields of view for stacking; simulations identifying the two periodicities and a null simulation for the ideal structure. Gaps: T-modulated signal used as Kerr strength; thresholded stacking fractions without uncertainty; strain not separated from stacking disorder; tilt and faults not treated in the diffraction asymmetry; three spots; no composition measurement; no data statement.

## 8. What would settle the open questions

The first two form the smallest set that addresses the Critical findings.

1. Fit the superlattice streaks with a stacking model and map residual strain in real space (I-1).
2. Find, over many regions of both signs, a structural or chemical variable that tracks the sign (I-2).
3. Calculate σxy at 633 nm for the candidate structures, or measure the local bands (I-3).
4. Static Kerr angle at more spots, with stacking fraction and EDS (I-5).
5. Tilt- and thickness-fitted, fault-containing diffraction simulations; column-position measurements of V (I-4).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: strong spatial inhomogeneity | established |
| B-07: opposite signs need a further degree of freedom | established |
| C-06: MOKE strength scales with fraction | established in part |
| D-02: shifts show shear strain | contradicted |
| D-03: accommodation by shear strains | not established |
| D-04: strain gradients in hotspots promote polar displacements | not established |
| D-06: asymmetry indicates local inversion breaking | established in part |
| D-09: hotspot distortion is stronger | established in part |
| D-10: AB-rich regions have less disorder and strain and more distortion | established in part |
| E-01: electronic structure reshaped | established in part |
| E-02: produces varying MOKE with opposite contrast | established in part |
| E-03: defects determine the magnitude | established in part |
| E-08: defects determine the sign | not established |
| E-04: three mechanisms offer the sign mechanism | not established |
| E-05: title: symmetry lowering controls Kerr | established in part |
| E-07: generalizes to any disordered altermagnet | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | altermagnet sensitivity and MnTe strain | 1 | Supported | none | Medium |
| A-02 | structural perturbations couple to the multipole | 1 | Supported | none | Medium |
| A-03 | two polytypes and their Hall channels | 1 | Supported | none | High |
| A-04 | both polytypes altermagnetic | 1 | Partially Supported | Minor | Medium |
| A-05 | neutron confirmation of A-type order | 2 | Partially Supported | Minor | High |
| A-06 | AHE onset below ordering temperature | 1 | Supported | none | High |
| A-07 | Raman intercalant mode by spot | 1 | Unsupported | Minor | High |
| B-01 | MOKE and AHE share symmetry constraints | 1 | Supported | none | High |
| B-02 | strong spatial inhomogeneity | 2 | Supported | none | High |
| B-03 | reversal with training field | 1 | Supported | none | High |
| B-04 | onset well below TN in all regions | 1 | Contradicted | Minor | High |
| B-05 | Spot III higher onset and amplitude | 1 | Supported | none | High |
| B-06 | Mz coupling explains field reversal | 1 | Supported | none | Medium |
| B-07 | opposite signs need a further degree of freedom | 2 | Supported | none | Medium |
| C-01 | host ordered, V on three sites | 1 | Supported | none | High |
| C-02 | coexisting domains throughout crystal | 2 | Partially Supported | Minor | High |
| C-03 | EWPC quantifies stacking fractions | 2 | Partially Supported | Minor | High |
| C-04 | hotspot III has longer coherent two-layer domains | 2 | Partially Supported | Minor | Medium |
| C-05 | MOKE increases with two-layer fraction | 2 | Supported | none | High |
| C-06 | MOKE strength scales with fraction | 2 | Partially Supported | Major | High |
| C-07 | only two-layer contributes to sigma_xy | 1 | Supported | none | Medium |
| D-01 | superlattice peaks displaced | 2 | Supported | none | Medium |
| D-02 | shifts show shear strain | 2 | Contradicted | Critical | High |
| D-03 | accommodation by shear strains | 2 | Unsupported | Critical | High |
| D-04 | strain gradients in hotspots promote polar displacements | 3 | Unsupported | Critical | High |
| D-05 | ideal structure shows no asymmetry | 1 | Supported | none | Medium |
| D-06 | asymmetry indicates local inversion breaking | 2 | Partially Supported | Major | Medium |
| D-07 | V displacements as the source | 3 | Unsupported | Major | Medium |
| D-08 | P3_1 2 chiral model | 1 | Contradicted | Minor | High |
| D-09 | hotspot distortion is stronger | 2 | Partially Supported | Major | Medium |
| D-10 | AB-rich regions have less disorder and strain and more distortion | 2 | Partially Supported | Major | High |
| E-01 | electronic structure reshaped | 3 | Partially Supported | Major | Medium |
| E-02 | produces varying MOKE with opposite contrast | 2 | Partially Supported | Major | High |
| E-03 | defects determine the magnitude | 2 | Partially Supported | Major | High |
| E-08 | defects determine the sign | 3 | Unsupported | Critical | Medium |
| E-04 | three mechanisms offer the sign mechanism | 3 | Unsupported | Critical | Medium |
| E-05 | title: symmetry lowering controls Kerr | 3 | Partially Supported | Major | High |
| E-06 | strain may stabilize AB-rich regions | 2 | Unsupported | Minor | Medium |
| E-07 | generalizes to any disordered altermagnet | 3 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ray et al. 2025 | full_text | confirmed |
| C-002 | Fender et al. 2025 (arXiv v1) | full_text | confirmed |
| C-003 | Lygouras et al. 2026 | full_text | confirmed |
| C-004 | Smolenski et al. 2025 | abstract | confirmed |
| C-005 | Bouzidi et al. 2026 | abstract | confirmed |
| C-006 | Khodas et al. 2026 | abstract | confirmed |
| C-007 | Deb et al. 2020 (arXiv v1) | full_text | confirmed |
| C-008 | Padgett et al. 2020 (arXiv v3) | abstract | confirmed |

## Appendix C: Limits of this review

- The eight outside sources this review relies on were opened, some at abstract level only (Appendix B). The paper's other references were not relied on: refs. 14, 15, 27, 28 and 31 were not confirmed, and background and coupling references (including 23–25, 30) were checked for record only or not opened.
- Refs. 20, 21 and 29 were read as arXiv versions; only the relevant passages of 20, 21 and 29 were examined.
- Ref. 19 was read through a web-fetch sub-agent; its supplement was not opened.
- No raw data, structure files or code were available.
- The fault calculation in I-1 is a kinematic one-dimensional model, not a dynamical diffraction simulation or a fit to the paper's data; the fault statistics are assumed.
- The benchmark for the T-modulated MOKE checklist item (P-15) is unverified judgement.
